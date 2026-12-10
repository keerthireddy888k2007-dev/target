marks = int(input("Enter your marks: "))
attendance = int(input("Enter your attendance: "))

if marks >= 35 and attendance >= 75:
    print("Eligible for exam")
else:
    print("Not eligible for exam")

age = int(input("Enter your age: "))

if age < 12 or age > 60:
    print("Discount available")
else:
    print("Discount not available")