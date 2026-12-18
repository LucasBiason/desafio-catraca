from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class EventView(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    name: str
    starts_at: datetime
    location: str
    capacity: int
    price_cents: int
    status: Literal["draft", "published", "cancelled"]
