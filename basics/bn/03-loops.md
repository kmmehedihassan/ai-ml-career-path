# Loop: বারবার করা

[English](../03-loops.md) | **বাংলা**

> **এক লাইনে:** loop কয়েকটি লাইন বারবার চালায়, তাই একই কথা বারবার লিখতে হয় না।

**কঠিন কতটা:** সহজ। **সময়:** ৬০ মিনিট। **আগে কী লাগবে:** [সিদ্ধান্ত নেওয়া](02-decisions.md)।

![তিন ধাপের একটি চক্র: পরের জিনিসটি নাও, ভেতরের লাইনগুলো চালাও, ফিরে যাও। আর কিছু না থাকলে loop শেষ](../../figures/loop-circle.svg)

## ১. প্রতিটির জন্য একবার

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

প্রতিবার `fruit` তালিকার পরের জিনিসটি পায়। যে লাইনের শুরুতে ফাঁকা আছে, সেটি বারবার চলে। `print("Done")` চলে একবার, loop শেষ হওয়ার পর।

## ২. কয়েকবার

`range(5)` গোনে 0, 1, 2, 3, 4। শুরু হয় ০ থেকে, আর ৫-এর **আগেই** থামে।

```python
for i in range(1, 4):
    print(i, "times 7 is", i * 7)
```

```text
1 times 7 is 7
2 times 7 is 14
3 times 7 is 21
```

দুটি সংখ্যা দিলে কোথা থেকে শুরু হবে, সেটিও ঠিক করা যায়। `range(1, 4)` দেয় 1, 2, 3।

## ৩. চলতে চলতে জমা করা

এই কৌশলটি সবখানে দেখবেন: **খালি ফল দিয়ে শুরু করুন, আর প্রতিবার তাতে একটু একটু যোগ করুন।**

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

মাটির ব্যাংকে টাকা জমানোর মতো। `total += price` লিখলেও একই কাজ হয়। Sandbox-এ **Step through** চেপে দেখুন, `total` কীভাবে বাড়ে।

## ৪. কিছু একটা না হওয়া পর্যন্ত

তালিকা জানা থাকলে `for`। আর "যতক্ষণ না..." হলে `while`।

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

**ভেতরের কোনো একটি লাইনকে প্রশ্নের উত্তর বদলাতে হবে।** `money` কখনো না কমলে loop কখনো থামবে না। এটি সবারই হয়। তখন **Stop** চাপুন।

## ৫. আগেই বেরিয়ে আসা

- `break` এখনই loop থেকে বের হয়
- `continue` এবারের বাকিটুকু বাদ দিয়ে পরেরটিতে যায়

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

গেম বানাতে সাধারণত `while True:` আর `break` লাগে: খেলোয়াড় না জেতা পর্যন্ত জিজ্ঞেস করতে থাকো।

## এবার আপনি

### আপনার পালা: কয়জন পাস করল

৫০ বা তার বেশি নম্বর কয়টি, তা গুনুন।

```python
marks = [72, 45, 50, 38, 91]

passed = 0
# loop over the marks here

print(f"{passed} students passed")
```

যা ছাপার কথা:

```text
3 students passed
```

<details><summary>একটি উত্তর দেখুন</summary>

```python
marks = [72, 45, 50, 38, 91]

passed = 0
for mark in marks:
    if mark >= 50:
        passed += 1

print(f"{passed} students passed")
```

</details>

### আপনার পালা: ত্রিভুজ আঁকুন

`"*" * 3` দিলে `***` পাওয়া যায়। এটি loop-এর ভেতরে ব্যবহার করে চারটি সারি আঁকুন।

```python
for row in range(4):
    print("*")
```

যা ছাপার কথা:

```text
*
**
***
****
```

<details><summary>একটি উত্তর দেখুন</summary>

```python
for row in range(1, 5):
    print("*" * row)
```

</details>

### আপনার পালা: দ্বিগুণ হতে হতে

১ টাকা দিয়ে শুরু। প্রতিদিন দ্বিগুণ হয়। কোন দিন আপনার কাছে ১০০০ বা তার বেশি টাকা থাকবে?

```python
money = 1
day = 1

# while ... :

print(f"Day {day}: {money} taka")
```

যা ছাপার কথা:

```text
Day 11: 1024 taka
```

<details><summary>একটি উত্তর দেখুন</summary>

```python
money = 1
day = 1

while money < 1000:
    money = money * 2
    day = day + 1

print(f"Day {day}: {money} taka")
```

</details>

**আরও চান?** [সংখ্যা অনুমানের খেলাটি](../../roadmap/bn/first-week.md#সংখ্যা-অনুমানের-খেলা) বানান। এর জন্য যা যা লাগে, সবই এখন আপনি জানেন।

## নিজেকে যাচাই করুন

1. `range(3)` কোন কোন সংখ্যা দেয়?
2. `for` না নিয়ে `while` কখন ব্যবহার করবেন?
3. আপনার loop থামছেই না। আগে কী দেখবেন?

<details>
<summary>উত্তর</summary>

1. ০, ১ আর ২।
2. যখন জানি না কতবার চলবে, শুধু জানি কখন থামবে।
3. `while` লাইনের মানটি loop-এর ভেতরে কোথাও বদলাচ্ছে কি না।

</details>

**এরপর:** [Functions](../04-functions.md) (ইংরেজিতে)
