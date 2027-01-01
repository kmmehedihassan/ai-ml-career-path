# Lesson 5: From one tree to boosting

> **In one line:** one tree memorises, but many trees together are wise.

**Level:** medium. **Time:** 45 minutes. **You need:** [Lesson 4](04-honest-evaluation.md).

For data in tables, tree-based models are usually the first serious thing to try. You will meet them in most ML interviews.

## A tree plays twenty questions

Will a customer leave?

```text
Support calls > 3?
├── yes: Contract is monthly?
│   ├── yes → leaves
│   └── no  → stays
└── no → stays
```

The model learns **which** question to ask, and **where** to cut.

## How it picks a question: purity

**Gini impurity** is the chance of being wrong if you label a random item by drawing a random label from the same group. 0 means pure. For two classes, 0.5 is the worst.

```python
>>> def gini(yes, no):
...     total = yes + no
...     return round(1 - (yes / total) ** 2 - (no / total) ** 2, 3)
>>> gini(5, 5), gini(9, 1), gini(10, 0)
(0.5, 0.18, 0.0)
```

Take 10 customers, 5 leaving and 5 staying. Compare two questions, weighting each side by its size:

```python
>>> def split(left, right):
...     n_left, n_right = sum(left), sum(right)
...     total = n_left + n_right
...     return round((n_left * gini(*left) + n_right * gini(*right)) / total, 3)
>>> split((4, 1), (1, 4))     # "more than 3 calls?"
0.32
>>> split((3, 2), (2, 3))     # "name starts with A to M?"
0.48
```

The first question leaves less mess, so the tree picks it. Then it repeats inside each side.

## The problem with one tree

Let it grow and it keeps asking until every customer has their own leaf. That is memorising. Change a few rows and you get a very different tree. This is **high variance**.

There are two famous cures.

## Cure 1: Ask a crowd (random forest)

Train hundreds of trees. Each sees a random sample of rows and, at each split, a random set of columns. Then vote.

Why does it work? If trees are right 70% of the time and make **independent** mistakes, a majority vote is far better than any one tree:

```python
>>> from math import comb
>>> def majority(n, p):
...     return round(sum(comb(n, k) * p**k * (1 - p)**(n - k) for k in range(n // 2 + 1, n + 1)), 3)
>>> majority(1, 0.7), majority(11, 0.7), majority(101, 0.7)
(0.7, 0.922, 1.0)
```

![If each voter is right 70% or 60% of the time, a larger crowd approaches 100%. At 45%, a larger crowd gets worse](../figures/crowd-vote.svg)

Real trees are not independent, so gains are smaller. That is exactly why the forest adds randomness: to make the trees disagree in useful ways.

## Cure 2: Learn from mistakes (gradient boosting)

Train one small tree. Look at its errors. Train the next tree to predict **those errors**. Add a little of it, and repeat.

Predicting house prices of 100, 200 and 300 with a learning rate of 0.5, and imagining each tree predicts the errors perfectly:

```python
>>> prices = [100, 200, 300]
>>> guess = [200, 200, 200]          # start with the average
>>> for tree in range(3):
...     errors = [p - g for p, g in zip(prices, guess)]
...     guess = [g + 0.5 * e for g, e in zip(guess, errors)]
...     print(guess)
[150.0, 200.0, 250.0]
[125.0, 200.0, 275.0]
[112.5, 200.0, 287.5]
```

![The same noisy wave fitted by 1, 5 and 40 small trees. Each picture follows the points more closely](../figures/boosting-rounds.svg)

Each round removes half of the remaining error. Real trees are imperfect, so it takes hundreds of rounds, and too many rounds will fit noise. Use **early stopping**: stop when the validation score stops improving.

## Side by side

| | Random forest | Gradient boosting |
| --- | --- | --- |
| Trees are built | In parallel, independently | One after another |
| Each tree is | Deep | Small |
| Mainly reduces | Variance | Bias |
| More trees | Rarely hurts accuracy | Can overfit |
| Tuning needed | Little | More |
| Libraries | scikit-learn | XGBoost, LightGBM, CatBoost |

**A practical order:** lazy baseline → logistic regression → random forest → tuned boosting. Stop when the gain no longer pays for the complexity.

## Check yourself

1. Is a group of 8 yes and 2 no purer than one with 6 yes and 4 no?
2. Why does a forest give each tree different data?
3. Your boosted model gets better on training data and worse on validation. What do you change?

<details>
<summary>Answers</summary>

1. Yes. Gini is 0.32 against 0.48.
2. So their mistakes differ and cancel out in the vote.
3. Use early stopping, a smaller learning rate, or shallower trees.

</details>

**Practise:** [exercise 07](../exercises/starter/ex07_tree_split.py).

**Next:** [Lesson 6: A neural network by hand](06-neural-networks.md)
