def greet(name="Student"):
    print("Hello", name)

greet()
greet("Anu")

def student(name, age, branch):
    print("Name:", name)
    print("Age:", age)
    print("Branch:", branch)

student(branch="CSE", name="Rahul", age=18)

def total(*numbers):
    result = 0

    for num in numbers:
        result += num

    return result

print("Total:", total(10, 20, 30))
print("Total:", total(5, 10, 15, 20, 25))

def display(**details):
    for key, value in details.items():
        print(key, ":", value)

display(name="Anu", age=18, branch="CSE")

def calculate(a, b):
    return a + b, a - b, a * b

sum_value, difference, product = calculate(20, 10)

print("Sum:", sum_value)
print("Difference:", difference)
print("Product:", product)

