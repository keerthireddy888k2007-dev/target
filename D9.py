def greet():
    print("Hello, Welcome to Python!")

greet()

def addition():
    a = 10
    b = 20
    print(a + b)

addition()

def greet(name):
    print("Hello", name)

greet("Keerthi")def add(a, b):
    print(a + b)

add(10, 20)


def add(a, b):
    return a + b

result = add(10, 20)

print(result)

def greet(name="Student"):
    print("Hello", name)

greet()
greet("Anu")


def check_number(num):
    if num % 2 == 0:
        print("Even Number")
    else:
        print("Odd Number")

check_number(10)
check_number(7)

def greet():
    print("Hello")

def greet():
    print("Hello Python")

greet()
greet()

def add(a, b):
    print(a + b)

add(10, 20)

def square(num):
    return num * num

result = square(5)

print(result)


def greet(name="Student"):
    print("Hello", name)

greet()

def greet(name):
    print("Hello", name)

greet("Anu")

def greet(name):  # name is a parameter
    print("Hello", name)

greet("Anu")     # "Anu" is an argument

def add(a, b):
    print(a + b)

result = add(5, 3)

print(result)

def multiply(a, b, c):
    return a * b * c

print(multiply(2, 3, 4))

def check(num):
    if num > 0:
        return "Positive"
    else:
        return "Negative"

print(check(-5))

def greet(name):
    return "Hello " + name

a = greet("Anu")
b = greet("Ravi")

print(a)
print(b)

def greet(name):  # Parameter
    print(name)

greet("Anu")      # Argument
