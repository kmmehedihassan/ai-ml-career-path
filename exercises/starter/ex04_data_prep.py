"""Exercise 04: splitting and scaling without leaking test data."""

import numpy as np


def train_test_split(X, y, test_ratio=0.2, seed=0):
    """Shuffle rows with the seed, then return X_train, X_test, y_train, y_test.

    The test set has round(len(X) * test_ratio) rows. X and y must stay aligned.
    """
    raise NotImplementedError("your turn")


class Standardizer:
    """Scale columns to mean 0 and standard deviation 1."""

    def fit(self, X):
        """Store the mean and std of each column, then return self.

        For a constant column store a std of 1, so transform never divides by 0.
        """
        raise NotImplementedError("your turn")

    def transform(self, X):
        """Scale X with the STORED statistics. Never recompute them here."""
        raise NotImplementedError("your turn")
