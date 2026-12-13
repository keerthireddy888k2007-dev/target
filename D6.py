num = abs(int(input("enter your number: ")))
total = 0
while num > 0:
    digit = num % 10
    total += digit
    num //= 10
print("sum of digits =", total)

while True:
    num = int(input("Enter a number (0 to stop): "))

    if num == 0:
        print("Program stopped")
        break

    print("You entered:", num)

num = int(input("Enter a number: "))

original = num
reverse = 0

if num < 0:
    print("Not a palindrome")
else:
    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num //= 10

    if original == reverse:
        print("Palindrome")
    else:
        print("Not a palindrome")

for i in range(1, 6):
    for j in range(i):
        print("*", end="")
    print()

for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end="")
    print()

for i in range(1, 11):
    if i == 5:
        continue

    print(i)

for i in range(1, 11):
    if i == 7:
        break

    print(i)

for i in range(1, 6):
    print(i, "x", i, "=", i * i)