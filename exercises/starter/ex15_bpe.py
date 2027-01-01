"""Exercise 15: byte-pair encoding, the idea behind many LLM tokenizers."""


def most_common_pair(tokens):
    """Return the most frequent neighbouring pair as a tuple, or None.

    Count every position, overlaps included. On a tie, return the pair that
    appears first. Return None for fewer than 2 tokens.

    >>> most_common_pair(["a", "b", "a", "b", "c"])
    ('a', 'b')
    """
    raise NotImplementedError("your turn")


def merge(tokens, pair):
    """Replace each occurrence of pair, left to right, with the joined token.

    >>> merge(["a", "a", "a"], ("a", "a"))
    ['aa', 'a']
    """
    raise NotImplementedError("your turn")


def train(text, num_merges):
    """Start from single characters and learn up to num_merges merges.

    Return the list of pairs in the order learned. Stop early when no pair
    appears at least twice.
    """
    raise NotImplementedError("your turn")


def encode(text, rules):
    """Tokenise new text: apply the learned merges in order."""
    raise NotImplementedError("your turn")
