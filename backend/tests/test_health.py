from fastapi.testclient import TestClient

from catraca.app import app


def test_health_exposes_runtime_status() -> None:
    with TestClient(app) as client:
        response = client.get("/healthz")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_health_ignores_session_cookie_when_database_is_offline(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "invalid-url")
    from catraca.database import engine

    engine.cache_clear()
    with TestClient(app, cookies={"catraca_session": "sintetico"}) as client:
        assert client.get("/healthz").json() == {"status": "ok"}
