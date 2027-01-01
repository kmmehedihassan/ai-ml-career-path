import numpy as np
import pytest
from helper import load

m = load("ex05_linear_regression")


def test_mse():
    assert m.mse(np.array([1.0, 2.0]), np.array([1.0, 4.0])) == pytest.approx(2.0)


def test_gradients_match_finite_differences():
    rng = np.random.default_rng(0)
    X, y, w, b = rng.normal(size=(8, 3)), rng.normal(size=8), rng.normal(size=3), 0.3
    dw, db = m.gradients(X, y, w, b)
    h = 1e-6

    def loss(w_, b_):
        return np.mean((X @ w_ + b_ - y) ** 2)

    numeric = [(loss(w + h * e, b) - loss(w - h * e, b)) / (2 * h) for e in np.eye(3)]
    np.testing.assert_allclose(dw, numeric, atol=1e-5)
    assert db == pytest.approx((loss(w, b + h) - loss(w, b - h)) / (2 * h), abs=1e-5)


def test_fit_recovers_line():
    X = np.random.default_rng(1).normal(size=(200, 2))
    w, b = m.fit(X, X @ np.array([2.0, -3.0]) + 1.0)
    np.testing.assert_allclose(w, [2, -3], atol=1e-3)
    assert b == pytest.approx(1, abs=1e-3)
