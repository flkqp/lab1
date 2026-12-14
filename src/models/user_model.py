from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from settings import app_settings
from .mixin_soft_delete_model import SoftDeleteModel


class UserModel(SoftDeleteModel):
    """Модель пользователя."""

    __tablename__ = 'user'
    __table_args__ = {'schema': app_settings.USERS_SQL_SCHEMA}

    username: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        unique=True,
        comment='Никнейм пользователя',
    )

    email: Mapped[str] = mapped_column(
        String(120),
        nullable=False,
        unique=True,
        comment='Почта',
    )

    login: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        unique=True,
        comment='Логин',
    )

    password: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        comment='Пароль',
    )
