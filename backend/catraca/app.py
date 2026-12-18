from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from catraca.events.routers.events import router as events_router
from catraca.health import router as health_router
from catraca.identity.middleware import resolve_principal
from catraca.identity.routers.account import router
from catraca.partners.auth import authenticate_partner
from catraca.partners.router import router as partner_router
from catraca.sales.routers.history import router as history_router
from catraca.sales.routers.payments import router as payments_router
from catraca.sales.routers.purchase import router as purchase_router

app = FastAPI(title="Catraca")


@app.exception_handler(RequestValidationError)
async def invalid_input(request: Request, exc: RequestValidationError):
    return JSONResponse({"detail": "Dados de formulário inválidos."}, status_code=422)


app.middleware("http")(resolve_principal)
app.middleware("http")(authenticate_partner)
app.include_router(partner_router)
app.include_router(router)
app.include_router(health_router)
app.include_router(events_router)
app.include_router(payments_router)
app.include_router(purchase_router)
app.include_router(history_router)
