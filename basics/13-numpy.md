# NumPy: whole columns at once

> **In one line:** an array does the same sum on thousands of numbers in one line, and fast.

**Level:** easy. **Time:** 45 minutes. **You need:** [lists](05-lists-and-dictionaries.md).

![Left: a loop takes the numbers one by one. Right: an array handles the whole row in one move](../figures/vectorised.svg)

## 1. An array is a list that can calculate

```python
import numpy as np

prices = np.array([100, 250, 80])
print(prices * 2)
print(prices + 10)
print(prices[prices > 90])
```

```text
[200 500 160]
[110 260  90]
[100 250]
```

There is no loop. This is called **vectorised** code. On a million numbers it is often 10 to 100 times faster than a Python loop, because the work happens in fast, compiled code.

The last line deserves a second look. `prices > 90` gives `[True, True, False]`, and those answers choose which numbers stay. It is called a **mask**.

## 2. Shape: rows and columns

```python
import numpy as np

marks = np.array([[70, 80],
                  [90, 60],
                  [50, 40]])
print(marks.shape)
print(marks[0])
print(marks[:, 1])
```

```text
(3, 2)
[70 80]
[80 60 40]
```

`(3, 2)` means 3 rows and 2 columns. `[:, 1]` means "all rows, column 1". In machine learning a row is usually one **example**, and a column is one **feature**.

**When something breaks, print the shape.** Most bugs in this field are shapes that don't fit.

## 3. Which way? The axis

![A table with 3 rows and 2 columns. axis 0 squeezes it downwards into 2 numbers, axis 1 squeezes it sideways into 3 numbers](../figures/numpy-axis.svg)

```python
import numpy as np

marks = np.array([[70, 80], [90, 60], [50, 40]])
print(marks.mean(axis=0))
print(marks.mean(axis=1))
```

```text
[70. 60.]
[75. 75. 45.]
```

`axis=0` squeezes the **rows** together: one mean for each subject. `axis=1` squeezes the **columns** together: one mean for each student.

## 4. Small stretches to fit big

```python
import numpy as np

marks = np.array([[70, 80], [90, 60], [50, 40]])
average = marks.mean(axis=0)
print(marks - average)
```

```text
[[  0.  20.]
 [ 20.   0.]
 [-20. -20.]]
```

`marks` has the shape (3, 2), and `average` has (2,). NumPy repeats the small one for every row. This is **broadcasting**. It works when the last sizes are equal, or one of them is 1.

## 5. The multiplication behind every model

```python
import numpy as np

X = np.array([[1, 2],      # one row for each house: rooms, floors
              [3, 1]])
w = np.array([10, 5])      # what each is worth
print(X @ w)
```

```text
[20 35]
```

`@` multiplies each row with `w` and adds it up: 1×10 + 2×5 = 20. A linear model is exactly this line. [Lesson 1](../lessons/01-maths-you-need.md) explains it with pictures.

## Your turn

### Your turn: Curve the exam

The teacher adds 15 points to everyone, but nobody may get more than 100. Use `np.minimum(a, b)`, and no loop.

```python
import numpy as np

marks = np.array([55, 92, 78, 88])
new = marks
print(new)
```

It should print:

```text
[ 70 100  93 100]
```

<details><summary>Show one answer</summary>

```python
import numpy as np

marks = np.array([55, 92, 78, 88])
new = np.minimum(marks + 15, 100)
print(new)
```

</details>

### Your turn: Same size for every column

Models like columns of a similar size. For each column: subtract its mean, then divide by its standard deviation (`.std(axis=0)`).

```python
import numpy as np

X = np.array([[1.0, 1000.0],
              [2.0, 3000.0],
              [3.0, 2000.0]])
scaled = X
print(scaled.round(2))
```

It should print:

```text
[[-1.22 -1.22]
 [ 0.    1.22]
 [ 1.22  0.  ]]
```

<details><summary>Show one answer</summary>

```python
import numpy as np

X = np.array([[1.0, 1000.0],
              [2.0, 3000.0],
              [3.0, 2000.0]])
scaled = (X - X.mean(axis=0)) / X.std(axis=0)
print(scaled.round(2))
```

This is called standardising. Both columns now have mean 0, and the same spread.

</details>

## Check yourself

1. What does the shape `(200, 5)` tell you?
2. What does `X.mean(axis=0)` give for that shape?
3. What is a mask?

<details>
<summary>Answers</summary>

1. 200 rows and 5 columns: usually 200 examples with 5 features each.
2. Five numbers, one mean for each column.
3. An array of True and False that chooses which items stay.

</details>

**Next:** [pandas: answer a question with data](14-pandas.md)
