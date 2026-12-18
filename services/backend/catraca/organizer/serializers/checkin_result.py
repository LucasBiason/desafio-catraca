from pydantic import BaseModel


class CheckInResult(BaseModel):
    message: str
    admitted: bool
