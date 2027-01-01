import pytest
from helper import load

m = load("ex01_text_tools")


def test_word_count():
    assert m.word_count("Dog bites dog!") == {"dog": 2, "bites": 1}
    assert m.word_count("  ... ") == {}


def test_chunks_overlap():
    assert m.chunk_text("abcdefgh", 4, 1) == ["abcd", "defg", "gh"]


def test_chunks_edges():
    assert m.chunk_text("", 4) == []
    assert m.chunk_text("abcd", 4, 2) == ["abcd"]
    assert m.chunk_text("abcdef", 4, 2) == ["abcd", "cdef"]


@pytest.mark.parametrize("size,overlap", [(0, 0), (4, 4), (4, -1)])
def test_bad_arguments(size, overlap):
    with pytest.raises(ValueError):
        m.chunk_text("abc", size, overlap)
