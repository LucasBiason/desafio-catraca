from datetime import UTC, datetime, timedelta
from secrets import token_hex
from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from catraca.events.repositories.events import Events
from catraca.sales.models.ticket import PaymentJob, Ticket
from catraca.sales.schemas.purchase import SaleError


def occupied(db: Session, event_id: UUID):
    return db.scalar(
        select(func.count(Ticket.id)).where(
            Ticket.event_id == event_id, Ticket.status.in_(("pending", "confirmed"))
        )
    )


def reserve(db: Session, event_id: UUID, buyer: dict, profile: str):
    event = Events(db).locked(event_id)
    if event is None or event.status != "published":
        raise SaleError("event_not_available")
    if occupied(db, event_id) >= event.capacity:
        raise SaleError("sold_out")
    now = datetime.now(UTC)
    for _ in range(4):
        try:
            with db.begin_nested():
                ticket = Ticket(
                    event_id=event_id,
                    price_cents=event.price_cents,
                    code=token_hex(8).upper(),
                    created_at=now,
                    **buyer,
                )
                db.add(ticket)
                db.flush()
            break
        except IntegrityError as exc:
            if (
                getattr(getattr(exc.orig, "diag", None), "constraint_name", None)
                != "uq_ticket_code"
            ):
                raise
    else:
        raise RuntimeError("Falha ao emitir código do ingresso.")
    delay = 35 if profile.startswith("slow_") else 3
    db.add(
        PaymentJob(
            ticket_id=ticket.id, profile=profile, due_at=now + timedelta(seconds=delay)
        )
    )
    db.flush()
    return ticket
