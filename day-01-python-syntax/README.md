# Day 01: Python Syntax

The first day covers the basic building blocks of Python, using the code in [`main.py`](main.py).

## What you will learn

- Comments and docstrings
- `print()`
- Variables and data types
- f-strings and number formatting
- Arithmetic operators
- `if` / `else` and comparison operators
- Indentation

## How to run

```bash
python3 main.py
```

On Windows, use `python main.py`.

## Output

```text
Day 1 of the 90-Day AI Challenge
Arafat is on day 1 of 90.
Days left: 89
Progress: 1.1%
Keep going.
```

## 1. Docstrings and comments

```python
"""Day 01: Python syntax basics."""

# Printing
```

- Text in triple quotes at the top of a file is a **docstring**. It describes what the file does.
- A line starting with `#` is a **comment**. Python ignores it. It is there for people reading the code.

## 2. The print() function

```python
print("Day 1 of the 90-Day AI Challenge")
```

- `print` is a built-in **function** that shows output on the screen.
- The parentheses `()` call the function.
- The text inside quotes is a **string**. Single and double quotes both work.

You can print several values at once:

```python
print("Day", 1)            # Day 1
print("a", "b", sep="-")   # a-b
```

## 3. Variables

```python
name = "Arafat"
total_days = 90
current_day = 1
```

- A **variable** is a name that refers to a value.
- `=` means assignment, not mathematical equality.
- You do not declare the type. Python works it out from the value.

| Variable | Value | Type |
|---|---|---|
| `name` | `"Arafat"` | `str` (text) |
| `total_days` | `90` | `int` (whole number) |
| `current_day` | `1` | `int` |
| `progress` | `1.111...` | `float` (decimal) |

Check a type with `type(name)`.

**Naming rules**

- Use letters, digits and underscores, and do not start with a digit.
- Names are case-sensitive: `day` and `Day` are different.
- Do not use keywords such as `if`, `for` or `class`.
- The Python convention is `snake_case`, as in `total_days`.

## 4. f-strings

```python
print(f"{name} is on day {current_day} of {total_days}.")
```

- The `f` before the quote makes it a formatted string.
- Anything inside `{}` is evaluated and placed into the text.
- Expressions work too: `f"{total_days - 1}"` gives `89`.

## 5. Arithmetic

```python
days_left = total_days - current_day
progress = current_day / total_days * 100
```

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | add | `7 + 2` | `9` |
| `-` | subtract | `7 - 2` | `5` |
| `*` | multiply | `7 * 2` | `14` |
| `/` | divide | `7 / 2` | `3.5` |
| `//` | floor division | `7 // 2` | `3` |
| `%` | remainder | `7 % 2` | `1` |
| `**` | power | `7 ** 2` | `49` |

`/` and `*` have equal priority and run left to right. Use parentheses to change the order.

## 6. Number formatting

```python
print(f"Progress: {progress:.1f}%")
```

- `:` starts the format rule.
- `.1f` means one digit after the decimal point.
- `%` outside the braces is just a normal character.

## 7. if / else and indentation

```python
if days_left > 0:
    print("Keep going.")
else:
    print("Challenge complete.")
```

- `if` runs its block when the condition is `True`.
- `else` runs when the condition is `False`.
- A colon `:` starts a block.
- **Indentation** (4 spaces) shows which lines belong to the block. Wrong indentation causes an `IndentationError`.

| Operator | Meaning |
|---|---|
| `==` | equal to |
| `!=` | not equal to |
| `>` / `<` | greater / less than |
| `>=` / `<=` | greater / less than or equal |

## Common mistakes

| Mistake | Error |
|---|---|
| `print("Hi)` | `SyntaxError` (missing quote) |
| `if x > 0` | `SyntaxError` (missing colon) |
| `print(Name)` when the variable is `name` | `NameError` |
| `"Day " + 1` | `TypeError` (use an f-string) |

## Practice

1. Change `current_day` to 45 and predict the progress before running.
2. Set `current_day` to 90 and check which message prints.
3. Add a variable `weeks_left` using `days_left // 7`.
4. Add an `elif` branch that prints `"Halfway there!"` when `current_day` is 45.
