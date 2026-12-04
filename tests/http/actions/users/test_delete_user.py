import json

from blog.exceptions import UserNotFoundException
from blog.http.actions.users.delete_user import DeleteUser
from blog.person.name import Name
from blog.repositories.users.in_memory import InMemoryUsersRepository
from blog.user import User
from blog.uuid import UUID
from tests.http.helpers import make_request


def make_repository() -> InMemoryUsersRepository:
    repository = InMemoryUsersRepository()
    repository.save(User(UUID.random(), "ivan", Name("Ivan", "Nikitin")))
    return repository


def test_it_returns_error_response_if_no_username_provided() -> None:
    action = DeleteUser(make_repository())

    response = action.handle(make_request("DELETE", "/users/delete"))

    assert response.status == 400
    assert json.loads(response.body()) == {
        "success": False,
        "reason": "No such query param in the request: username",
    }


def test_it_returns_error_response_if_user_not_found() -> None:
    action = DeleteUser(make_repository())

    response = action.handle(make_request("DELETE", "/users/delete", query="username=petr"))

    assert response.status == 404
    assert json.loads(response.body()) == {"success": False, "reason": "User not found: petr"}


def test_it_returns_successful_response() -> None:
    repository = make_repository()
    action = DeleteUser(repository)

    response = action.handle(make_request("DELETE", "/users/delete", query="username=ivan"))

    assert response.status == 200
    assert json.loads(response.body()) == {"success": True, "data": {}}


def test_it_deletes_user_from_repository() -> None:
    repository = make_repository()
    action = DeleteUser(repository)

    action.handle(make_request("DELETE", "/users/delete", query="username=ivan"))

    try:
        repository.get_by_username("ivan")
        assert False, "User should have been deleted"
    except UserNotFoundException:
        pass
