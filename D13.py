import math

a = float(input("Enter first side: "))
b = float(input("Enter second side: "))

c = math.sqrt(a**2 + b**2)

print("Hypotenuse:", c)

import math

num = float(input("Enter a positive number: "))

if num > 0:
    print("Natural logarithm:", math.log(num))
else:
    print("Enter a number greater than zero.")


import math

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("GCD:", math.gcd(a, b))

import math

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("LCM:", math.lcm(a, b))


import random

otp = random.randint(100000, 999999)

print("Your OTP is:", otp)

import random

cards = ["Ace", "King", "Queen", "Jack", "10",
         "9", "8", "7", "6", "5", "4", "3", "2"]

suits = ["Hearts", "Diamonds", "Clubs", "Spades"]

card = random.choice(cards)
suit = random.choice(suits)

print("Selected card:", card, "of", suit)

import random

questions = [
    "What is Python?",
    "What is a variable?",
    "What is a list?",
    "What is a function?",
    "What is a loop?"
]

question = random.choice(questions)

print("Your quiz question:")
print(question)

import math

degree = float(input("Enter angle in degrees: "))

radian = math.radians(degree)

print("Sine:", math.sin(radian))
print("Cosine:", math.cos(radian))
print("Tangent:", math.tan(radian))

def total(m1, m2, m3):
    return m1 + m2 + m3

def average(total_marks):
    return total_marks / 3

def display(name):
    print("Student Name:", name)

import student

name = input("Enter student name: ")

m1 = int(input("Enter mark 1: "))
m2 = int(input("Enter mark 2: "))
m3 = int(input("Enter mark 3: "))

result = student.total(m1, m2, m3)

student.display(name)

print("Total:", result)
print("Average:", student.average(result))

def total_price(price, quantity):
    return price * quantity

def discount(amount):
    return amount * 0.10

def final_bill(amount, discount_amount):
    return amount - discount_amount

import shopping

price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

total = shopping.total_price(price, quantity)
discount_amount = shopping.discount(total)
final = shopping.final_bill(total, discount_amount)

print("Total Price:", total)
print("Discount:", discount_amount)
print("Final Bill:", final)

