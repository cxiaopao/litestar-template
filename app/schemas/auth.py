"""Auth schemas."""

from datetime import datetime
from uuid import UUID

from msgspec import Struct


# 请求 Schema
class RegisterRequest(Struct):
    """注册请求."""

    username: str
    password: str


# 登录 Schema
class LoginRequest(Struct):
    """登录请求."""

    username: str
    password: str


# 刷新 Token Schema
class RefreshRequest(Struct):
    """刷新 Token 请求."""

    refresh_token: str


# 响应 Schema
class AuthResponse(Struct):
    """Token 响应."""

    access_token: str
    refresh_token: str
    token_type: str = "bearer"


# 用户信息响应 Schema
class UserResponse(Struct):
    """用户信息响应."""

    id: UUID
    username: str
    is_active: bool
