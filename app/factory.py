"""Repository factory."""

from app.config import Settings
from app.repository import InMemoryUserRepository, UserRepository


def create_repository(settings: Settings) -> UserRepository:
    """Build the appropriate repository based on configuration."""
    match settings.repo_type:
        case "memory":
            return InMemoryUserRepository()
        case _:
            raise ValueError(f"Unknown repo_type: {settings.repo_type!r}")
