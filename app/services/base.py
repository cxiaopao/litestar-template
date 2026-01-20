"""Base service."""

from typing import Generic, TypeVar

from advanced_alchemy.repository import SQLAlchemyAsyncRepository

T = TypeVar("T")


class BaseService(Generic[T]):
    """基础服务类."""

    def __init__(self, repository: SQLAlchemyAsyncRepository[T]) -> None:
        self.repository = repository
