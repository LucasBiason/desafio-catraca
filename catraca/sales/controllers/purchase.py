from uuid import UUID

from sqlalchemy.orm import Session

from catraca.identity.principal import Principal
from catraca.sales.repositories.tickets import reserve
from catraca.sales.schemas.purchase import PartnerBuyer
from catraca.sales.validators.purchase import buyer_fields, payment_profile


def buy(db: Session, event_id: UUID, buyer: Principal | PartnerBuyer, card: str):
    fields = buyer_fields(buyer)
    profile = payment_profile(card)
    ticket = reserve(db, event_id, fields, profile)
    return {"ticketId": str(ticket.id), "code": ticket.code, "status": ticket.status}
