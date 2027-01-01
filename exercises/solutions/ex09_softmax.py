"""Exercise 09: softmax and cross-entropy, the output layer of an LLM."""

import numpy as np


def softmax(logits, temperature=1.0):
    """Return softmax over the last axis, after dividing by temperature.

    Subtract the row maximum first so large logits do not overflow.
    """
    z = logits / temperature
    z = z - z.max(axis=-1, keepdims=True)
    e = np.exp(z)
    return e / e.sum(axis=-1, keepdims=True)


def cross_entropy(logits, targets):
    """Return mean cross-entropy. logits: (n, classes). targets: (n,) class ids."""
    z = logits - logits.max(axis=-1, keepdims=True)
    log_p = z - np.log(np.exp(z).sum(axis=-1, keepdims=True))
    return float(-log_p[np.arange(len(targets)), targets].mean())


def cross_entropy_grad(logits, targets):
    """Return the gradient of cross_entropy with respect to logits.

    It is beautifully simple: (softmax(logits) - one_hot(targets)) / n
    """
    grad = softmax(logits)
    grad[np.arange(len(targets)), targets] -= 1
    return grad / len(targets)
