"""Database configuration."""

from advanced_alchemy.extensions.litestar import (
    AsyncSessionConfig,
    SQLAlchemyAsyncConfig,
    async_autocommit_before_send_handler,
)

from app.config import settings


db_config = SQLAlchemyAsyncConfig(
    connection_string=settings.DATABASE_URL,
    session_config=AsyncSessionConfig(expire_on_commit=False),
    before_send_handler=async_autocommit_before_send_handler,
    create_all=True,  # 自动创建表
)

async_session_factory = db_config.create_session_maker()
