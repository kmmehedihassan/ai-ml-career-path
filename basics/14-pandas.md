# pandas: answer a question with data

> **In one line:** pandas is a spreadsheet that you control with code.

**Level:** easy. **Time:** 90 minutes. **You need:** [NumPy](13-numpy.md).

The first run downloads pandas, so it takes a little longer.

## 1. Look before you touch

```python
import pandas as pd

shop = pd.DataFrame({
    "day": ["Sat", "Sat", "Sun", "Sun", "Mon"],
    "item": ["tea", "cake", "tea", "cake", "tea"],
    "sold": [40, 12, 35, None, 30],
    "price": [15, 60, 15, 60, 15],
})
print(shop)
print(shop.shape)
print(shop.isna().sum())
```

```text
   day  item  sold  price
0  Sat   tea  40.0     15
1  Sat  cake  12.0     60
2  Sun   tea  35.0     15
3  Sun  cake   NaN     60
4  Mon   tea  30.0     15
(5, 4)
day      0
item     0
sold     1
price    0
dtype: int64
```

A table is called a **DataFrame**. `NaN` means missing. With a real file you write `pd.read_csv("shop.csv")`, and then ask the same three questions: **What is in it? How big is it? What is missing?**

Also useful: `shop.head()` for the first rows, `shop.describe()` for the numbers, and `shop["item"].value_counts()` to count words.

## 2. Choose columns and rows

```python
import pandas as pd

shop = pd.DataFrame({"item": ["tea", "cake", "tea"], "sold": [40, 12, 35], "price": [15, 60, 15]})
print(shop["sold"].sum())
print(shop[shop["sold"] > 20])
print(shop.loc[(shop["item"] == "tea") & (shop["sold"] > 36), "sold"])
```

```text
87
  item  sold  price
0  tea    40     15
2  tea    35     15
0    40
Name: sold, dtype: int64
```

- `shop["sold"]` is one column.
- `shop[condition]` keeps the rows where the condition is true.
- `shop.loc[rows, columns]` does both.

With two conditions, put each one in **brackets** and join them with `&` (and) or `|` (or).

## 3. Make a new column

```python
import pandas as pd

shop = pd.DataFrame({"item": ["tea", "cake"], "sold": [40, 12], "price": [15, 60]})
shop["income"] = shop["sold"] * shop["price"]
print(shop)
```

```text
   item  sold  price  income
0   tea    40     15     600
1  cake    12     60     720
```

No loop. The whole column is calculated at once, just as in NumPy.

## 4. Split, calculate, combine

![A table is split into a tea pile and a cake pile. Each pile is added up. The two answers become a new small table](../figures/groupby.svg)

```python
import pandas as pd

shop = pd.DataFrame({
    "item": ["tea", "cake", "tea", "cake", "tea"],
    "income": [600, 720, 525, 480, 450],
})
print(shop.groupby("item")["income"].sum())
print(shop.groupby("item").agg(days=("income", "size"), average=("income", "mean")))
```

```text
item
cake    1200
tea     1575
Name: income, dtype: int64
      days  average
item               
cake     2    600.0
tea      3    525.0
```

It is the same idea as `GROUP BY` in SQL. Most questions about data are one `groupby`.

## 5. Put two tables together

```python
import pandas as pd

orders = pd.DataFrame({"customer": [1, 1, 2, 9], "taka": [500, 250, 300, 80]})
people = pd.DataFrame({"customer": [1, 2, 3], "name": ["Zara", "Omar", "Nila"]})
both = orders.merge(people, on="customer", how="left", indicator=True)
print(both)
```

```text
   customer  taka  name     _merge
0         1   500  Zara       both
1         1   250  Zara       both
2         2   300  Omar       both
3         9    80   NaN  left_only
```

`how="left"` keeps every order, like a LEFT JOIN. `indicator=True` adds a column that shows who found a partner. Customer 9 doesn't exist, and now you know it.

## 6. Missing and messy values

```python
import pandas as pd

ages = pd.Series(["25", "31", "unknown", None, "19"])
numbers = pd.to_numeric(ages, errors="coerce")
print(numbers.isna().sum(), "missing")
print(numbers.fillna(numbers.median()).tolist())
```

```text
2 missing
[25.0, 31.0, 25.0, 25.0, 19.0]
```

`errors="coerce"` turns what can't be read into `NaN`. **Before you fill a hole, ask why it is there.** If people with a high income leave the income box empty, the average of the others is a wrong answer.

## 7. Draw it

```python
import matplotlib.pyplot as plt
import pandas as pd

sales = pd.Series([8200, 7100, 4000, 5100, 6300, 11000], index=["Sat", "Sun", "Mon", "Tue", "Wed", "Thu"])
sales.plot.bar(title="Thursday sells the most", ylabel="taka", rot=0, figsize=(6, 3))
plt.show()
```

Bars compare things. Lines show change over time. Points show whether two things move together. Put the **answer** in the title, and not only the name of the chart.

## The five steps of every analysis

1. **Ask** one clear question. "Which day should we open longer?" and not "analyse the sales".
2. **Look** at the data: the size, what is missing, what is impossible (an age of 200).
3. **Calculate.** Usually filter, then group.
4. **Doubt it.** Could something else explain this? Is the group big enough?
5. **Say it** in two sentences that a friend understands, and include what you are not sure about.

This is exactly what [project 1](../roadmap/projects.md#project-1-answer-a-question-with-data) asks for.

## Your turn

### Your turn: The best day

Add up the income for each day, and print the name of the best day. `.idxmax()` gives the label of the biggest value.

```python
import pandas as pd

shop = pd.DataFrame({
    "day": ["Sat", "Sat", "Sun", "Sun", "Mon"],
    "sold": [40, 12, 35, 20, 30],
    "price": [15, 60, 15, 60, 15],
})
shop["income"] = shop["sold"] * shop["price"]

by_day = shop
print(by_day)
```

It should print:

```text
Sun 1725
```

<details><summary>Show one answer</summary>

```python
import pandas as pd

shop = pd.DataFrame({
    "day": ["Sat", "Sat", "Sun", "Sun", "Mon"],
    "sold": [40, 12, 35, 20, 30],
    "price": [15, 60, 15, 60, 15],
})
shop["income"] = shop["sold"] * shop["price"]

by_day = shop.groupby("day")["income"].sum()
print(by_day.idxmax(), by_day.max())
```

</details>

### Your turn: Clean, then count

Some cities are written in different ways. Make them equal with `.str.strip().str.title()`, and count them.

```python
import pandas as pd

city = pd.Series(["Dhaka", "dhaka ", "Khulna", "DHAKA", " khulna"])

counts = city.value_counts()
print(counts.to_dict())
```

It should print:

```text
{'Dhaka': 3, 'Khulna': 2}
```

<details><summary>Show one answer</summary>

```python
import pandas as pd

city = pd.Series(["Dhaka", "dhaka ", "Khulna", "DHAKA", " khulna"])

counts = city.str.strip().str.title().value_counts()
print(counts.to_dict())
```

Without the cleaning you would report five different cities. This happens in almost every real file.

</details>

## Check yourself

1. Which three things do you check first in a new table?
2. What does `groupby` do, in three words?
3. Why not fill every missing value with the average?

<details>
<summary>Answers</summary>

1. What is in it, how big it is, and what is missing.
2. Split, calculate, combine.
3. Values are often missing for a reason. The average hides the reason, and can make the result wrong.

</details>

**Next:** [scikit-learn: your first model](15-scikit-learn.md)
