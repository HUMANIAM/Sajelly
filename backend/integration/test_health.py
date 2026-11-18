"""Verify the health endpoint through the complete HTTP application."""

import pytest
from fastapi.testclient import TestClient

from sajelly.app import app


def test_health() -> None:
    with TestClient(app) as client:
        response = client.get("/api/health")

    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"
    assert response.json() == {"status": "ok"}


@pytest.mark.parametrize("method", ["POST", "PUT", "PATCH", "DELETE"])
def test_health_rejects_mutations(method: str) -> None:
    with TestClient(app) as client:
        response = client.request(method, "/api/health")

    assert response.status_code == 405
