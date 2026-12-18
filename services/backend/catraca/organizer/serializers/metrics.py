from pydantic import BaseModel


class EventMetrics(BaseModel):
    confirmed: int
    pending: int
    checkins: int
    available_seats: int
    revenue_cents: int
    refunded: int
