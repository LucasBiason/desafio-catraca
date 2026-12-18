from dataclasses import dataclass


@dataclass(frozen=True)
class PartnerBuyer:
    email: str


class SaleError(Exception):
    """Public domain failure; never include submitted fields."""

    def __init__(self, code: str):
        self.code = code
        super().__init__(code)
