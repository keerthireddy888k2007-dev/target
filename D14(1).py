class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")

d1 = Dog()

d1.eat()
d1.bark()

class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

a1 = Animal()
d1 = Dog()

a1.sound()
d1.sound()

class Student:
    def __init__(self):
        self.__marks = 90

    def display(self):
        print("Marks:", self.__marks)

s1 = Student()
s1.display()

class Car:
    def start(self):
        print("Car starts with a key")

class Bike:
    def start(self):
        print("Bike starts with a button")

c1 = Car()
b1 = Bike()

c1.start()
b1.start()

class Student:
    college = "ABC Engineering College"

    def __init__(self, name):
        self.name = name

s1 = Student("Anu")
s2 = Student("Ravi")

print(s1.name)
print(s2.name)

print(s1.college)
print(s2.college)

