from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from catraca.app import app
from catraca.bootstrap import DEMO_PASSWORD, DEMO_USERS, bootstrap
from catraca.database import engine
from catraca.identity.models.session import BrowserSession
from catraca.identity.models.user import User
from catraca.identity.repositories.sessions import COOKIE, digest


@pytest.fixture(scope="module", autouse=True)
def migrated_database():
    bootstrap()


@pytest.fixture
def client():
    with TestClient(app, follow_redirects=False) as browser:
        yield browser


API = "/api/identity"


def csrf(client):
    response = client.get(f"{API}/csrf")
    assert response.status_code == 200
    return response.json()["csrf"]


def login(client, email="p@example.org", password=DEMO_PASSWORD):
    return client.post(
        f"{API}/login",
        data={"csrf": csrf(client), "email": email, "password": password},
    )


@pytest.mark.parametrize(("name", "email", "role"), DEMO_USERS)
def test_demo_sessions_rotate_and_enforce_roles(client, name, email, role):
    csrf(client)
    old = client.cookies[COOKIE]
    response = login(client, email)
    assert response.status_code == 200
    assert response.json() == {"user": {"name": name, "role": role}}
    assert client.cookies[COOKIE] != old
    assert client.get(f"{API}/account").json()["user"] == {"name": name, "role": role}
    assert client.get(f"{API}/organizer").status_code == (
        200 if role == "organizer" else 403
    )
    with TestClient(app, follow_redirects=False, cookies={COOKIE: old}) as other:
        assert other.get(f"{API}/account").status_code == 401


def test_register_logout_revokes_cookie(client):
    email = f"{uuid4()}@example.org"
    form = dict(
        name="<Nova Pessoa>",
        email=f" {email.upper()} ",
        password=f"sintética-{uuid4()}",
        csrf=csrf(client),
    )
    response = client.post(f"{API}/register", data=form)
    assert response.status_code == 201
    assert response.json() == {"detail": "Conta criada."}
    assert login(client, email, form["password"]).status_code == 200
    assert client.get(f"{API}/account").json()["user"] == {
        "name": "<Nova Pessoa>",
        "role": "participant",
    }
    token = client.cookies[COOKIE]
    assert client.post(f"{API}/logout").status_code == 403
    response = client.post(f"{API}/logout", data={"csrf": csrf(client)})
    assert response.status_code == 204 and response.content == b""
    assert COOKIE not in client.cookies
    with TestClient(app, cookies={COOKIE: token}, follow_redirects=False) as replay:
        assert replay.get(f"{API}/account").status_code == 401
        assert replay.get(f"{API}/organizer").status_code == 401
        assert replay.post(f"{API}/logout").status_code == 401


@pytest.mark.parametrize(
    "field,value",
    [("name", " "), ("email", "invalido"), ("password", ""), ("role", "organizer")],
)
def test_invalid_register_rejects_fields_without_echo(client, field, value):
    email = f"{uuid4()}@example.org"
    data = dict(
        name="Pessoa",
        email=email,
        password="variavel-ficticia",
        csrf=csrf(client),
    )
    data[field] = value
    response = client.post(f"{API}/register", data=data)
    assert response.status_code == 422
    assert "variavel-ficticia" not in response.text
    with Session(engine()) as db:
        assert db.scalar(select(User.id).where(User.email_normalized == email)) is None


def test_form_tokens_bound_to_browser(client):
    with TestClient(app) as other:
        token = csrf(other)
    csrf(client)
    for invalid in ["", token]:
        for path in [f"{API}/register", f"{API}/login"]:
            data = {
                "email": "a@example.org",
                "password": DEMO_PASSWORD,
                "csrf": invalid,
            }
            if path == f"{API}/register":
                data["name"] = "Pessoa"
            assert client.post(path, data=data).status_code == 403


@pytest.mark.parametrize("email", ["missing@example.org", "a@example.org"])
def test_invalid_credentials_are_generic(client, email):
    response = login(client, email, "sintetico-errado")
    assert response.status_code == 401
    assert response.json() == {"detail": "Credenciais inválidas."}
    assert client.get(f"{API}/account").status_code == 401


def test_expiration_and_unknown_session(client):
    assert login(client).status_code == 200
    token = client.cookies[COOKIE]
    with Session(engine()) as db, db.begin():
        row = db.get(BrowserSession, digest(token))
        assert row.token_digest != token
        row.expires_at = datetime.now(UTC) - timedelta(seconds=1)
    for stale in [token, "valor-ficticio"]:
        with TestClient(app, follow_redirects=False, cookies={COOKIE: stale}) as other:
            assert other.get(f"{API}/account").status_code == 401
            assert other.post(f"{API}/logout").status_code == 401


def test_https_cookie_flags():
    with TestClient(
        app, base_url="https://testserver", follow_redirects=False
    ) as client:
        response = login(client)
        cookie = response.headers["set-cookie"].lower()
        for flag in ["secure", "httponly", "samesite=lax", "path=/", "max-age=28800"]:
            assert flag in cookie


def test_concurrent_registration_preserves_single_identity():
    email = f"{uuid4()}@example.org"
    password = str(uuid4())

    def attempt(_):
        with TestClient(app, follow_redirects=False) as browser:
            return browser.post(
                f"{API}/register",
                data={
                    "csrf": csrf(browser),
                    "name": "Pessoa concorrente",
                    "email": email,
                    "password": password,
                },
            ).status_code

    with ThreadPoolExecutor(max_workers=2) as pool:
        assert sorted(pool.map(attempt, range(2))) == [201, 409]
    with Session(engine()) as db:
        rows = db.scalars(select(User).where(User.email_normalized == email)).all()
        assert len(rows) == 1
        assert rows[0].role == "participant"
        assert rows[0].password_hash.startswith("$argon2id$")


def test_session_and_csrf_are_same_origin_and_not_cached(client):
    unauthenticated = client.get(f"{API}/session")
    assert unauthenticated.json() == {"user": None}
    assert unauthenticated.headers["cache-control"] == "no-store"
    assert "set-cookie" not in unauthenticated.headers

    csrf_response = client.get(f"{API}/csrf")
    assert csrf_response.headers["cache-control"] == "no-store"
    assert csrf_response.json()["csrf"] != client.cookies[COOKIE]
    assert "httponly" in csrf_response.headers["set-cookie"].lower()

    assert login(client).status_code == 200
    identity = client.get(f"{API}/session")
    assert identity.json() == {
        "user": {"name": "Participante P", "role": "participant"}
    }
    assert identity.headers["cache-control"] == "no-store"

    account = client.get(f"{API}/account")
    assert account.status_code == 200
    assert set(account.json()) == {"user", "csrf"}
    assert account.json()["csrf"] != client.cookies[COOKIE]
