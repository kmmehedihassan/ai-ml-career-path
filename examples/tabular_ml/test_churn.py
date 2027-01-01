import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score

from churn import best_threshold, cost, make_data, make_model


def test_cost_by_hand():
    y, p = np.array([1, 1, 0, 0]), np.array([0.9, 0.2, 0.8, 0.1])
    assert cost(y, p, 0.5) == 15 * 2 + 100


def test_best_threshold_is_never_worse_than_the_default():
    rng = np.random.default_rng(0)
    y, p = rng.integers(0, 2, 200), rng.random(200)
    assert cost(y, p, best_threshold(y, p)) <= cost(y, p, 0.5)


def test_model_beats_no_skill_and_survives_surprises():
    X, y = make_data(2000)
    model = make_model(LogisticRegression()).fit(X[:1500], y[:1500])
    p = model.predict_proba(X[1500:])[:, 1]
    assert average_precision_score(y[1500:], p) > 1.5 * y[1500:].mean()

    row = X.iloc[[0]].assign(contract="weekly", monthly_fee=np.nan)  # never seen, and missing
    assert 0 <= model.predict_proba(row)[0, 1] <= 1
