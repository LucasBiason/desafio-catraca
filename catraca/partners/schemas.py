from pydantic import BaseModel, ConfigDict, EmailStr, Field


class PartnerPurchase(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    buyerEmail: EmailStr
    cardNumber: str = Field(pattern=r"^[0-9]{16}$", min_length=16, max_length=16)
