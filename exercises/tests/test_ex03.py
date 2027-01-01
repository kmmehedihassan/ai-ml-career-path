import pytest
from helper import load

m = load("ex03_metrics")
TRUE = [1, 1, 1, 0, 0, 0]
PRED = [1, 1, 0, 1, 0, 0]


def test_confusion():
    assert m.confusion_counts(TRUE, PRED) == (2, 1, 1, 2)


def test_precision_recall_f1():
    assert m.precision_recall_f1([1, 1, 1, 1, 0], [1, 1, 0, 0, 0]) == pytest.approx((1, 0.5, 2 / 3))


def test_zero_division():
    assert m.precision_recall_f1([1, 0], [0, 0]) == (0.0, 0.0, 0.0)


def test_auc():
    assert m.roc_auc([0, 0, 1, 1], [0.1, 0.4, 0.35, 0.8]) == pytest.approx(0.75)
    assert m.roc_auc([0, 1], [0.5, 0.5]) == pytest.approx(0.5)


def test_auc_needs_both_classes():
    with pytest.raises(ValueError):
        m.roc_auc([1, 1], [0.2, 0.3])
