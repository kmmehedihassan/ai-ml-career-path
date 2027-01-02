# Errors and tests

> **In one line:** an error is a message that tells you where to look, and a test tells you before anybody else does.

**Level:** easy. **Time:** 60 minutes. **You need:** [functions](04-functions.md).

![An error message with three parts marked: where it happened, which line of code, and what went wrong. Read the last line first](../figures/error-anatomy.svg)

## 1. Read an error in ten seconds

This program stops on purpose. Run it and look at the message.

```python error
def average(numbers):
    return sum(numbers) / len(numbers)

print(average([]))
```

Python answers with something like this:

```text
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    print(average([]))
  File "main.py", line 2, in average
    return sum(numbers) / len(numbers)
ZeroDivisionError: division by zero
```

Read it **from the bottom up**:

1. **Last line:** what went wrong. Something was divided by zero.
2. **The line above:** where. In `average`, line 2.
3. **Further up:** how it got there. Line 4 called `average` with an empty list.

So the mistake isn't in the sum. It is the empty list on line 4.

| Error | Usually means |
| --- | --- |
| `SyntaxError` | A missing colon, quote or bracket, often on the line **above** |
| `NameError` | A spelling mistake, or the variable isn't made yet |
| `TypeError` | The wrong kind of value, such as text plus a number |
| `IndexError`, `KeyError` | You asked for an item that isn't there |
| `ValueError` | The right kind, but an impossible value: `int("abc")` |

## 2. Catch an error you expect

```python
def to_number(text):
    try:
        return int(text)
    except ValueError:
        return None

print(to_number("42"))
print(to_number("banana"))
```

```text
42
None
```

Python **tries** the first part. If a `ValueError` happens, it jumps to `except`, and the program lives on.

**Name the error you expect.** A bare `except:` also hides the bugs you didn't think of, and then you search for hours.

## 3. Refuse bad input yourself

It is better to stop early with a clear message than to give a wrong answer.

```python
def average(numbers):
    if not numbers:
        raise ValueError("average needs at least one number")
    return sum(numbers) / len(numbers)

try:
    average([])
except ValueError as error:
    print("Problem:", error)
```

```text
Problem: average needs at least one number
```

## 4. A test is a promise

`assert` means "this must be true". If it isn't, the program stops.

```python
def discount(price, percent):
    return price - price * percent / 100

assert discount(200, 10) == 180
assert discount(200, 0) == 200
assert discount(200, 100) == 0
print("All promises kept")
```

```text
All promises kept
```

Choose your tests well. One normal case, then the **edges**: zero, empty, one item, the biggest, the strangest.

## 5. Let pytest run them

On your computer, put the tests in a file whose name starts with `test_`, and let `pytest` find them:

```python no-run
# test_shop.py
from shop import discount

def test_normal_price():
    assert discount(200, 10) == 180

def test_free():
    assert discount(200, 100) == 0
```

```bash
pip install pytest
pytest
```

Green means every promise is kept. Now you can change the code without fear, because the tests will tell you if you break something. That is the real reason tests exist.

The [coding exercises](../exercises/README.md) on this site work the same way: the tests are written, and you write the code.

## Your turn

### Your turn: Don't crash

`total` should skip everything that isn't a number.

```python
def total(texts):
    result = 0
    for text in texts:
        result += int(text)
    return result

print(total(["10", "x", "5", ""]))
```

It should print:

```text
15
```

<details><summary>Show one answer</summary>

```python
def total(texts):
    result = 0
    for text in texts:
        try:
            result += int(text)
        except ValueError:
            continue
    return result

print(total(["10", "x", "5", ""]))
```

In real work, also count what you skipped and say so. Data that disappears silently is a famous source of wrong results.

</details>

### Your turn: Make the tests pass

Don't change the tests. Change the function. Spaces and capital letters shouldn't matter.

```python
def is_palindrome(text):
    return text == text[::-1]

assert is_palindrome("level")
assert not is_palindrome("hello")
assert is_palindrome("Was it a car or a cat I saw")
print("All tests pass")
```

It should print:

```text
All tests pass
```

<details><summary>Show one answer</summary>

```python
def is_palindrome(text):
    clean = text.lower().replace(" ", "")
    return clean == clean[::-1]

assert is_palindrome("level")
assert not is_palindrome("hello")
assert is_palindrome("Was it a car or a cat I saw")
print("All tests pass")
```

</details>

## Check yourself

1. Which line of an error message do you read first?
2. Why is a bare `except:` dangerous?
3. You found a bug. What do you write before you fix it?

<details>
<summary>Answers</summary>

1. The last one. It says what went wrong.
2. It hides errors that you didn't expect, so real bugs stay invisible.
3. A test that fails because of it. When the test turns green, the bug is gone, and it can't come back unseen.

</details>

**Next:** [Files](07-files.md)
