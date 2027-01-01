"""Train a small delivery-time model and save it as plain JSON.

    python train_model.py

JSON and not pickle: a pickle file can run code when it is loaded, and it
breaks between library versions. For a linear model, the weights are enough.
"""

import json
from pathlib import Path

import numpy as np

MODEL_FILE = Path(__file__).resolve().parent / "model.json"
FEATURES = ["distance_km", "items", "is_raining"]


def make_data(n=2000, seed=0):
    """Made-up deliveries: 10 min base, 4 per km, 1.5 per item, 8 if raining."""
    rng = np.random.default_rng(seed)
    X = np.column_stack([rng.uniform(0.5, 15, n), rng.integers(1, 11, n), rng.integers(0, 2, n)])
    y = 10 + X @ np.array([4, 1.5, 8]) + rng.normal(0, 3, n)
    return X, y


def main():
    X, y = make_data()
    X_train, X_test, y_train, y_test = X[:1600], X[1600:], y[:1600], y[1600:]
    with_ones = np.column_stack([X_train, np.ones(len(X_train))])
    *weights, bias = np.linalg.lstsq(with_ones, y_train, rcond=None)[0]
    mae = np.abs(X_test @ np.array(weights) + bias - y_test).mean()
    baseline = np.abs(y_train.mean() - y_test).mean()
    model = {
        "version": "1.0.0",
        "features": FEATURES,
        "weights": [round(float(w), 4) for w in weights],
        "bias": round(float(bias), 4),
        "test_mae_minutes": round(float(mae), 2),
        "baseline_mae_minutes": round(float(baseline), 2),
    }
    MODEL_FILE.write_text(json.dumps(model, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(model, indent=2))


if __name__ == "__main__":
    main()
