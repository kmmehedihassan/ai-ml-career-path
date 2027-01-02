from fastapi.testclient import TestClient
from server import app

client = TestClient(app)


def test_it_answers():
    answer = client.post("/chat", json={"text": "When are you open?"})
    assert answer.status_code == 200
    assert answer.text.startswith("We are open from 9 to 18")


def test_it_admits_what_it_does_not_know():
    assert "I don't know" in client.post("/chat", json={"text": "Who won the match?"}).text


def test_empty_and_endless_questions_are_refused():
    assert client.post("/chat", json={"text": ""}).status_code == 422
    assert client.post("/chat", json={"text": "a" * 501}).status_code == 422


def test_trouble_is_said_clearly():
    answer = client.post("/chat", json={"text": "please crash"})
    assert answer.status_code == 503
    assert "Try again" in answer.json()["detail"]


def test_the_page_is_there():
    assert "Ask the shop" in client.get("/").text
    assert "fetch" in client.get("/chat.js").text
