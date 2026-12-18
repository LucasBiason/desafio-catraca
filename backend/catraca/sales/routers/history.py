from fastapi import APIRouter, Request
from sqlalchemy.orm import Session

from catraca.database import engine
from catraca.sales.controllers.history import personal_history
from catraca.sales.routers.purchase import participant

router = APIRouter(prefix="/api", tags=["Ingressos"])


@router.get("/me/tickets")
def history(request: Request):
    with Session(engine()) as db:
        return personal_history(db, participant(request))
