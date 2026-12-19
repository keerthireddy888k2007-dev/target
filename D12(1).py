with open("journal.txt", "a") as file:
    activity = input("Enter today's activity: ")
    file.write(activity + "\n")

print("Journal entry saved")

with open("students.txt", "w") as file:
    file.write("Anu\nRavi\nPriya\nKiran\n")

search = input("Enter student name: ")

with open("students.txt", "r") as file:
    names = file.read().splitlines()

if search in names:
    print("Student found")
else:
    print("Student not found")

with open("input.txt", "r") as file:
    content = file.read()

content = content.replace("Python", "Programming")

with open("output.txt", "w") as file:
    file.write(content)

print("Text replaced successfully")

with open("input.txt", "r") as file:
    content = file.read()

content = content.upper()

with open("uppercase.txt", "w") as file:
    file.write(content)

print("Content converted to uppercase")

with open("input.txt", "r") as file:
    content = file.read()

words = content.split()

if words:
    longest = max(words, key=len)
    print("Longest word:", longest)
    print("Length:", len(longest))
else:
    print("File is empty")

with open("input.txt", "r") as file:
    content = file.read()

count = 0

for ch in content.lower():
    if ch in "aeiou":
        count += 1

print("Total vowels:", count)

with open("numbers.txt", "r") as file:
    numbers = list(map(int, file.read().split()))

with open("even.txt", "w") as even:
    with open("odd.txt", "w") as odd:

        for num in numbers:
            if num % 2 == 0:
                even.write(str(num) + "\n")
            else:
                odd.write(str(num) + "\n")

print("Even and odd numbers separated")

with open("marks.txt", "w") as file:
    for i in range(3):
        name = input("Enter student name: ")
        marks = input("Enter marks: ")

        file.write(name + " - " + marks + "\n")

print("\nStudent Marks Report")

with open("marks.txt", "r") as file:
    print(file.read())

with open("input.txt", "r") as file:
    content = file.read()

reversed_content = content[::-1]

with open("reverse.txt", "w") as file:
    file.write(reversed_content)

print("Content reversed successfully")

with open("input.txt", "r") as file:
    content = file.read()

characters = len(content)
words = len(content.split())
lines = len(content.splitlines())
spaces = content.count(" ")

print("Characters:", characters)
print("Words:", words)
print("Lines:", lines)
print("Spaces:", spaces)