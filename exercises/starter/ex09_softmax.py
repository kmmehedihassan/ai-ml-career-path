"""Exercise 09: softmax and cross-entropy, the output layer of an LLM."""

import numpy as np


def softmax(logits, temperature=1.0):
    """Return softmax over the last axis, after dividing by temperature.

    Subtract the row maximum first so large logits do not overflow.
    """
    raise NotImplementedError("your turn")


def cross_entropy(logits, targets):
    """Return mean cross-entropy. logits: (n, classes). targets: (n,) class ids."""
    raise NotImplementedError("your turn")


def cross_entropy_grad(logits, targets):
    """Return the gradient of cross_entropy with respect to logits.

    It is beautifully simple: (softmax(logits) - one_hot(targets)) / n
    """
    raise NotImplementedError("your turn")
