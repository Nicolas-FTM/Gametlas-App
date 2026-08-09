"""
main.py

Gametlas API entry point — creates and configures the FastAPI application.

This module provides functions for:
- Instantiating the FastAPI app with CORS configured for the mobile client
- Mounting versioned routers under /api/v1

Example:
    pixi run dev
    # then: GET http://localhost:8000/api/v1/health
"""
# ============================================================================
# Packages
# ============================================================================
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1 import health
from app.core.config import settings

# ============================================================================
# App Factory
# ============================================================================
app = FastAPI(
    title="Gametlas API",
    description="REST API for cataloging and valuing a physical video game collection.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================================
# Routers
# ============================================================================
app.include_router(health.router, prefix="/api/v1")
