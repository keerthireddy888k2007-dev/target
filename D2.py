a = 10
b = 20
print(a+b)

a = 100
b = 35
print(a - b)

a = 12
b = 8
print(a * b)

a = 50
b = 4
print(a / b)

a = 45
b = 30
print(a>b)

a = 20
print(a>=20)

a = 40
print(a==40)

x = 10
x+= 15
print(x)

a = 10
b = 20
print(a<15 and b>15)

#even or odd
num = int(input("enter your number: "))
if num % 2== 0:
    print("even")
else:
    print("odd")

marks = int(input("enter your marks: "))
attendance = int (input("enter your attendance percentage: "))
if marks>=35 and attendance>=75:
    print("eligible to pass")
else:
    print("not eligible")

num = int(input("enter your number: "))
if num>0 and num%2 ==0 :
    print("positve and even number")
else:
    print("condition not satisfied")

username = int(input("enter your username: "))
password = int(input("enter your password: "))
if username == "admin" and password == 123:
    print("login succesfull")
else:
    print("login failed")