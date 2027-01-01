"""Exercise 05: linear regression trained with gradient descent."""

import numpy as np


def mse(y_true, y_pred):
    """Return the mean squared error."""
    raise NotImplementedError("your turn")


def gradients(X, y, w, b):
    """Return (dw, db), the gradients of MSE for predictions X @ w + b.

    X has shape (n, d), w has shape (d,), b is a number.
    """
    raise NotImplementedError("your turn")


def fit(X, y, lr=0.1, steps=1000):
    """Start from zeros, run gradient descent, return (w, b)."""
    raise NotImplementedError("your turn")
