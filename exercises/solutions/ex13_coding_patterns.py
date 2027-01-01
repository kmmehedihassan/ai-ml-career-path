"""Exercise 13: four patterns behind many coding-interview questions."""


def two_sum(numbers, target):
    """Hash map. Return indices (i, j), i < j, of two numbers adding to target.

    Return None if there is no such pair. If several exist, return the one
    with the smallest j. Aim for O(n).

    >>> two_sum([2, 7, 11, 15], 9)
    (0, 1)
    """
    seen = {}
    for j, n in enumerate(numbers):
        if target - n in seen:
            return seen[target - n], j
        seen.setdefault(n, j)
    return None


def longest_unique(text):
    """Sliding window. Return the length of the longest run with no repeats.

    >>> longest_unique("abcabcbb")
    3
    """
    last, start, best = {}, 0, 0
    for i, ch in enumerate(text):
        if last.get(ch, -1) >= start:
            start = last[ch] + 1
        last[ch] = i
        best = max(best, i - start + 1)
    return best


def merge_intervals(intervals):
    """Sort, then sweep. Merge overlapping [start, end] lists, sorted by start.

    Intervals that only touch also merge. Do not change the input.

    >>> merge_intervals([[1, 3], [2, 6], [8, 10]])
    [[1, 6], [8, 10]]
    """
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def k_most_frequent(items, k):
    """Counting plus a heap or sort. Return the k most common items.

    Most common first; break ties by the smaller item.

    >>> k_most_frequent(["b", "a", "b", "c"], 2)
    ['b', 'a']
    """
    counts = {}
    for x in items:
        counts[x] = counts.get(x, 0) + 1
    return sorted(counts, key=lambda x: (-counts[x], x))[:k]
