import pytest
from helper import load

m = load("ex12_agent_loop")
TOOLS = {"add": lambda a, b: a + b}


def scripted(*replies):
    """A fake model that plays back replies and records what it was shown."""
    queue, seen = list(replies), []

    def model(messages):
        seen.append([dict(x) for x in messages])
        return queue.pop(0)

    model.seen = seen
    return model


def call(name, **args):
    return {"type": "tool", "name": name, "args": args}


DONE = {"type": "final", "content": "done"}


def test_uses_tool_then_answers():
    model = scripted(call("add", a=2, b=3), DONE)
    assert m.run_agent(model, TOOLS, "2+3?") == "done"
    assert model.seen[0] == [{"role": "user", "content": "2+3?"}]
    assert model.seen[1][1]["role"] == "assistant"
    assert model.seen[1][2] == {"role": "tool", "name": "add", "content": "5"}


def test_unknown_tool_is_reported():
    model = scripted(call("fly"), DONE)
    m.run_agent(model, TOOLS, "x")
    assert model.seen[1][-1]["content"] == "error: unknown tool fly"


def test_tool_crash_is_reported():
    def broken():
        raise ValueError("disk full")

    model = scripted(call("broken"), DONE)
    assert m.run_agent(model, {"broken": broken}, "x") == "done"
    assert model.seen[1][-1]["content"] == "error: disk full"


def test_infinite_loop_is_stopped():
    calls = []

    def stuck(messages):
        calls.append(1)
        return call("add", a=1, b=1)

    with pytest.raises(RuntimeError):
        m.run_agent(stuck, TOOLS, "x", max_steps=3)
    assert len(calls) == 3
