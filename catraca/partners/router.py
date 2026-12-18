from fastapi import APIRouter
from sqlalchemy.orm import Session

from catraca.database import engine
from catraca.partners.auth import PREFIX
from catraca.sales.repositories.availability import published_offers

router = APIRouter(prefix=PREFIX, tags=["Parceiros"])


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
