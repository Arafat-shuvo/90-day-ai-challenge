# Day 07: Dictionaries and Sets

A dictionary stores key and value pairs. A set stores unique values. The code is in [`main.py`](main.py).

```bash
python3 main.py
```

## Output

```text
Arafat unknown
name: Arafat
day: 7
topic: dicts
dicts True 2
{1: 1, 2: 4, 3: 9, 4: 16}
{'b': 1, 'a': 3, 'n': 2}
{1, 2, 3}
{1, 2, 3, 4} {3} {1, 2} {1, 2, 4}
<class 'dict'> <class 'set'>
```

## 1. Dictionary basics

| Code | What it does |
|---|---|
| `d["name"]` | read a value, `KeyError` if missing |
| `d.get("city", "unknown")` | read with a fallback |
| `d["topic"] = "dicts"` | add or update |
| `d.pop("topic")` | remove and return |
| `"day" in d` | check for a key |
| `len(d)` | number of pairs |

## 2. Looping

```python
for key, value in student.items():
    print(key, value)
```

Use `.keys()` or `.values()` if you need only one side. Dictionaries keep insertion order.

## 3. Comprehension and counting

```python
squares = {n: n * n for n in range(1, 5)}
counts[ch] = counts.get(ch, 0) + 1
```

The second line is a common counting pattern. `collections.Counter` does the same job.

## 4. Sets

Duplicates are removed automatically, and a set has no index.

| Operator | Meaning |
|---|---|
| `a \| b` | union |
| `a & b` | intersection |
| `a - b` | in `a` but not in `b` |
| `a ^ b` | in only one of them |

Use `add()` and `discard()` to change a set.

## Common mistakes

| Mistake | Problem |
|---|---|
| `{}` for an empty set | that is an empty dictionary, use `set()` |
| A list as a key | `TypeError`, keys must be hashable |
| Relying on set order | order is not guaranteed |

## Practice

1. Count the words in a sentence.
2. Find the common items of two lists using sets.
3. Build a phone book with add and search.
4. Swap the keys and values of a dictionary.
