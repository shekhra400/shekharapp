from fastapi.testclient import TestClient

from shekharapp.main import app

client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "shekharapp"}


def test_info_endpoint() -> None:
    response = client.get("/info")

    assert response.status_code == 200
    assert response.json() == {
        "message": "ShekharApp API",
        "version": "0.1.0",
    }


def test_frontend_endpoint_returns_html() -> None:
    response = client.get("/frontend")

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/html")
    assert "id=\"count\"" in response.text
    assert "id=\"incrementBtn\"" in response.text
