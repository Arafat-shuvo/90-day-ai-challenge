"""Day 08: Comprehensions."""

numbers = range(1, 11)

# List comprehension
print([n * n for n in numbers])
print([n for n in numbers if n % 2 == 0])
print(["even" if n % 2 == 0 else "odd" for n in range(1, 5)])

# Dictionary and set comprehension
words = ["ai", "numpy", "pandas", "ai"]
print({w: len(w) for w in words})
print(sorted({len(w) for w in words}))

# Nested comprehension
matrix = [[1, 2, 3], [4, 5, 6]]
print([x for row in matrix for x in row])
print([[row[i] for row in matrix] for i in range(3)])

# Generator expression
total = sum(n * n for n in numbers)
print(total)
gen = (n for n in range(3))
print(next(gen), list(gen), list(gen))
