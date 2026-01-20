"""Schemas module - 数据传输对象 (DTO)."""

from .base import BaseSchema
from .response import ResponseSchema, PaginatedResponse

__all__ = ["BaseSchema", "ResponseSchema", "PaginatedResponse"]
