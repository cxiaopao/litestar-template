"""Application configuration."""

from dataclasses import dataclass, field
from os import getenv

from dotenv import load_dotenv

load_dotenv()


@dataclass
class Settings:
    """应用配置."""

    APP_NAME: str = "Do Backend"
    DEBUG: bool = field(default_factory=lambda: getenv("DEBUG", "false").lower() == "true")
    HOST: str = field(default_factory=lambda: getenv("HOST", "0.0.0.0"))
    PORT: int = field(default_factory=lambda: int(getenv("PORT", "8000")))
    DATABASE_URL: str = field(default_factory=lambda: getenv("DATABASE_URL", "sqlite+aiosqlite:///./do.db"))

    # JWT 配置
    JWT_SECRET: str = field(default_factory=lambda: getenv("JWT_SECRET", "change-me-in-production"))
    ACCESS_TOKEN_EXPIRE_MINUTES: int = field(default_factory=lambda: int(getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "15")))
    REFRESH_TOKEN_EXPIRE_DAYS: int = field(default_factory=lambda: int(getenv("REFRESH_TOKEN_EXPIRE_DAYS", "7")))


settings = Settings()
