from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass

from sqlalchemy.orm import Session

from catraca.database import engine
from catraca.identity.repositories.accounts import Accounts
from catraca.identity.repositories.sessions import Sessions


@dataclass(frozen=True)
class IdentityRepositories:
    accounts: Accounts
    sessions: Sessions


@contextmanager
def identity_transaction() -> Iterator[IdentityRepositories]:
    with Session(engine()) as db, db.begin():
        yield IdentityRepositories(Accounts(db), Sessions(db))
