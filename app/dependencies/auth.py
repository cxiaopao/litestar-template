"""Auth dependencies - JWT configuration."""

from datetime import timedelta
from typing import Any
from uuid import UUID

from litestar.connection import ASGIConnection
from litestar.security.jwt import JWTAuth, Token
from sqlalchemy import select

from app.config import settings
from app.db import db_config
from app.models import User


async def retrieve_user_handler(
    token: Token,
    connection: ASGIConnection[Any, Any, Any, Any],
) -> User | None:
    """从 Token 中获取用户."""
    async with db_config.get_session() as session:
        user_id = UUID(token.sub)
        statement = select(User).where(User.id == user_id)
        result = await session.execute(statement)
        user = result.scalar_one_or_none()

        if user and not user.is_active:
            return None

        return user


jwt_auth = JWTAuth[User](
    retrieve_user_handler=retrieve_user_handler,
    token_secret=settings.JWT_SECRET,
    default_token_expiration=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
    exclude=[
        "^/$",              # 仅匹配根路径
        "^/health$",
        "^/auth/register$",
        "^/auth/login$",
        "^/auth/refresh$",
        "^/schema",         # /schema 和 /schema/swagger
    ],
)
