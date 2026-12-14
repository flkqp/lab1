from pydantic import Field
from src.schemas.common import MixinIdSchema, MixinSoftDeleteSchema


class UserPublicDto(MixinIdSchema, MixinSoftDeleteSchema):
    """Данные пользователя в ответах API."""

    username: str = Field(description='Никнейм', examples=['Username'])
    email: str = Field(description='Почта', examples=['example@mail.com'])
    login: str = Field(description='Логин', examples=['login'])


class UserFullDto(UserPublicDto):
    password: str = Field(description='Пароль', examples=['qwerty'])
