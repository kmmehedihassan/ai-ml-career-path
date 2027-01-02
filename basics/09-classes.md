# Classes

> **In one line:** a class keeps some data together with the things you can do to it.

**Level:** medium. **Time:** 60 minutes. **You need:** [functions](04-functions.md) and [dictionaries](05-lists-and-dictionaries.md).

![One blueprint called Account on the left. Two real accounts on the right, Asha with 500 and Babul with 200, each with its own balance](../figures/class-blueprint.svg)

## 1. The problem

You keep a bank account in a dictionary. Nothing stops anybody from doing this:

```python
account = {"owner": "Asha", "balance": 500}
account["balance"] -= 9000
account["blance"] = 50
print(account)
```

```text
{'owner': 'Asha', 'balance': -8500, 'blance': 50}
```

The balance is negative, a spelling mistake made a new key, and Python said nothing. We want the data **and its rules** in one place.

## 2. A blueprint, and things made from it

```python
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("not enough money")
        self.balance -= amount

asha = Account("Asha", 500)
babul = Account("Babul", 200)
asha.withdraw(100)
print(asha.balance, babul.balance)
```

```text
400 200
```

- The **class** is the blueprint of a house. `asha` and `babul` are two real houses, called **objects**.
- `__init__` runs when you make a new object. It fills in the first values.
- `withdraw` is a **method**: a function that belongs to the object.

## 3. What is `self`?

When you write `asha.withdraw(100)`, Python really calls `Account.withdraw(asha, 100)`. So **`self` is the object before the dot**.

![asha.withdraw(100) with an arrow from asha to self, and an arrow from 100 to amount](../figures/self-arrow.svg)

Inside `withdraw`, `self.balance` means "the balance of *this* account". That is how one method serves every account. Press **Step through** on the example above, and watch which object changes.

## 4. Print it nicely

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

print([Point(1, 2), Point(3, 4)])
```

```text
[Point(1, 2), Point(3, 4)]
```

Without `__repr__` you would see something like `<Point object at 0x7f...>`.

## 5. The short way: dataclass

For a class that mostly holds data, Python can write `__init__` and `__repr__` for you:

```python
from dataclasses import dataclass

@dataclass
class Expense:
    what: str
    taka: int
    category: str = "other"

print(Expense("bus", 30, "travel"))
print(Expense("pen", 10) == Expense("pen", 10))
```

```text
Expense(what='bus', taka=30, category='travel')
True
```

`what: str` says which kind of value belongs there. Later you will meet **Pydantic**, which works the same way and also *checks* the values.

## Do I need a class?

- Only a calculation? Write a function.
- Only a few values? Use a dictionary or a dataclass.
- Data **with rules**, or several functions that all take the same data? Now a class helps.

## Your turn

### Your turn: Deposit

Add a method `deposit` that refuses amounts of 0 or less.

```python
class Account:
    def __init__(self, balance=0):
        self.balance = balance

    # add deposit here

account = Account(100)
account.deposit(50)
try:
    account.deposit(-5)
except ValueError:
    print("refused")
print(account.balance)
```

It should print:

```text
refused
150
```

<details><summary>Show one answer</summary>

```python
class Account:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be more than 0")
        self.balance += amount

account = Account(100)
account.deposit(50)
try:
    account.deposit(-5)
except ValueError:
    print("refused")
print(account.balance)
```

</details>

### Your turn: The start of your expense tracker

This is the heart of this week's project. Finish `total`.

```python
class Tracker:
    def __init__(self):
        self.expenses = []

    def add(self, what, taka, category):
        self.expenses.append({"what": what, "taka": taka, "category": category})

    def total(self, category):
        return 0

tracker = Tracker()
tracker.add("bus", 30, "travel")
tracker.add("lunch", 120, "food")
tracker.add("train", 90, "travel")
print(tracker.total("travel"))
```

It should print:

```text
120
```

<details><summary>Show one answer</summary>

```python
class Tracker:
    def __init__(self):
        self.expenses = []

    def add(self, what, taka, category):
        self.expenses.append({"what": what, "taka": taka, "category": category})

    def total(self, category):
        return sum(e["taka"] for e in self.expenses if e["category"] == category)

tracker = Tracker()
tracker.add("bus", 30, "travel")
tracker.add("lunch", 120, "food")
tracker.add("train", 90, "travel")
print(tracker.total("travel"))
```

</details>

## Check yourself

1. What is the difference between a class and an object?
2. In `asha.withdraw(100)`, what is `self`?
3. When does `__init__` run?

<details>
<summary>Answers</summary>

1. A class is the blueprint. An object is one real thing made from it, with its own values.
2. `asha`, the object before the dot.
3. Each time you make a new object, such as `Account("Asha")`.

</details>

**Next:** [Git and the terminal](10-git.md)
