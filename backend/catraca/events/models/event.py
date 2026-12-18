from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import CheckConstraint, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from catraca.database import Base


class Event(Base):
    __tablename__ = "events"
    __table_args__ = (
        CheckConstraint("length(trim(name)) > 0 and length(trim(location)) > 0"),
        CheckConstraint("capacity > 0 and price_cents > 0"),
        CheckConstraint("status in ('draft','published','cancelled')"),
    )

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    owner_id: Mapped[UUID] = mapped_column(ForeignKey("users.id"), index=True)
    name: Mapped[str]
    starts_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    location: Mapped[str]
    capacity: Mapped[int]
    price_cents: Mapped[int]
    status: Mapped[str] = mapped_column(default="draft", index=True)
