import math

celsius = float(input("Enter temperature in Celsius: "))

fahrenheit = (celsius * 9/5) + 32

print("Fahrenheit:", round(fahrenheit, 2))

import random

characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

password = ""

for i in range(8):
    password += random.choice(characters)

print("Generated password:", password)

import random

dice1 = random.randint(1, 6)
dice2 = random.randint(1, 6)

total = dice1 + dice2

print("Dice 1:", dice1)
print("Dice 2:", dice2)
print("Total:", total)

import random

numbers = random.sample(range(1, 50), 6)

print("Lottery numbers:", numbers)


import math

x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))

x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))

distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)

print("Distance:", distance)

import math

n = int(input("How many numbers? "))

for i in range(n):
    num = int(input("Enter a number: "))

    if num < 0:
        print("Factorial is not defined for negative numbers")
    else:
        print("Factorial:", math.factorial(num))

import random

students = ["Anu", "Ravi", "Priya", "Kiran",
            "Rahul", "Sneha", "Arun", "Meena"]

random.shuffle(students)

team1 = students[:4]
team2 = students[4:]

print("Team 1:", team1)
print("Team 2:", team2)

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

import operations

a = 20
b = 10

print("Addition:", operations.add(a, b))
print("Subtraction:", operations.subtract(a, b))
print("Multiplication:", operations.multiply(a, b))
print("Division:", operations.divide(a, b))

import math

def circle(radius):
    return math.pi * radius * radius

def rectangle(length, breadth):
    return length * breadth

def triangle(base, height):
    return 0.5 * base * height

import geometry

print("Circle area:", geometry.circle(5))

print("Rectangle area:", geometry.rectangle(10, 5))

print("Triangle area:", geometry.triangle(8, 4))

