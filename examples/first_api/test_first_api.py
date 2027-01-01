import expenses_api
import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def client(tmp_path, monkeypatch):
    """A fresh, empty file for each test, so tests can't affect each other."""
    monkeypatch.setattr(expenses_api, "FILE", tmp_path / "expenses.json")
    return TestClient(expenses_api.app)


def test_add_then_list(client):
    reply = client.post("/expenses", json={"item": "চা", "amount": 15, "category": "food"})
    assert reply.status_code == 201
    assert reply.json()["id"] == 1
    assert [e["item"] for e in client.get("/expenses").json()] == ["চা"]


def test_filter_and_totals(client):
    for item, amount, category in [("rice", 80, "food"), ("bus", 30, "transport"), ("egg", 12.5, "food")]:
        client.post("/expenses", json={"item": item, "amount": amount, "category": category})
    assert len(client.get("/expenses", params={"category": "food"}).json()) == 2
    assert client.get("/totals").json() == {"food": 92.5, "transport": 30}


@pytest.mark.parametrize("bad", [
    {"item": "", "amount": 5},
    {"item": "tea", "amount": -5},
    {"item": "tea", "amount": "a lot"},
    {"item": "tea"},
    {"item": "tea", "amount": 5, "category": "fun"},
    {"item": "tea", "amount": 5, "amuont": 6},
])
def test_bad_input_is_refused_and_not_saved(client, bad):
    assert client.post("/expenses", json=bad).status_code == 422
    assert client.get("/expenses").json() == []


def test_delete(client):
    client.post("/expenses", json={"item": "tea", "amount": 15})
    assert client.delete("/expenses/1").status_code == 204
    assert client.delete("/expenses/1").status_code == 404


def test_deleting_does_not_reuse_a_living_id(client):
    for item in ("a", "b"):
        client.post("/expenses", json={"item": item, "amount": 1})
    client.delete("/expenses/1")
    assert client.post("/expenses", json={"item": "c", "amount": 1}).json()["id"] == 3
