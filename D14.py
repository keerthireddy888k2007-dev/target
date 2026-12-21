class Student:
    name = "Anu"
    age = 18
    branch = "CSE"

s1 = Student()

print("Name:", s1.name)
print("Age:", s1.age)
print("Branch:", s1.branch)

class Student:
    name = "Rahul"
    roll_no = 101
    marks = 85

s1 = Student()

print("Student Details")
print("Name:", s1.name)
print("Roll Number:", s1.roll_no)
print("Marks:", s1.marks)

class Student:
    def display(self):
        print("Name: Rahul")
        print("Age: 18")
        print("Branch: CSE")

s1 = Student()
s1.display()

class Employee:
    name = "Arun"
    salary = 25000
    department = "IT"

e1 = Employee()

print("Name:", e1.name)
print("Salary:", e1.salary)
print("Department:", e1.department)

class Rectangle:
    length = 10
    breadth = 5

    def area(self):
        print("Area:", self.length * self.breadth)

r1 = Rectangle()
r1.area()


class Calculator:
    def add(self, a, b):
        print("Addition:", a + b)

    def subtract(self, a, b):
        print("Subtraction:", a - b)

    def multiply(self, a, b):
        print("Multiplication:", a * b)

c1 = Calculator()

c1.add(20, 10)
c1.subtract(20, 10)
c1.multiply(20, 10)

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

s1 = Student("Anu", 90)
s2 = Student("Ravi", 85)

s1.display()
s2.display()

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

e1 = Employee("Rahul", 30000)

print("Employee:", e1.name)
print("Annual Salary:", e1.annual_salary())

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid amount")

    def display(self):
        print("Balance:", self.balance)

a1 = BankAccount(5000)

a1.deposit(2000)
a1.display()

class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Price:", self.price)

b1 = Book("Python Basics", "John", 450)
b1.display()

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def calculate_bill(self):
        return self.price * self.quantity

p1 = Product("Laptop", 50000, 2)

print("Product:", p1.name)
print("Total Bill:", p1.calculate_bill())

