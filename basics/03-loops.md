# Loops

**English** | [বাংলা](bn/03-loops.md)

> **In one line:** a loop repeats some lines, so you don't have to write them again.

**Level:** easy. **Time:** 60 minutes. **You need:** [decisions](02-decisions.md).

![A circle of three steps: take the next item, run the lines inside, go back. When there are no items left, the loop ends](../figures/loop-circle.svg)

## 1. Once for each item

```python
for fruit in ["mango", "banana", "lychee"]:
    print(f"I like {fruit}")
print("Done")
```

```text
I like mango
I like banana
I like lychee
Done
```

Each time around, `fruit` gets the next item. The lines with space before them repeat. `print("Done")` runs once, after the loop.

## 2. A number of times

`range(5)` counts 0, 1, 2, 3, 4. It starts at 0 and stops **before** 5.

```python
for i in range(1, 4):
    print(i, "times 7 is", i * 7)
```

```text
1 times 7 is 7
2 times 7 is 14
3 times 7 is 21
```

With two numbers you choose the start: `range(1, 4)` gives 1, 2, 3.

## 3. Collect something while you go

This pattern is everywhere: **start with an empty result, and add to it each time around.**

```python
prices = [20, 35, 15]

total = 0
for price in prices:
    total = total + price
    print(f"after {price}: {total}")
print(f"Total: {total}")
```

```text
after 20: 20
after 35: 55
after 15: 70
Total: 70
```

`total += price` is a shorter way to write the same line. Press **Step through** in the sandbox, and watch `total` grow.

## 4. Until something happens

`for` is for a known list. `while` is for "keep going until".

```python
money = 100
days = 0
while money >= 30:
    money = money - 30
    days = days + 1
print(f"Lunch for {days} days, and {money} taka left")
```

```text
Lunch for 3 days, and 10 taka left
```

**Something inside must change the question.** If `money` never goes down, the loop never ends. It happens to everybody: press **Stop**.

## 5. Leave early

- `break` leaves the loop now
- `continue` skips the rest of this turn

```python
for number in [4, 8, 15, 16]:
    if number % 2 == 1:
        print(f"{number} is the first odd number")
        break
    print(f"{number} is even")
```

```text
4 is even
8 is even
15 is the first odd number
```

`while True:` with a `break` is the usual shape for games: keep asking until the player wins.

## Your turn

### Your turn: Count the passes

Count how many marks are 50 or more.

```python
marks = [72, 45, 50, 38, 91]

passed = 0
# loop over the marks here

print(f"{passed} students passed")
```

It should print:

```text
3 students passed
```

<details><summary>Show one answer</summary>

```python
marks = [72, 45, 50, 38, 91]

passed = 0
for mark in marks:
    if mark >= 50:
        passed += 1

print(f"{passed} students passed")
```

</details>

### Your turn: Draw a triangle

`"*" * 3` gives `***`. Use it in a loop to draw four rows.

```python
for row in range(4):
    print("*")
```

It should print:

```text
*
**
***
****
```

<details><summary>Show one answer</summary>

```python
for row in range(1, 5):
    print("*" * row)
```

</details>

### Your turn: Double until it is big

Start with 1 taka. It doubles every day. On which day do you have 1000 or more?

```python
money = 1
day = 1

# while ... :

print(f"Day {day}: {money} taka")
```

It should print:

```text
Day 11: 1024 taka
```

<details><summary>Show one answer</summary>

```python
money = 1
day = 1

while money < 1000:
    money = money * 2
    day = day + 1

print(f"Day {day}: {money} taka")
```

</details>

**Ready for more?** Build the [number-guessing game](../roadmap/first-week.md#the-number-guessing-game). You know everything it needs.

## Check yourself

1. Which numbers does `range(3)` give?
2. When do you use `while` instead of `for`?
3. Your loop never ends. What do you check first?

<details>
<summary>Answers</summary>

1. 0, 1 and 2.
2. When you don't know how many times it must repeat, only when it should stop.
3. Whether something inside the loop changes the value in the `while` line.

</details>

**Next:** [Functions](04-functions.md)
