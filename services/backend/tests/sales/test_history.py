from uuid import uuid4

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from catraca.app import app
from catraca.bootstrap import DEMO_PASSWORD
from catraca.database import engine
from catraca.sales.controllers.purchase import buy
from catraca.sales.schemas.purchase import PartnerBuyer


def login(email, register=False):
    client = TestClient(app)
    csrf = client.get("/api/identity/csrf").json()["csrf"]
    fields = {"email": email, "password": DEMO_PASSWORD, "csrf": csrf}
    if register:
        assert client.post(
            "/api/identity/register", data=fields | {"name": "Demo"}
        ).is_success
        fields["csrf"] = client.get("/api/identity/csrf").json()["csrf"]
    assert client.post("/api/identity/login", data=fields).is_success
    return client, client.get("/api/identity/csrf").json()["csrf"]


def test_browser_history_and_private_projections(make_event):
    a, csrf = login("p@example.org")
    b, second_csrf = login(str(uuid4()) + "@example.org", True)
    event_id = make_event(capacity=3)
    path = f"/api/events/{event_id}/purchases"
    history = "/api/me/tickets"
    card = "7070707070700003"
    assert a.post(path, data={"cardNumber": card, "csrf": "invalid"}).status_code == 403
    for bad in (card + "9", card[:-1], "A" + card[1:]):
        response = a.post(path, data={"cardNumber": bad, "csrf": csrf})
        assert response.status_code == 422 and bad not in response.text
    assert (
        a.post(
            path,
            data={"cardNumber": card, "csrf": csrf, "participant_id": str(uuid4())},
        ).status_code
        == 422
    )
    result = a.post(path, data={"cardNumber": card, "csrf": csrf})
    assert result.status_code == 202
    receipt = result.json()
    assert (
        set(receipt) == {"ticketId", "status", "code"}
        and receipt["status"] == "pending"
    )
    second = b.post(path, data={"cardNumber": card, "csrf": second_csrf}).json()
    with Session(engine()) as db, db.begin():
        partner = buy(db, event_id, PartnerBuyer("p@example.org"), card)
    assert a.post(path, data={"cardNumber": card, "csrf": csrf}).status_code == 409
    mine = a.get(history + "?participant_id=" + str(uuid4()))
    ids = {t["ticketId"] for t in mine.json()}
    assert receipt["ticketId"] in ids
    assert not ids.intersection({second["ticketId"], partner["ticketId"]})
    assert card not in mine.text and card not in result.text
    assert set(t["ticketId"] for t in b.get(history).json()) == {second["ticketId"]}
    assert a.post("/api/identity/logout", data={"csrf": csrf}).status_code == 204
    assert a.get(history).status_code == 401
