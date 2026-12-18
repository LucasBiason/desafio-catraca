from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Form, Request

from catraca.events.controllers import events as actions
from catraca.events.schemas.event_form import EventForm
from catraca.events.serializers.events import EventView
from catraca.events.serializers.public_event import PublicEvent
from catraca.organizer.router import router as operations_router
from catraca.organizer.serializers.event_detail import EventDetail

router = APIRouter(prefix="/api", tags=["Eventos"])
MANAGE = "/organizer/events"


@router.get(MANAGE)
def owned_list(request: Request) -> list[EventView]:
    return actions.owned_list(request)


@router.post(MANAGE, status_code=201)
def create(request: Request, form: Annotated[EventForm, Form()]) -> EventView:
    return actions.save(request, form)


@router.get(MANAGE + "/{event_id}")
def detail(request: Request, event_id: UUID) -> EventDetail:
    return actions.owned_detail(request, event_id)


@router.post(MANAGE + "/{event_id}/edit")
def edit(
    request: Request, event_id: UUID, form: Annotated[EventForm, Form()]
) -> EventView:
    return actions.save(request, form, event_id)


@router.get("/events")
def public_list() -> list[PublicEvent]:
    return actions.public_list()


@router.post(MANAGE + "/{event_id}/publish")
def publish(
    request: Request, event_id: UUID, csrf: Annotated[str, Form()] = ""
) -> EventView:
    return actions.publish(request, event_id, csrf)


router.include_router(operations_router)
