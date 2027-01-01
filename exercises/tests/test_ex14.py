import math

import pytest
from helper import load

m = load("ex14_autograd")
V = m.Value


def test_add_and_multiply():
    a, b = V(2), V(-3)
    out = a * b + 4
    out.backward()
    assert (out.data, a.grad, b.grad) == (-2, -3, 2)


def test_reused_value_adds_gradients():
    a = V(3)
    out = a * a + a
    out.backward()
    assert (out.data, a.grad) == (12, 7)


def test_shared_node_runs_after_all_its_users():
    a = V(2)
    b = a * 3
    out = b * b + b
    out.backward()
    assert a.grad == pytest.approx(39)


def test_neuron_matches_finite_differences():
    def neuron(w, x, b):
        return math.tanh(w * x + b)

    w, x, b = V(0.5), V(-1.2), V(0.3)
    (w * x + b).tanh().backward()
    h = 1e-6
    assert w.grad == pytest.approx((neuron(0.5 + h, -1.2, 0.3) - neuron(0.5 - h, -1.2, 0.3)) / (2 * h), abs=1e-6)
    assert x.grad == pytest.approx((neuron(0.5, -1.2 + h, 0.3) - neuron(0.5, -1.2 - h, 0.3)) / (2 * h), abs=1e-6)


def test_it_can_learn():
    w = V(0.0)
    for _ in range(50):
        error = w * 2 + (-6)
        loss = error * error
        w.grad = 0.0
        loss.backward()
        w.data -= 0.05 * w.grad
    assert w.data == pytest.approx(3, abs=1e-3)
