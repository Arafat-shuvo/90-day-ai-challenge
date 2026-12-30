# Day 06: Lists and Tuples

Both store several values in order. A list can change, a tuple cannot. The code is in [`main.py`](main.py).

```bash
python3 main.py
```

## Output

```text
linear lasso 3
['linear', 'knn', 'lasso'] | popped: logistic
[2, 9, 1] [7, 1, 9, 2, 5]
[1, 2, 5, 7, 9] [5, 2, 9, 1, 7]
[9, 7, 5, 2, 1]
[81, 49, 25]
[1, 2, 3] [1, 2]
3 4 <class 'tuple'>
<class 'tuple'>
```

## 1. Indexing and slicing

| Code | Meaning |
|---|---|
| `items[0]` | first item |
| `items[-1]` | last item |
| `items[1:4]` | index 1 to 3 |
| `items[::-1]` | reversed copy |

## 2. List methods

| Method | What it does |
|---|---|
| `append(x)` | add at the end |
| `insert(i, x)` | add at position `i` |
| `extend(other)` | add all items of another list |
| `remove(x)` | delete the first `x` |
| `pop()` | delete and return the last item |
| `sort()` | sort the list itself |

`sorted(items)` returns a new list. `items.sort()` changes the list and returns `None`.

## 3. List comprehension

```python
[n * n for n in numbers if n > 4]
```

Read it as: the square of each `n` in `numbers`, if `n` is greater than 4.

## 4. Copy or alias

`b = a` does not copy. Both names point to the same list. Use `a.copy()` or `a[:]`. For nested lists, use `copy.deepcopy()`.

## 5. Tuples

- Written with commas, usually inside `()`.
- Cannot be changed after creation.
- A one-item tuple needs a comma: `(5,)`.
- Unpacking: `x, y = point`.

Use a tuple for fixed data such as coordinates, and a list for data that grows or changes.

## Common mistakes

| Mistake | Problem |
|---|---|
| `items = items.sort()` | `items` becomes `None` |
| `items[len(items)]` | `IndexError` |
| `point[0] = 1` | `TypeError` |

## Practice

1. Find the largest number in a list without `max()`.
2. Remove duplicates while keeping the order.
3. Swap two variables using a tuple.
4. Make a list of even squares from 1 to 20.
