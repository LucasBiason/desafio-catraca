import hashlib
import secrets
from datetime import UTC, datetime, timedelta

from sqlalchemy import select
from sqlalchemy.orm import Session

from catraca.identity.models.session import BrowserSession
from catraca.identity.models.user import User
from catraca.identity.principal import Principal

COOKIE = "catraca_session"
TTL = timedelta(hours=8)


def digest(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()


def csrf_token(token: str) -> str:
    return digest("catraca/form/" + token)


class Sessions:
    def __init__(self, db: Session):
        self._db = db

    def active(self, token: str, *, lock: bool = False) -> BrowserSession | None:
        query = select(BrowserSession).where(
            BrowserSession.token_digest == digest(token),
            BrowserSession.revoked_at.is_(None),
            BrowserSession.expires_at > datetime.now(UTC),
        )
        if lock:
            query = query.with_for_update()
        return self._db.scalar(query)

    def principal(self, token: str) -> Principal | None:
        session = self.active(token)
        if session is None or session.user_id is None:
            return None
        user = self._db.get(User, session.user_id)
        return Principal(user.id, user.role)

    def issue(self, user: User | None = None) -> str:
        token = secrets.token_urlsafe(32)
        self._db.add(
            BrowserSession(
                token_digest=digest(token),
                csrf_digest=digest(csrf_token(token)),
                user_id=user.id if user else None,
                expires_at=datetime.now(UTC) + TTL,
            )
        )
        return token

    @staticmethod
    def revoke(session: BrowserSession) -> None:
        session.revoked_at = datetime.now(UTC)
