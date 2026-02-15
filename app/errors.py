"""Application-level exceptions."""


class DuplicateUsernameError(Exception):
    """Raised when a username already exists."""

    def __init__(self, username: str) -> None:
        self.username = username
        super().__init__(f"Username '{username}' already exists")


class UserNotFoundError(Exception):
    """Raised when a user is not found."""

    def __init__(self, user_id: int) -> None:
        self.user_id = user_id
        super().__init__(f"User with ID {user_id} not found")
