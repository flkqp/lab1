# Блог на FastAPI

Ветка `develop` содержит лабораторные 1–4. Ветки `feature/lab5`, `feature/lab6` и `feature/lab7` продолжают их последовательно. `feature/lab7` содержит итоговую версию приложения.

## Лабораторные работы

Итоговый код всех семи работ находится в этой ветке. По ссылкам можно посмотреть изменения каждой работы отдельно.

| № | Тема | Pull request |
| --- | --- | --- |
| 1 | Основы FastAPI, Git и Docker | [#1](https://github.com/flkqp/lab1/pull/1) |
| 2 | Модели данных с Pydantic и структура проекта | [#3](https://github.com/flkqp/lab1/pull/3) |
| 3 | PostgreSQL, SQLAlchemy и миграции с Alembic | [#4](https://github.com/flkqp/lab1/pull/4) |
| 4 | Аутентификация и авторизация с JWT | [#5](https://github.com/flkqp/lab1/pull/5) |
| 5 | Монтируемые приложения, middleware и админ-панель | [#6](https://github.com/flkqp/lab1/pull/6) |
| 6 | Фоновые задачи и SMTP | [#7](https://github.com/flkqp/lab1/pull/7) |
| 7 | Финальный проект | [#8](https://github.com/flkqp/lab1/pull/8) |

Чтобы скачать итоговый проект через Git:

```sh
git clone --branch feature/lab7 https://github.com/flkqp/lab1.git
```

## Запуск в PyCharm

1. Откройте корень проекта как отдельный проект. Выберите интерпретатор Python 3.12 и создайте виртуальное окружение.
2. Скопируйте `.env.template` в `.env`. В шаблоне указаны параметры локальной базы. Запустите PostgreSQL через `docker compose up -d database` или укажите свой PostgreSQL в `SQL_DSN`.
3. Установите зависимости командой `python -m pip install -r requirements/dev.txt` и примените миграции командой `python -m alembic upgrade head`.
4. Запустите конфигурацию **Blog API**. Swagger для блога доступен на [localhost:8000/web/docs](http://127.0.0.1:8000/web/docs), Swagger администратора — на [localhost:8000/admin/docs](http://127.0.0.1:8000/admin/docs).

Для запуска всего стека после создания `.env` выполните `docker compose up --build` или запустите **Compose Deployment** из контекстного меню `docker-compose.yml` в PyCharm. Контейнер API применяет миграции перед запуском. Порт базы на Windows можно изменить через `POSTGRES_PORT`; при локальном запуске API укажите этот же порт в `SQL_DSN`.

## Проверка функций

- Зарегистрируйте пользователя через `POST /web/v1/user`. Для назначения администратора внесите полученный ID в `ADMIN_USER_IDS`, например `[1]`, и перезапустите API.
- Кнопка **Authorize** в Swagger принимает логин и пароль. JSON-вход доступен по `POST /web/v1/authorization/login`, проверка токена — по `POST /web/v1/authentication/verify_access_token`.
- Для уведомлений установите `IS_NEED_SEND_EMAIL=true`, укажите SMTP-хост, порт, отправителя и допустимый домен. Для аутентификации заполните `SMTP_USER` и `SMTP_PASSWORD` в локальном `.env`. Для Gmail используется `smtp.gmail.com`, порт `587`, `SMTP_START_TLS=true` и пароль приложения. В Docker адрес `localhost` относится к самому контейнеру API.
- Создайте пост через `POST /web/v1/post`. API берёт ID автора из access-токена. Для выборки используйте `GET /web/v1/post/by-user/{user_id}` с `offset`, `limit`, `created_from` и `created_to`. Даты передаются в ISO 8601 с часовым поясом. Нижняя граница включается, верхняя исключается.
- Запустите `python -m flake8 .` и `python -m mypy .`.

[ERD в draw.io](erd_schema.drawio) · [Изображение ERD](erd_schema.svg) · [Ход работ](CHANGELOG.md)
