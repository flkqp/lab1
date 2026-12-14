from src.schemas.data_transfer_objects import TokenDto, VerifyAccessTokenResponseDto

from .auth_router import login, logout, refresh_tokens, verify_access_token
from .custom_router import CustomRouter


web_authorization_router = CustomRouter('/authorization', 'Вход', 'Вход и выход из блога')
web_authorization_router.add_api_route('/login', login, methods=['POST'], response_model=TokenDto)
web_authorization_router.add_api_route('/logout', logout, methods=['POST'])

web_authentication_router = CustomRouter('/authentication', 'Токены', 'Проверка и обновление токенов')
web_authentication_router.add_api_route(
    '/verify_access_token', verify_access_token, methods=['POST'], response_model=VerifyAccessTokenResponseDto,
)
web_authentication_router.add_api_route(
    '/refresh_tokens', refresh_tokens, methods=['POST'], response_model=TokenDto,
)
