"""Auth service."""

from datetime import timedelta

import bcrypt
from litestar.security.jwt import Token

from app.config import settings
from app.dependencies.auth import jwt_auth
from app.exceptions import UnauthorizedException, ValidationException
from app.models import User
from app.repositories.user import UserRepository
from app.schemas.auth import (
    AuthResponse,
    LoginRequest,
    RegisterRequest,
    UserResponse,
)


class AuthService:
    """认证服务."""

    def __init__(self, user_repo: UserRepository) -> None:
        self.user_repo = user_repo

    @staticmethod
    def hash_password(password: str) -> str:
        """哈希密码."""
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(password.encode(), salt).decode()

    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        """验证密码."""
        return bcrypt.checkpw(plain_password.encode(), hashed_password.encode())

    async def register(self, data: RegisterRequest) -> User:
        """注册新用户."""
        if await self.user_repo.username_exists(data.username):
            raise ValidationException(detail="用户名已存在")

        user = User(
            username=data.username,
            hashed_password=self.hash_password(data.password),
        )
        return await self.user_repo.add(user)

    async def authenticate(self, data: LoginRequest) -> User:
        """验证用户登录."""
        user = await self.user_repo.get_by_username(data.username)

        if not user:
            raise UnauthorizedException(detail="用户名或密码错误")

        if not self.verify_password(data.password, user.hashed_password):
            raise UnauthorizedException(detail="用户名或密码错误")

        if not user.is_active:
            raise UnauthorizedException(detail="账号已被禁用")

        return user

    @staticmethod
    def to_user_response(user: User) -> UserResponse:
        """转换为用户响应."""
        return UserResponse(
            id=user.id,
            username=user.username,
            is_active=user.is_active,
            created_at=user.created_at,
        )

    @staticmethod
    def create_tokens(user_id: str, username: str) -> AuthResponse:
        """创建 access_token 和 refresh_token."""
        access_token = jwt_auth.create_token(
            identifier=user_id,
            token_extras={"username": username},
        )

        refresh_token = jwt_auth.create_token(
            identifier=user_id,
            token_expiration=timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS),
            token_extras={"username": username, "type": "refresh"},
        )

        return AuthResponse(
            access_token=access_token,
            refresh_token=refresh_token,
        )

    async def refresh_tokens(self, refresh_token: str) -> AuthResponse:
        """使用 refresh_token 刷新令牌."""
        try:
            token = Token.decode(
                encoded_token=refresh_token,
                secret=settings.JWT_SECRET,
                algorithm="HS256",
            )
        except Exception:
            raise UnauthorizedException(detail="无效的刷新令牌")

        user = await self.user_repo.get(token.sub)
        if not user or not user.is_active:
            raise UnauthorizedException(detail="用户不存在或已被禁用")

        return self.create_tokens(str(user.id), user.username)


async def provide_auth_service(user_repo: UserRepository) -> AuthService:
    """提供 AuthService 依赖."""
    return AuthService(user_repo)
