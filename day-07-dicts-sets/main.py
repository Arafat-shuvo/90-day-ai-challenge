"""Day 07: Dictionaries and sets."""

student = {"name": "Arafat", "day": 7}
print(student["name"], student.get("city", "unknown"))

student["topic"] = "dicts"
for key, value in student.items():
    print(f"{key}: {value}")

removed = student.pop("topic")
print(removed, "day" in student, len(student))

# Dictionary comprehension
squares = {n: n * n for n in range(1, 5)}
print(squares)

# Count letters
counts = {}
for ch in "banana":
    counts[ch] = counts.get(ch, 0) + 1
print(counts)

# Sets
a = {1, 2, 3, 3}
b = {3, 4}
print(a)
print(a | b, a & b, a - b, a ^ b)
print(type({}), type(set()))
