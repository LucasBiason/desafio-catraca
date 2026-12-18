from uuid import UUID

from sqlalchemy import case, func, select
from sqlalchemy.orm import Session

from catraca.events.models.event import Event
from catraca.sales.models.ticket import Ticket


def inventory_query():
    occupied = func.count(Ticket.id).filter(Ticket.status.in_(("pending", "confirmed")))
    available = case((Event.status == "cancelled", 0), else_=Event.capacity - occupied)
    return (
        select(Event, available.label("available_seats"))
        .outerjoin(Ticket)
        .group_by(Event.id)
    )


def published_offers(db: Session):
    return db.execute(
        inventory_query()
        .where(Event.status == "published")
        .order_by(Event.starts_at, Event.id)
    ).all()


def availability(db: Session, event_id: UUID):
    row = db.execute(inventory_query().where(Event.id == event_id)).one_or_none()
    return row.available_seats if row else None
