import jwt
from fastapi.testclient import TestClient

from shekharapp.main import app

client = TestClient(app)


def test_secure_dashboard_unauthorized_without_header() -> None:
    response = client.get("/secure-dashboard")

    assert response.status_code == 401
    assert response.json() == {"detail": "ERROR: user unauthorized"}


def test_secure_dashboard_unauthorized_with_invalid_token(monkeypatch) -> None:
    monkeypatch.setenv("JWT_SECRET_KEY", "test-secret-key-for-hs256-minimum-length")

    response = client.get(
        "/secure-dashboard",
        headers={"Authorization": "Bearer invalid.token.value"},
    )

    assert response.status_code == 401
    assert response.json() == {"detail": "ERROR: user unauthorized"}


def test_secure_dashboard_authorized_with_valid_token(monkeypatch) -> None:
    secret = "test-secret-key-for-hs256-minimum-length"
    monkeypatch.setenv("JWT_SECRET_KEY", secret)
    token = jwt.encode({"sub": "user-123"}, secret, algorithm="HS256")

    response = client.get(
        "/secure-dashboard",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert response.json() == {"message": "Secure dashboard access granted"}
