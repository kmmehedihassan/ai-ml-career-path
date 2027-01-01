"""Exercise 15: byte-pair encoding, the idea behind many LLM tokenizers."""


def most_common_pair(tokens):
    """Return the most frequent neighbouring pair as a tuple, or None.

    Count every position, overlaps included. On a tie, return the pair that
    appears first. Return None for fewer than 2 tokens.

    >>> most_common_pair(["a", "b", "a", "b", "c"])
    ('a', 'b')
    """
    counts = {}
    for pair in zip(tokens, tokens[1:]):
        counts[pair] = counts.get(pair, 0) + 1
    return max(counts, key=counts.get) if counts else None


def merge(tokens, pair):
    """Replace each occurrence of pair, left to right, with the joined token.

    >>> merge(["a", "a", "a"], ("a", "a"))
    ['aa', 'a']
    """
    out, i = [], 0
    while i < len(tokens):
        if tuple(tokens[i:i + 2]) == tuple(pair):
            out.append(tokens[i] + tokens[i + 1])
            i += 2
        else:
            out.append(tokens[i])
            i += 1
    return out


def train(text, num_merges):
    """Start from single characters and learn up to num_merges merges.

    Return the list of pairs in the order learned. Stop early when no pair
    appears at least twice.
    """
    tokens, rules = list(text), []
    for _ in range(num_merges):
        pair = most_common_pair(tokens)
        if pair is None or list(zip(tokens, tokens[1:])).count(pair) < 2:
            break
        rules.append(pair)
        tokens = merge(tokens, pair)
    return rules


def encode(text, rules):
    """Tokenise new text: apply the learned merges in order."""
    tokens = list(text)
    for pair in rules:
        tokens = merge(tokens, pair)
    return tokens
