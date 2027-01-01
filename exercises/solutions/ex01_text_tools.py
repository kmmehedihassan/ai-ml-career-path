"""Exercise 01: text tools. Skills: dicts, slicing, loops, edge cases."""


def word_count(text):
    """Return a dict mapping each lowercase word to how often it appears.

    Words are separated by whitespace. Strip the characters .,!?;: from both
    ends of each word and ignore anything that becomes empty.

    >>> word_count("Dog bites dog!")
    {'dog': 2, 'bites': 1}
    """
    counts = {}
    for raw in text.lower().split():
        word = raw.strip(".,!?;:")
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


def chunk_text(text, size, overlap=0):
    """Split text into chunks of at most `size` characters.

    Each chunk starts `size - overlap` characters after the previous one, so
    neighbours share `overlap` characters. Stop once a chunk reaches the end
    of the text. Raise ValueError unless size > 0 and 0 <= overlap < size.
    This is the first step of almost every RAG system.

    >>> chunk_text("abcdefgh", size=4, overlap=1)
    ['abcd', 'defg', 'gh']
    """
    if size <= 0 or not 0 <= overlap < size:
        raise ValueError("need size > 0 and 0 <= overlap < size")
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start + size])
        if start + size >= len(text):
            break
        start += size - overlap
    return chunks
