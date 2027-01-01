"""Exercise 08: k-means clustering."""

import numpy as np


def assign(X, centers):
    """Return, for each row of X, the index of its nearest center."""
    distances = ((X[:, None, :] - centers[None, :, :]) ** 2).sum(axis=2)
    return distances.argmin(axis=1)


def update(X, labels, centers):
    """Return new centers: the mean of each cluster's points.

    Keep the old center when a cluster has no points.
    """
    new = centers.astype(float).copy()
    for k in range(len(centers)):
        members = X[labels == k]
        if len(members):
            new[k] = members.mean(axis=0)
    return new


def kmeans(X, initial_centers, max_steps=100):
    """Repeat assign and update until centers stop moving.

    Return (centers, labels).
    """
    centers = initial_centers.astype(float)
    for _ in range(max_steps):
        new = update(X, assign(X, centers), centers)
        if np.allclose(new, centers):
            break
        centers = new
    return centers, assign(X, centers)
