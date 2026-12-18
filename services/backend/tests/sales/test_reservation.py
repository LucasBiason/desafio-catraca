import pytest
from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from catraca.database import engine
from catraca.events.repositories.events import Events
from catraca.sales.controllers.purchase import buy
from catraca.sales.models.ticket import PaymentJob, Ticket
from catraca.sales.schemas.purchase import SaleError


def test_atomic_reservation_and_price(make_event, participant):
    event_id = make_event(status="draft")
    with Session(engine()) as db, db.begin():
        with pytest.raises(SaleError, match="event_not_available"):
            buy(db, event_id, participant, "0" * 15 + "3")
        Events(db).locked(event_id).status = "published"
    with pytest.raises(RuntimeError), Session(engine()) as db, db.begin():
        buy(db, event_id, participant, "0" * 15 + "3")
        raise RuntimeError("rollback")
    with Session(engine()) as db, db.begin():
        assert not db.scalar(select(Ticket.id).where(Ticket.event_id == event_id))
        assert not db.scalar(
            select(PaymentJob.id).join(Ticket).where(Ticket.event_id == event_id)
        )
        for _ in range(2):
            assert buy(db, event_id, participant, "0" * 15 + "3")["status"] == "pending"
        repo = Events(db)
        event = repo.locked(event_id)
        with pytest.raises(HTTPException) as err:
            repo.edit(event, {"capacity": 1, "price_cents": 15000})
        assert err.value.status_code == 409
        assert (event.capacity, event.price_cents) == (2, 10000)
        repo.edit(event, {"capacity": 3, "price_cents": 15000})
        buy(db, event_id, participant, "0" * 15 + "3")
        prices = db.scalars(
            select(Ticket.price_cents).where(Ticket.event_id == event_id)
        ).all()
        assert sorted(prices) == [10000, 10000, 15000]
