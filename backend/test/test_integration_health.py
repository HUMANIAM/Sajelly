"""Verify the health endpoint through the complete HTTP application."""

import pytest
from fastapi.testclient import TestClient
from src.app import app


@pytest.mark.requirement(None)
@pytest.mark.id("TC-HEALTH-001")
def test_health() -> None:
    """Infrastructure smoke test: report process liveness."""
    # Given the Sajelly application is running
    with TestClient(app) as client:
        # When a client requests the health endpoint
        response = client.get("/api/health")

    # Then it reports a healthy process as JSON
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"
    assert response.json() == {"status": "ok"}


@pytest.mark.requirement(None)
@pytest.mark.parametrize(
    "method",
    [
        pytest.param("POST", marks=pytest.mark.id("TC-HEALTH-002"), id="TC-HEALTH-002"),
        pytest.param("PUT", marks=pytest.mark.id("TC-HEALTH-003"), id="TC-HEALTH-003"),
        pytest.param(
            "PATCH", marks=pytest.mark.id("TC-HEALTH-004"), id="TC-HEALTH-004"
        ),
        pytest.param(
            "DELETE", marks=pytest.mark.id("TC-HEALTH-005"), id="TC-HEALTH-005"
        ),
    ],
)
def test_health_rejects_mutations(method: str) -> None:
    """Infrastructure smoke test: reject mutations at the health endpoint."""
    # Given the Sajelly application is running
    with TestClient(app) as client:
        # When a client sends a mutation request to the health endpoint
        response = client.request(method, "/api/health")

    # Then the application rejects the method
    assert response.status_code == 405
