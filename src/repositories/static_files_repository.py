from pathlib import Path

from settings import app_settings


class StaticFilesRepository:
    def login_template(self) -> str:
        path = app_settings.STATIC_PATH / 'success_login_template.html'
        return path.read_text(encoding='utf-8')
