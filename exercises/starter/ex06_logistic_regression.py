"""Exercise 06: logistic regression from scratch."""

import numpy as np


def sigmoid(z):
    """Return 1 / (1 + e^-z) for an array, without overflow for large |z|.

    Hint: clip z to a range such as [-500, 500] first.
    """
    raise NotImplementedError("your turn")


def log_loss(y_true, p, eps=1e-12):
    """Return mean binary cross-entropy. Clip p to [eps, 1 - eps] first."""
    raise NotImplementedError("your turn")


def fit(X, y, lr=0.5, steps=2000, l2=0.0):
    """Train with gradient descent from zeros and return (w, b).

    The loss is log_loss + l2 * sum(w ** 2). Do not regularise b.
    """
    raise NotImplementedError("your turn")


def predict(X, w, b, threshold=0.5):
    """Return an int array: 1 where the probability is >= threshold, else 0."""
    raise NotImplementedError("your turn")
