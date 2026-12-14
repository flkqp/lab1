from typing import Annotated

from fastapi import BackgroundTasks, Depends, status
from fastapi.security import OAuth2PasswordRequestForm

from settings import app_settings
from src.background_tasks.send_login_email_message_task import send_login_email_message_task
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


async def login_response(
    credentials: LoginRequestDto, controller: AuthController, tasks: BackgroundTasks,
) -> TokenDto:
    tokens, username, email = await controller.login(credentials)
    if app_settings.IS_NEED_SEND_EMAIL:
        tasks.add_task(send_login_email_message_task, email, username)
    return tokens


@auth_router.post(
    '/login',
    response_model=TokenDto,
)
async def login(
    credentials: LoginRequestDto,
    tasks: BackgroundTasks,
    controller: Annotated[
        AuthController,
        Depends(get_auth_controller),
    ],
):
    return await login_response(credentials, controller, tasks)


@auth_router.post('/token', response_model=TokenDto)
async def login_with_form(
    form: Annotated[OAuth2PasswordRequestForm, Depends()],
    tasks: BackgroundTasks,
    controller: Annotated[AuthController, Depends(get_auth_controller)],
) -> TokenDto:
    credentials = LoginRequestDto(login=form.username, password=form.password)
    return await login_response(credentials, controller, tasks)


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
