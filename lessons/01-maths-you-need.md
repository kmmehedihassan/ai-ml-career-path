# Lesson 1: The maths you need

> **In one line:** vectors, slopes, averages and chance, and nothing else for now.

**Level:** easy. **Time:** 60 minutes. **You need:** basic Python.

You can start ML with four ideas: vectors, slopes, averages and probability. That's it. Everything else can wait until a topic asks for it.

## 1. A vector is a list of numbers that describes something

A flat could be `[size, rooms, floor]`, for example `[80, 3, 5]`. Once things are numbers, you can compare them.

The **dot product** multiplies matching positions and adds up the results. It is the most used operation in all of ML.

Suppose a price model says each square metre adds 2, each room adds 10 and each floor adds 1:

```python
>>> flat = [80, 3, 5]
>>> weights = [2, 10, 1]
>>> sum(f * w for f, w in zip(flat, weights))
195
```

That is a full linear model: **multiply each feature by its weight, then add**.

## 2. A dot product also measures similarity

Arrows pointing the same way have a large dot product. Arrows at a right angle give zero. Divide by both lengths and you get **cosine similarity**, which ignores length and looks only at direction.

```python
>>> import numpy as np
>>> def cosine(a, b):
...     a, b = np.array(a), np.array(b)
...     return round(float(a @ b / np.linalg.norm(a) / np.linalg.norm(b)), 2)
>>> cosine([1, 2], [2, 4])      # same direction, different length
1.0
>>> cosine([1, 0], [0, 1])      # unrelated
0.0
>>> cosine([1, 0], [-1, 0])     # opposite
-1.0
```

![Three pairs of arrows: same direction gives 1, a right angle gives 0, opposite directions give minus 1](../figures/cosine-arrows.svg)

Search engines, recommenders and RAG systems all use this.

## 3. A matrix is a table, and shapes must match

One flat is a vector. A thousand flats are a matrix with 1,000 rows and 3 columns. Multiply by the weights and you get 1,000 prices at once.

The rule: **(n, d) @ (d, k) gives (n, k)**. The inner numbers must match, and then they disappear.

```python
>>> X = np.ones((1000, 3))
>>> w = np.ones((3, 1))
>>> (X @ w).shape
(1000, 1)
```

When code breaks, print the shapes first. It solves a surprising share of deep learning bugs.

## 4. A derivative is a slope

It answers: **if I nudge the input a little, how much does the output move?**

For `f(x) = x²` at `x = 3`, nudge by a tiny amount and look:

```python
>>> def f(x):
...     return x ** 2
>>> nudge = 0.0001
>>> round((f(3 + nudge) - f(3)) / nudge, 2)
6.0
```

The slope is 6, which matches the rule "the derivative of x² is 2x". Training a model means asking this question for each weight: if I nudge it, does the error go up or down?

With many inputs, you collect one slope per input. That list is called the **gradient**.

## 5. Mean and standard deviation

The mean is the centre. The standard deviation is the typical distance from it. Two classes can share a mean and be very different:

```python
>>> calm, wild = [49, 50, 51], [0, 50, 100]
>>> float(np.mean(calm)), float(np.mean(wild))
(50.0, 50.0)
>>> round(float(np.std(calm)), 1), round(float(np.std(wild)), 1)
(0.8, 40.8)
```

**Standardising** means subtracting the mean and dividing by the standard deviation. It puts metres and rooms on the same scale.

## 6. Conditional probability, and a famous trap

A disease affects 1 in 100 people. A test catches 90% of cases and wrongly flags 9% of healthy people. You test positive. How worried should you be?

Most people say about 90%. Count 1,000 people instead:

```python
>>> sick, healthy = 10, 990
>>> true_alarms = sick * 0.90
>>> false_alarms = healthy * 0.09
>>> round(true_alarms / (true_alarms + false_alarms), 2)
0.09
```

![1,000 dots for 1,000 people. 9 sick people test positive, and 89 healthy people also test positive](../figures/bayes-people.svg)

**Play with it:** [Change how rare the disease is](https://kmmehedihassan.github.io/ai-ml-career-path/play#rare-disease)

Only about 9%, because there are so many more healthy people to flag by mistake. This is **Bayes' theorem**, and it is also why precision is so hard when the thing you look for is rare.

## Check yourself

1. What is the shape of `(50, 8) @ (8, 2)`?
2. Two vectors have cosine similarity 0. What does that mean?
3. The slope of the error for a weight is positive. Should you raise or lower the weight?

<details>
<summary>Answers</summary>

1. `(50, 2)`
2. They point in unrelated directions, at a right angle.
3. Lower it. A positive slope means raising the weight raises the error.

</details>

**Next:** [Lesson 2: Gradient descent by hand](02-gradient-descent.md)
