from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from catraca.database import Base


class Ticket(Base):
    __tablename__ = "tickets"
    __table_args__ = (
        UniqueConstraint("code", name="uq_ticket_code"),
        CheckConstraint("price_cents > 0"),
        CheckConstraint(
            "status in ('pending','confirmed','declined','cancelled','refunded')"
        ),
        CheckConstraint(
            "(channel='personal' and participant_id is not null "
            "and buyer_email is null) "
            "or (channel='partner' and participant_id is null "
            "and buyer_email is not null)"
        ),
        Index("ix_ticket_occupancy", "event_id", "status"),
    )
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    event_id: Mapped[UUID] = mapped_column(ForeignKey("events.id"))
    participant_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("users.id"), index=True
    )
    buyer_email: Mapped[str | None]
    channel: Mapped[str]
    code: Mapped[str]
    price_cents: Mapped[int]
    status: Mapped[str] = mapped_column(default="pending")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    transitioned_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    checked_in_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class PaymentJob(Base):
    __tablename__ = "payment_jobs"
    __table_args__ = (
        CheckConstraint(
            "profile in ('fast_accept','fast_decline','slow_accept','slow_decline')"
        ),
        CheckConstraint("state in ('waiting','applied','cancelled')"),
        Index("ix_payment_due", "state", "due_at", "id"),
    )
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    ticket_id: Mapped[UUID] = mapped_column(ForeignKey("tickets.id"), unique=True)
    profile: Mapped[str]
    due_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    state: Mapped[str] = mapped_column(default="waiting")
    outcome: Mapped[str | None]
