import numpy as np
from helper import load

m = load("ex04_data_prep")


def test_split_is_aligned_and_complete():
    X = np.arange(20).reshape(10, 2)
    y = X[:, 0] * 10
    X_tr, X_te, y_tr, y_te = m.train_test_split(X, y, 0.3, seed=1)
    assert X_te.shape == (3, 2) and X_tr.shape == (7, 2)
    assert (y_tr == X_tr[:, 0] * 10).all() and (y_te == X_te[:, 0] * 10).all()
    assert sorted(np.concatenate([y_tr, y_te])) == sorted(y)


def test_split_repeats_with_seed():
    X = np.arange(50).reshape(50, 1)
    y = np.arange(50)
    a, b = m.train_test_split(X, y, seed=3), m.train_test_split(X, y, seed=3)
    assert all((p == q).all() for p, q in zip(a, b))
    assert not (a[0] == X[10:]).all(), "rows were not shuffled"


def test_scaler_uses_training_statistics():
    s = m.Standardizer().fit(np.array([[0.0, 5.0], [2.0, 5.0]]))
    out = s.transform(np.array([[3.0, 5.0]]))
    np.testing.assert_allclose(out, [[2.0, 0.0]])
