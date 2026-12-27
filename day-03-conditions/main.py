"""Day 03: Conditions."""

marks = 72

if marks >= 80:
    grade = "A+"
elif marks >= 70:
    grade = "A"
elif marks >= 60:
    grade = "A-"
elif marks >= 33:
    grade = "Pass"
else:
    grade = "Fail"
print(f"Marks: {marks}, Grade: {grade}")

# Logical operators
age, has_id = 20, True
if age >= 18 and has_id:
    print("Entry allowed")

# Nested condition
number = -4
if number != 0:
    if number > 0:
        print("Positive")
    else:
        print("Negative")
else:
    print("Zero")

# One-line conditional
print("Even" if number % 2 == 0 else "Odd")

# match (Python 3.10+)
day = 3
match day:
    case 1:
        print("Syntax")
    case 2:
        print("Data types")
    case 3:
        print("Conditions")
    case _:
        print("Coming soon")
