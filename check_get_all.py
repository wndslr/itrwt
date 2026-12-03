import sqlite3

from blog.person.name import Name
from blog.repositories.users.in_memory import InMemoryUsersRepository
from blog.repositories.users.interface import UserRepository
from blog.repositories.users.sqlite import SqliteUsersRepository
from blog.user import User
from blog.uuid import UUID
from init_db import create_schema


def check_get_all(users_repository: UserRepository, label: str) -> None:
    print(f"--- {label} ---")

    print(f"Пустой репозиторий: {users_repository.get_all()!r}")

    first_uuid = UUID.random()
    second_uuid = UUID.random()
    users_repository.save(
        User(first_uuid, f"user_a_{str(first_uuid)[:8]}", Name("Анна", "Петрова"))
    )
    users_repository.save(
        User(second_uuid, f"user_b_{str(second_uuid)[:8]}", Name("Борис", "Сидоров"))
    )

    all_users = users_repository.get_all()
    for user in all_users:
        print(user)

    all_users.clear()
    print(
        f"После очистки возвращённого списка в репозитории всё ещё {len(users_repository.get_all())} польз."
    )


if __name__ == "__main__":
    check_get_all(InMemoryUsersRepository(), "InMemoryUsersRepository")

    connection = sqlite3.connect(":memory:")
    create_schema(connection)
    check_get_all(SqliteUsersRepository(connection), "SqliteUsersRepository")
    connection.close()
