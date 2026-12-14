from typing import Annotated

from fastapi import Depends, HTTPException, Path, Response

from src.controllers import UserController
from src.dependencies.auth_dependencies import require_admin
from src.dependencies.controllers_dependencies import get_user_controller
from src.schemas.data_transfer_objects.user_full_dto import UserFullDto, UserPublicDto

from .custom_router import CustomRouter


admin_user_router = CustomRouter('/user', 'Администрирование', 'Управление пользователями')
Admin = Annotated[UserFullDto, Depends(require_admin)]
Controller = Annotated[UserController, Depends(get_user_controller)]


@admin_user_router.put('', response_model=UserPublicDto, status_code=201)
async def upsert(user: UserFullDto, controller: Controller, admin: Admin) -> UserFullDto:
    if user.id is None:
        return await controller.create_user(user)
    updated = await controller.update_user(user.id, user)
    if updated is None:
        raise HTTPException(404, 'Пользователь не найден')
    return updated


@admin_user_router.put('/many', response_model=list[UserPublicDto], status_code=201)
async def upsert_many(users: list[UserFullDto], controller: Controller, admin: Admin) -> list[UserFullDto]:
    return [await upsert(user, controller, admin) for user in users]


@admin_user_router.get('/many', response_model=list[UserPublicDto])
async def get_many(controller: Controller, admin: Admin) -> list[UserFullDto]:
    return await controller.get_user_many()


@admin_user_router.get('/{user_id}', response_model=UserPublicDto)
async def get_one(user_id: Annotated[int, Path(ge=1)], controller: Controller, admin: Admin) -> UserFullDto:
    user = await controller.get_user_by_id(user_id)
    if user is None:
        raise HTTPException(404, 'Пользователь не найден')
    return user


@admin_user_router.delete('/{user_id}', status_code=204)
async def delete_one(user_id: Annotated[int, Path(ge=1)], controller: Controller, admin: Admin) -> Response:
    if not await controller.delete_user(user_id):
        raise HTTPException(404, 'Пользователь не найден')
    return Response(status_code=204)
