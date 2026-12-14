
from secrets import token_urlsafe

from pydantic import Field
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
    APP_VERSION: str = '5.0.0'
    ROOT_PATH: str = ''
    IS_DEBUG: bool = False
    ADMIN_USER_IDS: list[int] = Field(default_factory=list)

    SQL_DSN: str = 'postgresql+asyncpg://user:password@localhost:5432/db'

    USERS_SQL_SCHEMA: str = 'users'
    POSTS_SQL_SCHEMA: str = 'post'

    SECRET_KEY: str = Field(default_factory=lambda: token_urlsafe(48))
    JWT_ALGORITHM: str = 'HS256'

    ACCESS_TOKEN_EXPIRES_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRES_DAYS: int = 7


app_settings = AppSettings()
