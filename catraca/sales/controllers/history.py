from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from catraca.events.models.event import Event
from catraca.identity.principal import Principal
from catraca.sales.models.ticket import Ticket
from catraca.sales.schemas.purchase import SaleError
from catraca.sales.serializers.ticket import public_ticket


def get_ticket(db: Session, ticket_id: UUID):
    ticket = db.get(Ticket, ticket_id)
    if ticket is None:
        raise SaleError("ticket_not_found")
    return public_ticket(ticket)


def personal_history(db: Session, actor: Principal):
    rows = db.execute(
        select(Ticket, Event.name)
        .join(Event)
        .where(Ticket.participant_id == actor.user_id, Ticket.channel == "personal")
        .order_by(Ticket.created_at.desc(), Ticket.id)
    )
    return [{**public_ticket(ticket), "eventName": name} for ticket, name in rows]
