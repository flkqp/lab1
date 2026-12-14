
from datetime import datetime
from typing import Annotated

from fastapi import Depends, HTTPException, Path, Query, status
from pydantic import AwareDatetime

from src.controllers import PostController
from src.dependencies.auth_dependencies import get_current_user
from src.dependencies.controllers_dependencies import get_post_controller
from src.schemas.data_transfer_objects import PostFullDto, UserFullDto
from src.schemas.data_transfer_objects.post_full_dto import PostWriteDto

from .custom_router import CustomRouter


TimezoneDatetime = Annotated[datetime, AwareDatetime()]

post_router = CustomRouter('/post', 'Посты', 'Чтение и редактирование публикаций')


@post_router.get('/many', response_model=list[PostFullDto])
async def get_post_many(
    controller: Annotated[PostController, Depends(get_post_controller)],
):
    return await controller.get_post_many()


@post_router.get('/by-user/{user_id}', response_model=list[PostFullDto])
async def get_posts_by_user(
    user_id: Annotated[int, Path(ge=1)],
    controller: Annotated[PostController, Depends(get_post_controller)],
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    created_from: Annotated[TimezoneDatetime | None, Query(description='Нижняя граница включительно')] = None,
    created_to: Annotated[TimezoneDatetime | None, Query(description='Верхняя граница исключительно')] = None,
) -> list[PostFullDto]:
    if created_from is not None and created_to is not None and created_from >= created_to:
        raise HTTPException(422, 'created_from должна быть раньше created_to')
    return await controller.get_posts_by_user(user_id, offset, limit, created_from, created_to)


@post_router.get('/{post_id}', response_model=PostFullDto)
async def get_post_by_id(
    post_id: Annotated[int, Path(ge=1)],
    controller: Annotated[PostController, Depends(get_post_controller)],
):
    post = await controller.get_post_by_id(post_id)
    if post is None:
        raise HTTPException(status_code=404, detail='Пост не найден')
    return post


@post_router.post(
    '',
    response_model=PostFullDto,
    status_code=status.HTTP_201_CREATED,
)
async def create_post(
    post: PostWriteDto,
    controller: Annotated[PostController, Depends(get_post_controller)],
    current_user: Annotated[UserFullDto, Depends(get_current_user)],
):
    if current_user.id is None:
        raise HTTPException(401, 'Пользователь не найден')
    return await controller.create_post(post, current_user.id)


@post_router.put('/{post_id}', response_model=PostFullDto)
async def update_post(
    post_id: Annotated[int, Path(ge=1)],
    post: PostWriteDto,
    controller: Annotated[PostController, Depends(get_post_controller)],
    current_user: Annotated[UserFullDto, Depends(get_current_user)],
):
    result = await controller.update_post(post_id, post)
    if result is None:
        raise HTTPException(status_code=404, detail='Пост не найден')
    return result


@post_router.delete(
    '/{post_id}',
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_post(
    post_id: Annotated[int, Path(ge=1)],
    controller: Annotated[PostController, Depends(get_post_controller)],
    current_user: Annotated[UserFullDto, Depends(get_current_user)],
):
    deleted = await controller.delete_post(post_id)
    if not deleted:
        raise HTTPException(status_code=404, detail='Пост не найден')
    return None
