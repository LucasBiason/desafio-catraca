from starlette.concurrency import run_in_threadpool
from starlette.requests import Request

from catraca.identity.repositories.sessions import COOKIE
from catraca.identity.repositories.unit_of_work import identity_transaction


def lookup(token: str):
    with identity_transaction() as identity:
        return identity.sessions.principal(token)


async def resolve_principal(request: Request, call_next):
    if request.url.path == "/healthz":
        return await call_next(request)
    token = request.cookies.get(COOKIE)
    request.state.principal = await run_in_threadpool(lookup, token) if token else None
    response = await call_next(request)
    response.headers["Cache-Control"] = "no-store"
    return response
