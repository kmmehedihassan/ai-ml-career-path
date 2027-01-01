import numpy as np
from helper import load

m = load("ex08_kmeans")
X = np.array([[0.0, 0], [0, 2], [10, 0], [10, 2]])


def test_assign():
    assert m.assign(X, np.array([[0.0, 0], [10, 0]])).tolist() == [0, 0, 1, 1]


def test_empty_cluster_keeps_center():
    centers = np.array([[0.0, 0], [99, 99]])
    out = m.update(X, np.zeros(4, dtype=int), centers)
    np.testing.assert_allclose(out, [[5, 1], [99, 99]])


def test_converges():
    centers, labels = m.kmeans(X, np.array([[1, 1], [8, 1]]))
    np.testing.assert_allclose(centers, [[0, 1], [10, 1]])
    assert labels.tolist() == [0, 0, 1, 1]
