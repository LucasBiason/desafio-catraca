from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class EventFields(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    name: str
    starts_at: datetime
    location: str
    price_cents: int


class PublicEvent(EventFields):
    available_seats: int
