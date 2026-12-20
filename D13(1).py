with open("products.txt", "w") as file:
    n = int(input("Enter number of products: "))

    for i in range(n):
        name = input("Enter product name: ")
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price: "))

        file.write(f"{name},{quantity},{price}\n")

with open("products.txt", "r") as file:
    print("\nProduct Inventory:")

    for line in file:
        print(line.strip())

with open("employee.txt", "w") as file:
    n = int(input("Enter number of employees: "))

    for i in range(n):
        name = input("Enter employee name: ")
        salary = float(input("Enter salary: "))

        file.write(f"{name},{salary}\n")

with open("employee.txt", "r") as file:
    print("\nEmployee Records:")

    for line in file:
        print(line.strip())

with open("sample.txt", "r") as file:
    content = file.read()

ch = input("Enter character to count: ")

count = content.count(ch)

print("Character count:", count)

with open("input.txt", "r") as file:
    lines = file.readlines()

with open("output.txt", "w") as file:
    for line in lines:
        if line.strip():
            file.write(line)

print("Empty lines removed.")

with open("sample.txt", "r") as file:
    content = file.read()

words = content.split()

if words:
    shortest = min(words, key=len)
    print("Shortest word:", shortest)
else:
    print("File is empty.")


with open("sample.txt", "r") as file:
    content = file.read()

upper = 0
lower = 0

for ch in content:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1

print("Uppercase letters:", upper)
print("Lowercase letters:", lower)

with open("sample.txt", "r") as file:
    for number, line in enumerate(file, start=1):
        print(number, line.strip())

with open("file1.txt", "r") as f1:
    data1 = f1.read()

with open("file2.txt", "r") as f2:
    data2 = f2.read()

with open("merged.txt", "w") as f3:
    f3.write(data1 + "\n" + data2)

print("Files merged successfully.")

with open("sample.txt", "r") as file:
    words = file.read().lower().split()

duplicates = []

for word in words:
    if words.count(word) > 1 and word not in duplicates:
        duplicates.append(word)

print("Duplicate words:", duplicates)

with open("sample.txt", "r") as file:
    words = file.read().lower().split()

frequency = {}

for word in words:
    frequency[word] = frequency.get(word, 0) + 1

for word, count in frequency.items():
    print(word, ":", count)
    