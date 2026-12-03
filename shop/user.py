"""Модуль с классами пользователей интернет-магазина."""

class User:
    """Пользователь интернет-магазина."""

    def __init__(self, name, email):
        """Создаёт пользователя с именем и email."""
        self.name = name
        self.email = email

    @property
    def email(self):
        """Возвращает email пользователя."""
        return self._email

    @email.setter
    def email(self, value):
        """Устанавливает email, проверяя наличие символа '@'."""
        if "@" not in value:
            raise ValueError("Email must contain '@'")
        self._email = value

    def __str__(self):
        """Возвращает имя пользователя."""
        return self.name

class Admin(User):
    """Администратор интернет-магазина. В отличие от User может удалять отзывы."""

    def remove_review(self, product, review):
        """Удаляет указанный отзыв у товара."""
        product._reviews.remove(review)
