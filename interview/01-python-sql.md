# Python and SQL

Answer out loud before you open each answer.

## Python

### What is the difference between a list, a tuple, a set and a dict?

<details>
<summary>Answer</summary>

- **List:** ordered, can change, allows duplicates.
- **Tuple:** ordered, cannot change, so it can be a dict key if its items are hashable.
- **Set:** no duplicates, very fast membership checks.
- **Dict:** maps keys to values, and remembers insertion order.

Checking `x in some_list` scans the whole list, O(n). In a set or dict it is O(1) on average. Swapping a list for a set is one of the most common speed fixes.

</details>

### Why is a mutable default argument dangerous?

<details>
<summary>Answer</summary>

Defaults are created once, when the function is defined, and then shared by every call.

```python
def add(item, box=[]):
    box.append(item)
    return box

add(1)  # [1]
add(2)  # [1, 2], surprise!
```

Use `box=None` and create the list inside the function.

</details>

### What is the difference between `is` and `==`?

<details>
<summary>Answer</summary>

`==` asks whether two values are equal. `is` asks whether they are the same object in memory. Two identical books are `==`, but only one copy `is` yours. Use `is` for `None`: `if x is None`.

</details>

### What is the difference between a shallow copy and a deep copy?

<details>
<summary>Answer</summary>

A shallow copy makes a new outer container, but the inner objects are shared. A deep copy duplicates everything inside too. With `b = a.copy()` on a nested list, changing `b[0][0]` also changes `a`. `copy.deepcopy(a)` avoids that and costs more time and memory.

</details>

### What is a generator, and why use one?

<details>
<summary>Answer</summary>

A function that uses `yield` to produce values one at a time instead of building them all in memory. Use it to read a 50 GB file line by line. The trade-off is that you can only go through it once, and you can't index into it.

</details>

### What is a decorator?

<details>
<summary>Answer</summary>

A function that takes a function and returns a new one, adding behaviour without editing the original. Common uses are timing, retries, caching and routes such as `@app.get("/")` in FastAPI.

```python
def log(fn):
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        print("calling", fn.__name__)
        return fn(*args, **kwargs)
    return wrapper
```

</details>

### What is the GIL, and when does it matter?

<details>
<summary>Answer</summary>

The Global Interpreter Lock lets only one thread run Python bytecode at a time in standard CPython. Threads still help with waiting (network, disk), because the lock is released while waiting. For heavy CPU work in pure Python, use processes or a library such as NumPy, which often releases the lock in C code. Free-threaded builds without the GIL also exist since Python 3.13.

</details>

### When would you use async instead of threads?

<details>
<summary>Answer</summary>

When one process must wait for many slow network calls, such as 200 LLM requests. Async handles them in one thread by switching while each one waits. It doesn't speed up CPU work, and one blocking call freezes everything else in the loop.

</details>

### Why is NumPy faster than a Python loop?

<details>
<summary>Answer</summary>

Data sits in one continuous block of a single type, and the loop runs in compiled C, often using CPU vector instructions. A Python loop checks types and follows pointers on every step.

</details>

### How do you find duplicates in a list, and what does it cost?

<details>
<summary>Answer</summary>

Keep a set of what you have seen. That is O(n) time and O(n) space.

```python
def duplicates(items):
    seen, dupes = set(), set()
    for x in items:
        (dupes if x in seen else seen).add(x)
    return dupes
```

Comparing every pair needs no extra memory but is O(n²). Sorting first is O(n log n).

</details>

### What do type hints do, and what don't they do?

<details>
<summary>Answer</summary>

They tell readers, editors and checkers such as mypy what a function expects and returns. Python itself doesn't enforce them when it runs, so `def double(n: int)` happily accepts a string.

At the edges of a system, where data comes from users, files or an LLM, use something that really checks, such as Pydantic. FastAPI uses your hints this way: it validates input and writes the documentation from them. Practise in [lesson 13](../lessons/13-python-for-backends.md).

</details>

## SQL

### What is the difference between INNER JOIN and LEFT JOIN?

<details>
<summary>Answer</summary>

INNER JOIN keeps only rows that match on both sides. LEFT JOIN keeps every row from the left table and fills the right side with NULL when nothing matches. To find customers with no orders, LEFT JOIN orders and keep rows where the order id is NULL.

</details>

### What is the difference between WHERE and HAVING?

<details>
<summary>Answer</summary>

WHERE filters rows before grouping. HAVING filters groups after aggregation. "Orders in January" belongs in WHERE. "Customers with more than five orders" belongs in HAVING.

</details>

### What is a window function?

<details>
<summary>Answer</summary>

It calculates across related rows **without** collapsing them, unlike GROUP BY. Examples are ranking employees within each department, running totals, and comparing each row with the previous one using LAG.

```sql
SELECT name, department,
       RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS position
FROM employees;
```

</details>

### How do RANK, DENSE_RANK and ROW_NUMBER differ?

<details>
<summary>Answer</summary>

For salaries 900, 900, 700:

| Function | Result |
| --- | --- |
| ROW_NUMBER | 1, 2, 3 |
| RANK | 1, 1, 3 |
| DENSE_RANK | 1, 1, 2 |

Use DENSE_RANK for "the second highest salary" when ties are possible.

</details>

### A query is slow. What do you do?

<details>
<summary>Answer</summary>

Look at the plan first (`EXPLAIN`). Check for a full table scan where an index would help, usually on join and filter columns. Select only the columns you need, filter early, and avoid wrapping an indexed column in a function. Indexes aren't free, because they slow down writes and use storage.

</details>

### Why can a JOIN give you too many rows?

<details>
<summary>Answer</summary>

The join key isn't unique on one side. If a customer has two addresses and three orders, joining both gives six rows, and any SUM is inflated. Check row counts before and after, and aggregate to one row per key before joining. This bug quietly ruins many ML datasets.

</details>
