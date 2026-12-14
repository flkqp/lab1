from datetime import datetime

from src.repositories import PostRepository
from src.schemas.data_transfer_objects import PostFullDto
from src.schemas.data_transfer_objects.post_full_dto import PostWriteDto


class PostController:
    def __init__(self, repository: PostRepository):
        self.repository = repository

    async def get_post_by_id(self, post_id: int) -> PostFullDto | None:
        return await self.repository.get_one_full_by_id(post_id)

    async def get_post_many(self) -> list[PostFullDto]:
        return await self.repository.get_all()

    async def get_posts_by_user(
        self, user_id: int, offset: int, limit: int, created_from: datetime | None, created_to: datetime | None,
    ) -> list[PostFullDto]:
        return await self.repository.get_by_user(user_id, offset, limit, created_from, created_to)

    async def create_post(self, post: PostWriteDto, user_id: int) -> PostFullDto:
        return await self.repository.upsert(PostFullDto(name=post.name, content=post.content, user_id=user_id))

    async def update_post(self, post_id: int, post: PostWriteDto) -> PostFullDto | None:
        return await self.repository.update_content(post_id, post)

    async def delete_post(self, post_id: int) -> bool:
        return await self.repository.delete_one_by_id(post_id)
