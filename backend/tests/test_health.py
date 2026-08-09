"""
test_health.py

Tests for the /api/v1/health endpoint.

This module provides functions for:
- Verifying the API boots and responds with a 200 status

Example:
    pixi run test
"""
# ============================================================================
# Packages
# ============================================================================
from fastapi.testclient import TestClient

from app.main import app

# ============================================================================
# Tests
# ============================================================================
client = TestClient(app)


def test_health_returns_ok():
    """The health endpoint should respond 200 with status 'ok'."""
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"
