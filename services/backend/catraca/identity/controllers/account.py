from fastapi import HTTPException, Request, Response

from catraca.identity.repositories import sessions
from catraca.identity.repositories.unit_of_work import identity_transaction
from catraca.identity.schemas.account import Account
from catraca.identity.schemas.csrf import Csrf
from catraca.identity.schemas.login import Login
from catraca.identity.schemas.register import Register
from catraca.identity.schemas.session_info import SessionInfo
from catraca.identity.serializers.account import public_account
from catraca.identity.validators import account as rules


def set_cookie(response: Response, request: Request, token: str) -> None:
    response.set_cookie(
        sessions.COOKIE,
        token,
        httponly=True,
        samesite="lax",
        secure=request.url.scheme == "https",
        max_age=int(sessions.TTL.total_seconds()),
    )


def session_info(request: Request) -> SessionInfo:
    principal = request.state.principal
    if principal is None:
        return {"user": None}

    with identity_transaction() as identity:
        user = identity.accounts.by_id(principal.user_id)
        return {"user": public_account(user.name, user.role) if user else None}


def csrf(request: Request, response: Response) -> Csrf:
    token = request.cookies.get(sessions.COOKIE, "")
    with identity_transaction() as identity:
        if identity.sessions.active(token) is not None:
            return {"csrf": sessions.csrf_token(token)}
        token = identity.sessions.issue()

    set_cookie(response, request, token)
    return {"csrf": sessions.csrf_token(token)}


def register(request: Request, form: Register) -> dict[str, str]:
    with identity_transaction() as identity:
        session = identity.sessions.active(
            request.cookies.get(sessions.COOKIE, ""), lock=True
        )
        rules.require_csrf(session, form.csrf)
        if not identity.accounts.create_participant(
            form, rules.hasher.hash(form.password)
        ):
            raise HTTPException(409, "E-mail em uso.")

    return {"detail": "Conta criada."}


def login(request: Request, response: Response, form: Login) -> SessionInfo:
    with identity_transaction() as identity:
        session = identity.sessions.active(
            request.cookies.get(sessions.COOKIE, ""), lock=True
        )
        rules.require_csrf(session, form.csrf)
        user = rules.verify_credentials(
            identity.accounts.by_email(form.email), form.password
        )
        identity.sessions.revoke(session)
        token = identity.sessions.issue(user)
        result = public_account(user.name, user.role)

    set_cookie(response, request, token)
    return {"user": result}


def account(request: Request, *, organizer: bool = False) -> Account:
    principal = request.state.principal
    if principal is None:
        raise HTTPException(401, "Autenticação necessária.")
    if organizer:
        rules.require_organizer(principal)

    with identity_transaction() as identity:
        user = identity.accounts.by_id(principal.user_id)
        if user is None:
            raise HTTPException(401, "Autenticação necessária.")
        return {
            "user": public_account(user.name, user.role),
            "csrf": sessions.csrf_token(request.cookies[sessions.COOKIE]),
        }


def logout(request: Request, response: Response, csrf_value: str) -> None:
    with identity_transaction() as identity:
        session = identity.sessions.active(
            request.cookies.get(sessions.COOKIE, ""), lock=True
        )
        if session is None or session.user_id is None:
            raise HTTPException(401, "Autenticação necessária.")
        rules.require_csrf(session, csrf_value)
        identity.sessions.revoke(session)

    response.delete_cookie(
        sessions.COOKIE,
        httponly=True,
        samesite="lax",
        secure=request.url.scheme == "https",
    )
