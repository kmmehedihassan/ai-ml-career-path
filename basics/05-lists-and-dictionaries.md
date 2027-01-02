# Lists and dictionaries

> **In one line:** a list keeps things in order, and a dictionary finds things by name.

**Level:** easy. **Time:** 60 minutes. **You need:** [functions](04-functions.md).

![A list is a row of numbered boxes that starts at 0. A dictionary is a phone book: look up a name and get its value](../figures/list-and-dict.svg)

## 1. A list: a row of boxes

```python
queue = ["Asha", "Babul", "Chitra"]
print(queue[0])
print(queue[-1])
print(len(queue))
```

```text
Asha
Chitra
3
```

Counting starts at **0**. The last item is `-1`. `len` counts the items.

Lists can change:

```python
queue = ["Asha", "Babul"]
queue.append("Chitra")
queue[0] = "Amina"
queue.remove("Babul")
print(queue)
```

```text
['Amina', 'Chitra']
```

## 2. Take a slice

`[start:stop]` takes a part. It includes the start and not the stop, just like `range`.

```python
week = ["Sat", "Sun", "Mon", "Tue", "Wed", "Thu", "Fri"]
print(week[:2])
print(week[5:])
print("machine learning"[:7])
```

```text
['Sat', 'Sun']
['Thu', 'Fri']
machine
```

Text works the same way, because text is a row of letters.

## 3. A dictionary: look it up by name

```python
price = {"tea": 15, "coffee": 60}
price["juice"] = 80
print(price["coffee"])
print("milk" in price)
print(price.get("milk", 0))
```

```text
60
False
0
```

`price["milk"]` would stop with a `KeyError`, because milk isn't there. `.get("milk", 0)` gives 0 instead.

Walk through it with `.items()`:

```python
price = {"tea": 15, "coffee": 60}
for name, taka in price.items():
    print(f"{name} costs {taka}")
```

```text
tea costs 15
coffee costs 60
```

## 4. Count things

This is the most useful dictionary pattern of all. You will meet it in interviews.

```python
votes = ["tea", "coffee", "tea", "tea", "juice"]

counts = {}
for drink in votes:
    counts[drink] = counts.get(drink, 0) + 1
print(counts)
```

```text
{'tea': 3, 'coffee': 1, 'juice': 1}
```

Read the middle line slowly: take the count so far, or 0 if this is the first one. Add 1. Store it.

## 5. Build a list in one line

```python
marks = [72, 45, 50, 38, 91]
passed = [m for m in marks if m >= 50]
plus_five = [m + 5 for m in marks]
print(passed)
print(plus_five)
```

```text
[72, 50, 91]
[77, 50, 55, 43, 96]
```

This is a **list comprehension**. Read it from the middle: *for each m in marks, if m is 50 or more, keep m*. If it gets hard to read, write a normal loop.

## 6. Put them together

Real data is usually a list of dictionaries. Each dictionary is one row:

```python
students = [
    {"name": "Asha", "mark": 91},
    {"name": "Babul", "mark": 48},
    {"name": "Chitra", "mark": 77},
]
best = sorted(students, key=lambda s: s["mark"], reverse=True)
for s in best[:2]:
    print(s["name"], s["mark"])
```

```text
Asha 91
Chitra 77
```

`key=` tells `sorted` what to look at. `lambda s: s["mark"]` is a tiny function without a name.

## Which one should I use?

| You want to | Use |
| --- | --- |
| Keep an order, or have doubles | list `[1, 2, 2]` |
| Look something up by a name | dictionary `{"tea": 15}` |
| Keep only different things, and check fast | set `{1, 2}` |
| Keep a few values that never change | tuple `(23.8, 90.4)` |

## Your turn

### Your turn: Total of the basket

Look up each thing in `price`, and add it up.

```python
price = {"rice": 70, "dal": 130, "egg": 12}
basket = ["rice", "egg", "egg", "dal"]

total = 0
# your loop here

print(total)
```

It should print:

```text
224
```

<details><summary>Show one answer</summary>

```python
price = {"rice": 70, "dal": 130, "egg": 12}
basket = ["rice", "egg", "egg", "dal"]

total = 0
for item in basket:
    total += price[item]

print(total)
```

Or in one line: `total = sum(price[item] for item in basket)`.

</details>

### Your turn: Long words

Make a list of the words with more than 4 letters, in capital letters. Use `len(word)` and `word.upper()`.

```python
words = "the quick brown fox jumps over the lazy dog".split()

long_words = words

print(long_words)
```

It should print:

```text
['QUICK', 'BROWN', 'JUMPS']
```

<details><summary>Show one answer</summary>

```python
words = "the quick brown fox jumps over the lazy dog".split()

long_words = [word.upper() for word in words if len(word) > 4]

print(long_words)
```

</details>

### Your turn: Group by city

Build a dictionary with a list of names for each city. Hint: `if city not in groups: groups[city] = []`.

```python
people = [("Zara", "Dhaka"), ("Omar", "Khulna"), ("Nila", "Dhaka")]

groups = {}
for name, city in people:
    pass

print(groups)
```

It should print:

```text
{'Dhaka': ['Zara', 'Nila'], 'Khulna': ['Omar']}
```

<details><summary>Show one answer</summary>

```python
people = [("Zara", "Dhaka"), ("Omar", "Khulna"), ("Nila", "Dhaka")]

groups = {}
for name, city in people:
    if city not in groups:
        groups[city] = []
    groups[city].append(name)

print(groups)
```

</details>

## Check yourself

1. How do you get the last item of a list?
2. What is the difference between `d["x"]` and `d.get("x")` when x is missing?
3. You must check a million times whether a name was seen before. List or set?

<details>
<summary>Answers</summary>

1. `items[-1]`.
2. The first stops with a `KeyError`. The second gives `None`.
3. A set. It finds a name at once, while a list has to look at the items one by one.

</details>

**Next:** [Errors and tests](06-errors-and-tests.md)
