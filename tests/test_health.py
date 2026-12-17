from fastapi.testclient import TestClient

from catraca.app import app


def test_health_exposes_runtime_status() -> None:
    with TestClient(app) as client:
        response = client.get("/healthz")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
