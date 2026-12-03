"""Единая точка запуска: демонстрация классов пакета shop."""

from shop.product import Product, DigitalProduct, HeavyProduct
from shop.cart import Cart
from shop.user import User, Admin
from shop.review import Review as ProductReview
from shop.feedback import FeedbackForm

if __name__ == "__main__":
    ebook = DigitalProduct("Электронная книга", 300)
    fridge = HeavyProduct("Холодильник", 45000, weight_kg=60)

    for product in (ebook, fridge):
        print(f"{product.title}: доставка {product.shipping_cost()} RUB")

    cart = Cart()
    cart.add(ebook)
    cart.add(fridge)
    print(cart)
    print(f"Итого: {cart.total()} RUB, товаров в корзине: {len(cart)}")

    user = User("Иван", "ivan@example.com")
    admin = Admin("Админ", "admin@example.com")

    review = ProductReview(user, ebook, 5, "Очень удобно читать")
    ebook.add_review(review)
    print(review, "положительный:", review.is_positive())

    admin.remove_review(ebook, review)
    print(f"Отзывов у товара после удаления: {len(ebook._reviews)}")

    feedback_form = FeedbackForm()
    feedback_form.send(user, "Спасибо за быструю доставку!")

    try:
        Product("Абстрактный товар", 10)
    except TypeError as error:
        print(f"Нельзя создать объект абстрактного товара: {error}")
