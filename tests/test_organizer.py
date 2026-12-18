from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from threading import Barrier
from uuid import UUID, uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from catraca.app import app
from catraca.bootstrap import DEMO_PASSWORD, bootstrap
from catraca.database import engine
from catraca.sales.controllers.purchase import buy
from catraca.sales.models.ticket import PaymentJob
from catraca.sales.repositories.payments import apply_payment
from catraca.sales.schemas.purchase import PartnerBuyer

MANAGE = "/api/organizer/events"
INVALID = "Ingresso inválido para este evento"
NOT_CONFIRMED = "Ingresso não confirmado"
ALREADY_USED = "Ingresso já utilizado"
ADMITTED = "Entrada liberada"


@pytest.fixture(scope="module", autouse=True)
def migrated():
    bootstrap()


def login(email):
    browser = TestClient(app)
    token = browser.get("/api/identity/csrf").json()["csrf"]
    response = browser.post(
        "/api/identity/login",
        data={"email": email, "password": DEMO_PASSWORD, "csrf": token},
    )
    assert response.status_code == 200
    return browser, browser.get("/api/identity/csrf").json()["csrf"]


def create_event(browser, token, capacity=5):
    fields = {
        "name": "Evento " + str(uuid4()),
        "starts_at": (datetime.now(UTC) + timedelta(days=35)).isoformat(),
        "location": "Auditório",
        "capacity": str(capacity),
        "price": "100.00",
        "csrf": token,
    }
    response = browser.post(MANAGE, data=fields)
    assert response.status_code == 201
    event_id = response.json()["id"]
    path = MANAGE + "/" + event_id
    assert browser.post(path + "/publish", data={"csrf": token}).status_code == 200
    return event_id, fields


def partner_purchase(event_id, suffix="1"):
    with Session(engine()) as db, db.begin():
        return buy(
            db,
            UUID(event_id),
            PartnerBuyer("partner@example.org"),
            "0" * 15 + suffix,
        )


def pay(receipt, outcome):
    with Session(engine()) as db, db.begin():
        job = db.scalar(
            select(PaymentJob).where(PaymentJob.ticket_id == UUID(receipt["ticketId"]))
        )
        job.due_at = datetime.now(UTC) - timedelta(seconds=1)
        apply_payment(db, job.id, outcome)


def enter(browser, token, event_id, code):
    return browser.post(
        MANAGE + "/" + event_id + "/check-in", data={"csrf": token, "code": code}
    )


def assert_decision(response, message, admitted=False):
    assert response.status_code == 200
    assert response.json() == {"message": message, "admitted": admitted}


def test_checkin_policy_and_concurrent_read():
    owner, owner_csrf = login("a@example.org")
    second, second_csrf = login("a@example.org")
    event_id, _ = create_event(owner, owner_csrf)
    other, _ = create_event(owner, owner_csrf)
    unrelated = partner_purchase(other)
    confirmed = partner_purchase(event_id)
    declined = partner_purchase(event_id, "2")
    pending = partner_purchase(event_id, "3")
    pay(confirmed, "approved")
    pay(declined, "declined")

    assert_decision(enter(owner, owner_csrf, event_id, "ZZZZZZZZ"), INVALID)
    assert_decision(enter(owner, owner_csrf, event_id, unrelated["code"]), INVALID)
    for receipt in (declined, pending):
        assert_decision(
            enter(owner, owner_csrf, event_id, receipt["code"]), NOT_CONFIRMED
        )

    start = Barrier(2)

    def attempt(session):
        browser, csrf = session
        start.wait(timeout=5)
        return enter(browser, csrf, event_id, confirmed["code"])

    with ThreadPoolExecutor(max_workers=2) as pool:
        both = list(pool.map(attempt, [(owner, owner_csrf), (second, second_csrf)]))
    assert all(response.status_code == 200 for response in both)
    assert sorted(response.json()["message"] for response in both) == sorted(
        [ADMITTED, ALREADY_USED]
    )
    assert sum(response.json()["admitted"] for response in both) == 1
    assert_decision(enter(owner, owner_csrf, event_id, confirmed["code"]), ALREADY_USED)
    assert owner.get(MANAGE + "/" + event_id).json()["metrics"]["checkins"] == 1


def test_checkin_rejects_unauthorized_and_cross_event_access():
    owner, owner_csrf = login("a@example.org")
    other_owner, other_csrf = login("b@example.org")
    participant, participant_csrf = login("p@example.org")
    event_id, _ = create_event(owner, owner_csrf)
    receipt = partner_purchase(event_id)
    pay(receipt, "approved")
    path = MANAGE + "/" + event_id
    initial = owner.get(path).json()

    for browser, csrf, status in [
        (other_owner, other_csrf, 404),
        (participant, participant_csrf, 403),
        (TestClient(app), "", 401),
        (owner, "", 403),
        (owner, other_csrf, 403),
    ]:
        denied = enter(browser, csrf, event_id, receipt["code"])
        assert denied.status_code == status
        assert receipt["code"] not in denied.text
        assert initial["name"] not in denied.text
    nonexistent = enter(other_owner, other_csrf, str(uuid4()), receipt["code"])
    assert (
        nonexistent.json()
        == enter(other_owner, other_csrf, event_id, receipt["code"]).json()
    )
    assert owner.get(path).json() == initial


def test_metrics_preserve_historical_prices_across_channels():
    owner, owner_csrf = login("a@example.org")
    participant, participant_csrf = login("p@example.org")
    event_id, fields = create_event(owner, owner_csrf, 3)
    path = MANAGE + "/" + event_id
    purchase = participant.post(
        f"/api/events/{event_id}/purchases",
        data={"cardNumber": "0" * 15 + "1", "csrf": participant_csrf},
    )
    assert purchase.status_code == 202
    for receipt in (purchase.json(), partner_purchase(event_id)):
        pay(receipt, "approved")
    assert (
        owner.post(path + "/edit", data=fields | {"price": "150.00"}).status_code == 200
    )
    third = partner_purchase(event_id)

    metrics = owner.get(path).json()["metrics"]
    assert metrics == dict(
        confirmed=2,
        pending=1,
        checkins=0,
        available_seats=0,
        revenue_cents=20000,
        refunded=0,
    )
    pay(third, "approved")
    metrics = metrics | {"confirmed": 3, "pending": 0, "revenue_cents": 35000}
    assert owner.get(path).json()["metrics"] == metrics
    assert_decision(enter(owner, owner_csrf, event_id, third["code"]), ADMITTED, True)
    assert owner.get(path).json()["metrics"] == metrics | {"checkins": 1}


def cancel(browser, token, event_id):
    return browser.post(MANAGE + "/" + event_id + "/cancel", data={"csrf": token})


def test_cancellation_preserves_states_and_checkin_precedence():
    from catraca.sales.controllers.history import get_ticket

    owner, owner_csrf = login("a@example.org")
    other_owner, other_csrf = login("b@example.org")
    participant, participant_csrf = login("p@example.org")
    event_id, fields = create_event(owner, owner_csrf, 3)
    path = MANAGE + "/" + event_id
    confirmed = partner_purchase(event_id)
    pending = partner_purchase(event_id, "3")
    pay(confirmed, "approved")
    assert_decision(
        enter(owner, owner_csrf, event_id, confirmed["code"]), ADMITTED, True
    )
    before = owner.get(path).json()
    for browser, csrf, status in [
        (other_owner, other_csrf, 404),
        (participant, participant_csrf, 403),
        (TestClient(app), "", 401),
        (owner, "", 403),
        (owner, other_csrf, 403),
    ]:
        response = cancel(browser, csrf, event_id)
        assert response.status_code == status
        assert before["name"] not in response.text
        assert owner.get(path).json() == before

    for _ in range(2):
        response = cancel(owner, owner_csrf, event_id)
        assert response.status_code == 200
        assert response.json() == {"message": "Evento cancelado"}

    assert owner.get(path).json()["status"] == "cancelled"
    assert owner.get(path).json()["metrics"] == dict(
        confirmed=0,
        pending=0,
        checkins=0,
        available_seats=0,
        revenue_cents=0,
        refunded=1,
    )
    assert event_id not in {event["id"] for event in owner.get("/api/events").json()}
    assert owner.post(path + "/edit", data=fields).status_code == 409
    assert owner.post(path + "/publish", data={"csrf": owner_csrf}).status_code == 409
    purchase = participant.post(
        f"/api/events/{event_id}/purchases",
        data={"cardNumber": "0" * 15 + "1", "csrf": participant_csrf},
    )
    assert purchase.status_code == 404

    pay(pending, "approved")
    with Session(engine()) as db:
        first = get_ticket(db, UUID(confirmed["ticketId"]))
        late = get_ticket(db, UUID(pending["ticketId"]))
    assert first["status"] == "refunded" and first["checkedIn"] is True
    assert late["status"] == "cancelled" and late["checkedIn"] is False
    assert_decision(enter(owner, owner_csrf, event_id, "ZZZZZZZZ"), INVALID)
    other, _ = create_event(owner, owner_csrf)
    foreign = partner_purchase(other)
    assert_decision(enter(owner, owner_csrf, event_id, foreign["code"]), INVALID)
    for receipt in (confirmed, pending):
        assert_decision(
            enter(owner, owner_csrf, event_id, receipt["code"]), "Evento cancelado"
        )


def test_draft_cannot_be_cancelled():
    owner, token = login("a@example.org")
    response = owner.post(
        MANAGE,
        data={
            "name": "Rascunho " + str(uuid4()),
            "starts_at": (datetime.now(UTC) + timedelta(days=35)).isoformat(),
            "location": "Auditório",
            "capacity": "1",
            "price": "10.00",
            "csrf": token,
        },
    )
    assert response.status_code == 201
    event_id = response.json()["id"]
    assert cancel(owner, token, event_id).status_code == 409
    assert owner.get(MANAGE + "/" + event_id).json()["status"] == "draft"
