"""User routes."""

from fastapi import APIRouter

from app.dependencies import ServiceDep
from app.models import UserCreate, UserRead

router = APIRouter(prefix="/users", tags=["users"])


@router.post("/", response_model=UserRead, status_code=201)
async def register_user(user_data: UserCreate, service: ServiceDep):
    """Register a new user."""
    return await service.register(user_data)


@router.get("/", response_model=list[UserRead])
async def list_users(service: ServiceDep):
    """List all registered users."""
    return await service.list_all()


@router.get("/{user_id}", response_model=UserRead)
async def get_user(user_id: int, service: ServiceDep):
    """Get a specific user by ID."""
    return await service.get(user_id)
