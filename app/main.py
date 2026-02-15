"""FastAPI User Registration App."""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.config import get_settings
from app.errors import DuplicateUsernameError, UserNotFoundError
from app.factory import create_repository
from app.router import router

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize repository at startup via factory."""
    settings = get_settings()

    logging.basicConfig(
        level=settings.log_level,
        format="%(asctime)s | %(levelname)-7s | %(name)s | %(message)s",
    )

    app.state.repo = create_repository(settings)
    logger.info("API ready (repo=%s)", type(app.state.repo).__name__)
    yield
    logger.info("Shutdown complete")


app = FastAPI(
    title="User Registration API",
    version="1.0.0",
    lifespan=lifespan,
)


@app.exception_handler(DuplicateUsernameError)
async def duplicate_username_handler(
    _request: Request,
    exc: DuplicateUsernameError,
) -> JSONResponse:
    return JSONResponse(status_code=409, content={"detail": str(exc)})


@app.exception_handler(UserNotFoundError)
async def user_not_found_handler(
    _request: Request,
    exc: UserNotFoundError,
) -> JSONResponse:
    return JSONResponse(status_code=404, content={"detail": str(exc)})


@app.get("/health", tags=["system"])
async def health():
    """Health check endpoint."""
    return {"status": "ok"}


app.include_router(router)
