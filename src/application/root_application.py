from fastapi import FastAPI

from settings import app_settings
from src.application.mounted_application import create_application
from src.routers import auth_router, post_router, user_router
from src.routers.admin_user_router import admin_user_router
from src.routers.web_auth_router import web_authentication_router, web_authorization_router


def create_root_application() -> FastAPI:
    web_routers = [post_router, user_router, auth_router]
    root = create_application('API', 0, web_routers, root_path=app_settings.ROOT_PATH)
    root.mount('/web', create_application(
        'Web', 1, [*web_routers, web_authorization_router, web_authentication_router], prefix='/v1',
    ))
    root.mount('/admin', create_application('Admin', 2, [admin_user_router], prefix='/v1'))
    return root
