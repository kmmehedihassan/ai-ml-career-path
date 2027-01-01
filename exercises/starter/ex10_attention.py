"""Exercise 10: scaled dot-product attention, the core of the transformer."""

import numpy as np


def causal_mask(n):
    """Return an (n, n) boolean array, True where row i MAY look at column j.

    A token may look at itself and earlier tokens only.
    """
    raise NotImplementedError("your turn")


def attention(Q, K, V, mask=None):
    """Return (output, weights).

    Q: (q, d), K: (k, d), V: (k, v). scores = Q @ K.T / sqrt(d). Where mask is
    False, set the score to -inf BEFORE the softmax. Each row of weights must
    sum to 1. output = weights @ V.
    """
    raise NotImplementedError("your turn")
