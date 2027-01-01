"""Exercise 10: scaled dot-product attention, the core of the transformer."""

import numpy as np


def causal_mask(n):
    """Return an (n, n) boolean array, True where row i MAY look at column j.

    A token may look at itself and earlier tokens only.
    """
    return np.tril(np.ones((n, n), dtype=bool))


def attention(Q, K, V, mask=None):
    """Return (output, weights).

    Q: (q, d), K: (k, d), V: (k, v). scores = Q @ K.T / sqrt(d). Where mask is
    False, set the score to -inf BEFORE the softmax. Each row of weights must
    sum to 1. output = weights @ V.
    """
    scores = Q @ K.T / np.sqrt(K.shape[-1])
    if mask is not None:
        scores = np.where(mask, scores, -np.inf)
    scores = scores - scores.max(axis=-1, keepdims=True)
    weights = np.exp(scores)
    weights = weights / weights.sum(axis=-1, keepdims=True)
    return weights @ V, weights
