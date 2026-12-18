from datetime import UTC, datetime
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from catraca.events.repositories.events import Events
from catraca.sales.models.ticket import PaymentJob, Ticket
from catraca.sales.schemas.purchase import SaleError


def due_jobs(db: Session):
    jobs = db.scalars(
        select(PaymentJob)
        .where(PaymentJob.state == "waiting", PaymentJob.due_at <= datetime.now(UTC))
        .order_by(PaymentJob.due_at, PaymentJob.id)
        .limit(100)
    )
    return [
        {"jobId": str(job.id), "profile": job.profile, "dueAt": job.due_at}
        for job in jobs
    ]


def apply_payment(db: Session, job_id: UUID, outcome: str):
    target = db.execute(
        select(Ticket.event_id, Ticket.id)
        .join(PaymentJob)
        .where(PaymentJob.id == job_id)
    ).one_or_none()
    if target is None:
        raise SaleError("job_not_found")
    event = Events(db).locked(target.event_id)
    ticket = db.scalar(select(Ticket).where(Ticket.id == target.id).with_for_update())
    job = db.scalar(select(PaymentJob).where(PaymentJob.id == job_id).with_for_update())
    if job.state == "cancelled":
        return
    expected = "approved" if job.profile.endswith("_accept") else "declined"
    now = datetime.now(UTC)
    if outcome != expected or now < job.due_at:
        raise SaleError("payment_conflict")
    if job.state == "applied" and job.outcome == outcome:
        return
    if (
        job.state != "waiting"
        or event.status != "published"
        or ticket.status != "pending"
    ):
        raise SaleError("payment_conflict")
    ticket.status = "confirmed" if outcome == "approved" else "declined"
    ticket.transitioned_at = now
    job.state = "applied"
    job.outcome = outcome
