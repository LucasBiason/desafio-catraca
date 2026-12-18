from typing import Annotated

from pydantic import StringConstraints

from catraca.identity.schemas.login import Login


class Register(Login):
    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
