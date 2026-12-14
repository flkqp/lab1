from email.headerregistry import Address

from aiosmtplib import SMTP, SMTPException

from settings import app_settings
from src.builtin_types.custom_logger import CustomLogger
from src.controllers.smtp_controller import SMTPController
from src.repositories.smtp_repository import SMTPRepository
from src.repositories.static_files_repository import StaticFilesRepository


async def send_login_email_message_task(email_to: str, username: str) -> None:
    try:
        sender = Address(addr_spec=app_settings.SMTP_SENDER)
        domains = {domain.strip().lower() for domain in app_settings.SMTP_ALLOWED_SENDER_DOMAINS.split(',')}
        if sender.domain.lower() not in domains:
            raise ValueError('Недопустимый домен отправителя')

        smtp = SMTP(
            hostname=app_settings.SMTP_HOST,
            port=app_settings.SMTP_PORT,
            username=app_settings.SMTP_USER or None,
            password=app_settings.SMTP_PASSWORD.get_secret_value() or None,
            timeout=app_settings.SMTP_TIMEOUT,
            use_tls=app_settings.SMTP_USE_TLS,
            start_tls=app_settings.SMTP_START_TLS,
        )
        repository = SMTPRepository(smtp, app_settings.IS_NEED_SEND_EMAIL)
        controller = SMTPController(repository, StaticFilesRepository(), sender)
        await controller.send_login_message(email_to, username)
        CustomLogger.info('Уведомление о входе обработано')
    except (SMTPException, OSError, ValueError) as exc:
        CustomLogger.warning(f'Сбой уведомления о входе: {type(exc).__name__}')
