import pytest
from helper import load

m = load("ex18_ab_testing")


def test_normal_cdf():
    assert m.normal_cdf(0) == pytest.approx(0.5)
    assert m.normal_cdf(1.96) == pytest.approx(0.975, abs=1e-4)


def test_clear_win():
    lift, z, p = m.z_test(100, 1000, 150, 1000)
    assert lift == pytest.approx(0.05)
    assert z == pytest.approx(3.3806, abs=1e-3)
    assert p < 0.01


def test_same_lift_with_few_users_is_not_proof():
    _, _, p = m.z_test(10, 100, 15, 100)
    assert p > 0.05


def test_no_variation():
    assert m.z_test(0, 10, 0, 10) == (0, 0, 1)


def test_interval():
    low, high = m.confidence_interval(100, 1000, 150, 1000)
    assert 0 < low < 0.05 < high
    low, high = m.confidence_interval(10, 100, 15, 100)
    assert low < 0 < high


def test_sample_size():
    assert m.sample_size(0.5, 0.1) == 400
    assert m.sample_size(0.1, 0.01) == 14400
