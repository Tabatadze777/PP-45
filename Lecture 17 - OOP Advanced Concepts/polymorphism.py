###########################################################
# Polymorphism
###########################################################
import math

class Shape:

    def area(self):
        raise NotImplementedError(f'{type(self).__name__} class must implement area()')

    def describe(self):
        print(f'{type(self).__name__} area = {self.area():.2f}')

# shape = Shape()
# shape.area()

class Rectangle(Shape):

    def __init__(self, width, length):
        self.width = width
        self.length = length

    def area(self):
        return self.width * self.length


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * (self.radius ** 2)


rect = Rectangle(100, 200)
# rect.area()
rect.describe()


circle = Circle(100)
circle.describe()