from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest
from sqlalchemy import select
from sqlalchemy.orm import Session

from catraca.bootstrap import bootstrap
from catraca.database import engine
from catraca.events.models.event import Event
from catraca.identity.models.user import User
from catraca.identity.principal import Principal


@pytest.fixture(scope="session", autouse=True)
def migrated():
    bootstrap()


@pytest.fixture
def participant():
    with Session(engine()) as db:
        return Principal(
            db.scalar(select(User.id).where(User.email_normalized == "p@example.org")),
            "participant",
        )


@pytest.fixture
def organizer():
    with Session(engine()) as db:
        return Principal(
            db.scalar(select(User.id).where(User.email_normalized == "a@example.org")),
            "organizer",
        )


@pytest.fixture
def make_event(organizer):
    def create(capacity=2, status="published"):
        with Session(engine()) as db, db.begin():
            event = Event(
                owner_id=organizer.user_id,
                name=str(uuid4()),
                location="Demo",
                starts_at=datetime.now(UTC) + timedelta(days=2),
                capacity=capacity,
                price_cents=10000,
                status=status,
            )
            db.add(event)
            db.flush()
            return event.id

    return create
