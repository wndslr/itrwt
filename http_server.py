import sqlite3
from collections.abc import Iterable
from pathlib import Path
from wsgiref.simple_server import make_server
from wsgiref.types import StartResponse, WSGIEnvironment

from blog.exceptions import HttpException
from blog.http.actions.action import Action
from blog.http.actions.users.create_user import CreateUser
from blog.http.actions.users.delete_user import DeleteUser
from blog.http.actions.users.find_by_username import FindByUsername
from blog.http.request import Request
from blog.http.response import ErrorResponse
from blog.repositories.users.sqlite import SqliteUsersRepository

# Побочный эффект импорта этого модуля — установка соединения с БД
# (sqlite3.connect) и создание SqliteUsersRepository на уровне модуля.
# Поэтому простой `import http_server` в тесте уже открывает реальный
# файл blog.sqlite, и любой маршрут, который ходит в репозиторий,
# в тесте читает/пишет настоящую базу, а не подставную. Тест
# маршрутов из-за этого не изолирован: он зависит от состояния
# файла blog.sqlite и может его менять.
#
# Способ изоляции: не создавать соединение и routes на уровне
# модуля, а собирать приложение фабрикой (например,
# `create_application(users_repository)`), которая принимает
# репозиторий как зависимость. В тестах можно передать
# InMemoryUsersRepository или DummyUsersRepository и получить
# WSGI-приложение, не трогающее файл с базой.
connection = sqlite3.connect(Path(__file__).parent / "blog.sqlite")
users_repository = SqliteUsersRepository(connection)

routes: dict[str, dict[str, Action]] = {
    "/users/show": {
        "GET": FindByUsername(users_repository),
    },
    "/users/create": {
        "POST": CreateUser(users_repository),
    },
    "/users/delete": {
        "DELETE": DeleteUser(users_repository),
    },
}


def application(environ: WSGIEnvironment, start_response: StartResponse) -> Iterable[bytes]:
    request = Request(environ)

    try:
        method = request.method()
        path = request.path()
    except HttpException as error:
        return ErrorResponse(str(error)).send(start_response)

    if path not in routes:
        return ErrorResponse(f"Route not found: {method} {path}", status=404).send(start_response)

    # Добавили необязательный параметр headers в ErrorResponse, а не в send():
    # заголовок Allow — это свойство конкретного ответа (405), а не способа
    # его отправки, и так сигнатура Response.send() не меняется для всех
    # остальных ответов, которым дополнительные заголовки не нужны.
    methods_for_path = routes[path]
    if method not in methods_for_path:
        return ErrorResponse(
            f"Method not allowed: {method} {path}",
            status=405,
            headers=[("Allow", ", ".join(sorted(methods_for_path)))],
        ).send(start_response)

    try:
        response = methods_for_path[method].handle(request)
    except Exception as error:  # noqa: BLE001 — верхнеуровневый обработчик 500
        print(f"Internal server error: {error!r}")
        return ErrorResponse("Internal server error", status=500).send(start_response)

    return response.send(start_response)


if __name__ == "__main__":
    with make_server("0.0.0.0", 8000, application) as server:
        print("Сервер запущен: http://localhost:8000")
        server.serve_forever()
