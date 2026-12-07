# ==============================================================================
# OOP - Object Oriented Programming
# ==============================================================================


# ==============================================================================
# კლასი - შაბლონი, რომლის მიხედვითაც იქმნება ობიექტები
# კლასის ატრიბუტები (wheel_count, engine, steering_wheel) საერთოა ყველა ობიექტისთვის.
# __init__() ავტომატურად გამოიძახება ობიექტის შექმნისას და ანიჭებს
# მას საკუთარ ატრიბუტებს (brand, color).
# მეთოდი კლასის შიგნით აღწერილი ფუნქციაა; ერთი მეთოდიდან მეორეს
# self-ის მეშვეობით ვიძახებთ
# ==============================================================================
class Car:
    """this class created car"""

    wheel_count = 4
    engine = 3.5
    steering_wheel = 1

    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def drive(self):
        print(f'{self.brand} is driving...')

    def break_car(self):
        print('car is breaking')

    def overflow(self):
        print('car is starting')
        self.drive()
        self.break_car()


# ==============================================================================
# ობიექტის შექმნა - მეთოდებისა და ატრიბუტების გამოყენება
# car_1.engine = 5.5 მნიშვნელობას ცვლის მხოლოდ car_1-ისთვის,
# კლასის ატრიბუტი Car.engine კი უცვლელი რჩება
# ==============================================================================
car_1 = Car('Ferrari', 'RED')
car_1.overflow()
car_1.drive()
car_1.drive()
car_1.break_car()
print(car_1.engine)
car_1.engine = 5.5
print(car_1.engine)
print(car_1.engine)
print(car_1.brand)
print(car_1.color)


# ==============================================================================
# მეორე ობიექტი - ერთი კლასიდან შექმნილი ობიექტები ერთმანეთისგან დამოუკიდებელია
# ==============================================================================
car_2 = Car('Lamborghini', 'Huracan')
car_2.drive()
car_2.drive()
car_2.break_car()
print(car_2.engine)
print(car_2.brand)
print(car_2.color)


# ==============================================================================
# id(), type() და isinstance()
# id() აბრუნებს ობიექტის უნიკალურ იდენტიფიკატორს, type() - ობიექტის ტიპს (კლასს),
# isinstance() კი ამოწმებს, ეკუთვნის თუ არა ობიექტი მითითებულ კლასს
# ==============================================================================
print(id(car_1))
print(id(car_2))

hello = 'Hello World'
print(type(hello))
print(type(car_1))

print(isinstance(hello, str))
print(isinstance(car_1, Car))


# ==============================================================================
# self - მიუთითებს იმ ობიექტზე, რომელზეც მეთოდი გამოიძახეს
# ==============================================================================
car_1.drive() # self = car_1
car_2.drive() # self = car_2


# ==============================================================================
# სტრიქონიც ობიექტია
# 'Hello World' str კლასის ობიექტია, upper() კი ამ კლასის მეთოდი
# ==============================================================================
hello = "Hello World"
hello_upper = hello.upper()
print(hello_upper)


# ==============================================================================
# საკუთარი String კლასი
# str-ის მსგავსი კლასი, რომელიც ტექსტს value ატრიბუტში ინახავს.
# მეთოდები შედეგს return-ით აბრუნებს და არ ბეჭდავს
# ==============================================================================
class String:
    def __init__(self, value):
        self.value = value

    def upper_txt(self):
        return self.value.upper()

    def lower_txt(self):
        return self.value.lower()


hello = String('Hello World')
hello_upper = hello.upper_txt()
print(hello_upper)
hello_lower = hello.lower_txt()
print(hello_lower)
