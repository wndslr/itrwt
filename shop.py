"""Основы ООП интернет-магазин."""


class Product:
    """Товар в интернет-магазине."""

    def __init__(self, title, price, weight=0):
        self._title = title
        self._price = price
        self._weight = weight
        self._reviews = []

    @property
    def title(self):
        return self._title

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("Price must be greater than zero")
        self._price = value

    def add_review(self, review):
        """Добавить отзыв о товаре."""
        if not isinstance(review, Review):
            raise TypeError("review must be a Review instance")
        self._reviews.append(review)

    def average_rating(self):
        """Средняя оценка товара по отзывам."""
        if not self._reviews:
            return 0
        return sum(review.rating for review in self._reviews) / len(self._reviews)

    def shipping_cost(self):
        """Стоимость доставки обычного товара — зависит от веса."""
        return self._weight * 10

    def __str__(self):
        return f"{self._title} ({self._price} руб.)"


class DigitalProduct(Product):
    """Цифровой товар — не требует доставки, в отличие от обычного Product."""

    def __init__(self, title, price):
        super().__init__(title, price, weight=0)

    def shipping_cost(self):
        """У цифрового товара доставки нет."""
        return 0


class HeavyProduct(Product):
    """Тяжёлый товар — доставка считается по повышенному тарифу за вес."""

    def __init__(self, title, price, weight):
        super().__init__(title, price, weight)

    def shipping_cost(self):
        """Доставка тяжёлого товара дороже за килограмм, чем у обычного."""
        return self._weight * 25


class Cart:
    """Корзина покупателя с товарами."""

    def __init__(self):
        self._items = []

    def add(self, product):
        """Добавить товар в корзину."""
        if not isinstance(product, Product):
            raise TypeError("item must be a Product instance")
        self._items.append(product)

    def total(self):
        """Суммарная стоимость товаров в корзине."""
        return sum(product.price for product in self._items)

    def total_shipping(self):
        """Суммарная стоимость доставки всех товаров корзины (полиморфизм)."""
        return sum(product.shipping_cost() for product in self._items)

    def items_count(self):
        """Количество товаров в корзине."""
        return len(self._items)


class User:
    """Пользователь интернет-магазина."""

    def __init__(self, name, email):
        self._name = name
        self.email = email
        self._cart = Cart()

    @property
    def name(self):
        return self._name

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if "@" not in value:
            raise ValueError("Email must contain '@'")
        self._email = value

    @property
    def cart(self):
        return self._cart

    def delete_review(self, review):
        """Обычный пользователь не может удалять отзывы."""
        raise PermissionError("Only admin can delete reviews")


class Admin(User):
    """Администратор — в отличие от обычного пользователя, может удалять отзывы."""

    def delete_review(self, product, review):
        """Удалить отзыв о товаре (доступно только администратору)."""
        if review in product._reviews:
            product._reviews.remove(review)
            return True
        return False


class Review:
    """Отзыв пользователя о товаре."""

    def __init__(self, user, product, rating, text=""):
        self._user = user
        self._product = product
        self.rating = rating
        self._text = text

    @property
    def rating(self):
        return self._rating

    @rating.setter
    def rating(self, value):
        if not 1 <= value <= 5:
            raise ValueError("Rating must be between 1 and 5")
        self._rating = value

    def is_positive(self):
        """Считается ли отзыв положительным (оценка 4 и выше)."""
        return self._rating >= 4

    def __str__(self):
        return f"{self._user.name} -> {self._product.title}: {self._rating}"


class FeedbackForm:
    """Форма обратной связи для сообщений от пользователей."""

    def __init__(self):
        self._messages = []

    def send(self, user, text):
        """Отправить сообщение через форму обратной связи."""
        message = {"user": user.name, "text": text}
        self._messages.append(message)
        return message

    def messages_count(self):
        """Количество отправленных сообщений."""
        return len(self._messages)


if __name__ == "__main__":
    laptop = HeavyProduct("Ноутбук", 70000, weight=3)
    ebook = DigitalProduct("Электронная книга", 500)

    alice = User("Алиса", "alice@example.com")
    bob = Admin("Боб", "bob@example.com")

    alice.cart.add(laptop)
    alice.cart.add(ebook)
    print(f"Сумма корзины Алисы: {alice.cart.total()}")
    print(f"Доставка корзины Алисы: {alice.cart.total_shipping()}")

    for product in (laptop, ebook):
        print(f"{product.title}: доставка = {product.shipping_cost()}")

    review1 = Review(alice, laptop, 5, "Отличный ноутбук")
    review2 = Review(alice, ebook, 2, "Так себе книга")
    laptop.add_review(review1)
    ebook.add_review(review2)

    print(f"Отзыв позитивный? {review1.is_positive()}")
    print(f"Средний рейтинг ноутбука: {laptop.average_rating()}")

    bob.delete_review(ebook, review2)
    print(f"Отзывов о книге после удаления админом: {len(ebook._reviews)}")

    try:
        alice.delete_review(review1)
    except PermissionError as error:
        print(f"Ошибка доступа: {error}")

    form = FeedbackForm()
    form.send(alice, "Когда будет доставка?")
    print(f"Сообщений в форме обратной связи: {form.messages_count()}")

    try:
        laptop.price = -100
    except ValueError as error:
        print(f"Ошибка валидации цены: {error}")

    try:
        Review(alice, laptop, 10)
    except ValueError as error:
        print(f"Ошибка валидации рейтинга: {error}")
