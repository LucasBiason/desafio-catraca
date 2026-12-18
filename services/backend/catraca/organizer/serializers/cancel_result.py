from pydantic import BaseModel


class CancelResult(BaseModel):
    message: str
