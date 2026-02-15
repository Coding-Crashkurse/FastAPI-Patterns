"""User service – business logic layer."""

import logging

from app.errors import UserNotFoundError
from app.models import UserCreate, UserRead
from app.repository import UserRepository

logger = logging.getLogger(__name__)


class UserService:
    """Encapsulates user-related business logic."""

    def __init__(self, repo: UserRepository) -> None:
        self._repo = repo

    async def register(self, data: UserCreate) -> UserRead:
        user = await self._repo.create(username=data.username, email=data.email)
        logger.info("Registered user %s", user.username)
        return user

    async def get(self, user_id: int) -> UserRead:
        user = await self._repo.get_by_id(user_id)
        if user is None:
            raise UserNotFoundError(user_id)
        return user

    async def list_all(self) -> list[UserRead]:
        return await self._repo.list_all()
