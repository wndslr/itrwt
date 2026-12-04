# itr-wt-02-2026

Информационно-технологические решения на базе web-технологий

## Задача 1. Намеренная поломка тестов `InMemoryUsersRepository`

### Тест `test_it_saves_and_finds_user_by_uuid`

Поломка: в `get()` возврат заменён на `return None`.

```
(venv) wnd@wndArch ~/U/4/i/l/itr-wt-02-2026-feature-lesson-5> pytest tests/repositories/users/test_in_memory_users_repository.py -v
tests/repositories/users/test_in_memory_users_repository.py::test_it_saves_and_finds_user_by_uuid FAILED

    def test_it_saves_and_finds_user_by_uuid() -> None:
        repository = InMemoryUsersRepository()
        user = User(UUID.random(), "ivan", Name("Ivan", "Ivanov"))

        repository.save(user)

>       assert repository.get(user.uuid) == user
E       AssertionError: assert None == User(uuid=UUID('a53ed081-60d2-46e8-aa61-df1cc000b241'), username='ivan', name=Name(first_name='Ivan', last_name='Ivanov'))
E        +  where None = get(UUID('a53ed081-60d2-46e8-aa61-df1cc000b241'))
E        +    where get = <blog.repositories.users.in_memory.InMemoryUsersRepository object at 0x7fe48c1b5a90>.get
E        +    and   UUID('a53ed081-60d2-46e8-aa61-df1cc000b241') = User(uuid=UUID('a53ed081-60d2-46e8-aa61-df1cc000b241'), username='ivan', name=Name(first_name='Ivan', last_name='Ivanov')).uuid

1 failed, 3 passed in 0.06s
```

### Тест `test_it_finds_user_by_username`

Поломка: в `get_by_username()` сравнение заменено на `user.username == username.upper()`.

```
(venv) wnd@wndArch ~/U/4/i/l/itr-wt-02-2026-feature-lesson-5> pytest tests/repositories/users/test_in_memory_users_repository.py -v
tests/repositories/users/test_in_memory_users_repository.py::test_it_finds_user_by_username FAILED

    def test_it_finds_user_by_username() -> None:
        repository = InMemoryUsersRepository()
        user = User(UUID.random(), "ivan", Name("Ivan", "Ivanov"))
        repository.save(user)

>       found = repository.get_by_username("ivan")

    def get_by_username(self, username: str) -> User:
        for user in self._users.values():
            if user.username == username.upper():
                return user
>       raise UserNotFoundException(f"User not found: {username}")
E       blog.exceptions.UserNotFoundException: User not found: ivan

1 failed, 3 passed in 0.05s
```

### Тест `test_it_throws_an_exception_when_user_is_not_found`

Поломка: в `get()` текст сообщения изменён с `"User not found: {uuid}"` на `"No user: {uuid}"`.

```
(venv) wnd@wndArch ~/U/4/i/l/itr-wt-02-2026-feature-lesson-5> pytest tests/repositories/users/test_in_memory_users_repository.py -v
tests/repositories/users/test_in_memory_users_repository.py::test_it_throws_an_exception_when_user_is_not_found FAILED

    def test_it_throws_an_exception_when_user_is_not_found() -> None:
        repository = InMemoryUsersRepository()
        uuid = UUID.random()

        # Текст сообщения состоит только из подстроки "User not found: " и UUID,
        # сгенерированного через uuid4 (шестнадцатеричные цифры и дефисы), в котором
        # нет символов, спецсимволов для регулярных выражений (., *, +, ?, (, ) и т.д.),
        # поэтому экранирование re.escape не требуется — match воспримет строку как есть.
>       with pytest.raises(UserNotFoundException, match=f"User not found: {uuid}"):
E       AssertionError: Regex pattern did not match.
E         Expected regex: 'User not found: d4d8f4ff-beaa-4dd9-adf7-25d30ef76287'
E         Actual message: 'No user: d4d8f4ff-beaa-4dd9-adf7-25d30ef76287'

1 failed, 3 passed in 0.05s
```

После каждой поломки изменение откатывалось (`git checkout -- blog/repositories/users/in_memory.py`), финальный прогон `pytest -q` — все тесты зелёные, покрытие `pytest --cov=blog.repositories.users.in_memory` — 100%.

---

## Задача 2. Красный прогон до реализации `default`

До добавления поддержки `default` из метода `get` была убрана конструкция:

```python
if default is not None:
    return default
```

Сигнатура при этом осталась прежней (`default: str | None = None`), поэтому новые тесты,
обращающиеся к `default`, падали не с `TypeError`, а с бизнес-исключением
`ArgumentException`: без этой ветки метод при отсутствующем аргументе сразу бросал
исключение, игнорируя переданный `default`.

```
(venv) wnd@wndArch ~/U/4/i/l/itr-wt-02-2026-feature-lesson-5> pytest tests/commands/test_arguments.py -v
tests/commands/test_arguments.py::test_it_returns_default_when_argument_is_absent FAILED
tests/commands/test_arguments.py::test_it_keeps_zero_and_skips_empty_value_from_argv FAILED

____________________________________________________________ test_it_returns_default_when_argument_is_absent ______________________________________________________________

    def test_it_returns_default_when_argument_is_absent() -> None:
        arguments = Arguments({})

>       assert arguments.get("some_key", default="x") == "x"

    def get(self, name: str, default: str | None = None) -> str | None:
        if name not in self._arguments:
>           raise ArgumentException(f"No such argument: {name}")
E           blog.exceptions.ArgumentException: No such argument: some_key

____________________________________________________________ test_it_keeps_zero_and_skips_empty_value_from_argv ____________________________________________________________

    def test_it_keeps_zero_and_skips_empty_value_from_argv() -> None:
        arguments = Arguments.from_argv(["n=0", "e="])

        assert arguments.get("n") == "0"
>       assert arguments.get("e", default="missing") == "missing"

    def get(self, name: str, default: str | None = None) -> str | None:
        if name not in self._arguments:
>           raise ArgumentException(f"No such argument: {name}")
E           blog.exceptions.ArgumentException: No such argument: e

FAILED tests/commands/test_arguments.py::test_it_returns_default_when_argument_is_absent - blog.exceptions.ArgumentException: No such argument: some_key
FAILED tests/commands/test_arguments.py::test_it_keeps_zero_and_skips_empty_value_from_argv - blog.exceptions.ArgumentException: No such argument: e
2 failed, 11 passed in 0.06s
```

После возврата ветки `if default is not None: return default` на место все 13 тестов
в файле снова зелёные, старые тесты не пострадали.

---

## Задача 3. Покрытие `blog/commands`

```
(venv) wnd@wndArch ~/U/4/i/l/itr-wt-02-2026-feature-lesson-5> pytest --cov=blog.commands --cov-report=term-missing
tests/commands/test_arguments.py .............                                                                                                                       [ 50%]
tests/commands/test_create_user_command.py .....                                                                                                                     [ 69%]
tests/repositories/users/test_in_memory_users_repository.py ....                                                                                                     [ 84%]
tests/repositories/users/test_sqlite_users_repository.py ....                                                                                                        [100%]

Name                                   Stmts   Miss  Cover   Missing
--------------------------------------------------------------------
blog/commands/__init__.py                  0      0   100%
blog/commands/arguments.py                25      0   100%
blog/commands/create_user_command.py      20      0   100%
--------------------------------------------------------------------
TOTAL                                     45      0   100%
26 passed in 0.06s
```

Тест на дубликат пользователя: `test_it_does_not_save_anything_when_user_already_exists` —
использует тестовый двойник `ExistingUserRepository`, который трекает сохранённых
пользователей в списке `saved`. Тест проверяет, что при попытке создать существующего
пользователя `CommandException` брошен и `repository.saved == []`.

**Строка кода, которую 100% покрытие не защищает от ошибки:**

```python
if default is not None:
    return default
```
