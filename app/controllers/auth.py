"""Auth controller."""

from typing import Any

from litestar import Controller, Request, get, post
from litestar.di import Provide
from litestar.security.jwt import Token

from app.models import User
from app.schemas.auth import (
    RegisterRequest,
    LoginRequest,
    RefreshRequest,
    UserResponse,
    AuthResponse,
)
from app.services.auth import AuthService, provide_auth_service
from app.repositories.user import provide_user_repository


class AuthController(Controller):
    """认证控制器."""

    path = "/auth"
    tags = ["auth"]
    dependencies = {
        "user_repo": Provide(provide_user_repository),
        "auth_service": Provide(provide_auth_service),
    }

    @post("/register")
    async def register(
        self,
        data: RegisterRequest,
        auth_service: AuthService,
    ) -> None:
        """用户注册."""
        await auth_service.register(data)

    @post("/login")
    async def login(
        self,
        data: LoginRequest,
        auth_service: AuthService,
    ) -> AuthResponse:
        """用户登录."""
        user = await auth_service.authenticate(data)
        tokens = auth_service.create_tokens(str(user.id), user.username)
        return AuthResponse(**tokens)

    @post("/refresh")
    async def refresh(
        self,
        data: RefreshRequest,
        auth_service: AuthService,
    ) -> AuthResponse:
        """刷新 Token."""
        tokens = await auth_service.refresh_tokens(data.refresh_token)
        return AuthResponse(**tokens)

    @get("/me")
    async def get_current_user(
        self,
        request: Request[User, Token, Any],
    ) -> UserResponse:
        """获取当前用户信息."""
        return UserResponse(
            id=request.user.id,
            username=request.user.username,
            is_active=request.user.is_active,
        )
