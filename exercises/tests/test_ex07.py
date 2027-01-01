import numpy as np
import pytest
from helper import load

m = load("ex07_tree_split")


def test_gini():
    assert m.gini(np.array([1, 1, 1])) == pytest.approx(0)
    assert m.gini(np.array([0, 1])) == pytest.approx(0.5)
    assert m.gini(np.array([])) == 0.0


def test_perfect_split():
    assert m.best_split(np.array([3, 1, 10, 12]), np.array([0, 0, 1, 1])) == pytest.approx((6.5, 0))


def test_imperfect_split():
    t, score = m.best_split(np.array([1, 2, 3, 4]), np.array([0, 1, 1, 1]))
    assert (t, score) == pytest.approx((1.5, 0))
    t, score = m.best_split(np.array([1, 2, 3, 4]), np.array([0, 1, 0, 1]))
    assert (t, score) == pytest.approx((1.5, 1 / 3))


def test_constant_feature():
    t, score = m.best_split(np.array([2, 2]), np.array([0, 1]))
    assert t is None and score == pytest.approx(0.5)
