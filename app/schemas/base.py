"""Base schema definitions."""

from datetime import datetime
from typing import Optional

from msgspec import Struct


class BaseSchema(Struct):
    """基础 Schema."""

    pass


class TimestampMixin(Struct):
    """时间戳混入."""

    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
