# Day 08: Comprehensions

A comprehension builds a collection from another one in a single expression. The code is in [`main.py`](main.py).

```bash
python3 main.py
```

## Output

```text
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
[2, 4, 6, 8, 10]
['odd', 'even', 'odd', 'even']
{'ai': 2, 'numpy': 5, 'pandas': 6}
[2, 5, 6]
[1, 2, 3, 4, 5, 6]
[[1, 4], [2, 5], [3, 6]]
385
0 [1, 2] []
```

## 1. List comprehension

```python
squares = [n * n for n in numbers]
```

This is the same as:

```python
squares = []
for n in numbers:
    squares.append(n * n)
```

## 2. Filtering and choosing

| Goal | Form |
|---|---|
| Keep some items | `[n for n in numbers if n % 2 == 0]` |
| Change every item by a condition | `["even" if n % 2 == 0 else "odd" for n in numbers]` |

A filter `if` goes after `for`. An `if ... else` goes before it.

## 3. Dictionary and set

```python
{w: len(w) for w in words}   # dictionary
{len(w) for w in words}      # set
```

Repeated keys and repeated set items appear only once.

## 4. Nested

```python
[x for row in matrix for x in row]
```

The `for` parts are read in the same order as nested loops: rows first, then items.

## 5. Generator expression

With `()` instead of `[]`, values are produced one at a time, which saves memory. A generator can be used only once, so the last `list(gen)` is empty.

## When not to use one

If it needs several conditions or is hard to read aloud, write a normal loop.

## Practice

1. Make a list of the cubes of 1 to 10.
2. Keep only the words longer than 3 letters.
3. Build a dictionary of number to square for odd numbers.
4. Flatten a list of lists.
