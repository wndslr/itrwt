import sqlite3

from blog.exceptions import UserNotFoundException
from blog.person.name import Name
from blog.repositories.users.in_memory import InMemoryUsersRepository
from blog.repositories.users.interface import UserRepository
from blog.repositories.users.sqlite import SqliteUsersRepository
from blog.user import User
from blog.uuid import UUID
from init_db import create_schema


def check_delete(users_repository: UserRepository, label: str) -> None:
    print(f"--- {label} ---")
    uuid = UUID.random()
    users_repository.save(User(uuid, f"user_{str(uuid)[:8]}", Name("Иван", "Иванов")))
    print(users_repository.get(uuid))

    users_repository.delete(uuid)
    print(f"Удалён: {uuid}")

    try:
        users_repository.get(uuid)
    except UserNotFoundException as error:
        print(f"Ожидаемое исключение: {error}")

    try:
        users_repository.delete(UUID.random())
    except UserNotFoundException as error:
        print(f"Ожидаемое исключение при повторном удалении: {error}")


if __name__ == "__main__":
    check_delete(InMemoryUsersRepository(), "InMemoryUsersRepository")

    connection = sqlite3.connect(":memory:")
    create_schema(connection)
    check_delete(SqliteUsersRepository(connection), "SqliteUsersRepository")
    connection.close()
