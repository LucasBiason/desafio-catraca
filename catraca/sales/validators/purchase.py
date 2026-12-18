import re

from email_validator import EmailNotValidError, validate_email

from catraca.identity.principal import Principal
from catraca.sales.schemas.purchase import PartnerBuyer, SaleError


def buyer_fields(buyer: Principal | PartnerBuyer):
    if isinstance(buyer, Principal) and buyer.role == "participant":
        return {"channel": "personal", "participant_id": buyer.user_id}
    if isinstance(buyer, PartnerBuyer) and isinstance(buyer.email, str):
        try:
            email = validate_email(buyer.email, check_deliverability=False).normalized
        except EmailNotValidError:
            raise SaleError("invalid_request") from None
        return {"channel": "partner", "buyer_email": email}
    raise SaleError("invalid_request")


def payment_profile(card: str):
    if not isinstance(card, str) or re.fullmatch(r"[0-9]{16}", card) is None:
        raise SaleError("invalid_request")
    return {"0001": "fast_accept", "0003": "slow_accept", "0004": "slow_decline"}.get(
        card[-4:], "fast_decline"
    )
