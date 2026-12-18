from typing import TypedDict

from catraca.identity.schemas.public_account import PublicAccount


class Account(TypedDict):
    user: PublicAccount
    csrf: str
