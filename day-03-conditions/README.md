# Day 03: Conditions

Conditions let a program decide which code to run. The code is in [`main.py`](main.py) and needs Python 3.10 or newer.

```bash
python3 main.py
```

## Output

```text
Marks: 72, Grade: A
Entry allowed
Negative
Even
Conditions
```

## 1. if, elif, else

```python
if marks >= 80:
    grade = "A+"
elif marks >= 70:
    grade = "A"
else:
    grade = "Other"
```

- `if` is checked first.
- `elif` is checked only when the conditions above it were false. You can have many.
- `else` runs when nothing matched. It is optional.
- Each line ends with `:` and the block is indented by 4 spaces.

**Order matters.** Python stops at the first true condition. If `marks >= 33` came first, a mark of 95 would only get `Pass`.

## 2. Comparison operators

| Operator | Meaning | Example |
|---|---|---|
| `==` | equal | `5 == 5` |
| `!=` | not equal | `5 != 3` |
| `>` `<` | greater, less | `5 > 3` |
| `>=` `<=` | greater or equal, less or equal | `5 >= 5` |

`=` assigns a value. `==` compares values.

Comparisons can be chained: `18 <= age < 60`.

## 3. Logical operators

| Operator | True when | Example |
|---|---|---|
| `and` | both are true | `age >= 18 and has_id` |
| `or` | at least one is true | `day == "Fri" or day == "Sat"` |
| `not` | the value is false | `not has_id` |

Priority: `not`, then `and`, then `or`. Use parentheses when unsure.

## 4. Membership and identity

```python
"a" in "Python"          # False
day in ["Fri", "Sat"]    # membership
result is None           # identity check for None
```

## 5. Truthy and falsy

`0`, `""`, `None`, `[]` and `{}` count as false. So `if name:` means the name is not empty.

## 6. Nested conditions

An `if` inside another `if`. More than two or three levels gets hard to read, so combine conditions with `and` where you can.

## 7. One-line conditional

```python
print("Even" if number % 2 == 0 else "Odd")
```

The form is `value_if_true if condition else value_if_false`.

## 8. match

`match` compares one value against several cases. `case _` is the default.

## Common mistakes

| Mistake | Problem |
|---|---|
| `if x = 5:` | `SyntaxError`, use `==` |
| Missing `:` | `SyntaxError` |
| `if day == "Fri" or "Sat":` | always true, compare both sides |
| Mixed indentation | `IndentationError` or `TabError` |

## Practice

1. Find the largest of three numbers.
2. Check whether a year is a leap year.
3. Build a simple login check with a username and password.
4. Classify a temperature as cold, warm or hot.
