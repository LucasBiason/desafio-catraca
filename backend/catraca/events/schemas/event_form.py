from datetime import datetime
from decimal import Decimal
from typing import Annotated

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, StringConstraints
from pydantic.functional_validators import field_validator

Text = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class EventForm(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: Text
    starts_at: AwareDatetime
    location: Text
    capacity: int = Field(gt=0, le=2147483647)
    price: Decimal = Field(gt=0, le=Decimal("21474836.47"), decimal_places=2)
    csrf: str = ""

    @field_validator("starts_at", mode="before")
    @classmethod
    def require_iso_datetime(cls, value):
        if isinstance(value, str):
            return datetime.fromisoformat(value)
        return value
