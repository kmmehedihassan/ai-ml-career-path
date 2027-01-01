"""An honest tabular ML project in one file: which customers will leave?

    python churn.py

The data is generated below, so the true pattern is known and anyone can run
it. One column is a trap: it is filled in only after a customer has left.
"""

import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, roc_auc_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

import pandas as pd

NUMERIC = ["months", "monthly_fee", "support_calls"]
CATEGORICAL = ["contract"]
COST_MISSED, COST_OFFER = 100, 15  # losing a customer, versus a discount


def make_data(n=4000, seed=0):
    """Return (X, y). About one customer in five leaves."""
    rng = np.random.default_rng(seed)
    X = pd.DataFrame({
        "months": rng.integers(1, 73, n).astype(float),
        "monthly_fee": rng.normal(50, 15, n).clip(10, 120),
        "support_calls": rng.poisson(1.5, n).astype(float),
        "contract": rng.choice(["monthly", "yearly"], n, p=[0.6, 0.4]),
    })
    logit = (-2.9 - 0.03 * X["months"] + 0.02 * X["monthly_fee"]
             + 0.45 * X["support_calls"] + 1.0 * (X["contract"] == "monthly"))
    y = (rng.random(n) < 1 / (1 + np.exp(-logit))).astype(int)
    # The trap: staff fill this in when a customer cancels.
    X["exit_calls"] = np.where(y == 1, rng.poisson(2, n), 0)
    # Real data has gaps.
    X.loc[rng.random(n) < 0.05, "monthly_fee"] = np.nan
    return X, y.to_numpy()


def make_model(estimator, extra=()):
    """Keep preprocessing inside the pipeline, so it only learns from training rows."""
    prepare = ColumnTransformer([
        ("numbers", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()),
         NUMERIC + list(extra)),
        ("categories", OneHotEncoder(handle_unknown="ignore", sparse_output=False), CATEGORICAL),
    ])
    return make_pipeline(prepare, estimator)


def cost(y, p, threshold):
    """Money lost if we send an offer to everyone scoring at or above threshold.

    Simplification: every offer works. Check that in real life.
    """
    offered = p >= threshold
    return int(COST_OFFER * offered.sum() + COST_MISSED * ((y == 1) & ~offered).sum())


def best_threshold(y, p):
    """Return the cheapest threshold on this data."""
    return float(min(np.linspace(0, 1, 101), key=lambda t: cost(y, p, t)))


def main():
    X, y = make_data()
    X_rest, X_test, y_rest, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=0)
    X_train, X_val, y_train, y_val = train_test_split(
        X_rest, y_rest, test_size=0.25, stratify=y_rest, random_state=0)
    print(f"{len(X)} customers, {y.mean():.0%} left\n")

    models = {
        "baseline (no skill)": make_model(DummyClassifier(strategy="prior")),
        "logistic regression": make_model(LogisticRegression()),
        "gradient boosting": make_model(HistGradientBoostingClassifier(random_state=0)),
        "with the leaky column": make_model(LogisticRegression(), extra=["exit_calls"]),
    }
    print("5-fold average precision on training data")
    for name, model in models.items():
        s = cross_val_score(model, X_train, y_train, cv=5, scoring="average_precision")
        print(f"  {name:24}{s.mean():.2f} ± {s.std():.2f}")

    model = models["logistic regression"].fit(X_train, y_train)
    threshold = best_threshold(y_val, model.predict_proba(X_val)[:, 1])
    p = model.predict_proba(X_test)[:, 1]
    print("\nFinal check on the test set, used once")
    print(f"  average precision        {average_precision_score(y_test, p):.2f}")
    print(f"  ROC AUC                  {roc_auc_score(y_test, p):.2f}")
    print(f"  threshold from validation {threshold:.2f}")
    print(f"  cost, offer to nobody    {cost(y_test, p, 1.01)}")
    print(f"  cost, offer to everyone  {cost(y_test, p, 0)}")
    print(f"  cost, using 0.50         {cost(y_test, p, 0.5)}")
    print(f"  cost, chosen threshold   {cost(y_test, p, threshold)}")

    print("\nWhere is it weak? Average precision by group")
    for contract in ("monthly", "yearly"):
        rows = (X_test["contract"] == contract).to_numpy()
        ap = average_precision_score(y_test[rows], p[rows])
        print(f"  {contract:10}{ap:.2f}   ({y_test[rows].mean():.0%} of {rows.sum()} left)")


if __name__ == "__main__":
    main()
