"""Common dependencies."""

from litestar.di import Provide

from app.config import settings, Settings


async def provide_settings() -> Settings:
    """提供应用配置."""
    return settings


# 依赖注入配置
common_dependencies = {
    "settings": Provide(provide_settings),
}
