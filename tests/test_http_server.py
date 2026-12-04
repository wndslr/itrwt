import json
from typing import Any
from wsgiref.types import WSGIEnvironment
from wsgiref.util import setup_testing_defaults

import http_server

# Импорт http_server на уровне модуля создаёт соединение с реальным файлом
# blog.sqlite (побочный эффект импорта, см. комментарий в http_server.py).
# Поэтому маршруты, которые ходят в базу (/users/show, /users/create,
# /users/delete), в этом тесте не изолированы от состояния файла на диске.
# Здесь мы проверяем только маршрутизацию (404/405), которая в базу не
# ходит и от неё не зависит.


class FakeStartResponse:
    def __init__(self) -> None:
        self.calls: list[tuple[str, list[tuple[str, str]]]] = []

    def __call__(self, status: str, headers: list[tuple[str, str]], exc_info: Any = None) -> None:
        self.calls.append((status, headers))

    @property
    def status(self) -> str:
        return self.calls[-1][0]

    @property
    def headers(self) -> list[tuple[str, str]]:
        return self.calls[-1][1]


def make_environ(method: str = "GET", path: str = "/") -> WSGIEnvironment:
    environ: dict[str, Any] = {
        "REQUEST_METHOD": method,
        "PATH_INFO": path,
    }
    setup_testing_defaults(environ)
    return environ


def test_it_returns_404_for_unknown_route() -> None:
    start_response = FakeStartResponse()

    body = http_server.application(make_environ("GET", "/nothing"), start_response)

    assert start_response.status == "404 Not Found"
    assert ("Content-Type", "application/json; charset=utf-8") in start_response.headers
    assert json.loads(b"".join(body)) == {
        "success": False,
        "reason": "Route not found: GET /nothing",
    }


def test_it_returns_405_for_known_path_with_wrong_method() -> None:
    start_response = FakeStartResponse()

    body = http_server.application(make_environ("POST", "/users/show"), start_response)

    assert start_response.status == "405 Method Not Allowed"
    assert ("Allow", "GET") in start_response.headers
    assert json.loads(b"".join(body)) == {
        "success": False,
        "reason": "Method not allowed: POST /users/show",
    }


def test_it_still_returns_404_for_a_path_not_in_any_method() -> None:
    start_response = FakeStartResponse()

    body = http_server.application(make_environ("DELETE", "/nowhere"), start_response)

    assert start_response.status == "404 Not Found"
    assert json.loads(b"".join(body)) == {
        "success": False,
        "reason": "Route not found: DELETE /nowhere",
    }
