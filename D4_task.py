#conditional statements
#1 positive,negative,zero
number = int(input("enter the number: "))
if number > 0:
    print("the number is positive.")
elif number == 0:
    print("the number is zero.")
else:
    print("the number is negative.")

#2. even odd
number = int(input("enter the number: "))
if number % 2 == 0:
    print("the number is even.")
else:
    print("the number is odd.")

#3. voting eligiblity
age = int(input("enter your age: "))
if age>= 18:
    print("eligible to vote.")
else:
     print("not eligible to vote.")
#4. largest of two numbers
num_1 = int(input("enter the first number: "))
num_2 = int(input("enter the second number: "))
if num_1 > num_2:
    print("the first number is greater.")
else:
    print("the second number is greater.")

#5. student grading
marks = int(input("enter the student marks: "))
if marks >=90:
    print("grade A")
elif marks>=80:
    print("grade B")
elif marks >=75:
    print("grade C")
else:
    print("grade D")


