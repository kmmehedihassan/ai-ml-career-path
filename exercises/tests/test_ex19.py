import pytest
from helper import load

m = load("ex19_reliability")


class Flaky:
    def __init__(self, *outcomes):
        self.outcomes, self.calls = list(outcomes), 0

    def __call__(self):
        self.calls += 1
        result = self.outcomes.pop(0)
        if isinstance(result, Exception):
            raise result
        return result


def test_retries_with_growing_waits():
    waits, fn = [], Flaky(TimeoutError(), TimeoutError(), "ok")
    assert m.retry(fn, sleep=waits.append) == "ok"
    assert waits == [1, 2]


def test_gives_up_without_a_last_sleep():
    waits, fn = [], Flaky(*[TimeoutError()] * 3)
    with pytest.raises(TimeoutError):
        m.retry(fn, sleep=waits.append)
    assert (fn.calls, len(waits)) == (3, 2)


def test_other_errors_are_not_retried():
    fn = Flaky(ValueError("bad request"), "ok")
    with pytest.raises(ValueError):
        m.retry(fn, sleep=lambda s: None)
    assert fn.calls == 1


@pytest.fixture
def cache():
    now = [0.0]
    c = m.TTLCache(max_size=2, ttl=10, clock=lambda: now[0])
    c.now = now
    return c


def test_expiry(cache):
    cache.set("a", 1)
    cache.now[0] = 9
    assert cache.get("a") == 1
    cache.now[0] = 10
    assert cache.get("a", "gone") == "gone"
    assert len(cache) == 0


def test_least_recently_used_is_dropped(cache):
    cache.set("a", 1)
    cache.set("b", 2)
    cache.get("a")
    cache.set("c", 3)
    assert (cache.get("a"), cache.get("b"), cache.get("c")) == (1, None, 3)


def test_updating_a_key_does_not_evict(cache):
    cache.set("a", 1)
    cache.set("b", 2)
    cache.set("a", 9)
    assert (cache.get("a"), cache.get("b")) == (9, 2)
