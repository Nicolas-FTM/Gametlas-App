"""
health.py

Health check endpoint used to verify the API is up and reachable.

This module provides functions for:
- Exposing a lightweight GET /health endpoint with no dependencies

Example:
    GET /api/v1/health -> {"status": "ok", "environment": "development"}
"""
# ============================================================================
# Packages
# ============================================================================
from fastapi import APIRouter

from app.core.config import settings

# ============================================================================
# Router
# ============================================================================
router = APIRouter(tags=["health"])


@router.get("/health")
def health_check() -> dict[str, str]:
    """Return a simple status payload confirming the API is running.

    Returns:
        A dict with the service status and current environment name.
    """
    return {"status": "ok", "environment": settings.environment}
