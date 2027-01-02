# Functions

> **In one line:** a function is a small machine with a name. Put something in, and get something back.

**Level:** easy. **Time:** 50 minutes. **You need:** [loops](03-loops.md).

![A machine called area. The numbers 4 and 3 go in on the left, and 12 comes out on the right](../figures/function-machine.svg)

## 1. Make one, then use it

```python
def area(width, height):
    return width * height

kitchen = area(4, 3)
bedroom = area(5, 4)
print(kitchen + bedroom)
```

```text
32
```

- `def` **makes** the machine. Nothing happens yet.
- `area(4, 3)` **uses** it. We say you *call* the function.
- `width` and `height` are names for what goes in. They are called **parameters**.
- `return` hands the answer back to the place that called.

## 2. `return` is not `print`

This confuses almost everybody, so look closely:

```python
def shows(x):
    print(x * 2)

def gives(x):
    return x * 2

a = shows(5)
b = gives(5)
print("a is", a)
print("b is", b)
```

```text
10
a is None
b is 10
```

`print` shows a value to a **person**. `return` gives it to the **program**, which can use it again. Without `return`, you get `None`, Python's word for "nothing". In most functions you want `return`.

## 3. Default values

```python
def greet(name, language="en"):
    if language == "bn":
        return f"শুভ সকাল, {name}"
    return f"Good morning, {name}"

print(greet("Mina"))
print(greet("Mina", language="bn"))
```

```text
Good morning, Mina
শুভ সকাল, Mina
```

Notice that `return` also **ends** the function. That is why no `else` is needed.

## 4. Names inside stay inside

```python
def add_tax(price):
    total = price * 1.15
    return total

print(round(add_tax(200), 2))
```

```text
230.0
```

`total` only exists while the function runs. Ask for it outside, and you get a `NameError`. That is good: two functions can both use the name `total` and never disturb each other.

## 5. Why bother?

Three reasons, in this order:

1. **A name explains.** `is_valid_email(text)` says more than six lines of code.
2. **One place to fix.** A bug in `add_tax` is repaired once, not in nine places.
3. **You can test it.** You will do that in [errors and tests](06-errors-and-tests.md).

A good function does **one thing**. If you need the word "and" to describe it, make two.

## Use what others made

Python comes with hundreds of ready functions in **modules**. Import the module first:

```python
import math
import random

print(math.sqrt(81))
random.seed(1)
print(random.choice(["tea", "coffee", "juice"]))
```

```text
9.0
tea
```

## Your turn

### Your turn: From Fahrenheit to Celsius

Subtract 32, then multiply by 5, then divide by 9. Return the answer, rounded to 1 decimal with `round(x, 1)`.

```python
def to_celsius(f):
    return f

print(to_celsius(212))
print(to_celsius(98.6))
```

It should print:

```text
100.0
37.0
```

<details><summary>Show one answer</summary>

```python
def to_celsius(f):
    return round((f - 32) * 5 / 9, 1)

print(to_celsius(212))
print(to_celsius(98.6))
```

</details>

### Your turn: The biggest number

Write your own `biggest`, without using `max`. Keep the best one so far, and replace it when you see a bigger one.

```python
def biggest(numbers):
    best = numbers[0]
    # your loop here
    return best

print(biggest([3, 9, 4]))
print(biggest([-5, -2, -8]))
```

It should print:

```text
9
-2
```

<details><summary>Show one answer</summary>

```python
def biggest(numbers):
    best = numbers[0]
    for n in numbers:
        if n > best:
            best = n
    return best

print(biggest([3, 9, 4]))
print(biggest([-5, -2, -8]))
```

Starting with `best = 0` looks fine, but fails for the second list. That is why it starts with the first number.

</details>

## Check yourself

1. What does a function give back when it has no `return`?
2. What is the difference between making a function and calling it?
3. What happens to the lines after a `return`?

<details>
<summary>Answers</summary>

1. `None`.
2. `def` only describes it. The lines inside run when you call it with brackets.
3. They don't run, because `return` ends the function.

</details>

**Next:** [Lists and dictionaries](05-lists-and-dictionaries.md)
