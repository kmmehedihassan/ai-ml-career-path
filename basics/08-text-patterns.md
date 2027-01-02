# Text patterns

> **In one line:** a regular expression describes what a text looks like, and Python finds every piece that fits.

**Level:** medium. **Time:** 45 minutes. **You need:** [files](07-files.md).

![The pattern 01, then nine digits, is compared with a sentence, and the phone number inside lights up](../figures/regex-match.svg)

## 1. Try simple tools first

Often you don't need a pattern at all:

```python
line = "  Order 1042: Tea, Cake , Juice "
print(line.strip())
print("Cake" in line)
print([x.strip() for x in line.split(":")[1].split(",")])
print(line.strip().replace("Order", "No."))
```

```text
Order 1042: Tea, Cake , Juice
True
['Tea', 'Cake', 'Juice']
No. 1042: Tea, Cake , Juice
```

Use a regular expression when you know the **shape** of the text, but not the exact letters.

## 2. Describe the shape

```python
import re

text = "Call 01712345678 or 01898765432 before 9 pm."
print(re.findall(r"01\d{9}", text))
```

```text
['01712345678', '01898765432']
```

Read the pattern as a sentence: *01, then a digit, nine times*. The `r` before the quotes keeps Python from changing the backslash. Always write it.

| Piece | Means | Example |
| --- | --- | --- |
| `\d` | one digit | `\d\d` fits 42 |
| `\w` | a letter, digit or _ | `\w` fits a |
| `\s` | a space, tab or new line | |
| `.` | any one character | `c.t` fits cat and cut |
| `[abc]` | one of these | `[aeiou]` fits a vowel |
| `+` | one or more | `\d+` fits 7 and 1042 |
| `*` | none or more | |
| `?` | maybe one | `colou?r` fits both spellings |
| `{3}` | exactly three | `\d{3}` |
| `^` and `$` | start and end | `^Hi` only at the start |

## 3. Pull out the parts

Brackets make a **group**, a part you want to keep:

```python
import re

line = "2026-03-14 ERROR payment failed"
found = re.search(r"(\d{4})-(\d\d)-(\d\d) (\w+) (.+)", line)
if found:
    year, month, day, level, message = found.groups()
    print(level, "|", message, "|", day)
```

```text
ERROR | payment failed | 14
```

`search` gives `None` when nothing fits, so check with `if` before you use it.

## 4. Replace

```python
import re

print(re.sub(r"\s+", " ", "too    many     spaces"))
print(re.sub(r"\d{7}(\d{4})", r"*******\1", "My number is 01712345678"))
```

```text
too many spaces
My number is *******5678
```

Hiding personal data like this before you save a log, or send text to an AI model, is a real part of the job.

## When to stop

Don't try to read HTML, or check whether an email address truly exists, with one clever pattern. If the pattern is longer than a line, use a proper tool or a few simple steps. Your teammates have to read it too.

## Your turn

### Your turn: Find the prices

Find all the numbers that come right after the word Tk and a space.

```python
import re

text = "Rice Tk 70, oil Tk 185 and 2 eggs Tk 24"
prices = re.findall(r"\d+", text)
print(prices)
```

It should print:

```text
['70', '185', '24']
```

<details><summary>Show one answer</summary>

```python
import re

text = "Rice Tk 70, oil Tk 185 and 2 eggs Tk 24"
prices = re.findall(r"Tk (\d+)", text)
print(prices)
```

With a group in the pattern, `findall` gives back only the group.

</details>

### Your turn: Count the errors

Count the lines that start with ERROR, and not the line that only mentions it.

```python
import re

log = """INFO started
ERROR disk full
INFO no ERROR today
ERROR no network"""

count = 0
for line in log.splitlines():
    if re.search(r"ERROR", line):
        count += 1
print(count)
```

It should print:

```text
2
```

<details><summary>Show one answer</summary>

```python
import re

log = """INFO started
ERROR disk full
INFO no ERROR today
ERROR no network"""

count = 0
for line in log.splitlines():
    if re.search(r"^ERROR", line):
        count += 1
print(count)
```

`line.startswith("ERROR")` is even simpler. Good programmers choose the simple one.

</details>

## Check yourself

1. What does `\d+` fit?
2. Why do we write `r"..."`?
3. What does `re.search` give when nothing fits?

<details>
<summary>Answers</summary>

1. One or more digits in a row.
2. So that Python leaves the backslashes in the pattern alone.
3. `None`. Check for it before you use the result.

</details>

**Next:** [Classes](09-classes.md)
