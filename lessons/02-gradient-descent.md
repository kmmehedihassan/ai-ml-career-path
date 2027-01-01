# Lesson 2: Gradient descent by hand

> **In one line:** measure the error, feel the slope, take a small step, repeat.

**Level:** easy. **Time:** 45 minutes. **You need:** [Lesson 1](01-maths-you-need.md).

Almost every modern model, from linear regression to an LLM, is trained with this one idea. Do it once on paper and it stops being mysterious.

## The problem

You have two data points: when `x` is 1, `y` is 2. When `x` is 2, `y` is 4. The model is `prediction = w * x`. You can see that `w` should be 2. The computer can't, so it starts at `w = 0` and improves.

## Step 1: Measure how wrong you are

The **loss** is the average squared error (MSE). Squaring makes every error positive and punishes big ones more.

```python
>>> xs, ys = [1, 2], [2, 4]
>>> def loss(w):
...     return sum((w * x - y) ** 2 for x, y in zip(xs, ys)) / len(xs)
>>> loss(0)
10.0
```

By hand: errors are −2 and −4, squares are 4 and 16, and the average is 10.

## Step 2: Find the slope

The derivative of `(w*x − y)²` with respect to `w` is `2 * x * (w*x − y)`. Average it over the data:

```python
>>> def slope(w):
...     return sum(2 * x * (w * x - y) for x, y in zip(xs, ys)) / len(xs)
>>> slope(0)
-10.0
```

Negative slope: raising `w` lowers the loss. So go up.

## Step 3: Take a small step the other way

`new w = w − learning_rate * slope`

```python
>>> w = 0
>>> for step in range(5):
...     w = w - 0.1 * slope(w)
...     print(step + 1, round(w, 3), round(loss(w), 4))
1 1.0 2.5
2 1.5 0.625
3 1.75 0.1562
4 1.875 0.0391
5 1.938 0.0098
```

It closes half of the remaining gap each step. Nobody told it the answer was 2.

![A bowl-shaped loss curve. Five steps move from w = 0 down towards the best value, w = 2](../figures/descent-path.svg)

## The learning rate decides everything

```python
>>> def train(lr, steps=20):
...     w = 0
...     for _ in range(steps):
...         w = w - lr * slope(w)
...     return round(w, 2)
>>> train(0.001)     # too small: barely moved
0.19
>>> train(0.1)       # good
2.0
>>> train(0.5)       # too large: flies away
-6648.51
```

![Three loss curves. A rate of 0.01 falls slowly, 0.1 falls quickly, and 0.42 climbs away](../figures/learning-rates.svg)

**Play with it:** [Move the learning rate yourself](https://kmmehedihassan.github.io/ai-ml-career-path/play#learning-rate)

**Too small** wastes time. **Too large** jumps over the valley and lands higher on the other side each time. If your loss becomes huge or NaN, lower the learning rate first.

## From this to a real model

| Here | In an LLM |
| --- | --- |
| 1 weight | Billions of weights |
| 2 examples per step | A mini-batch |
| Slope worked out by hand | Backpropagation ([Lesson 6](06-neural-networks.md)) |
| Plain step | Adam, which adapts the step for each weight |
| Squared error | Cross-entropy on the next token |

The loop is the same: predict, measure, find the slope, step, repeat.

## Check yourself

1. The slope is 0. What happens next?
2. Your loss goes 5, 9, 31, 240. What do you change?
3. Why use a mini-batch and not the whole dataset for each step?

<details>
<summary>Answers</summary>

1. Nothing moves. You are at a flat point, which may be the bottom.
2. Lower the learning rate.
3. It is much cheaper per step, and the slightly noisy slope is good enough.

</details>

**Practise:** [exercise 05](../exercises/starter/ex05_linear_regression.py), then [exercise 06](../exercises/starter/ex06_logistic_regression.py).

**Next:** [Lesson 3: Metrics without confusion](03-metrics.md)
