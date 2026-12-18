with open("student.txt", "w") as file:
    file.write("My name is Anu")

print("File created successfully")

with open("student.txt", "r") as file:
    content = file.read()

print("File content:")
print(content)

name = input("Enter name: ")
age = input("Enter age: ")
branch = input("Enter branch: ")
college = input("Enter college: ")

with open("student_details.txt", "w") as file:
    file.write("Name: " + name + "\n")
    file.write("Age: " + age + "\n")
    file.write("Branch: " + branch + "\n")
    file.write("College: " + college)

print("Student details saved")

with open("student.txt", "a") as file:
    file.write("\nMy favourite subject is Computer Science")

print("Content appended successfully")

with open("student.txt", "r") as file:
    content = file.read()

print("Total characters:", len(content))

with open("student.txt", "r") as file:
    content = file.read()

words = content.split()

print("Total words:", len(words))

with open("student.txt", "r") as file:
    lines = file.readlines()

print("Total lines:", len(lines))

with open("source.txt", "r") as file:
    content = file.read()

with open("destination.txt", "w") as file:
    file.write(content)

print("File copied successfully")

with open("student.txt", "r") as file:
    content = file.read()

word = input("Enter word to search: ")

if word.lower() in content.lower():
    print("Word found")
else:
    print("Word not found")

with open("students.txt", "w") as file:

    for i in range(5):
        name = input("Enter student name: ")
        file.write(name + "\n")

print("All student names saved successfully")