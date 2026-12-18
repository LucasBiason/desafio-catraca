from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Form, Request

from catraca.organizer import controller
from catraca.organizer.serializers.cancel_result import CancelResult
from catraca.organizer.serializers.checkin_result import CheckInResult

router = APIRouter(prefix="/organizer/events", tags=["Gestão"])


@router.post("/{event_id}/check-in")
def check_in(
    request: Request,
    event_id: UUID,
    code: Annotated[str, Form()] = "",
    csrf: Annotated[str, Form()] = "",
) -> CheckInResult:
    return controller.register_entry(request, event_id, code, csrf)


@router.post("/{event_id}/cancel")
def cancel(
    request: Request, event_id: UUID, csrf: Annotated[str, Form()] = ""
) -> CancelResult:
    return controller.cancel(request, event_id, csrf)
