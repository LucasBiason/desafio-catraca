import os
from functools import cache

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


@cache
def engine():
    return create_engine(os.environ["DATABASE_URL"], hide_parameters=True)
