from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from catraca.identity.models.user import User
from catraca.identity.schemas.register import Register


class Accounts:
    def __init__(self, db: Session):
        self._db = db

    def by_email(self, email: str) -> User | None:
        return self._db.scalar(select(User).where(User.email_normalized == email))

    def create_participant(self, form: Register, password_hash: str) -> bool:
        statement = (
            insert(User)
            .values(
                name=form.name,
                email_normalized=form.email,
                password_hash=password_hash,
                role="participant",
            )
            .on_conflict_do_nothing(index_elements=[User.email_normalized])
            .returning(User.id)
        )
        return self._db.scalar(statement) is not None

    def by_id(self, user_id):
        return self._db.get(User, user_id)
