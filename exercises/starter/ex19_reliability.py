"""Exercise 19: call an unreliable API without falling over.

Time is passed in as a function, so tests run instantly. Real code does this
too: it is called dependency injection.
"""

import time


def retry(fn, attempts=3, base_delay=1.0, retry_on=(TimeoutError,), sleep=time.sleep):
    """Call fn() and return its result, retrying on the listed errors.

    Wait base_delay, then 2x, then 4x, and so on between attempts. After the
    last attempt, let the error through without sleeping. Any other error must
    surface at once: retrying a bad request only wastes money.
    """
    raise NotImplementedError("your turn")


class TTLCache:
    """A cache whose entries expire, and which drops the least recently used."""

    def __init__(self, max_size, ttl, clock=time.monotonic):
        self.max_size, self.ttl, self.clock = max_size, ttl, clock
        self._items = {}  # key -> (value, time stored); dicts keep order

    def get(self, key, default=None):
        """Return the value, or default if missing or stored >= ttl ago.

        Remove an expired entry. Reading an entry makes it the most recently
        used, but does not extend its life.
        """
        raise NotImplementedError("your turn")

    def set(self, key, value):
        """Store the value as most recently used, then drop the oldest if full."""
        raise NotImplementedError("your turn")

    def __len__(self):
        return len(self._items)
