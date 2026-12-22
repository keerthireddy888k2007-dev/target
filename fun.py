def greet():
    print("Welcome to Python Programming!")

greet()

def add(a, b):
    print("Sum:", a + b)

add(10, 20)

def subtract(a, b):
    return a - b

result = subtract(50, 20)
print("Difference:", result)

def check_number(num):
    if num % 2 == 0:
        print("Even number")
    else:
        print("Odd number")

n = int(input("Enter a number: "))
check_number(n)

def largest(a, b):
    if a > b:
        return a
    else:
        return b

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

print("Largest:", largest(x, y))

