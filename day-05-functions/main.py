"""Day 05: Functions."""


def greet(name, day=5):
    """Return a greeting for the given day."""
    return f"Hello {name}, welcome to Day {day}!"


def add_all(*numbers):
    """Add any number of values."""
    return sum(numbers)


def min_max(values):
    """Return the smallest and largest value."""
    return min(values), max(values)


def show_info(**details):
    for key, value in details.items():
        print(f"{key}: {value}")


def factorial(n):
    """Recursive factorial for n >= 0."""
    if n <= 1:
        return 1
    return n * factorial(n - 1)


print(greet("Arafat"))
print(greet(day=6, name="friend"))
print(add_all(1, 2, 3, 4))
low, high = min_max([7, 2, 9, 4])
print(low, high)
show_info(topic="functions", day=5)
print(factorial(5))

square = lambda x: x * x
print(square(6))
print(sorted(["pandas", "ai", "numpy"], key=len))
