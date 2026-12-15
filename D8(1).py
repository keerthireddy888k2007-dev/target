student = {
    "name": "Keerthi",
    "age": 18,
    "branch": "CSE",
    "marks": 90
}

print(student)

student = {
    "name": "Keerthi",
    "age": 18,
    "branch": "CSE"
}

print(student["name"])
print(student["age"])

student = {"name": "Anu", "age": 19}

print(student.get("name"))
print(student.get("marks"))

student = {"name": "Anu", "age": 19}

student["marks"] = 85

print(student)

student = {"name": "Anu", "marks": 75}

student["marks"] = 90

print(student)

student = {"name": "Anu", "age": 19}

print(student.keys())
print(student.values())
print(student.items())
print(len(student))

student = {
    "name": "Anu",
    "age": 19,
    "marks": 85
}

print(student["name"])

student = {"name": "Anu", "age": 19}

student["marks"] = 90

print(student["marks"])

student = {"name": "Ravi", "marks": 75}

student["marks"] = 95

print(student["marks"])

student = {"name": "Anu", "age": 19}

print(student.get("marks"))

student = {
    "name": "Anu",
    "age": 19,
    "marks": 85,
    "branch": "CSE"
}

print(len(student))

student = {"name": "Anu", "age": 19, "marks": 85}

print(list(student.keys()))

student = {"name": "Anu", "age": 19, "marks": 85}

print(list(student.values()))

student = {"name": "Anu", "age": 19, "marks": 85}

student.pop("age")

print(len(student))

student = {"name": "Anu", "age": 19}

print(list(student.items()))

student = {"name": "Anu", "marks": 75}

student.update({"marks": 90, "age": 19})

print(student["marks"])
print(student["age"])
