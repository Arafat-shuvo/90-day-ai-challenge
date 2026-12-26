# Day 02: Data Types

A data type tells Python what kind of value it has and what can be done with it. The code is in [`main.py`](main.py).

```bash
python3 main.py
```

## Overview

| Type | Meaning | Example |
|---|---|---|
| `int` | whole number | `25`, `-3`, `0` |
| `float` | decimal number | `5.8`, `-0.5` |
| `str` | text | `"Python"` |
| `bool` | true or false | `True`, `False` |
| `NoneType` | no value | `None` |

Use `type(value)` to see the type. Python is **dynamically typed**: you do not declare types, and a name can later refer to a value of another type.

## 1. Integer (int)

```python
age = 25
big = 1_000_000      # underscores improve readability
```

Integers have no fixed size limit. They support `+ - * // % **`. Note that `/` always returns a float: `10 / 2` is `5.0`.

## 2. Float

```python
height = 5.8
small = 1.5e-3       # 0.0015
```

Floats are approximate: `0.1 + 0.2` gives `0.30000000000000004`. Compare them with `math.isclose()`, and use `round(x, 2)` for rounding.

## 3. String (str)

```python
language = "Python"
```

| Operation | Code | Result |
|---|---|---|
| Length | `len(language)` | `6` |
| First character | `language[0]` | `"P"` |
| Last character | `language[-1]` | `"n"` |
| Slice | `language[0:3]` | `"Pyt"` |
| Upper case | `language.upper()` | `"PYTHON"` |
| Join | `"Hi " + language` | `"Hi Python"` |
| Repeat | `"-" * 3` | `"---"` |

Other useful methods: `lower()`, `strip()`, `replace()`, `split()`.

Strings are **immutable**: `language[0] = "J"` raises a `TypeError`.

## 4. Boolean (bool)

```python
is_learning = True
print(10 > 3)                  # True
print(True and False)          # False
print(True or False)           # True
print(not True)                # False
```

`bool` is a subtype of `int`, so `True + True` is `2`.

## 5. None

`None` means there is no value yet. Check it with `if result is None:`.

## 6. Type casting

Type casting means converting a value from one type to another.

### Explicit casting (you do it)

| Code | Result | Note |
|---|---|---|
| `int("42")` | `42` | text to integer |
| `float("3.5")` | `3.5` | text to float |
| `str(2)` | `"2"` | number to text |
| `int(9.99)` | `9` | cuts the decimal part, does not round |
| `round(9.99)` | `10` | rounds |
| `int(float("7.5"))` | `7` | `int("7.5")` alone raises `ValueError` |

### Truthy and falsy

`bool()` gives `False` for `0`, `0.0`, `""`, `None` and empty containers (`[]`, `{}`, `()`). Most other values are `True`, including the string `"False"`.

### Implicit casting (Python does it)

```python
total = 5 + 2.5      # 7.5, a float
```

Python does not join text and numbers for you: `"Day " + 2` raises a `TypeError`.

## Input is always a string

```python
age = int(input("Your age: "))
```

`input()` returns `str`, so cast it before doing math.

## Practice

1. Ask for two numbers with `input()` and print their sum.
2. Convert a temperature from Celsius to Fahrenheit: `f = c * 9 / 5 + 32`.
3. Predict `bool(" ")` and `bool("0")`, then check.
4. Print the first and last letter of your name.
