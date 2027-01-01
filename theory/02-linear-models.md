# Linear models

> **In one line:** give each input a weight, add everything up, and you have a prediction.

**Level:** medium. **Time:** 7 minutes.

They are old, fast and easy to explain. They are also inside every neural network, so time spent here pays off twice.

## Linear regression: a fair price list

A taxi fare might be `50 + 20 × km + 2 × minutes waiting`. That is a linear model. Nobody told you the numbers, but from enough receipts you could work them out. That is what training does.

- **Weights** (20 and 2): how much the answer moves when that input goes up by one
- **Bias** (50): the answer when every input is zero

```python
>>> import numpy as np
>>> trips = np.array([[2, 5, 1], [10, 0, 1], [5, 20, 1], [8, 3, 1]])    # km, waiting, 1 for the bias
>>> fares = np.array([100, 250, 190, 216])
>>> [round(float(w), 1) for w in np.linalg.lstsq(trips, fares, rcond=None)[0]]
[20.0, 2.0, 50.0]
```

It found the price list from four receipts.

**How to read a weight:** "one more km adds 20, *if everything else stays the same*". That last part matters. If two inputs always move together (size in metres and size in feet), the model can't tell which deserves the credit, and the weights become unreliable. This is **multicollinearity**. Predictions may still be fine.

### When a line isn't enough

- The true pattern bends: add `x²`, use logs, or choose another model.
- Two inputs matter **together**: rain adds delay, traffic adds delay, and both at once are much worse. Add `rain × traffic`, called an **interaction**.
- One extreme point drags the whole line: squared error makes far-away points very powerful. Look at outliers, or use a robust loss such as Huber.

## Logistic regression: from a score to a chance

To predict yes or no, a plain sum isn't enough, because it can give 250 or −7. We need something between 0 and 1. The **sigmoid** squeezes any number into that range:

```python
>>> def sigmoid(z):
...     return round(float(1 / (1 + np.exp(-z))), 2)
>>> [sigmoid(z) for z in (-4, -1, 0, 1, 4)]
[0.02, 0.27, 0.5, 0.73, 0.98]
```

![An S-shaped curve from 0% to 100%, crossing 50% at a score of 0](../figures/sigmoid.svg)

A score of 0 means "no idea", 50%. Bigger scores mean more sure.

### What the weights mean: odds

If the chance of rain is 0.75, the **odds** are 0.75 / 0.25 = 3, or "3 to 1". Logistic regression adds up **log-odds**, so each weight multiplies the odds by e^weight.

```python
>>> round(float(np.exp(0.7)), 1)      # a weight of 0.7
2.0
```

So a weight of 0.7 on "late last month" means: being late last month about **doubles the odds** of being late again. People who decide on loans or treatments like this, because it can be explained.

Careful: doubling the odds isn't doubling the chance. From 50%, odds go from 1 to 2, and the chance goes to 67%, not 100%.

## Regularisation: a price on complexity

Left alone, a model with many inputs gives strange large weights to noise. Regularisation charges a fee for large weights:

`total loss = error + strength × size of the weights`

Think of packing a suitcase:

- **L2 (ridge):** you pay by total weight, so you pack a bit less of everything. Weights shrink, and few reach zero.
- **L1 (lasso):** you pay per item, so you leave things at home. Many weights become exactly zero, which **selects features**.
- **Elastic net:** a mix of both.

Why does L1 reach zero? For a single weight, compare the shrinking step each rule makes:

```python
>>> w1 = w2 = 1.0
>>> for step in range(20):
...     w1 = max(w1 - 0.1, 0)      # L1: a fixed amount off each time
...     w2 = w2 - 0.1 * w2         # L2: a share of what is left
>>> w1, round(w2, 2)
(0, 0.12)
```

![L1 falls in a straight line and reaches zero at step 10. L2 bends and is still at 0.12 after 20 steps](../figures/l1-and-l2.svg)

L1 takes off a fixed amount and arrives at zero. L2 takes a share of what remains, so it gets close and never quite arrives.

**Scale your inputs first.** Otherwise a feature measured in grams gets a tiny weight and a tiny fee, and one measured in tonnes gets punished.

## When to use them

**Good:** a first baseline, small data, many sparse features (such as word counts), when you must explain each decision, when you need very fast answers.

**Poor:** images, sound, raw text, or strong interactions you can't list.

## Say it in an interview

> "Logistic regression is linear in the log-odds. Each weight multiplies the odds by e to that weight. I use it as a first baseline because it is fast and explainable, and I scale features so that regularisation treats them fairly."

## Check yourself

1. In `price = 30 + 5 × rooms`, what does 5 mean?
2. You have 10,000 features and think only 50 matter. L1 or L2?
3. Why not use plain linear regression to predict yes or no?

<details>
<summary>Answers</summary>

1. Each extra room adds 5 to the price, if everything else stays the same.
2. L1, because it sets many weights to zero.
3. It can give values below 0 or above 1, and squared error suits probabilities poorly.

</details>

**Practise:** [exercise 05](../exercises/starter/ex05_linear_regression.py) and [exercise 06](../exercises/starter/ex06_logistic_regression.py).

**Next:** [Probability and information](03-probability-and-information.md)
