"""Day 02: Python data types and type casting."""

# Integer
age = 25
print(age, type(age))

# Float
height = 5.8
print(height, type(height))

# String
language = "Python"
print(language, type(language))
print(language.upper(), len(language), language[0], language[-1])

# Boolean
is_learning = True
print(is_learning, type(is_learning))

# None
result = None
print(result, type(result))

# Type casting
print(int("42") + 1)
print(float("3.5") * 2)
print("Day " + str(2))
print(int(9.99))
print(bool(0), bool(""), bool("False"))
print(int(float("7.5")))

# Implicit conversion
total = 5 + 2.5
print(total, type(total))
