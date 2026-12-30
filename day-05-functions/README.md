# Day 05: Functions

A function is a named block of code you can reuse. The code is in [`main.py`](main.py).

```bash
python3 main.py
```

## Output

```text
Hello Arafat, welcome to Day 5!
Hello friend, welcome to Day 6!
10
2 9
topic: functions
day: 5
120
36
['ai', 'numpy', 'pandas']
```

## 1. Defining and calling

```python
def greet(name, day=5):
    """Return a greeting for the given day."""
    return f"Hello {name}, welcome to Day {day}!"
```

- `def` starts the definition.
- `name` and `day` are **parameters**. The values you pass in are **arguments**.
- The docstring says what the function does.
- `return` sends a value back. Without it, a function returns `None`.

## 2. Kinds of arguments

| Kind | Example |
|---|---|
| Positional | `greet("Arafat")` |
| Keyword | `greet(day=6, name="friend")` |
| Default | `day=5` is used when you pass nothing |
| `*args` | `add_all(1, 2, 3)` collects values into a tuple |
| `**kwargs` | `show_info(day=5)` collects names and values into a dictionary |

## 3. Returning several values

```python
low, high = min_max([7, 2, 9, 4])
```

Python returns a tuple, which you can unpack into separate names.

## 4. Scope

A variable created inside a function is **local** and cannot be used outside it. Prefer passing values in and returning results over `global`.

## 5. Recursion

A recursive function calls itself. It needs a **base case** (`n <= 1`), otherwise Python raises `RecursionError`.

## 6. lambda

A small one-expression function:

```python
square = lambda x: x * x
sorted(words, key=len)
```

Use `def` when you want a name; `lambda` is handy for short arguments such as `key=`.

## Common mistakes

| Mistake | Problem |
|---|---|
| `print` instead of `return` | the caller gets `None` |
| Calling `greet` without `()` | the function does not run |
| `def f(items=[])` | the same list is shared between calls; use `None` |

## Practice

1. Write `is_even(n)` that returns `True` or `False`.
2. Write a function that counts the vowels in a string.
3. Write a calculator with one function per operation.
4. Write a recursive function that adds 1 to `n`.
