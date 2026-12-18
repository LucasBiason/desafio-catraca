from uuid import UUID

from fastapi import APIRouter
from sqlalchemy.orm import Session

from catraca.database import engine
from catraca.partners.auth import PREFIX
from catraca.partners.route import PartnerRoute
from catraca.partners.schemas import PartnerPurchase
from catraca.sales.controllers.history import get_ticket
from catraca.sales.controllers.purchase import buy
from catraca.sales.repositories.availability import published_offers
from catraca.sales.schemas.purchase import PartnerBuyer, SaleError

router = APIRouter(prefix=PREFIX, tags=["Parceiros"], route_class=PartnerRoute)


@router.get("/events")
def events():
    with Session(engine()) as db:
        return [
            {
                "id": str(event.id),
                "name": event.name,
                "startsAt": event.starts_at,
                "priceCents": event.price_cents,
                "availableSeats": seats,
            }
            for event, seats in published_offers(db)
        ]


def resource_id(value: str, missing: str) -> UUID:
    try:
        return UUID(value)
    except ValueError:
        raise SaleError(missing) from None


@router.post("/events/{eventId}/purchases", status_code=202)
def purchase(eventId: str, order: PartnerPurchase):
    event_id = resource_id(eventId, "event_not_available")
    with Session(engine()) as db, db.begin():
        return buy(db, event_id, PartnerBuyer(order.buyerEmail), order.cardNumber)


@router.get("/tickets/{ticketId}")
def ticket(ticketId: str):
    ticket_id = resource_id(ticketId, "ticket_not_found")
    with Session(engine()) as db:
        return get_ticket(db, ticket_id)
