from uuid import UUID

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from catraca.events.models.event import Event
from catraca.identity.principal import Principal
from catraca.identity.validators.account import require_organizer


class Events:
    def __init__(self, db: Session):
        self.db = db

    def create(self, principal: Principal, fields: dict) -> Event:
        event = Event(owner_id=principal.user_id, **fields)
        self.db.add(event)
        self.db.flush()
        return event

    def list_owned(self, principal: Principal):
        require_organizer(principal)
        return self.db.scalars(
            select(Event)
            .where(Event.owner_id == principal.user_id)
            .order_by(Event.starts_at, Event.id)
        ).all()

    def require_owned_event(self, principal: Principal, event_id: UUID, *, lock=False):
        require_organizer(principal)
        query = select(Event).where(
            Event.id == event_id, Event.owner_id == principal.user_id
        )
        if lock:
            query = query.with_for_update()
        event = self.db.scalar(query)
        if event is None:
            raise HTTPException(404, "Evento não encontrado.")
        return event

    def list_published(self):
        return self.db.scalars(
            select(Event)
            .where(Event.status == "published")
            .order_by(Event.starts_at, Event.id)
        ).all()

    def locked(self, event_id: UUID) -> Event | None:
        return self.db.scalar(
            select(Event).where(Event.id == event_id).with_for_update()
        )

    def edit(self, event: Event, fields: dict):
        from catraca.sales.repositories.tickets import occupied

        if fields["capacity"] < occupied(self.db, event.id):
            raise HTTPException(409, "A lotação é menor que a ocupação atual.")
        for field, value in fields.items():
            setattr(event, field, value)
