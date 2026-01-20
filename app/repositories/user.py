"""User repository."""

from advanced_alchemy.repository import SQLAlchemyAsyncRepository
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import User


class UserRepository(SQLAlchemyAsyncRepository[User]):
    """用户仓储."""

    model_type = User

    async def get_by_username(self, username: str) -> User | None:
        """根据用户名获取用户."""
        statement = select(User).where(User.username == username)
        result = await self.session.execute(statement)
        return result.scalar_one_or_none()

    async def username_exists(self, username: str) -> bool:
        """检查用户名是否存在."""
        user = await self.get_by_username(username)
        return user is not None


async def provide_user_repository(db_session: AsyncSession) -> UserRepository:
    """提供 UserRepository 依赖."""
    return UserRepository(session=db_session)
