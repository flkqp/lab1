from datetime import datetime

from pydantic import Field

from src.schemas.common import BaseSchema, MixinIdSchema, MixinSoftDeleteSchema


class PostWriteDto(BaseSchema):
    name: str = Field(max_length=255, description='Название поста', examples=['My first post'])
    content: str = Field(description='Содержание поста', examples=['Post content'])


class PostFullDto(PostWriteDto, MixinIdSchema, MixinSoftDeleteSchema):
    """Публикация с датой создания и ID автора."""

    created_at: datetime | None = None
    user_id: int | None = Field(default=None, ge=1, description='ID автора публикации')
