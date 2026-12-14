from datetime import datetime

from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import PostModel
from src.schemas.data_transfer_objects import PostFullDto
from src.schemas.data_transfer_objects.post_full_dto import PostWriteDto

from .base_db_repository import BaseDbRepository


class PostRepository(BaseDbRepository[PostModel, PostFullDto, PostFullDto]):
    def __init__(self, async_db_session: AsyncSession):
        super().__init__(async_db_session, PostModel, PostFullDto, PostFullDto)

    async def get_by_user(
        self, user_id: int, offset: int, limit: int, created_from: datetime | None, created_to: datetime | None,
    ) -> list[PostFullDto]:
        statement = select(PostModel).where(
            PostModel.user_id == user_id,
            PostModel.is_deleted.is_(False),
        )
        if created_from is not None:
            statement = statement.where(PostModel.created_at >= created_from)
        if created_to is not None:
            statement = statement.where(PostModel.created_at < created_to)
        statement = statement.order_by(PostModel.created_at.desc(), PostModel.id.desc()).offset(offset).limit(limit)
        result = await self.async_db_session.scalars(statement)
        return [PostFullDto.model_validate(post) for post in result]

    async def update_content(self, post_id: int, post: PostWriteDto) -> PostFullDto | None:
        statement = (
            update(PostModel)
            .where(PostModel.id == post_id, PostModel.is_deleted.is_(False))
            .values(name=post.name, content=post.content)
            .returning(PostModel)
        )
        model = await self.async_db_session.scalar(statement)
        return PostFullDto.model_validate(model) if model is not None else None
