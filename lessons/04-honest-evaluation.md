# Lesson 4: Honest evaluation

> **In one line:** how to know that a good score is real.

**Level:** easy. **Time:** 45 minutes. **You need:** [Lesson 3](03-metrics.md), NumPy.

The most expensive mistake in ML isn't a bad model. It is a bad model that looked good.

## Three sets, three jobs

- **Training set:** the textbook. The model studies it.
- **Validation set:** practice exams. You use them to choose between options.
- **Test set:** the final exam. Open it once.

A common split is 70/15/15. With very large datasets, smaller shares for validation and test are enough.

## See leakage with your own eyes

Here is pure noise: 50 rows, 5,000 random columns and random labels. Nothing can be learned, so an honest score must be near 50%.

First, pick the 10 columns that best match the labels **using all the data**, and only then split:

```python
>>> import numpy as np
>>> def accuracy(leak, seed):
...     rng = np.random.default_rng(seed)
...     X, y = rng.normal(size=(50, 5000)), np.array([-1, 1] * 25)
...     train, test = np.arange(0, 30), np.arange(30, 50)
...     rows = np.arange(50) if leak else train
...     strength = X[rows].T @ y[rows]
...     best = np.argsort(-np.abs(strength))[:10]
...     guess = np.sign(X[test][:, best] @ np.sign(strength[best]))
...     return np.mean(guess == y[test])
>>> round(float(np.mean([accuracy(leak=True, seed=s) for s in range(50)])), 2)
0.94
```

About 94% accuracy, on **random numbers**. Choosing the columns had already looked at the test labels.

Choose the columns from the training rows only, and the truth returns:

```python
>>> round(float(np.mean([accuracy(leak=False, seed=s) for s in range(50)])), 1)
0.5
```

![Fifty repeats on random numbers. Choosing columns with all the data averages 94%. Choosing from training data averages 50%](../figures/leakage-accuracy.svg)

**The rule:** split first. Anything that *learns* from data (scaling, filling gaps, choosing features) is fitted on the training part only.

## Four common leaks

| Leak | Example | Fix |
| --- | --- | --- |
| Preprocessing | Scaling before the split | Use a `Pipeline` |
| From the future | Using the cancellation date to predict cancellation | Ask "would I know this at prediction time?" |
| Shared groups | Two scans of one patient in both sets | Split by patient |
| Time | A random split of daily sales | Train on the past, test on the future |

## Cross-validation

One split can be lucky. With 5-fold cross-validation, each row takes one turn in validation:

```text
Fold 1: [VAL] train train train train
Fold 2: train [VAL] train train train
Fold 3: train train [VAL] train train
Fold 4: train train train [VAL] train
Fold 5: train train train train [VAL]
```

Report the average **and** the spread. "0.81 ± 0.02" and "0.81 ± 0.10" are very different claims.

For time series, always validate on a period after the training period.

## Read the curves

| Training score | Validation score | Diagnosis | Try |
| --- | --- | --- | --- |
| Low | Low | Underfitting | Better features, a bigger model |
| High | Low | Overfitting | More data, a simpler model, regularisation |
| High | High | Good, or leaking | Check for leaks before you celebrate |
| Low | High | Suspicious | Look for a bug or an easy validation set |

![As a model becomes more flexible, training error keeps falling, and error on new data falls, then rises](../figures/complexity-curve.svg)

The gap between the two lines is overfitting. The best model is at the bottom of the red curve, not the blue one.

**Play with it:** [Make a model overfit](https://kmmehedihassan.github.io/ai-ml-career-path/play#overfitting)

## Check yourself

1. You fill missing ages with the average age of the whole dataset, then split. Is that leakage?
2. You tried 200 settings and picked the best validation score. Will the test score be the same?
3. Your first model scores 0.99. What do you do?

<details>
<summary>Answers</summary>

1. Yes, usually a small one. Compute the average from training rows only.
2. Probably a little lower. With 200 tries, the winner was partly lucky.
3. Look for leakage. Check the most important feature first.

</details>

**Practise:** [exercise 04](../exercises/starter/ex04_data_prep.py), then run the [tabular example](../examples/tabular_ml/README.md).

**Next:** [Lesson 5: From one tree to boosting](05-trees-and-boosting.md)
