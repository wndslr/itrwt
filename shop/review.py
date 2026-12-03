"""Модуль с классом отзыва о товаре."""

class Review:
    """Отзыв пользователя о товаре (композиция: хранит user и product)."""

    def __init__(self, user, product, rating, text):
        """Создаёт отзыв с автором, товаром, оценкой и текстом."""
        self.user = user
        self.product = product
        self.rating = rating
        self.text = text

    @property
    def rating(self):
        """Возвращает оценку отзыва."""
        return self._rating

    @rating.setter
    def rating(self, value):
        """Устанавливает оценку, проверяя диапазон от 1 до 5."""
        if not 1 <= value <= 5:
            raise ValueError("Rating must be between 1 and 5")
        self._rating = value

    def is_positive(self):
        """Возвращает True, если оценка 4 балла или выше."""
        return self.rating >= 4

    def __str__(self):
        """Возвращает краткое текстовое представление отзыва."""
        return f"{self.user}: {self.rating}/5 — {self.text}"
