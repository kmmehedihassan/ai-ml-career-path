import json

import pytest
from helper import load

m = load("ex20_structured_output")
GOOD = {"supplier": "Dhaka Paper", "items": [{"quantity": 2, "price": 1.5}], "total": 3.0}


def test_extract_from_chatty_reply():
    assert m.extract_json('Sure!\n```json\n{"a": {"b": 1}}\n```\nAnything else?') == {"a": {"b": 1}}
    assert m.extract_json('use {braces} like {"a": 1}') == {"a": 1}


@pytest.mark.parametrize("reply", ["no json", "", '{"a": '])
def test_extract_fails_loudly(reply):
    with pytest.raises(ValueError):
        m.extract_json(reply)


def test_good_invoice():
    assert m.check_invoice(GOOD) == []


@pytest.mark.parametrize("change,problem", [
    ({"supplier": "  "}, "supplier is missing"),
    ({"items": []}, "items are missing"),
    ({"total": 30.0}, "total does not match items"),
    ({"total": "3.0"}, "total does not match items"),
    ({"total": None}, "total does not match items"),
])
def test_bad_invoice(change, problem):
    assert m.check_invoice({**GOOD, **change}) == [problem]


def test_model_is_told_what_to_fix():
    prompts = []
    replies = ["oops", json.dumps({**GOOD, "total": 9}), json.dumps(GOOD)]

    def model(prompt):
        prompts.append(prompt)
        return replies[len(prompts) - 1]

    assert m.ask_until_valid(model, "Read this") == GOOD
    assert prompts[0] == "Read this"
    assert prompts[1].startswith("Read this\nFix this: ")
    assert prompts[2] == "Read this\nFix this: total does not match items"


def test_gives_up():
    calls = []
    with pytest.raises(RuntimeError):
        m.ask_until_valid(lambda p: calls.append(p) or "nope", "x", max_tries=2)
    assert len(calls) == 2
