file = open("student.txt", "w")

file.write("Hello Python")

file.close()

file = open("student.txt", "r")

content = file.read()

print(content)

file.close()

file = open("student.txt", "a")

file.write("\nWelcome to Python")

file.close()

with open("student.txt", "r") as file:
    content = file.read()
    print(content)

with open("student.txt", "r") as file:
    for line in file:
        print(line)

with open("student.txt", "r") as file:
    for line in file:
        print(line)

with open("data.txt", "w") as file:
    file.write("Hello")

with open("data.txt", "a") as file:
    file.write(" Python")

with open("data.txt", "r") as file:
    print(file.read())

