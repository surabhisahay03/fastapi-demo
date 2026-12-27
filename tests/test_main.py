import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_info_names_the_service() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["service"] == "fastapi-demo"
    assert response.json()["python"].startswith("3.14.")
    assert response.json()["docs"] == "/docs"
    assert response.json()["health"] == "/healthz"
    assert response.json()["source"].endswith("/fastapi-demo")


def test_health() -> None:
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_greeting() -> None:
    response = client.get("/api/v1/greetings/Ada")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, Ada"}


@pytest.mark.parametrize("name", ["<script>", "a" * 41])
def test_greeting_rejects_invalid_names(name: str) -> None:
    assert client.get(f"/api/v1/greetings/{name}").status_code == 422
