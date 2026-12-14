import logging

from .session import external_request_session

logger = logging.getLogger('uvicorn.error')


class CustomLogger:
    @staticmethod
    def _log(level: int, message: str) -> None:
        session = external_request_session.get()
        if session is None:
            logger.log(level, '%s', message)
        else:
            logger.log(
                level, 'request=%s app=%s user=%s %s',
                session.request_id, session.application_id, session.user_id, message,
            )

    @classmethod
    def info(cls, message: str) -> None:
        cls._log(logging.INFO, message)

    @classmethod
    def warning(cls, message: str) -> None:
        cls._log(logging.WARNING, message)

    @classmethod
    def error(cls, message: str) -> None:
        cls._log(logging.ERROR, message)
