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
