import numpy as np
import pytest
from helper import load

m = load("ex11_retrieval")


def test_top_k_is_cosine():
    docs = np.array([[100.0, 100.0], [1.0, 0.1], [0.0, 1.0]])
    assert list(m.top_k(np.array([1.0, 0.0]), docs, 2)) == [1, 0]


def test_rrf():
    assert m.reciprocal_rank_fusion([["a", "b", "c"], ["b", "d"]]) == ["b", "a", "d", "c"]
    assert m.reciprocal_rank_fusion([["b"], ["a"]]) == ["a", "b"]


def test_recall():
    assert m.recall_at_k([5, 1, 9], {1, 2}, 2) == pytest.approx(0.5)
    assert m.recall_at_k([5, 1, 9], {1, 2}, 1) == 0
    assert m.recall_at_k([1], set(), 1) == 0


def test_reciprocal_rank():
    assert m.reciprocal_rank([5, 1, 9], {1, 9}) == pytest.approx(0.5)
    assert m.reciprocal_rank([5], {1}) == 0
