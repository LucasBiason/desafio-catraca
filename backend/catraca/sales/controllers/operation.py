from collections.abc import Callable
from datetime import UTC, datetime
from uuid import UUID

from fastapi import HTTPException
from sqlalchemy import case, func, select, update
from sqlalchemy.orm import Session

from catraca.events.models.event import Event
from catraca.events.repositories.events import Events
from catraca.identity.principal import Principal
from catraca.identity.validators.account import require_organizer
from catraca.sales.models.ticket import PaymentJob, Ticket

CheckInPolicy = Callable[[str, str | None, bool], tuple[bool, str]]


def check_in(
    db: Session, event_id: UUID, code: str, actor: Principal, decide: CheckInPolicy
) -> str:
    event = Events(db).require_owned_event(actor, event_id, lock=True)
    ticket = db.scalar(
        select(Ticket)
        .where(Ticket.event_id == event.id, Ticket.code == code)
        .with_for_update()
    )
    allowed, message = decide(
        event.status,
        ticket.status if ticket else None,
        bool(ticket and ticket.checked_in_at),
    )
    if allowed:
        if (
            ticket is None
            or event.status != "published"
            or ticket.status != "confirmed"
            or ticket.checked_in_at is not None
        ):
            raise ValueError("Política de entrada incompatível com o ingresso.")
        ticket.checked_in_at = datetime.now(UTC)
    return message


def cancel_event(db: Session, event_id: UUID, actor: Principal):
    event = Events(db).require_owned_event(actor, event_id, lock=True)
    if event.status == "cancelled":
        return
    if event.status != "published":
        raise HTTPException(409, "Só é possível cancelar eventos publicados.")
    event.status = "cancelled"
    db.execute(
        update(Ticket)
        .where(Ticket.event_id == event_id, Ticket.status.in_(("pending", "confirmed")))
        .values(
            status=case((Ticket.status == "pending", "cancelled"), else_="refunded"),
            transitioned_at=datetime.now(UTC),
        )
    )
    event_tickets = select(Ticket.id).where(Ticket.event_id == event_id)
    db.execute(
        update(PaymentJob)
        .where(PaymentJob.ticket_id.in_(event_tickets), PaymentJob.state == "waiting")
        .values(state="cancelled"),
        execution_options={"synchronize_session": False},
    )


def event_metrics(db: Session, event_id: UUID, actor: Principal):
    require_organizer(actor)
    confirmed = func.count(Ticket.id).filter(Ticket.status == "confirmed")
    pending = func.count(Ticket.id).filter(Ticket.status == "pending")
    checked = func.count(Ticket.id).filter(
        Ticket.status == "confirmed", Ticket.checked_in_at.is_not(None)
    )
    available = case(
        (Event.status == "cancelled", 0), else_=Event.capacity - confirmed - pending
    )
    revenue = func.coalesce(
        func.sum(Ticket.price_cents).filter(Ticket.status == "confirmed"), 0
    )
    refunded = func.count(Ticket.id).filter(Ticket.status == "refunded")
    query = (
        select(
            confirmed.label("confirmed"),
            pending.label("pending"),
            checked.label("checkins"),
            available.label("available_seats"),
            revenue.label("revenue_cents"),
            refunded.label("refunded"),
        )
        .select_from(Event)
        .outerjoin(Ticket)
        .where(Event.id == event_id, Event.owner_id == actor.user_id)
        .group_by(Event.id)
    )
    result = db.execute(query).mappings().one_or_none()
    if result is None:
        raise HTTPException(404, "Evento não encontrado.")
    return dict(result)
