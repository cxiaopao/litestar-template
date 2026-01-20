"""Base model."""

from advanced_alchemy.base import UUIDAuditBase, UUIDBase, BigIntAuditBase, BigIntBase

__all__ = [
    "UUIDAuditBase",
    "UUIDBase",
    "BigIntAuditBase",
    "BigIntBase",
]

# 选择合适的基类:
# - UUIDBase: UUID 主键
# - UUIDAuditBase: UUID 主键 + created_at/updated_at
# - BigIntBase: 自增整数主键
# - BigIntAuditBase: 自增整数主键 + created_at/updated_at
#
# 示例:
# class User(UUIDAuditBase):
#     __tablename__ = "users"
#     name: Mapped[str]
#     email: Mapped[str]
