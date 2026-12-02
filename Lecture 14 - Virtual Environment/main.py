# import calculator as calc_module
# from calculator import calculator as calc
# from calculator import *

# def calculator(num1, num2):
#     return num1 * num2
#
# num1 = int(input("Enter a number: "))
# num2 = int(input("Enter a number: "))

# print(calculator.calculator(num1, num2))
# print(calculator(num1, num2))
# print(calc(num1, num2))


import requests


response = requests.get('https://books.toscrape.com/')
print(response.text)