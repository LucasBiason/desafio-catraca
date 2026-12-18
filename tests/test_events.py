from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient

from catraca.app import app
from catraca.bootstrap import DEMO_PASSWORD, bootstrap
from catraca.events.schemas.event_form import EventForm
from catraca.events.validators.events import validated_fields

MANAGE = "/api/organizer/events"


@pytest.fixture(scope="module", autouse=True)
def migrated():
    bootstrap()


def authenticated(email):
    browser = TestClient(app)
    csrf = browser.get("/api/identity/csrf").json()["csrf"]
    response = browser.post(
        "/api/identity/login",
        data={
            "email": email,
            "password": DEMO_PASSWORD,
            "csrf": csrf,
        },
    )
    assert response.status_code == 200
    return browser, browser.get("/api/identity/csrf").json()["csrf"]


def fields(csrf):
    return dict(
        name=str(uuid4()),
        starts_at=(datetime.now(UTC) + timedelta(days=7)).isoformat(),
        location="Auditório",
        capacity="2",
        price="100.00",
        csrf=csrf,
    )


def test_required_fields_and_boundaries_preserve_draft():
    a, token = authenticated("a@example.org")
    valid = fields(token)
    saved = a.post(MANAGE, data=valid)
    assert saved.status_code == 201
    event = saved.json()
    assert event["price_cents"] == 10000 and event["status"] == "draft"
    path = MANAGE + "/" + event["id"]
    invalid = [
        {k: v for k, v in valid.items() if k != missing}
        for missing in ("name", "starts_at", "location", "capacity", "price")
    ]
    invalid += [
        valid | {key: value}
        for key, value in [
            ("capacity", "0"),
            ("capacity", "1.5"),
            ("capacity", "2147483648"),
            ("price", "0"),
            ("price", "0.001"),
            ("price", "21474836.48"),
            ("name", "  "),
            ("location", " "),
            ("owner_id", str(uuid4())),
            ("starts_at", "2035-01-01T10:00"),
            ("starts_at", "2000-01-01T10:00Z"),
        ]
    ]
    initial_detail = a.get(path).json()
    assert initial_detail == event | {
        "metrics": dict(
            confirmed=0,
            pending=0,
            checkins=0,
            available_seats=2,
            revenue_cents=0,
            refunded=0,
        )
    }
    before = len(a.get(MANAGE).json())
    for bad in invalid:
        assert a.post(MANAGE, data=bad).status_code == 422
        assert a.post(path + "/edit", data=bad).status_code == 422
        assert a.get(path).json() == initial_detail
    assert len(a.get(MANAGE).json()) == before
    assert (
        a.post(path + "/edit", data=valid | {"name": "Editado"}).json()["name"]
        == "Editado"
    )
    other = a.post(MANAGE, data=fields(token)).json()
    assert event["id"] != other["id"]
    assert a.post("/api/identity/logout", data={"csrf": token}).status_code == 204
    a, _ = authenticated("a@example.org")
    for expected in (event, other):
        assert a.get(MANAGE + "/" + expected["id"]).json()["id"] == expected["id"]


def test_future_boundary():
    now = datetime.now(UTC)
    form = EventForm(**(fields("") | {"starts_at": now}))
    with pytest.raises(HTTPException) as rejected:
        validated_fields(form, now)
    assert rejected.value.status_code == 422
    assert validated_fields(form, now - timedelta(microseconds=1))["starts_at"] == now


def test_publication_and_authorization_isolate_organizers():
    a, csrf_a = authenticated("a@example.org")
    b, csrf_b = authenticated("b@example.org")
    participant, csrf_p = authenticated("p@example.org")
    public = TestClient(app)
    event = a.post(MANAGE, data=fields(csrf_a)).json()
    path = MANAGE + "/" + event["id"]
    missing = MANAGE + "/" + str(uuid4())
    assert event["id"] not in {item["id"] for item in public.get("/api/events").json()}
    for browser, csrf, expected in [
        (b, csrf_b, 404),
        (participant, csrf_p, 403),
        (public, "", 401),
    ]:
        assert browser.get(path).status_code == expected
        assert browser.post(path + "/edit", data=fields(csrf)).status_code == expected
        assert (
            browser.post(path + "/publish", data={"csrf": csrf}).status_code == expected
        )
    assert b.get(missing).json() == b.get(path).json()
    assert a.post(path + "/publish", data={"csrf": csrf_b}).status_code == 403
    assert a.post(path + "/edit", data=fields(csrf_b)).status_code == 403
    initial_detail = a.get(path).json()
    assert {k: initial_detail[k] for k in event} == event
    assert all(item["id"] != event["id"] for item in b.get(MANAGE).json())
    for _ in range(2):
        assert a.post(path + "/publish", data={"csrf": csrf_a}).json() == event | {
            "status": "published"
        }
    projection = {
        k: event[k] for k in ("id", "name", "starts_at", "location", "price_cents")
    }
    projection["available_seats"] = 2
    assert projection in public.get("/api/events").json()
    assert projection in b.get("/api/events").json()
    assert a.get(path).json() == initial_detail | {"status": "published"}
