# সিদ্ধান্ত নেওয়া

[English](../02-decisions.md) | **বাংলা**

> **এক লাইনে:** `if` দিয়ে একটি প্রোগ্রাম নিজেই ঠিক করতে পারে কী করবে।

**কঠিন কতটা:** সহজ। **সময়:** ৪০ মিনিট। **আগে কী লাগবে:** [প্রথম প্রোগ্রাম](01-your-first-program.md)।

![রাস্তা দুই ভাগ হয়েছে। নম্বর ৫০ বা বেশি হলে এক দিকে Passed, না হলে অন্য দিকে Try again। শেষে দুই রাস্তা আবার মিলেছে](../../figures/if-branch.svg)

## ১. এক প্রশ্ন, দুই উত্তর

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

`if` মানে "যদি", আর `else` মানে "না হলে"। দুটি ছোট জিনিস খুব জরুরি:

- লাইনের শেষের **কোলন** `:` বলে, "এবার কী করতে হবে, তা আসছে"।
- পরের লাইনের **শুরুর ফাঁকা জায়গা** বলে, কোন লাইনগুলো `if`-এর ভেতরে। চারটি space দিন, বা Tab চাপুন।

`print("The end")`-এর আগে ফাঁকা নেই। তাই এটি প্রতিবারই চলে।

## ২. কীভাবে তুলনা করবেন

| লিখুন | মানে |
| --- | --- |
| `a == b` | সমান। **দুটি** চিহ্ন, কারণ একটি চিহ্ন মান রাখে |
| `a != b` | সমান নয় |
| `a < b`, `a > b` | ছোট, বড় |
| `a <= b`, `a >= b` | ছোট বা সমান, বড় বা সমান |

প্রতিটি তুলনার ফল হয় `True` (সত্য) বা `False` (মিথ্যা):

```python
print(5 > 3)
print("tea" == "Tea")
```

```text
True
False
```

বড় হাতের আর ছোট হাতের অক্ষর Python-এর কাছে আলাদা। কেউ নিজে টাইপ করলে `answer.lower()` দিয়ে তুলনা করুন।

## ৩. দুইয়ের বেশি রাস্তা

`elif` মানে "না হলে, যদি"। যে রাস্তাটি **প্রথমে** মেলে, Python সেটিই নেয়। বাকিগুলো আর দেখে না।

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

তাই কোনটি আগে, কোনটি পরে, সেটি জরুরি। `mark >= 50` দিয়ে শুরু করলে পাস করা সবাই C পাবে।

## ৪. কয়েকটি প্রশ্ন একসঙ্গে

- `and`: দুটিই সত্য হতে হবে
- `or`: একটি সত্য হলেই চলবে
- `not`: উল্টে দেয়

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

## ৫. জোড় নাকি বিজোড়?

`%` চিহ্নটি ভাগশেষ দেয়, মানে ভাগ করার পর যা বাকি থাকে। জোড় সংখ্যাকে ২ দিয়ে ভাগ করলে বাকি থাকে ০।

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

## এবার আপনি

### আপনার পালা: বাসের ভাড়া

৫ বছরের কম হলে ভাড়া লাগে না। ১৮-এর কম হলে ২০ টাকা, বাকি সবার ৪০ টাকা। যে রাস্তাগুলো নেই, সেগুলো লিখুন।

```python
age = 12

if age < 5:
    price = 0

print(f"Age {age} pays {price} taka")
```

যা ছাপার কথা:

```text
Age 12 pays 20 taka
```

<details><summary>একটি উত্তর দেখুন</summary>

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

এবার ৩ আর ৪০ দিয়েও চালিয়ে দেখুন। শুধু একটি মান দিয়ে পরীক্ষা করলে তেমন কিছু প্রমাণ হয় না।

</details>

### আপনার পালা: ভুলটি খুঁজুন

এখানে ৫০-এর ওপরে সবাই C পাচ্ছে, এমনকি ৯২ পাওয়া এই ছাত্রীও। আগে-পরে বদলে ঠিক করুন।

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

যা ছাপার কথা:

```text
A
```

<details><summary>একটি উত্তর দেখুন</summary>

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

## নিজেকে যাচাই করুন

1. `=` আর `==`-এর মধ্যে পার্থক্য কী?
2. কোন লাইনগুলো `if`-এর ভেতরে, Python কীভাবে বোঝে?
3. দুটি `elif` লাইনই সত্য। কোনটি চলবে?

<details>
<summary>উত্তর</summary>

1. `=` একটি নামে মান রাখে। `==` জিজ্ঞেস করে দুটি মান সমান কি না।
2. লাইনের শুরুর ফাঁকা জায়গা দেখে।
3. শুধু প্রথমটি।

</details>

**এরপর:** [Loop: বারবার করা](03-loops.md)
