from helper import load

m = load("ex15_bpe")


def test_most_common_pair():
    assert m.most_common_pair(list("ababc")) == ("a", "b")
    assert m.most_common_pair(list("abcd")) == ("a", "b")
    assert m.most_common_pair(["a"]) is None


def test_merge():
    assert m.merge(list("aaa"), ("a", "a")) == ["aa", "a"]
    assert m.merge(list("xabyab"), ("a", "b")) == ["x", "ab", "y", "ab"]


def test_train_builds_on_earlier_merges():
    rules = m.train("low low low", 2)
    assert rules == [("l", "o"), ("lo", "w")]


def test_train_stops_when_nothing_repeats():
    assert m.train("abc", 10) == []


def test_encode_is_shorter_and_lossless():
    rules = m.train("low lower lowest low", 3)
    tokens = m.encode("slow lower", rules)
    assert "".join(tokens) == "slow lower"
    assert len(tokens) < len("slow lower")
