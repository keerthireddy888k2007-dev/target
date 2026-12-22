def square(n):
    return n * n

num = int(input("Enter number: "))

print("Square:", square(num))

def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result *= i

    return result

num = int(input("Enter number: "))

if num < 0:
    print("Factorial is not defined for negative integers.")
else:
    print("Factorial:", factorial(num))

def simple_interest(p, r, t):
    return (p * r * t) / 100

p = float(input("Enter principal: "))
r = float(input("Enter rate: "))
t = float(input("Enter time: "))

print("Simple Interest:", simple_interest(p, r, t))

def average(a, b, c):
    return (a + b + c) / 3

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
z = float(input("Enter third number: "))

print("Average:", average(x, y, z))

def convert(celsius):
    return (celsius * 9/5) + 32

temp = float(input("Enter temperature in Celsius: "))

print("Fahrenheit:", convert(temp))

