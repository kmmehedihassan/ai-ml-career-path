# Decisions

**English** | [বাংলা](bn/02-decisions.md)

> **In one line:** `if` lets a program choose what to do.

**Level:** easy. **Time:** 40 minutes. **You need:** [your first program](01-your-first-program.md).

![A road splits. If the mark is at least 50, take the road to Passed. Otherwise, take the road to Try again. Both roads meet again at the end](../figures/if-branch.svg)

## 1. A question with two answers

```python
mark = 64

if mark >= 50:
    print("Passed")
else:
    print("Try again")
print("The end")
```

```text
Passed
The end
```

Two small things matter a lot:

- The **colon** `:` at the end of the line says "here comes what to do".
- The **space at the start** of the next line says which lines belong to the `if`. Use four spaces, or press Tab.

`print("The end")` has no space before it, so it runs every time.

## 2. How to compare

| Write | Meaning |
| --- | --- |
| `a == b` | equal. **Two** signs, because one sign stores a value |
| `a != b` | not equal |
| `a < b`, `a > b` | less, more |
| `a <= b`, `a >= b` | less or equal, more or equal |

Each comparison becomes `True` or `False`:

```python
print(5 > 3)
print("tea" == "Tea")
```

```text
True
False
```

Capital letters count. When a person types the text, compare `answer.lower()`.

## 3. More than two roads

`elif` means "otherwise, if". Python takes the **first** road that fits, and skips the rest.

```python
mark = 85

if mark >= 80:
    grade = "A"
elif mark >= 60:
    grade = "B"
elif mark >= 50:
    grade = "C"
else:
    grade = "F"
print(grade)
```

```text
A
```

So order matters. Start with `mark >= 50`, and everybody who passes gets a C.

## 4. Combine questions

- `and`: both must be true
- `or`: one is enough
- `not`: turns it around

```python
age = 25
has_ticket = False

if age >= 18 and has_ticket:
    print("Welcome")
elif age >= 18 and not has_ticket:
    print("Please buy a ticket")
else:
    print("Come with a parent")
```

```text
Please buy a ticket
```

## 5. Is it even?

`%` gives what is left over after dividing. An even number leaves 0.

```python
number = 14
if number % 2 == 0:
    print(f"{number} is even")
else:
    print(f"{number} is odd")
```

```text
14 is even
```

## Your turn

### Your turn: Bus ticket

Children under 5 travel free. Under 18 they pay 20, and everybody else pays 40. Fill in the missing roads.

```python
age = 12

if age < 5:
    price = 0

print(f"Age {age} pays {price} taka")
```

It should print:

```text
Age 12 pays 20 taka
```

<details><summary>Show one answer</summary>

```python
age = 12

if age < 5:
    price = 0
elif age < 18:
    price = 20
else:
    price = 40

print(f"Age {age} pays {price} taka")
```

Try it with 3 and 40 too. A test with only one value proves very little.

</details>

### Your turn: Find the mistake

Everyone with a mark above 50 gets a C here, even this student with 92. Fix it by changing the order.

```python
mark = 92

if mark >= 50:
    grade = "C"
elif mark >= 80:
    grade = "A"
else:
    grade = "F"
print(grade)
```

It should print:

```text
A
```

<details><summary>Show one answer</summary>

```python
mark = 92

if mark >= 80:
    grade = "A"
elif mark >= 50:
    grade = "C"
else:
    grade = "F"
print(grade)
```

</details>

## Check yourself

1. What is the difference between `=` and `==`?
2. How does Python know which lines belong to an `if`?
3. Two `elif` lines are both true. Which one runs?

<details>
<summary>Answers</summary>

1. `=` stores a value in a name. `==` asks whether two values are equal.
2. By the spaces at the start of the line.
3. Only the first one.

</details>

**Next:** [Loops](03-loops.md)
