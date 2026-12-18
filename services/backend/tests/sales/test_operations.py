from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from threading import Barrier
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from catraca.database import engine
from catraca.sales.controllers.history import get_ticket
from catraca.sales.controllers.operation import cancel_event, check_in, event_metrics
from catraca.sales.controllers.purchase import buy
from catraca.sales.models.ticket import PaymentJob, Ticket
from catraca.sales.repositories.payments import apply_payment


def policy(event, status, checked):
    if status is None:
        return False, "invalid"
    if event == "cancelled":
        return False, "cancelled"
    if status != "confirmed":
        return False, "pending"
    if checked:
        return False, "used"
    return True, "admitted"


def test_operations_and_late_result(make_event, participant, organizer):
    event_id = make_event()
    with Session(engine()) as db, db.begin():
        first = buy(db, event_id, participant, "0" * 15 + "1")
        slow = buy(db, event_id, participant, "0" * 15 + "3")
        job = db.scalar(
            select(PaymentJob).where(PaymentJob.ticket_id == UUID(first["ticketId"]))
        )
        job.due_at = datetime.now(UTC) - timedelta(seconds=1)
        apply_payment(db, job.id, "approved")
        late = db.scalar(
            select(PaymentJob.id).where(PaymentJob.ticket_id == UUID(slow["ticketId"]))
        )
        assert check_in(db, event_id, slow["code"], organizer, policy) == "pending"
        assert check_in(db, event_id, first["code"], organizer, policy) == "admitted"
        assert check_in(db, event_id, first["code"], organizer, policy) == "used"
        assert event_metrics(db, event_id, organizer) == dict(
            confirmed=1,
            pending=1,
            checkins=1,
            available_seats=0,
            revenue_cents=10000,
            refunded=0,
        )
    with Session(engine()) as db, db.begin():
        for _ in range(2):
            cancel_event(db, event_id, organizer)
            apply_payment(db, late, "approved")
        assert event_metrics(db, event_id, organizer) == dict(
            confirmed=0,
            pending=0,
            checkins=0,
            available_seats=0,
            revenue_cents=0,
            refunded=1,
        )
        historical = get_ticket(db, UUID(first["ticketId"]))
        assert historical["checkedIn"] and historical["status"] == "refunded"
        assert get_ticket(db, UUID(slow["ticketId"]))["status"] == "cancelled"


def test_race_checkin_cancel(make_event, participant, organizer):
    event_id = make_event()
    with Session(engine()) as db, db.begin():
        receipt = buy(db, event_id, participant, "0" * 15 + "1")
        ticket = db.get(Ticket, UUID(receipt["ticketId"]))
        job = db.scalar(select(PaymentJob).where(PaymentJob.ticket_id == ticket.id))
        job.due_at = datetime.now(UTC) - timedelta(seconds=1)
        apply_payment(db, job.id, "approved")
    start = Barrier(2)

    def mutate(cancel):
        start.wait(timeout=5)
        with Session(engine()) as db, db.begin():
            if cancel:
                return cancel_event(db, event_id, organizer)
            return check_in(db, event_id, receipt["code"], organizer, policy)

    with ThreadPoolExecutor(max_workers=2) as pool:
        decision, _ = list(pool.map(mutate, [False, True]))
    assert decision in ("cancelled", "admitted")
    with Session(engine()) as db:
        ticket = get_ticket(db, UUID(receipt["ticketId"]))
        assert ticket["status"] == "refunded" and ticket["checkedIn"] == (
            decision == "admitted"
        )
        assert event_metrics(db, event_id, organizer)["checkins"] == 0
