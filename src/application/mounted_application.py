from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

from settings import app_settings
from src.builtin_types.custom_logger import CustomLogger
from src.builtin_types.session_middleware import SessionMiddleware
from src.routers.custom_router import CustomRouter


async def validation_error(request: Request, exc: Exception) -> JSONResponse:
    if not isinstance(exc, RequestValidationError):
        raise exc
    CustomLogger.warning('Ошибка валидации запроса')
    return JSONResponse(
        status_code=422,
        content={
            'message': 'Проверьте данные запроса',
            'detail': [
                {key: error[key] for key in ('loc', 'msg', 'type')}
                for error in exc.errors()
            ],
        },
    )


async def integrity_error(request: Request, exc: Exception) -> JSONResponse:
    CustomLogger.warning('Ограничение базы данных')
    return JSONResponse(status_code=409, content={'detail': 'Данные конфликтуют с существующей записью'})


def create_application(
    name: str, application_id: int, routers: list[CustomRouter], prefix: str = '', root_path: str = '',
) -> FastAPI:
    app = FastAPI(
        title=f'{app_settings.SWAGGER_TITLE} — {name}',
        version=app_settings.APP_VERSION,
        root_path=root_path,
        openapi_tags=[router.documentation for router in routers],
    )
    app.add_middleware(SessionMiddleware, application_id=application_id)
    app.add_exception_handler(RequestValidationError, validation_error)
    app.add_exception_handler(IntegrityError, integrity_error)
    for router in routers:
        app.include_router(router, prefix=prefix)
    return app
