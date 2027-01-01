"""Exercise 18: did version B really do better, or was it luck?"""

import math


def normal_cdf(z):
    """Return P(Z <= z) for a standard normal. Hint: math.erf."""
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def z_test(wins_a, n_a, wins_b, n_b):
    """Two-proportion z-test. Return (lift, z, two-sided p-value).

    lift = rate_b - rate_a. Use the pooled rate p = all wins / all users, and
    standard error sqrt(p * (1 - p) * (1 / n_a + 1 / n_b)). If the standard
    error is 0, return z = 0.0 and p-value = 1.0.
    """
    lift = wins_b / n_b - wins_a / n_a
    p = (wins_a + wins_b) / (n_a + n_b)
    se = math.sqrt(p * (1 - p) * (1 / n_a + 1 / n_b))
    if se == 0:
        return lift, 0.0, 1.0
    z = lift / se
    return lift, z, 2 * (1 - normal_cdf(abs(z)))


def confidence_interval(wins_a, n_a, wins_b, n_b, z=1.96):
    """Return (low, high), a 95% interval for the lift.

    Here the standard error is NOT pooled:
    sqrt(pa * (1 - pa) / n_a + pb * (1 - pb) / n_b)
    """
    pa, pb = wins_a / n_a, wins_b / n_b
    se = math.sqrt(pa * (1 - pa) / n_a + pb * (1 - pb) / n_b)
    return pb - pa - z * se, pb - pa + z * se


def sample_size(base_rate, min_lift):
    """Return users needed PER GROUP, rounded up.

    For 5% significance and 80% power use this common approximation:
    16 * p * (1 - p) / min_lift ** 2, with p = base_rate.
    """
    # Round first so floating-point noise cannot add an extra user.
    return math.ceil(round(16 * base_rate * (1 - base_rate) / min_lift ** 2, 6))
