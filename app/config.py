"""Application settings."""

from functools import lru_cache

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application configuration via environment variables."""

    app_title: str = "User Registration API"
    app_version: str = "1.0.0"
    log_level: str = "INFO"
    repo_type: str = "memory"
    db_url: str | None = None

    model_config = {"env_prefix": "APP_"}


@lru_cache
def get_settings() -> Settings:
    """Cached settings singleton."""
    return Settings()
