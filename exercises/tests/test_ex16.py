import math

import pytest
from helper import load

m = load("ex16_bm25")
DOCS = [["cat", "sat"], ["dog", "sat", "sat"], ["dog", "ran", "far", "away", "today", "cat"]]


def test_idf_prefers_rare_words():
    bm = m.BM25(DOCS)
    assert bm.idf("ran") == pytest.approx(math.log(1 + 2.5 / 1.5))
    assert bm.idf("ran") > bm.idf("sat") > 0


def test_score_by_hand():
    bm = m.BM25([["a", "b"], ["b", "c"]])
    assert bm.score(["a"], 0) == pytest.approx(math.log(2))
    assert bm.score(["a"], 1) == 0


def test_shorter_document_wins():
    assert [i for i, _ in m.BM25(DOCS).search(["cat"])] == [0, 2]


def test_repetition_has_diminishing_returns():
    bm = m.BM25([["x"] * n + ["y"] * (10 - n) for n in (1, 2, 9)])
    one, two, nine = (bm.score(["x"], i) for i in range(3))
    assert one < two < nine < 9 * one


def test_no_match_and_k():
    bm = m.BM25(DOCS)
    assert bm.search(["zebra"]) == []
    assert len(bm.search(["sat", "dog"], k=1)) == 1
