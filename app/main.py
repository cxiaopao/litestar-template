"""Main application entry point."""

from litestar import Litestar, get
from litestar.openapi import OpenAPIConfig
from advanced_alchemy.extensions.litestar import SQLAlchemyPlugin

from app.controllers import HealthController, AuthController
from app.config import settings
from app.db import db_config
from app.dependencies.auth import jwt_auth
from app.middleware.logging import structlog_plugin


@get("/")
async def index() -> dict[str, str]:
    """根路径."""
    return {"message": f"Welcome to {settings.APP_NAME}"}


app = Litestar(
    route_handlers=[index, HealthController, AuthController],
    plugins=[SQLAlchemyPlugin(config=db_config), structlog_plugin],
    on_app_init=[jwt_auth.on_app_init],
    openapi_config=OpenAPIConfig(
        title=settings.APP_NAME,
        version="0.1.0",
    ),
    debug=settings.DEBUG,
)
