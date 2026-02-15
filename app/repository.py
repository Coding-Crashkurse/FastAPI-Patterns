"""User Repository – abstract interface and in-memory implementation."""

import asyncio
import logging
from abc import ABC, abstractmethod
from datetime import UTC, datetime

from app.errors import DuplicateUsernameError
from app.models import UserRead

logger = logging.getLogger(__name__)


class UserRepository(ABC):
    """Abstract base class for user persistence."""

    @abstractmethod
    async def create(self, username: str, email: str) -> UserRead: ...

    @abstractmethod
    async def get_by_id(self, user_id: int) -> UserRead | None: ...

    @abstractmethod
    async def list_all(self) -> list[UserRead]: ...


class InMemoryUserRepository(UserRepository):
    """Dictionary-backed user storage."""

    def __init__(self) -> None:
        self._users: dict[int, UserRead] = {}
        self._next_id: int = 1
        self._lock = asyncio.Lock()
        logger.info("InMemoryUserRepository initialized")

    async def create(self, username: str, email: str) -> UserRead:
        async with self._lock:
            if any(u.username == username for u in self._users.values()):
                raise DuplicateUsernameError(username)

            user = UserRead(
                id=self._next_id,
                username=username,
                email=email,
                created_at=datetime.now(UTC),
            )
            self._users[user.id] = user
            self._next_id += 1

        logger.info("Created user: %s (ID: %d)", user.username, user.id)
        return user

    async def get_by_id(self, user_id: int) -> UserRead | None:
        return self._users.get(user_id)

    async def list_all(self) -> list[UserRead]:
        return list(self._users.values())
