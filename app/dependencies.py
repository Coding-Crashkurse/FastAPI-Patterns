"""FastAPI dependency injection."""

from typing import Annotated

from fastapi import Depends, Request

from app.repository import UserRepository
from app.service import UserService


def _get_repo(request: Request) -> UserRepository:
    """Retrieve the UserRepository from application state."""
    return request.app.state.repo


def _get_service(repo: Annotated[UserRepository, Depends(_get_repo)]) -> UserService:
    """Build a UserService with the current repository."""
    return UserService(repo)


RepoDep = Annotated[UserRepository, Depends(_get_repo)]
ServiceDep = Annotated[UserService, Depends(_get_service)]
