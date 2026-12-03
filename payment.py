"""Модуль со способами оплаты интернет-магазина."""

from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    """Абстрактный базовый класс для способов оплаты."""

    def __init__(self, name):
        """Сохраняет название способа оплаты."""
        self.name = name

    @abstractmethod
    def pay(self, amount):
        """Выполняет оплату указанной суммы."""
        raise NotImplementedError

    def describe(self):
        """Печатает название способа оплаты."""
        print(f"Способ оплаты: {self.name}")


class CardPayment(PaymentMethod):
    """Оплата банковской картой."""

    def __init__(self, card_number):
        """Инициализирует оплату картой, сохраняя номер карты."""
        super().__init__("Банковская карта")
        self.card_number = card_number

    def pay(self, amount):
        """Списывает сумму с карты и возвращает сообщение о результате."""
        masked_number = self.card_number[-4:]
        return f"Charged {amount} RUB from card ending in {masked_number}"


class CashPayment(PaymentMethod):
    """Оплата наличными."""

    def __init__(self, cashier_name):
        """Инициализирует оплату наличными, сохраняя имя кассира."""
        super().__init__("Наличные")
        self.cashier_name = cashier_name

    def pay(self, amount):
        """Принимает оплату наличными и возвращает сообщение о результате."""
        return f"Received {amount} RUB in cash by cashier {self.cashier_name}"


if __name__ == "__main__":
    try:
        PaymentMethod("Абстрактный способ")
    except TypeError as error:
        print(f"Нельзя создать объект абстрактного класса: {error}")

    card_payment = CardPayment("1234567812345678")
    cash_payment = CashPayment("Иван")

    card_payment.describe()
    print(card_payment.pay(100))

    cash_payment.describe()
    print(cash_payment.pay(100))

    class BrokenPayment(PaymentMethod):
        """Наследник без переопределения pay — для демонстрации TypeError."""

    try:
        BrokenPayment("Сломанный способ")
    except TypeError as error:
        print(f"Нельзя создать наследника без pay: {error}")
