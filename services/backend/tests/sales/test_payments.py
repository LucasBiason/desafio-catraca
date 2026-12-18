from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from catraca.app import app
from catraca.database import engine
from catraca.sales.controllers.purchase import buy
from catraca.sales.models.ticket import PaymentJob, Ticket
from catraca.sales.schemas.purchase import SaleError
from catraca.sales.validators.purchase import payment_profile


def test_payment_port(make_event, participant, monkeypatch):
    key = "fixture-private-service"
    monkeypatch.setenv("PAYMENT_SERVICE_TOKEN", key)
    browser = TestClient(app)
    jobs = "/internal/payments/jobs"
    headers = {"Authorization": "Bearer " + key}
    assert browser.get(jobs).status_code == 401
    event_id = make_event()
    with Session(engine()) as db, db.begin():
        receipt = buy(db, event_id, participant, "0" * 15 + "3")
        job = db.scalar(
            select(PaymentJob).join(Ticket).where(Ticket.event_id == event_id)
        )
        job_id = str(job.id)
    path = jobs + "/" + job_id + "/result"

    def post(outcome):
        return browser.post(
            path, headers=headers, json={"outcome": outcome}
        ).status_code

    assert post("approved") == 409
    assert post("nope") == 422
    with Session(engine()) as db, db.begin():
        job = db.get(PaymentJob, job_id)
        job.due_at = datetime.now(UTC) - timedelta(seconds=1)
    visible = next(
        j for j in browser.get(jobs, headers=headers).json() if j["jobId"] == job_id
    )
    assert (
        set(visible) == {"jobId", "profile", "dueAt"}
        and visible["profile"] == "slow_accept"
    )
    assert post("declined") == 409
    assert post("approved") == 204
    with Session(engine()) as db:
        when = db.get(Ticket, receipt["ticketId"]).transitioned_at
    assert post("approved") == 204 and post("declined") == 409
    with Session(engine()) as db:
        assert db.get(Ticket, receipt["ticketId"]).transitioned_at == when
    assert (
        browser.post(
            jobs + "/" + str(uuid4()) + "/result",
            headers=headers,
            json={"outcome": "approved"},
        ).status_code
        == 404
    )


def test_profiles_and_card_validation():
    assert [
        payment_profile("0" * 12 + suffix)
        for suffix in ("0001", "0002", "0003", "0004", "9876")
    ] == ["fast_accept", "fast_decline", "slow_accept", "slow_decline", "fast_decline"]
    for invalid in ("1" * 15, "2" * 17, "A" * 16, "１" * 16):
        with pytest.raises(SaleError):
            payment_profile(invalid)
