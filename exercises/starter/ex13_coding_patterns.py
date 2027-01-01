"""Exercise 13: four patterns behind many coding-interview questions."""


def two_sum(numbers, target):
    """Hash map. Return indices (i, j), i < j, of two numbers adding to target.

    Return None if there is no such pair. If several exist, return the one
    with the smallest j. Aim for O(n).

    >>> two_sum([2, 7, 11, 15], 9)
    (0, 1)
    """
    raise NotImplementedError("your turn")


def longest_unique(text):
    """Sliding window. Return the length of the longest run with no repeats.

    >>> longest_unique("abcabcbb")
    3
    """
    raise NotImplementedError("your turn")


def merge_intervals(intervals):
    """Sort, then sweep. Merge overlapping [start, end] lists, sorted by start.

    Intervals that only touch also merge. Do not change the input.

    >>> merge_intervals([[1, 3], [2, 6], [8, 10]])
    [[1, 6], [8, 10]]
    """
    raise NotImplementedError("your turn")


def k_most_frequent(items, k):
    """Counting plus a heap or sort. Return the k most common items.

    Most common first; break ties by the smaller item.

    >>> k_most_frequent(["b", "a", "b", "c"], 2)
    ['b', 'a']
    """
    raise NotImplementedError("your turn")
