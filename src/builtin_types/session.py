from contextvars import ContextVar
from dataclasses import dataclass


@dataclass
class Session:
    request_id: str
    application_id: int
    user_id: int | None = None


external_request_session: ContextVar[Session | None] = ContextVar(
    'external_request_session', default=None
)
