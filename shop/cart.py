"""Модуль с классом корзины покупок интернет-магазина."""

from shop.product import Product as ShopProduct

class Cart:
    """Корзина покупок пользователя. Хранит товары, не наследуется от них."""

    def __init__(self):
        """Создаёт пустую корзину с собственным списком товаров."""
        self._items = []

    def add(self, product):
        """Добавляет товар в корзину."""
        if not isinstance(product, ShopProduct):
            raise TypeError("Only Product instances can be added to cart")
        self._items.append(product)

    def total(self):
        """Возвращает суммарную стоимость товаров в корзине."""
        return sum(item.price for item in self._items)

    def __len__(self):
        """Возвращает количество товаров в корзине."""
        return len(self._items)

    def __str__(self):
        """Возвращает краткое описание содержимого корзины."""
        if not self._items:
            return "Корзина пуста"
        titles = ", ".join(item.title for item in self._items)
        return f"Корзина ({len(self)} шт.): {titles}"
