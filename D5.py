#to print from 1 to 100
for i in range(1,101):
    print(i)
for i in range(10,0,-1):
    print(i)
for i in range(1,21):
    if(i%2==0):
        print(i)
#multiplication table
num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)
#sum of numbers from 1 to 100
total = 0

for i in range(1, 101):
    total += i

print("Sum =", total)

#sum of all even numbers
total = 0

for i in range(2, 51, 2):
    total += i

print("Sum of even numbers =", total)
#calculating fractorial of a number
num = int(input("Enter a number: "))
fact = 1

if num < 0:
    print("Factorial is not defined for negative numbers")
else:
    for i in range(1, num + 1):
        fact *= i

    print("Factorial =", fact)
#count the digits in a number
num = int(input("Enter a number: "))
num = abs(num)
count = 0

if num == 0:
    count = 1
else:
    while num > 0:
        count += 1
        num //= 10

print("Number of digits =", count)