import numpy as np
import pytest
from helper import load

m = load("ex06_logistic_regression")


def data():
    X = np.random.default_rng(0).normal(size=(300, 2))
    return X, (X[:, 0] + X[:, 1] > 0).astype(int)


def test_sigmoid():
    with np.errstate(over="raise"):
        np.testing.assert_allclose(m.sigmoid(np.array([-1e4, 0, 1e4])), [0, 0.5, 1], atol=1e-9)


def test_log_loss():
    assert m.log_loss(np.array([1, 0]), np.array([0.5, 0.5])) == pytest.approx(np.log(2))
    assert np.isfinite(m.log_loss(np.array([1]), np.array([0.0])))


def test_learns():
    X, y = data()
    w, b = m.fit(X, y)
    assert (m.predict(X, w, b) == y).mean() > 0.97


def test_l2_shrinks_weights():
    X, y = data()
    plain, _ = m.fit(X, y)
    shrunk, _ = m.fit(X, y, l2=0.1)
    assert np.linalg.norm(shrunk) < np.linalg.norm(plain)


def test_threshold():
    X = np.array([[0.0]])
    assert m.predict(X, np.array([1.0]), 0.0, threshold=0.5).tolist() == [1]
    assert m.predict(X, np.array([1.0]), 0.0, threshold=0.6).tolist() == [0]
