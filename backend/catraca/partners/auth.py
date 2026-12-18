from hmac import compare_digest
from os import environ

from fastapi import Request
from fastapi.responses import JSONResponse

PREFIX = "/api/partner"
DEMO_PARTNER_KEY = "catraca-parceiro-demo"


async def authenticate_partner(request: Request, call_next):
    if request.url.path.startswith(PREFIX + "/"):
        provided = request.headers.getlist("x-api-key")
        expected = environ.get("PARTNER_API_KEY", DEMO_PARTNER_KEY).encode()
        if (
            not expected
            or len(provided) != 1
            or not compare_digest(provided[0].encode(), expected)
        ):
            return JSONResponse(
                {"error": "unauthorized"},
                status_code=401,
                headers={"Cache-Control": "no-store"},
            )
    return await call_next(request)
