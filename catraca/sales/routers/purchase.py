from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Form, HTTPException, Request
from pydantic import BaseModel, ConfigDict
from sqlalchemy.orm import Session

from catraca.database import engine
from catraca.identity.repositories.sessions import COOKIE, Sessions
from catraca.identity.validators.account import require_csrf
from catraca.sales.controllers.purchase import buy
from catraca.sales.schemas.purchase import SaleError

router = APIRouter(prefix="/api", tags=["Ingressos"])


class PurchaseForm(BaseModel):
    model_config = ConfigDict(extra="forbid")
    cardNumber: str = ""
    csrf: str = ""


def participant(request: Request):
    actor = request.state.principal
    if actor is None:
        raise HTTPException(401, "Autenticação necessária.")
    if actor.role != "participant":
        raise HTTPException(403, "Acesso restrito a participantes.")
    return actor


@router.post("/events/{event_id}/purchases", status_code=202)
def purchase(request: Request, event_id: UUID, form: Annotated[PurchaseForm, Form()]):
    actor = participant(request)
    try:
        with Session(engine()) as db, db.begin():
            session = Sessions(db).active(request.cookies.get(COOKIE, ""), lock=True)
            require_csrf(session, form.csrf)
            return buy(db, event_id, actor, form.cardNumber)
    except SaleError as err:
        status, message = {
            "invalid_request": (422, "Informe um cartão fictício de 16 dígitos."),
            "event_not_available": (404, "Evento indisponível."),
            "sold_out": (409, "Ingressos esgotados"),
        }[err.code]
        raise HTTPException(status, message) from None
