from email.headerregistry import Address
from email.message import EmailMessage
from html import escape

from src.repositories.smtp_repository import SMTPRepository
from src.repositories.static_files_repository import StaticFilesRepository


class SMTPController:
    def __init__(self, repository: SMTPRepository, templates: StaticFilesRepository, sender: Address):
        self._repository = repository
        self._templates = templates
        self._sender = sender

    async def send_login_message(self, email_to: str, username: str) -> None:
        message = EmailMessage()
        message['From'] = self._sender
        message['To'] = Address(addr_spec=email_to)
        message['Subject'] = 'Успешный вход в приложение'
        message.set_content(f'{username}, вы успешно вошли в блог.')
        message.add_alternative(
            self._templates.login_template().format(username=escape(username)),
            subtype='html',
        )
        await self._repository.send_message(message)
