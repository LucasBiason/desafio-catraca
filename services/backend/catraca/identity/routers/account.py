from typing import Annotated

from fastapi import APIRouter, Form, Request, Response

from catraca.identity.controllers import account as actions
from catraca.identity.schemas.account import Account
from catraca.identity.schemas.csrf import Csrf
from catraca.identity.schemas.login import Login
from catraca.identity.schemas.register import Register
from catraca.identity.schemas.session_info import SessionInfo

router = APIRouter(prefix="/api/identity", tags=["Identidade"])


@router.get("/session")
def session_info(request: Request) -> SessionInfo:
    return actions.session_info(request)


@router.get("/csrf")
def csrf_token(request: Request, response: Response) -> Csrf:
    return actions.csrf(request, response)


@router.post("/register", status_code=201)
def register(request: Request, form: Annotated[Register, Form()]) -> dict[str, str]:
    return actions.register(request, form)


@router.post("/login")
def login(
    request: Request, response: Response, form: Annotated[Login, Form()]
) -> SessionInfo:
    return actions.login(request, response, form)


@router.get("/account")
def account(request: Request) -> Account:
    return actions.account(request)


@router.get("/organizer")
def organizer(request: Request) -> Account:
    return actions.account(request, organizer=True)


@router.post("/logout", status_code=204, response_class=Response)
def logout(
    request: Request, response: Response, csrf: Annotated[str, Form()] = ""
) -> None:
    actions.logout(request, response, csrf)
