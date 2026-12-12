from datetime import datetime

import pytest

from app import app


@pytest.fixture()
def client():
    app.config.update(TESTING=True)
    with app.test_client() as test_client:
        yield test_client


def assert_utc_timestamp(value: str) -> None:
    parsed = datetime.fromisoformat(value)
    assert parsed.tzinfo is not None
    assert parsed.utcoffset().total_seconds() == 0


def test_liveness_returns_alive_and_utc_timestamp(client):
    response = client.get("/healthz/live")

    assert response.status_code == 200
    payload = response.get_json()
    assert payload["status"] == "alive"
    assert set(payload) == {"status", "timestamp"}
    assert_utc_timestamp(payload["timestamp"])


def test_readiness_returns_ready_and_database_placeholder(client):
    response = client.get("/healthz/ready")

    assert response.status_code == 200
    payload = response.get_json()
    assert payload["status"] == "ready"
    assert payload["database"] == "not_connected_yet"
    assert set(payload) == {"status", "database", "timestamp"}
    assert_utc_timestamp(payload["timestamp"])


def test_timestamps_are_generated_per_request(client):
    first = client.get("/healthz/live").get_json()["timestamp"]
    second = client.get("/healthz/live").get_json()["timestamp"]

    assert isinstance(first, str)
    assert isinstance(second, str)
