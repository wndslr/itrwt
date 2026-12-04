import pytest

from blog.exceptions import UserNotFoundException
from blog.person.name import Name
from blog.repositories.users.in_memory import InMemoryUsersRepository
from blog.user import User
from blog.uuid import UUID


def test_it_saves_and_finds_user_by_uuid() -> None:
    repository = InMemoryUsersRepository()
    user = User(UUID.random(), "ivan", Name("Ivan", "Ivanov"))

    repository.save(user)

    assert repository.get(user.uuid) == user


def test_it_finds_user_by_username() -> None:
    repository = InMemoryUsersRepository()
    user = User(UUID.random(), "ivan", Name("Ivan", "Ivanov"))
    repository.save(user)

    found = repository.get_by_username("ivan")

    assert found == user


def test_it_throws_an_exception_when_user_is_not_found() -> None:
    repository = InMemoryUsersRepository()
    uuid = UUID.random()

    # Текст сообщения состоит только из подстроки "User not found: " и UUID,
    # сгенерированного через uuid4 (шестнадцатеричные цифры и дефисы), в котором
    # нет символов, спецсимволов для регулярных выражений (., *, +, ?, (, ) и т.д.),
    # поэтому экранирование re.escape не требуется, match воспримет строку как есть.

    with pytest.raises(UserNotFoundException, match=f"User not found: {uuid}"):
        repository.get(uuid)


def test_it_throws_an_exception_when_user_is_not_found_by_username() -> None:
    repository = InMemoryUsersRepository()

    with pytest.raises(UserNotFoundException, match="User not found: ivan"):
        repository.get_by_username("ivan")
