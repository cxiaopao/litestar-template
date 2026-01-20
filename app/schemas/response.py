"""Response schemas."""

from typing import Generic, TypeVar, Optional

from msgspec import Struct

T = TypeVar("T")


class ResponseSchema(Struct, Generic[T]):
    """通用响应 Schema."""

    success: bool = True
    message: str = "ok"
    data: Optional[T] = None


class PaginatedResponse(Struct, Generic[T]):
    """分页响应 Schema."""

    items: list[T]
    total: int
    page: int
    page_size: int
    total_pages: int
