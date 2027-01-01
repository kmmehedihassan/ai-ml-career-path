"""Exercise 07: how a decision tree picks a split."""

import numpy as np


def gini(y):
    """Return Gini impurity: 1 - sum(share_of_class ** 2). Empty input gives 0.0."""
    raise NotImplementedError("your turn")


def best_split(x, y):
    """Find the best threshold for ONE numeric feature.

    Candidate thresholds are the midpoints between neighbouring distinct
    sorted values of x. Rows with x <= threshold go left. Return
    (threshold, impurity), where impurity is the size-weighted Gini of the two
    sides. On a tie keep the smallest threshold. Return (None, gini(y)) when x
    has only one distinct value.
    """
    raise NotImplementedError("your turn")
