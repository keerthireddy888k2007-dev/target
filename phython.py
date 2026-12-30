def cube(n):
    return n ** 3

num = int(input("Enter a number: "))
print("Cube:", cube(num))

def check(n):
    if n % 3 == 0 and n % 5 == 0:
        print("Divisible by both 3 and 5")
    else:
        print("Not divisible by both")

num = int(input("Enter number: "))
check(num)

def perimeter(length, breadth):
    return 2 * (length + breadth)

l = float(input("Enter length: "))
b = float(input("Enter breadth: "))

print("Perimeter:", perimeter(l, b))

def smallest(a, b):
    if a < b:
        return a
    else:
        return b

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

print("Smallest:", smallest(x, y))

def convert(km):
    return km * 1000

distance = float(input("Enter kilometres: "))

print("Metres:", convert(distance))

def percentage(marks):
    return sum(marks) / 500 * 100

marks = []

for i in range(5):
    m = float(input("Enter subject marks: "))
    marks.append(m)

print("Percentage:", percentage(marks))


def eligibility(age):
    if age >= 18:
        print("Eligible based on age")
    else:
        print("Not eligible based on age")

age = int(input("Enter age: "))
eligibility(age)

def total_price(price, gst):
    return price + (price * gst / 100)

p = float(input("Enter price: "))
g = float(input("Enter GST percentage: "))

print("Final price:", total_price(p, g))

