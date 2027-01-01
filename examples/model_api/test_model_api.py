import pytest
from fastapi.testclient import TestClient

from app import MODEL, app

client = TestClient(app)
GOOD = {"distance_km": 5, "items": 2, "is_raining": False}


def test_health():
    assert client.get("/health").json() == {"status": "ok", "model_version": MODEL["version"]}


def test_prediction_is_sensible():
    response = client.post("/predict", json=GOOD)
    assert response.status_code == 200
    assert response.json()["minutes"] == pytest.approx(33, abs=1)  # 10 + 4*5 + 1.5*2
    assert response.headers["X-Request-ID"]


@pytest.mark.parametrize("change", [{"distance_km": 10}, {"items": 9}, {"is_raining": True}])
def test_harder_deliveries_take_longer(change):
    """Behaviour tests catch a wrong model that returns tidy numbers."""
    easy = client.post("/predict", json=GOOD).json()["minutes"]
    assert client.post("/predict", json={**GOOD, **change}).json()["minutes"] > easy


@pytest.mark.parametrize("change", [
    {"distance_km": -1}, {"distance_km": 500}, {"items": 0}, {"items": "many"}, {"colour": "red"},
])
def test_bad_input_is_refused(change):
    assert client.post("/predict", json={**GOOD, **change}).status_code == 422


def test_missing_field_is_named():
    response = client.post("/predict", json={"items": 2, "is_raining": False})
    assert response.status_code == 422
    assert "distance_km" in response.text


def test_model_beats_the_baseline():
    assert MODEL["test_mae_minutes"] < MODEL["baseline_mae_minutes"] / 2
