from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.routing import APIRoute
from starlette.exceptions import HTTPException

from catraca.sales.schemas.purchase import SaleError

STATUS = {
    "invalid_request": 422,
    "event_not_available": 404,
    "sold_out": 409,
    "ticket_not_found": 404,
}


class PartnerRoute(APIRoute):
    def get_route_handler(self):
        handle = super().get_route_handler()

        async def partner_response(request: Request):
            try:
                return await handle(request)
            except RequestValidationError:
                return JSONResponse({"error": "invalid_request"}, status_code=422)
            except HTTPException as error:
                if error.status_code != 400:
                    raise
                return JSONResponse({"error": "invalid_request"}, status_code=422)
            except SaleError as error:
                return JSONResponse(
                    {"error": error.code}, status_code=STATUS[error.code]
                )

        return partner_response
