"""Модуль с классами товаров интернет-магазина."""

from abc import ABC, abstractmethod

class Product(ABC):
    """Абстрактный базовый класс товара интернет-магазина."""

    def __init__(self, title, price):
        """Создаёт товар с названием, ценой и пустым списком отзывов."""
        self.title = title
        self.price = price
        self._reviews = []

    @property
    def price(self):
        """Возвращает цену товара."""
        return self._price

    @price.setter
    def price(self, value):
        """Устанавливает цену товара, проверяя, что она больше нуля."""
        if value <= 0:
            raise ValueError("Price must be greater than zero")
        self._price = value

    @abstractmethod
    def shipping_cost(self):
        """Возвращает стоимость доставки товара (своя у каждого наследника)."""
        raise NotImplementedError

    def add_review(self, review):
        """Добавляет отзыв к товару."""
        self._reviews.append(review)

    def __str__(self):
        """Возвращает название и цену товара."""
        return f"{self.title} ({self.price} RUB)"

class DigitalProduct(Product):
    """Цифровой товар, не требующий физической доставки."""

    def shipping_cost(self):
        """Доставка цифрового товара бесплатна."""
        return 0

class HeavyProduct(Product):
    """Тяжёлый товар, стоимость доставки которого зависит от веса."""

    def __init__(self, title, price, weight_kg):
        """Создаёт тяжёлый товар с указанием веса в килограммах."""
        super().__init__(title, price)
        self.weight_kg = weight_kg

    def shipping_cost(self):
        """Стоимость доставки пропорциональна весу товара."""
        return self.weight_kg * 50
