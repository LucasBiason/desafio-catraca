import secrets

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from fastapi import HTTPException

from catraca.identity.models.session import BrowserSession
from catraca.identity.models.user import User
from catraca.identity.principal import Principal
from catraca.identity.repositories.sessions import digest

hasher = PasswordHasher()
_dummy_hash = hasher.hash(secrets.token_urlsafe(32))


def verify_credentials(user: User | None, password: str) -> User:
    try:
        hasher.verify(user.password_hash if user else _dummy_hash, password)
    except VerifyMismatchError:
        raise HTTPException(401, "Credenciais inválidas.") from None
    if user is None:
        raise HTTPException(401, "Credenciais inválidas.")
    return user


def require_csrf(session: BrowserSession | None, csrf: str) -> None:
    if session is None or not secrets.compare_digest(session.csrf_digest, digest(csrf)):
        raise HTTPException(403, "Formulário expirado ou inválido.")


def require_organizer(principal: Principal) -> None:
    if principal.role != "organizer":
        raise HTTPException(403, "Acesso restrito à organização.")
