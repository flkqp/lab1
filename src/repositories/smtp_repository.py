from email.message import EmailMessage

from aiosmtplib import SMTP


class SMTPRepository:
    def __init__(self, client: SMTP, is_need_send_email: bool):
        self._client = client
        self._is_need_send_email = is_need_send_email

    async def send_message(self, message: EmailMessage) -> None:
        if self._is_need_send_email:
            async with self._client:
                await self._client.send_message(message)
