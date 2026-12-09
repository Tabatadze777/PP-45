###########################################################
# Inheritance
###########################################################


class Animal:

    leg_count = 4

    def __init__(self, name):
        self.name = name

    def move(self):
        print(f'{self.name} is moving')
        # print('move from Animal class')

class Dog(Animal):

    def __init__(self, name, age, breed):
        super().__init__(name)
        self.age = age
        self.breed = breed

    def bark(self):
        print(f'{self.name} is barking')


class Cat(Animal):

    def __init__(self, name, color):
        super().__init__(name)
        self.color = color

    def meow(self):
        print(f'{self.name} is meowing')

    # def __move(self):
    #     print('move from Cat class')


animal = Animal('Animal')
# animal.move()

# dog = Dog('Buddy', 3, 'Labrador')
# dog.move()
# print(dog.breed)
# dog.bark()


cat = Cat('Loki', 'Black')
print(cat.color)
# cat.move()
# cat._Cat__move()
# cat._Animal__move()