import numpy as np
import pytest
from helper import load

m = load("ex17_drift")
RNG = np.random.default_rng(0)
REF = RNG.normal(size=5000)


def test_bin_shares():
    np.testing.assert_allclose(m.bin_shares(np.array([0, 1, 1, 5]), [1, 3]), [0.25, 0.5, 0.25])
    np.testing.assert_allclose(m.bin_shares(np.array([0, 0]), [1, 3]), [1, 0, 0])


def test_same_data_has_no_drift():
    assert m.psi(REF, REF) == pytest.approx(0)


def test_similar_sample_is_stable():
    assert m.psi(REF, RNG.normal(size=5000)) < 0.1


def test_shift_is_detected():
    small, big = m.psi(REF, REF + 0.3), m.psi(REF, REF + 1.0)
    assert 0 < small < big
    assert big > 0.25


def test_empty_bins_do_not_crash():
    assert np.isfinite(m.psi(REF, np.full(100, 50.0)))
