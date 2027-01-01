"""Exercise 17: notice when production data stops looking like training data."""

import numpy as np


def bin_shares(values, edges):
    """Return the share of values in each bin.

    edges are the INNER cut points, sorted. With m edges there are m + 1 bins:
    below the first edge, between edges, and from the last edge upward. A value
    equal to an edge goes in the bin above it. Hint: np.digitize.
    """
    bins = np.digitize(values, edges)
    return np.bincount(bins, minlength=len(edges) + 1) / len(values)


def psi(reference, current, n_bins=10, eps=1e-4):
    """Return the Population Stability Index between two samples.

    1. Inner edges are the quantiles of REFERENCE that give n_bins equal bins.
    2. Get the bin shares of both samples and raise any share below eps to eps.
    3. Return the sum of (current - reference) * ln(current / reference).

    A common rule of thumb, not a law: below 0.1 stable, 0.1 to 0.25 look
    closer, above 0.25 a large shift.
    """
    edges = np.quantile(reference, np.linspace(0, 1, n_bins + 1)[1:-1])
    r = np.maximum(bin_shares(reference, edges), eps)
    c = np.maximum(bin_shares(current, edges), eps)
    return float(np.sum((c - r) * np.log(c / r)))
