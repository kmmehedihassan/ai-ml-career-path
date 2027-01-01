import numpy as np
from helper import load

m = load("ex10_attention")


def test_mask():
    assert m.causal_mask(3).tolist() == [[True, False, False], [True, True, False], [True, True, True]]


def test_attention_values():
    Q = np.array([[1.0, 0.0]])
    K = np.array([[1.0, 0.0], [0.0, 1.0]])
    out, w = m.attention(Q, K, np.array([[10.0], [20.0]]))
    a = np.exp(1 / np.sqrt(2))
    np.testing.assert_allclose(w, [[a / (a + 1), 1 / (a + 1)]])
    np.testing.assert_allclose(out, w @ [[10.0], [20.0]])


def test_future_is_invisible():
    X = np.random.default_rng(0).normal(size=(4, 8))
    out, w = m.attention(X, X, X, m.causal_mask(4))
    np.testing.assert_allclose(w.sum(axis=1), 1)
    assert np.allclose(np.triu(w, 1), 0)
    changed = X.copy()
    changed[3] += 5
    out2, _ = m.attention(changed, changed, changed, m.causal_mask(4))
    np.testing.assert_allclose(out[:3], out2[:3])
