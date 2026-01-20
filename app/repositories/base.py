"""Base repository."""

from advanced_alchemy.repository import SQLAlchemyAsyncRepository

__all__ = ["SQLAlchemyAsyncRepository"]

# 使用示例:
# from app.models import User
#
# class UserRepository(SQLAlchemyAsyncRepository[User]):
#     model_type = User
#
# 提供的方法:
# - get(id) -> Model | None
# - get_one(id) -> Model (raises if not found)
# - list(*filters, **kwargs) -> list[Model]
# - create(data) -> Model
# - update(data) -> Model
# - delete(id) -> Model
# - count(*filters) -> int
# - exists(*filters) -> bool
