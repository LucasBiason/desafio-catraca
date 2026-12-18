from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from catraca.app import app
from catraca.bootstrap import DEMO_PASSWORD, bootstrap
from catraca.partners.auth import DEMO_PARTNER_KEY

KEY = {"X-Api-Key": DEMO_PARTNER_KEY}
BASE = "/api/partner"
MANAGE = "/api/organizer/events"


@pytest.fixture(scope="module", autouse=True)
def migrated():
    bootstrap()


def login(email):
    client = TestClient(app)
    csrf = client.get("/api/identity/csrf").json()["csrf"]
    assert (
        client.post(
            "/api/identity/login",
            data={
                "email": email,
                "password": DEMO_PASSWORD,
                "csrf": csrf,
            },
        ).status_code
        == 200
    )
    return client, client.get("/api/identity/csrf").json()["csrf"]


def make_event(capacity=2):
    owner, csrf = login("a@example.org")
    event = owner.post(
        MANAGE,
        data={
            "csrf": csrf,
            "name": str(uuid4()),
            "starts_at": (datetime.now(UTC) + timedelta(days=30)).isoformat(),
            "location": "Recinto",
            "capacity": capacity,
            "price": "100",
        },
    ).json()
    return event, owner, csrf


@pytest.mark.parametrize("headers", [{}, {"X-Api-Key": "ficticia-incorreta"}])
def test_key_precedes_routing_and_parsing(headers):
    client = TestClient(app)
    for method, route in [
        ("GET", "/events"),
        ("POST", "/events/bad/purchases"),
        ("GET", "/tickets/bad"),
    ]:
        response = client.request(method, BASE + route, headers=headers, content=b"{")
        assert response.status_code == 401 and response.json() == {
            "error": "unauthorized"
        }


def test_public_offer_projection():
    client = TestClient(app, headers=KEY)
    event, owner, csrf = make_event()

    def offers():
        return {row["id"]: row for row in client.get(BASE + "/events").json()}

    assert event["id"] not in offers()
    assert (
        owner.post(
            MANAGE + "/" + event["id"] + "/publish", data={"csrf": csrf}
        ).status_code
        == 200
    )
    offer = offers()[event["id"]]
    assert set(offer) == {"id", "name", "startsAt", "priceCents", "availableSeats"}
    assert (offer["name"], offer["priceCents"], offer["availableSeats"]) == (
        event["name"],
        10000,
        2,
    )
    assert datetime.fromisoformat(offer["startsAt"]) == datetime.fromisoformat(
        event["starts_at"]
    )


def test_purchase_precedence_exact_shapes_and_terminal_states():
    from uuid import UUID

    from sqlalchemy.orm import Session

    from catraca.database import engine
    from catraca.events.models.event import Event
    from catraca.identity.principal import Principal
    from catraca.sales.controllers.operation import cancel_event

    client = TestClient(app, headers=KEY)
    event, owner, csrf = make_event(capacity=1)
    eid = event["id"]
    route = f"{BASE}/events/{eid}/purchases"
    card = "0000000000000001"
    valid = {"buyerEmail": "ficticio@example.org", "cardNumber": card}

    def failure(resp, status, code):
        assert (resp.status_code, resp.json()) == (status, {"error": code})

    for body in [
        None,
        "string",
        [],
        {},
        valid | {"buyerEmail": "invalido"},
        valid | {"cardNumber": 1111},
        valid | {"cardNumber": "１" * 16},
        valid | {"cardNumber": card + "8"},
        valid | {"extra": card},
    ]:
        failure(
            client.post(f"{BASE}/events/malformado/purchases", json=body),
            422,
            "invalid_request",
        )
    for malformed in [b"{", b"\xff"]:
        failure(
            client.post(
                route, content=malformed, headers={"Content-Type": "application/json"}
            ),
            422,
            "invalid_request",
        )
    for absent in ("malformado", str(uuid4()), eid):
        failure(
            client.post(f"{BASE}/events/{absent}/purchases", json=valid),
            404,
            "event_not_available",
        )
    assert (
        owner.post(MANAGE + "/" + eid + "/publish", data={"csrf": csrf}).status_code
        == 200
    )
    response = client.post(route, json=valid)
    assert response.status_code == 202
    receipt = response.json()
    assert (
        set(receipt) == {"ticketId", "code", "status"}
        and receipt["status"] == "pending"
    )
    lookup = f"{BASE}/tickets/{receipt['ticketId']}"
    assert client.get(lookup).json() == receipt | {"eventId": eid, "checkedIn": False}
    failure(client.post(route, json={}), 422, "invalid_request")
    failure(client.post(route, json=valid), 409, "sold_out")
    assert (
        next(e for e in client.get(BASE + "/events").json() if e["id"] == eid)[
            "availableSeats"
        ]
        == 0
    )
    with Session(engine()) as db, db.begin():
        event_row = db.get(Event, UUID(eid))
        cancel_event(db, event_row.id, Principal(event_row.owner_id, "organizer"))
    assert client.get(lookup).json()["status"] == "cancelled"
    assert eid not in {e["id"] for e in client.get(BASE + "/events").json()}
    failure(client.post(route, json=valid), 404, "event_not_available")
    for absent in ("unknown", str(uuid4())):
        failure(client.get(BASE + "/tickets/" + absent), 404, "ticket_not_found")


def test_personal_ticket_lookup_uses_same_receipt():
    event, owner, csrf = make_event()
    assert (
        owner.post(
            MANAGE + "/" + event["id"] + "/publish", data={"csrf": csrf}
        ).status_code
        == 200
    )
    person, csrf_p = login("p@example.org")
    response = person.post(
        "/api/events/" + event["id"] + "/purchases",
        data={"csrf": csrf_p, "cardNumber": "0000000000000002"},
    )
    assert response.status_code == 202
    receipt = response.json()
    detail = TestClient(app, headers=KEY).get(BASE + "/tickets/" + receipt["ticketId"])
    assert detail.json() == receipt | {"eventId": event["id"], "checkedIn": False}
