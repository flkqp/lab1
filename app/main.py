from uvicorn import run

from settings import app_settings
from src.application.root_application import create_root_application


app = create_root_application()


@app.get('/')
async def hello_world() -> dict[str, str]:
    return {'message': 'Привет, мир!'}


@app.get('/about')
async def about_page() -> dict[str, str]:
    return {'name': 'Мой блог', 'version': app_settings.APP_VERSION}


def main() -> None:
    run(app, host=app_settings.HOST, port=app_settings.PORT)


if __name__ == '__main__':
    main()
