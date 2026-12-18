from typing import TypedDict

from catraca.identity.schemas.public_account import PublicAccount


class SessionInfo(TypedDict):
    user: PublicAccount | None
