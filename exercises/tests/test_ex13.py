from helper import load

m = load("ex13_coding_patterns")


def test_two_sum():
    assert tuple(m.two_sum([2, 7, 11, 15], 9)) == (0, 1)
    assert tuple(m.two_sum([3, 3], 6)) == (0, 1)
    assert m.two_sum([3], 6) is None
    assert tuple(m.two_sum([1, 4, 5, 2], 6)) == (0, 2)


def test_longest_unique():
    assert [m.longest_unique(s) for s in ("abcabcbb", "", "aaaa", "abba", "pwwkew")] == [3, 0, 1, 2, 3]


def test_merge_intervals():
    original = [[8, 10], [1, 3], [2, 6], [10, 12]]
    assert m.merge_intervals(original) == [[1, 6], [8, 12]]
    assert original == [[8, 10], [1, 3], [2, 6], [10, 12]], "input was changed"
    assert m.merge_intervals([[1, 10], [2, 3]]) == [[1, 10]]
    assert m.merge_intervals([]) == []


def test_k_most_frequent():
    assert m.k_most_frequent(["b", "a", "b", "c"], 2) == ["b", "a"]
    assert m.k_most_frequent([3, 1, 1, 3, 2], 5) == [1, 3, 2]
