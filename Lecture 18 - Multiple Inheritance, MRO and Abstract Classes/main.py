class Date:
    def __init__(self, day, month, year):
        self.day, self.month, self.year = day, month, year

    @classmethod
    def from_string(cls, date_string):
        """შექმენით Date 'DD-MM-YYYY' სტრინგიდან."""
        day, month, year = map(int, date_string.split("-"))
        return cls(day, month, year)

    @classmethod
    def today(cls):
        """შექმენით Date დღევანდელი თარიღისთვის."""
        import datetime
        t = datetime.date.today()
        return cls(t.day, t.month, t.year)

    def get_day(self):
        return self.day

    def get_month(self):
        return self.month

    def get_year(self):
        return self.year

    def __str__(self):
        return f"{self.day:02d}/{self.month:02d}/{self.year}"


# date = Date.from_string('10-12-2026')
# print(date.get_day())
# print(date.get_month())
# print(date.get_year())


# date = Date.today()
# print(date)





class MathUtils:

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def is_even(n):
        return n % 2 == 0

    @staticmethod
    def factorial(n):
        if n == 0:
            return 1
        return n * MathUtils.factorial(n - 1)

    @staticmethod
    def clamp(value, min_val, max_val):
        return max(min_val, min(value, max_val))


# math_util = MathUtils()
# print(math_util.add(5, 10))



#################################################################
# Multiple Inheritance
#################################################################

class Flyable:
    def __init__(self, name):
        self.name = name

    def fly(self):
        return 'Flying'


class Swimmable:
    def __init__(self, color):
        self.color = color

    def swim(self):
        return 'Swimming'


class Duck(Flyable, Swimmable):
    def __init__(self, name, color):
        Flyable.__init__(self, name)
        Swimmable.__init__(self, color)

    def swim(self):
        return 'Ducking'

duck = Duck('Donald', 'White')
# print(duck.fly())
# print(duck.swim())
# print(duck.name)
# print(duck.color)
# print(Duck.__mro__)

#       object
#        /  \
#  Flyable  Swimmable
#        \  /
#        Duck



class BaseReport:
    def render(self):
        return ["შინაარსი"]

class HeaderReport(BaseReport):
    def render(self):
        return ["სათაური", *super().render()]

class FooterReport(BaseReport):
    def render(self):
        return [*super().render(), "ქვედა კოლ."]

class Report(HeaderReport, FooterReport):
    pass

# print([cls.__name__ for cls in Report.mro()])


#################################################################
# Abstract Classes
#################################################################
from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    def describe(self):
        return f'Area: {self.area()}'

class Rectangle(Shape):

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def __repr__(self):
        return f'Rectangle({self.width}, {self.height})'

    def __str__(self):
        return f'Rectangle width={self.width}, height={self.height}'

rect = Rectangle(100, 100)
# print(rect.describe())
# print(rect)
# print(rect.__repr__())
# print(repr(rect))


#################################################################
# Custom Exceptions
#################################################################

class InsufficientStockError(Exception):
    def __init__(self, requested, available):
        self.requested = requested
        self.available = available
        super().__init__(
            f"მოთხოვნილია {requested},"
            f" მარაგშია {available}")


def reserve_stock(available, requested):
    if requested <= 0:
        raise ValueError("მოთხოვნილი რაოდენობა დადებითი უნდა იყოს")

    if requested > available:
        raise InsufficientStockError(requested, available)

    return available - requested


try:
    reserve_stock(10, 25)

except ValueError as e:
    print(e)

except InsufficientStockError as e:
    print(e)


