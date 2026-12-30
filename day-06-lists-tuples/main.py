"""Day 06: Lists and tuples."""

models = ["linear", "ridge", "lasso"]
print(models[0], models[-1], len(models))

models.append("logistic")
models.insert(1, "knn")
models.remove("ridge")
last = models.pop()
print(models, "| popped:", last)

numbers = [5, 2, 9, 1, 7]
print(numbers[1:4], numbers[::-1])
print(sorted(numbers), numbers)
numbers.sort(reverse=True)
print(numbers)
print([n * n for n in numbers if n > 4])

# Copy vs alias
a = [1, 2]
b = a
c = a.copy()
a.append(3)
print(b, c)

# Tuples
point = (3, 4)
x, y = point
print(x, y, type(point))
single = (5,)
print(type(single))
