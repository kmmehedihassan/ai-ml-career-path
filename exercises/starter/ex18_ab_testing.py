"""Exercise 18: did version B really do better, or was it luck?"""

import math


def normal_cdf(z):
    """Return P(Z <= z) for a standard normal. Hint: math.erf."""
    raise NotImplementedError("your turn")


def z_test(wins_a, n_a, wins_b, n_b):
    """Two-proportion z-test. Return (lift, z, two-sided p-value).

    lift = rate_b - rate_a. Use the pooled rate p = all wins / all users, and
    standard error sqrt(p * (1 - p) * (1 / n_a + 1 / n_b)). If the standard
    error is 0, return z = 0.0 and p-value = 1.0.
    """
    raise NotImplementedError("your turn")


def confidence_interval(wins_a, n_a, wins_b, n_b, z=1.96):
    """Return (low, high), a 95% interval for the lift.

    Here the standard error is NOT pooled:
    sqrt(pa * (1 - pa) / n_a + pb * (1 - pb) / n_b)
    """
    raise NotImplementedError("your turn")


def sample_size(base_rate, min_lift):
    """Return users needed PER GROUP, rounded up.

    For 5% significance and 80% power use this common approximation:
    16 * p * (1 - p) / min_lift ** 2, with p = base_rate.
    """
    raise NotImplementedError("your turn")
