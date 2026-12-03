"""Модуль с классом Money для работы с денежными суммами."""


class Money:
    """Денежная сумма с указанием валюты."""

    def __init__(self, amount, currency="RUB"):
        """Создаёт денежную сумму в заданной валюте (по умолчанию RUB)."""
        self.amount = amount
        self.currency = currency

    def __str__(self):
        """Возвращает сумму и валюту в виде '5 RUB'."""
        return f"{self.amount} {self.currency}"

    def __repr__(self):
        """Возвращает техническое представление объекта."""
        return f"Money(amount={self.amount!r}, currency={self.currency!r})"

    def __eq__(self, other):
        """Сравнивает сумму и валюту; для других типов — NotImplemented."""
        if not isinstance(other, Money):
            return NotImplemented
        return self.amount == other.amount and self.currency == other.currency

    def __add__(self, other):
        """Складывает две суммы в одной валюте, возвращая новый объект."""
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError("Cannot add money with different currencies")
        return Money(self.amount + other.amount, self.currency)


if __name__ == "__main__":
    print(str(Money(5)))
    print(repr(Money(5)))

    print(Money(5) == Money(5))
    print(Money(5) == Money(7))
    print(Money(5, "USD") == Money(5))
    print(Money(5) == 5)

    first_sum = Money(5)
    second_sum = Money(7)
    total_sum = first_sum + second_sum
    print(total_sum, first_sum, second_sum)

    try:
        Money(5) + Money(5, "USD")
    except ValueError as error:
        print(f"Ошибка сложения разных валют: {error}")
