# Your first program

**English** | [বাংলা](bn/01-your-first-program.md)

> **In one line:** a program is a list of instructions, and the computer follows them from top to bottom.

**Level:** easy. **Time:** 45 minutes. **You need:** nothing. Every example runs in your browser.

![A program is a list. Python reads line 1, then line 2, then line 3, and never skips ahead](../figures/top-to-bottom.svg)

## 1. Say something

Press **Try it** under the code, then **Run**.

```python
print("Hello")
print("I am learning Python")
```

It prints:

```text
Hello
I am learning Python
```

`print` is a **command** that shows something. What you want to show goes inside the brackets. Words need quotes around them, so that Python knows they are text and not commands.

## 2. Remember something

A **variable** is a name for a value, like a label on a box.

![Three boxes with labels: name holds Mina, age holds 20, and city holds Khulna](../figures/variable-boxes.svg)

```python
name = "Mina"
age = 20
print(name)
print(age + 1)
```

```text
Mina
21
```

Read `=` as "gets", not as "equals". `age = 20` means: age **gets** the value 20. You can put something new in the box later:

```python
age = 20
age = age + 1
print(age)
```

```text
21
```

Python works out the right side first (20 + 1), and then puts the answer in the box.

## 3. Text and numbers are different things

| Kind | Python's name | Example |
| --- | --- | --- |
| Text | `str`, short for string | `"hello"`, `"20"` |
| Whole number | `int` | `20` |
| Number with a point | `float` | `3.5` |
| True or false | `bool` | `True` |

`20` and `"20"` look alike, but one is a number and the other is text:

```python
print(20 + 20)
print("20" + "20")
```

```text
40
2020
```

Plus **adds** numbers, and **glues** texts together.

## 4. Mix text and values

Put an `f` before the quotes, and a name inside `{ }`. Python fills in the value:

```python
name = "Mina"
price = 45.5
count = 3
print(f"{name} pays {price * count} taka")
```

```text
Mina pays 136.5 taka
```

This is called an **f-string**. You will use it every day.

## 5. Ask the person a question

`input()` waits for someone to type. It always gives you **text**, even if they type a number, so turn it into a number with `int()`.

```python
name = input("What is your name? ")
age = int(input("How old are you? "))
print(f"Hi {name}, next year you will be {age + 1}")
```

Forget the `int()`, and `age + 1` stops with an error, because Python won't add a number to text.

## Your turn

Type the code yourself. Copying teaches your eyes, and typing teaches your hands.

### Your turn: Fix the price

A cup of tea costs 15 taka, and you buy 4. Change one line, so that the total is right.

```python
price = 15
cups = 4
total = price + cups
print(f"You pay {total} taka")
```

It should print:

```text
You pay 60 taka
```

<details><summary>Show one answer</summary>

```python
price = 15
cups = 4
total = price * cups
print(f"You pay {total} taka")
```

</details>

### Your turn: Swap the boxes

`a` holds "tea" and `b` holds "coffee". Swap them, without typing the words again. You need a third box.

```python
a = "tea"
b = "coffee"

# write your lines here

print(a)
print(b)
```

It should print:

```text
coffee
tea
```

<details><summary>Show one answer</summary>

```python
a = "tea"
b = "coffee"

keep = a
a = b
b = keep

print(a)
print(b)
```

Python also has a shortcut: `a, b = b, a`.

</details>

## Check yourself

1. What is the difference between `7` and `"7"`?
2. What does `x = x + 1` do?
3. Why do we write `int(input())`?

<details>
<summary>Answers</summary>

1. The first is a number, so you can calculate with it. The second is text.
2. It takes the value of x, adds 1, and stores the result in x again.
3. `input()` always gives text. `int()` turns it into a whole number.

</details>

**Next:** [Decisions](02-decisions.md)
