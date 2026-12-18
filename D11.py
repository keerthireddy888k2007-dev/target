import math

num = float(input("Enter a number: "))

result = math.sqrt(num)

print("Square root:", result)

import math

result = math.pow(2, 5)

print("Power:", result)

import random

num = random.randint(1, 100)

print("Random number:", num)


import random

names = ["Anu", "Ravi", "Priya", "Kiran", "Rahul"]

selected = random.choice(names)

print("Selected student:", selected)

import random

num = random.randint(1, 50)

print("Generated number:", num)

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")

import math

radius = float(input("Enter radius: "))

area = math.pi * radius ** 2

print("Area of circle:", area)

from math import sqrt, factorial

num = 25
print("Square root:", sqrt(num))

number = 5
print("Factorial:", factorial(number))

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

import calculator

print("Addition:", calculator.add(10, 5))

print("Subtraction:", calculator.subtract(10, 5))

print("Multiplication:", calculator.multiply(10, 5))

