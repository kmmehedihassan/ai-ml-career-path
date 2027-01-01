"""Exercise 08: k-means clustering."""

import numpy as np


def assign(X, centers):
    """Return, for each row of X, the index of its nearest center."""
    raise NotImplementedError("your turn")


def update(X, labels, centers):
    """Return new centers: the mean of each cluster's points.

    Keep the old center when a cluster has no points.
    """
    raise NotImplementedError("your turn")


def kmeans(X, initial_centers, max_steps=100):
    """Repeat assign and update until centers stop moving.

    Return (centers, labels).
    """
    raise NotImplementedError("your turn")
