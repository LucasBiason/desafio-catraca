from datetime import UTC, datetime

from fastapi import HTTPException, Request
from sqlalchemy.orm import Session

from catraca.events.schemas.event_form import EventForm
from catraca.identity.principal import Principal
from catraca.identity.repositories.sessions import COOKIE, Sessions
from catraca.identity.validators.account import require_csrf, require_organizer


def organizer(request: Request, db: Session, csrf: str | None = None) -> Principal:
    principal = request.state.principal
    if principal is None:
        raise HTTPException(401, "Autenticação necessária.")
    require_organizer(principal)
    if csrf is not None:
        active = Sessions(db).active(request.cookies.get(COOKIE, ""), lock=True)
        require_csrf(active, csrf)
    return principal


def validated_fields(form: EventForm, now: datetime):
    starts_at = form.starts_at.astimezone(UTC)
    if starts_at <= now:
        raise HTTPException(422, "Escolha um início no futuro.")
    return {
        "name": form.name,
        "starts_at": starts_at,
        "location": form.location,
        "capacity": form.capacity,
        "price_cents": int(form.price * 100),
    }


def require_editable(status: str):
    if status == "cancelled":
        raise HTTPException(409, "Evento cancelado.")
