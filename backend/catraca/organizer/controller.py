from uuid import UUID

from fastapi import Request
from sqlalchemy.orm import Session

from catraca.database import engine
from catraca.events.validators.events import organizer
from catraca.organizer.checkin_policy import ADMITTED, decide_checkin
from catraca.organizer.serializers.cancel_result import CancelResult
from catraca.organizer.serializers.checkin_result import CheckInResult
from catraca.sales.controllers.operation import cancel_event, check_in


def register_entry(request: Request, event_id: UUID, code: str, csrf: str):
    with Session(engine()) as db, db.begin():
        actor = organizer(request, db, csrf)
        message = check_in(db, event_id, code, actor, decide_checkin)
        return CheckInResult(message=message, admitted=message == ADMITTED)


def cancel(request: Request, event_id: UUID, csrf: str):
    with Session(engine()) as db, db.begin():
        actor = organizer(request, db, csrf)
        cancel_event(db, event_id, actor)
        return CancelResult(message="Evento cancelado")
