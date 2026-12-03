"""Дополнительные упражнения к уроку 1. Основы ООП."""

class BankAccount:
    """Банковский счёт с проверкой баланса."""

    def __init__(self, owner, balance=0):
        self._owner = owner
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = value

    def deposit(self, amount):
        """Пополнить счёт."""
        self.balance = self._balance + amount

    def withdraw(self, amount):
        """Снять деньги со счёта."""
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self.balance = self._balance - amount

class MathOperation:
    """Вспомогательный класс с математическими константами."""

    PI = 3.14


class Shape(MathOperation):
    """Базовая геометрическая фигура."""

    def area(self):
        raise NotImplementedError("Subclasses must implement area()")


class Circle(Shape):
    """Круг с заданным радиусом."""

    def __init__(self, radius):
        self._radius = radius

    def area(self):
        return Shape.PI * self._radius ** 2


class Rectangle(Shape):
    """Прямоугольник с шириной и высотой."""

    def __init__(self, width, height):
        self._width = width
        self._height = height

    def area(self):
        return self._width * self._height

class Book:
    """Книга с названием и автором."""

    def __init__(self, title, author):
        self._title = title
        self._author = author

    @property
    def title(self):
        return self._title

    @property
    def author(self):
        return self._author

    def __str__(self):
        return f"{self._title} ({self._author})"


class Library:
    """Библиотека хранит коллекцию книг."""

    def __init__(self):
        self._books = []

    def add_book(self, book):
        """Добавить книгу в библиотеку."""
        if not isinstance(book, Book):
            raise TypeError("book must be a Book instance")
        self._books.append(book)

    def find_by_author(self, author):
        """Найти книги по автору."""
        return [book for book in self._books if book.author == author]

    def count(self):
        """Количество книг в библиотеке."""
        return len(self._books)


if __name__ == "__main__":
    acc = BankAccount("Иван", 100)
    print(f"Баланс счёта Ивана: {acc.balance}")

    try:
        acc.balance = -5
    except ValueError as error:
        print(f"Ошибка: {error}")
    print(f"Баланс остался прежним: {acc.balance}")

    try:
        acc.withdraw(500)
    except ValueError as error:
        print(f"Ошибка снятия: {error}")

    acc.deposit(50)
    print(f"Баланс после пополнения: {acc.balance}")

    try:
        BankAccount("Иван", -1)
    except ValueError as error:
        print(f"Ошибка создания счёта с отрицательным балансом: {error}")

    print(f"Площадь круга: {Circle(2).area()}")
    print(f"Площадь прямоугольника: {Rectangle(3, 4).area()}")

    try:
        Shape().area()
    except NotImplementedError as error:
        print(f"Ошибка базового класса: {error}")

    for shape in (Circle(1), Rectangle(2, 5)):
        print(f"Площадь фигуры: {shape.area()}")

    print(f"Circle это Shape? {isinstance(Circle(1), Shape)}")
    print(f"Rectangle это Shape? {isinstance(Rectangle(2, 5), Shape)}")

    book1 = Book("Мастер и Маргарита", "Булгаков")
    book2 = Book("Собачье сердце", "Булгаков")

    l1 = Library()
    l2 = Library()
    l1.add_book(book1)
    l1.add_book(book2)
    print(f"Книг в l1: {l1.count()}, книг в l2: {l2.count()}")

    print(f"Книги Булгакова в l1: {[str(book) for book in l1.find_by_author('Булгаков')]}")
    print(f"Книги неизвестного автора в l2: {l2.find_by_author('Неизвестный')}")

    try:
        l1.add_book("не книга")
    except TypeError as error:
        print(f"Ошибка типа: {error}")
