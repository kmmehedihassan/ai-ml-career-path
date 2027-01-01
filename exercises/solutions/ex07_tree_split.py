"""Exercise 07: how a decision tree picks a split."""

import numpy as np


def gini(y):
    """Return Gini impurity: 1 - sum(share_of_class ** 2). Empty input gives 0.0."""
    if len(y) == 0:
        return 0.0
    _, counts = np.unique(y, return_counts=True)
    return float(1 - np.sum((counts / len(y)) ** 2))


def best_split(x, y):
    """Find the best threshold for ONE numeric feature.

    Candidate thresholds are the midpoints between neighbouring distinct
    sorted values of x. Rows with x <= threshold go left. Return
    (threshold, impurity), where impurity is the size-weighted Gini of the two
    sides. On a tie keep the smallest threshold. Return (None, gini(y)) when x
    has only one distinct value.
    """
    values = np.unique(x)
    best = (None, gini(y))
    if len(values) < 2:
        return best
    best = (None, float("inf"))
    for t in (values[:-1] + values[1:]) / 2:
        left, right = y[x <= t], y[x > t]
        score = (len(left) * gini(left) + len(right) * gini(right)) / len(y)
        if score < best[1]:
            best = (float(t), score)
    return best
