a = 10
b = 0

print(a / b)

try:
    a = 10
    b = 0
    print(a / b)

except ZeroDivisionError:
    print("Cannot divide by zero")

try:
    num = 10
    print(num / 2)

except ZeroDivisionError:
    print("Cannot divide by zero")

else:
    print("Division successful")

try:
    print("Hello Python")

except:
    print("Error occurred")

finally:
    print("Program completed")

try:
    num = int(input("Enter a number: "))
    print(100 / num)

except ValueError:
    print("Please enter a valid number")

except ZeroDivisionError:
    print("Cannot divide by zero ")

age = 15

if age < 18:
    raise ValueError("Age must be 18 or above")

