import os
import secrets
from typing import Annotated, Literal
from uuid import UUID

from fastapi import APIRouter, Depends, Header, HTTPException, Response
from pydantic import BaseModel, ConfigDict
from sqlalchemy.orm import Session

from catraca.database import engine
from catraca.sales.repositories.payments import apply_payment, due_jobs
from catraca.sales.schemas.purchase import SaleError


def authorize(authorization: Annotated[str | None, Header()] = None):
    key = os.getenv("PAYMENT_SERVICE_TOKEN")
    if not key or not secrets.compare_digest(
        (authorization or "").encode(), ("Bearer " + key).encode()
    ):
        raise HTTPException(401, "Credencial de serviço inválida.")


router = APIRouter(
    prefix="/internal/payments",
    dependencies=[Depends(authorize)],
    include_in_schema=False,
)


class Result(BaseModel):
    model_config = ConfigDict(extra="forbid")
    outcome: Literal["approved", "declined"]


@router.get("/jobs")
def jobs():
    with Session(engine()) as db:
        return due_jobs(db)


@router.post("/jobs/{job_id}/result", status_code=204)
def result(job_id: UUID, body: Result):
    try:
        with Session(engine()) as db, db.begin():
            apply_payment(db, job_id, body.outcome)
    except SaleError as exc:
        raise HTTPException(
            404 if exc.code == "job_not_found" else 409, exc.code
        ) from None
    return Response(status_code=204)
