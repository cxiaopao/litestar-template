"""User model."""

from sqlalchemy import String, Boolean
from sqlalchemy.orm import Mapped, mapped_column

from advanced_alchemy.base import UUIDAuditBase


class User(UUIDAuditBase):
    """用户模型."""

    __tablename__ = "users"

    username: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(128))
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
