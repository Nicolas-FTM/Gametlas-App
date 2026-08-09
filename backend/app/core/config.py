"""
config.py

Centralized application settings, loaded from environment variables.

This module provides functions for:
- Defining all configurable values the app depends on (DB, JWT, CORS)
- Exposing a single cached `settings` instance for the rest of the app

Example:
    from app.core.config import settings
    print(settings.database_url)
"""
# ============================================================================
# Packages
# ============================================================================
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


# ============================================================================
# Settings
# ============================================================================
class Settings(BaseSettings):
    """Application settings sourced from environment variables / .env file."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # --- Environment ---
    environment: str = "development"
    debug: bool = True

    # --- Database ---
    db_user: str = "postgres"
    db_password: str = "postgres"
    db_host: str = "localhost"
    db_port: int = 5432
    db_name: str = "gametlas_db"

    # --- JWT / Auth ---
    jwt_secret: str = "change-me-in-env"
    jwt_algorithm: str = "HS256"
    jwt_access_token_expire_minutes: int = 60

    # --- CORS ---
    cors_origins: str = "http://localhost:8081,http://localhost:19006"

    @property
    def database_url(self) -> str:
        """Assemble the async SQLAlchemy connection string from parts."""
        return (
            f"postgresql+asyncpg://{self.db_user}:{self.db_password}"
            f"@{self.db_host}:{self.db_port}/{self.db_name}"
        )

    @property
    def cors_origins_list(self) -> list[str]:
        """Split the comma-separated CORS_ORIGINS env var into a list."""
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance so env vars are parsed only once."""
    return Settings()


settings = get_settings()
