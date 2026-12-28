# Day 04: Loops

A loop repeats a block of code. The code is in [`main.py`](main.py).

```bash
python3 main.py
```

## Output

```text
1 2 3 4 5
Day 1: syntax
Day 2: data types
Day 3: conditions
Day 4: loops
3 2 1 Go!
1 3 5 7
2x1=2  2x2=4  2x3=6
3x1=3  3x2=6  3x3=9
```

## 1. for loop and range()

A `for` loop goes through the items of a sequence one by one.

```python
for i in range(1, 6):
    print(i, end=" ")
```

| Call | Numbers |
|---|---|
| `range(5)` | 0, 1, 2, 3, 4 |
| `range(1, 6)` | 1, 2, 3, 4, 5 |
| `range(0, 10, 3)` | 0, 3, 6, 9 |
| `range(5, 0, -1)` | 5, 4, 3, 2, 1 |

The stop value is not included. `end=" "` keeps the output on one line.

## 2. enumerate()

```python
for day, topic in enumerate(topics, start=1):
    print(f"Day {day}: {topic}")
```

`enumerate` gives a counter together with each item, so you do not need to manage an index yourself. To walk through two lists together, use `zip(a, b)`.

## 3. while loop

A `while` loop runs as long as its condition is true.

```python
count = 3
while count > 0:
    print(count)
    count -= 1
```

If the condition never becomes false, the loop runs forever. Stop it with `Ctrl+C`.

Use `for` when you know what you are looping over, and `while` when you are waiting for something to change.

## 4. break, continue, pass

| Keyword | Effect |
|---|---|
| `break` | leaves the loop |
| `continue` | skips to the next round |
| `pass` | does nothing, a placeholder |

A loop can also have `else`, which runs only if the loop ended without `break`.

## 5. Nested loops

The inner loop runs fully for every round of the outer loop. Here the outer loop runs 2 times and the inner one 3 times, giving 6 results.

## Common mistakes

| Mistake | Problem |
|---|---|
| `range(1, 5)` to get 1–5 | stops at 4 |
| Forgetting `count -= 1` | infinite loop |
| Removing items from a list while looping over it | items get skipped |
| Missing `:` | `SyntaxError` |

## Practice

1. Add the numbers from 1 to 100.
2. Print the multiplication table of 7.
3. Count the vowels in your name.
4. Print a triangle of `*` with 5 rows.
