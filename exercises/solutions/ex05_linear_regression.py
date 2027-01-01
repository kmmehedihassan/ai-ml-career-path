"""Exercise 05: linear regression trained with gradient descent."""

import numpy as np


def mse(y_true, y_pred):
    """Return the mean squared error."""
    return float(np.mean((y_true - y_pred) ** 2))


def gradients(X, y, w, b):
    """Return (dw, db), the gradients of MSE for predictions X @ w + b.

    X has shape (n, d), w has shape (d,), b is a number.
    """
    error = X @ w + b - y
    return 2 / len(X) * X.T @ error, 2 * float(np.mean(error))


def fit(X, y, lr=0.1, steps=1000):
    """Start from zeros, run gradient descent, return (w, b)."""
    w, b = np.zeros(X.shape[1]), 0.0
    for _ in range(steps):
        dw, db = gradients(X, y, w, b)
        w = w - lr * dw
        b = b - lr * db
    return w, b
