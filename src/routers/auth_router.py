from typing import Annotated

from fastapi import Depends, status
from fastapi.security import OAuth2PasswordRequestForm

from src.dependencies.auth_dependencies import require_admin
from src.schemas.data_transfer_objects.user_full_dto import UserFullDto

from src.controllers import AuthController
from src.dependencies.controllers_dependencies import get_auth_controller
from src.schemas.data_transfer_objects import (
    LoginRequestDto,
    RefreshTokenRequestDto,
    TokenDto,
    VerifyAccessTokenRequestDto,
    VerifyAccessTokenResponseDto,
)

from .custom_router import CustomRouter


auth_router = CustomRouter('/auth', 'Авторизация', 'Вход и управление токенами')


@auth_router.post(
    '/login',
    response_model=TokenDto,
)
async def login(
    credentials: LoginRequestDto,
    controller: Annotated[
        AuthController,
        Depends(get_auth_controller),
    ],
):
    return await controller.login(credentials)


@auth_router.post('/token', response_model=TokenDto)
async def login_with_form(
    form: Annotated[OAuth2PasswordRequestForm, Depends()],
    controller: Annotated[AuthController, Depends(get_auth_controller)],
) -> TokenDto:
    return await controller.login(LoginRequestDto(login=form.username, password=form.password))


@auth_router.post(
    '/verify_access_token',
    response_model=VerifyAccessTokenResponseDto,
)
async def verify_access_token(
    request: VerifyAccessTokenRequestDto,
    controller: Annotated[
        AuthController,
        Depends(get_auth_controller),
    ],
):
    return await controller.verify_access_token(request)


@auth_router.post(
    '/refresh_tokens',
    response_model=TokenDto,
)
async def refresh_tokens(
    request: RefreshTokenRequestDto,
    controller: Annotated[
        AuthController,
        Depends(get_auth_controller),
    ],
):
    return await controller.refresh_tokens(request)


@auth_router.post(
    '/logout',
    status_code=status.HTTP_200_OK,
)
async def logout(
    request: RefreshTokenRequestDto,
    controller: Annotated[
        AuthController,
        Depends(get_auth_controller),
    ],
):
    return await controller.logout(request)


@auth_router.delete(
    '/expired_tokens',
    status_code=status.HTTP_200_OK,
)
async def delete_expired_tokens(
    admin: Annotated[UserFullDto, Depends(require_admin)],
    controller: Annotated[
        AuthController,
        Depends(get_auth_controller),
    ],
):
    return await controller.delete_expired_tokens()