
from pathlib import Path
from secrets import token_urlsafe

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppSettings(BaseSettings):
    """Настройки приложения."""

    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
        extra='ignore',
    )

    HOST: str = '0.0.0.0'
    PORT: int = 8000
    SWAGGER_TITLE: str = 'Blog API'
    APP_VERSION: str = '6.0.0'
    ROOT_PATH: str = ''
    IS_DEBUG: bool = False
    ADMIN_USER_IDS: list[int] = Field(default_factory=list)

    STATIC_PATH: Path = Path(__file__).parent / 'src' / 'static'
    IS_NEED_SEND_EMAIL: bool = False
    SMTP_HOST: str = 'localhost'
    SMTP_PORT: int = 1025
    SMTP_USER: str = ''
    SMTP_PASSWORD: SecretStr = SecretStr('')
    SMTP_SENDER: str = 'blog@example.com'
    SMTP_TIMEOUT: int = 10
    SMTP_USE_TLS: bool = False
    SMTP_START_TLS: bool = False
    SMTP_ALLOWED_SENDER_DOMAINS: str = 'example.com'

    SQL_DSN: str = 'postgresql+asyncpg://user:password@localhost:5432/db'

    USERS_SQL_SCHEMA: str = 'users'
    POSTS_SQL_SCHEMA: str = 'post'

    SECRET_KEY: str = Field(default_factory=lambda: token_urlsafe(48))
    JWT_ALGORITHM: str = 'HS256'

    ACCESS_TOKEN_EXPIRES_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRES_DAYS: int = 7


app_settings = AppSettings()
