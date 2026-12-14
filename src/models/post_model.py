from datetime import datetime

from sqlalchemy import ForeignKey, Index, String, Text, TIMESTAMP, text
from sqlalchemy.orm import Mapped, mapped_column

from settings import app_settings
from .mixin_soft_delete_model import SoftDeleteModel


class PostModel(SoftDeleteModel):
    """Модель поста."""

    __tablename__ = 'post'
    __table_args__ = (
        Index('ix_post_author_created_id', 'user_id', 'created_at', 'id'),
        {'schema': app_settings.POSTS_SQL_SCHEMA},
    )

    user_id: Mapped[int | None] = mapped_column(
        ForeignKey(f'{app_settings.USERS_SQL_SCHEMA}.user.id', name='fk_post_user_id', ondelete='SET NULL'),
        nullable=True,
        comment='Автор',
    )

    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        comment='Название поста',
    )

    content: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        comment='Контент',
    )

    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=True),
        nullable=False,
        server_default=text('NOW()'),
        comment='Создан',
    )
