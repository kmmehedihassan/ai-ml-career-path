"""Exercise 06: logistic regression from scratch."""

import numpy as np


def sigmoid(z):
    """Return 1 / (1 + e^-z) for an array, without overflow for large |z|.

    Hint: clip z to a range such as [-500, 500] first.
    """
    return 1 / (1 + np.exp(-np.clip(z, -500, 500)))


def log_loss(y_true, p, eps=1e-12):
    """Return mean binary cross-entropy. Clip p to [eps, 1 - eps] first."""
    p = np.clip(p, eps, 1 - eps)
    return float(-np.mean(y_true * np.log(p) + (1 - y_true) * np.log(1 - p)))


def fit(X, y, lr=0.5, steps=2000, l2=0.0):
    """Train with gradient descent from zeros and return (w, b).

    The loss is log_loss + l2 * sum(w ** 2). Do not regularise b.
    """
    w, b = np.zeros(X.shape[1]), 0.0
    for _ in range(steps):
        error = sigmoid(X @ w + b) - y
        w = w - lr * (X.T @ error / len(X) + 2 * l2 * w)
        b = b - lr * float(np.mean(error))
    return w, b


def predict(X, w, b, threshold=0.5):
    """Return an int array: 1 where the probability is >= threshold, else 0."""
    return (sigmoid(X @ w + b) >= threshold).astype(int)
