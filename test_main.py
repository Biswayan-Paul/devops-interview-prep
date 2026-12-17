import pytest

from app.main import create_app


@pytest.fixture
def client():
    return create_app().test_client()


def test_index_returns_message_and_version(client, monkeypatch):
    monkeypatch.setenv("APP_VERSION", "abc1234")
    response = client.get("/")
    assert response.status_code == 200
    body = response.get_json()
    assert body["message"] == "Hello from the DevOps capstone"
    assert body["version"] == "abc1234"


def test_health_is_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_metrics_exposes_request_counter(client):
    client.get("/")
    response = client.get("/metrics")
    assert response.status_code == 200
    assert b"app_requests_total" in response.data
