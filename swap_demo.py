from blog.person.name import Name
from blog.repositories.users.in_memory import InMemoryUsersRepository
from blog.user import User
from blog.uuid import UUID

users_repository = InMemoryUsersRepository()

first_uuid = UUID.random()
second_uuid = UUID.random()

users_repository.save(User(first_uuid, f"ivan_{str(first_uuid)[:8]}", Name("Иван", "Иванов")))
users_repository.save(User(second_uuid, f"petr_{str(second_uuid)[:8]}", Name("Пётр", "Петров")))

print(users_repository.get_by_username(f"ivan_{str(first_uuid)[:8]}"))
print(users_repository.get_by_username(f"petr_{str(second_uuid)[:8]}"))
