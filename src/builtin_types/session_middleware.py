from time import perf_counter
from uuid import uuid4

from starlette.datastructures import MutableHeaders
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from .custom_logger import CustomLogger
from .session import Session, external_request_session


class SessionMiddleware:
    def __init__(self, app: ASGIApp, application_id: int):
        self.app = app
        self.application_id = application_id

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope['type'] != 'http':
            await self.app(scope, receive, send)
            return

        parent = external_request_session.get()
        session = Session(parent.request_id if parent else str(uuid4()), self.application_id)
        token = external_request_session.set(session)
        started = perf_counter()

        async def send_with_request_id(message: Message) -> None:
            if message['type'] == 'http.response.start' and 'x-request-id' not in MutableHeaders(scope=message):
                MutableHeaders(scope=message)['X-Request-ID'] = session.request_id
                CustomLogger.info(
                    f"{scope['method']} {message['status']} "
                    f'{(perf_counter() - started) * 1000:.1f} ms'
                )
            await send(message)

        try:
            await self.app(scope, receive, send_with_request_id)
        except Exception:
            CustomLogger.error('Необработанная ошибка запроса')
            raise
        finally:
            external_request_session.reset(token)
