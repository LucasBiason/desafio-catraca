from pathlib import Path

from alembic import command
from alembic.config import Config
from argon2 import PasswordHasher
from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert

from catraca.database import engine
from catraca.identity.models.user import User

# Credenciais públicas e fictícias do laboratório local.
DEMO_PASSWORD = "Catraca-Demo-Local!"
DEMO_USERS = (
    ("Organização A", "a@example.org", "organizer"),
    ("Organização B", "b@example.org", "organizer"),
    ("Participante P", "p@example.org", "participant"),
)


def bootstrap():
    config = Config()
    config.set_main_option(
        "script_location", str(Path(__file__).with_name("migrations"))
    )
    command.upgrade(config, "head")
    with engine().begin() as connection:
        for name, email, role in DEMO_USERS:
            exists = select(User.id).where(User.email_normalized == email)
            if connection.scalar(exists) is None:
                statement = insert(User).values(
                    name=name,
                    email_normalized=email,
                    role=role,
                    password_hash=PasswordHasher().hash(DEMO_PASSWORD),
                )
                connection.execute(
                    statement.on_conflict_do_nothing(
                        index_elements=[User.email_normalized]
                    )
                )


if __name__ == "__main__":
    bootstrap()
