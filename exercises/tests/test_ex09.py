import numpy as np
import pytest
from helper import load

m = load("ex09_softmax")


def test_softmax():
    p = m.softmax(np.array([[1000.0, 1000.0], [0.0, np.log(3)]]))
    np.testing.assert_allclose(p, [[0.5, 0.5], [0.25, 0.75]])


def test_temperature():
    z = np.array([[1.0, 2.0]])
    assert m.softmax(z, 0.1).max() > m.softmax(z, 1.0).max() > m.softmax(z, 10.0).max()


def test_cross_entropy():
    assert m.cross_entropy(np.zeros((2, 4)), np.array([0, 3])) == pytest.approx(np.log(4))


def test_gradient():
    rng = np.random.default_rng(0)
    z, t = rng.normal(size=(3, 4)), np.array([0, 2, 3])
    g, h = m.cross_entropy_grad(z.copy(), t), 1e-6
    for i in np.ndindex(z.shape):
        up, down = z.copy(), z.copy()
        up[i] += h
        down[i] -= h
        assert g[i] == pytest.approx((m.cross_entropy(up, t) - m.cross_entropy(down, t)) / (2 * h), abs=1e-5)
