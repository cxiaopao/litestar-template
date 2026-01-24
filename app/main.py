"""Main application entry point."""

from litestar import Litestar, get
from litestar.config.cors import CORSConfig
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


# 开发模式下禁用 JWT 认证
on_app_init = [] if settings.DEBUG else [jwt_auth.on_app_init]

# CORS 配置（开发模式允许所有来源）
cors_config = CORSConfig(
    allow_origins=["*"] if settings.DEBUG else [],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

# 创建 Litestar 应用实例
app = Litestar(
    route_handlers=[index, HealthController, AuthController],
    plugins=[SQLAlchemyPlugin(config=db_config), structlog_plugin],
    on_app_init=on_app_init,
    cors_config=cors_config,
    openapi_config=OpenAPIConfig(
        title=settings.APP_NAME,
        version="0.1.0",
    ),
    debug=settings.DEBUG,
)
