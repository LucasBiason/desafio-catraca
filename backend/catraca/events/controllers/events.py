from datetime import UTC, datetime
from uuid import UUID

from fastapi import Request
from sqlalchemy.orm import Session

from catraca.database import engine
from catraca.events.repositories.events import Events
from catraca.events.schemas.event_form import EventForm
from catraca.events.serializers.events import EventView
from catraca.events.serializers.public_event import PublicEvent
from catraca.events.validators.events import (
    organizer,
    require_editable,
    validated_fields,
)
from catraca.organizer.serializers.event_detail import EventDetail
from catraca.sales.controllers.operation import event_metrics
from catraca.sales.repositories.availability import published_offers


def owned_list(request: Request):
    with Session(engine()) as db:
        events = Events(db).list_owned(organizer(request, db))
        return [EventView.model_validate(event) for event in events]


def owned_detail(request: Request, event_id: UUID):
    with Session(engine()) as db, db.begin():
        principal = organizer(request, db)
        # Hold the event lock while reading both the event and its aggregated sales.
        event = Events(db).require_owned_event(principal, event_id, lock=True)
        fields = EventView.model_validate(event)
        return EventDetail(
            **fields.model_dump(), metrics=event_metrics(db, event_id, principal)
        )


def save(request: Request, form: EventForm, event_id: UUID | None = None):
    with Session(engine()) as db, db.begin():
        principal = organizer(request, db, form.csrf)
        repo = Events(db)
        if event_id is None:
            event = repo.create(principal, validated_fields(form, datetime.now(UTC)))
        else:
            event = repo.require_owned_event(principal, event_id, lock=True)
            require_editable(event.status)
            repo.edit(event, validated_fields(form, datetime.now(UTC)))
        return EventView.model_validate(event)


def public_list():
    with Session(engine()) as db:
        return [
            PublicEvent(
                id=event.id,
                name=event.name,
                starts_at=event.starts_at,
                location=event.location,
                price_cents=event.price_cents,
                available_seats=seats,
            )
            for event, seats in published_offers(db)
        ]


def publish(request: Request, event_id: UUID, csrf: str):
    with Session(engine()) as db, db.begin():
        principal = organizer(request, db, csrf)
        event = Events(db).require_owned_event(principal, event_id, lock=True)
        require_editable(event.status)
        event.status = "published"
        return EventView.model_validate(event)
