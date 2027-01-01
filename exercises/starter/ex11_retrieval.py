"""Exercise 11: vector search, rank fusion and retrieval metrics for RAG."""

import numpy as np


def top_k(query, docs, k):
    """Return indices of the k rows of docs most similar to query, best first.

    Use cosine similarity. Assume no vector is all zeros.
    """
    raise NotImplementedError("your turn")


def reciprocal_rank_fusion(rankings, k=60):
    """Merge several ranked lists of doc ids into one, best first.

    A doc earns 1 / (k + rank) from each list it appears in; ranks start at 1.
    Break ties by doc id, ascending. This is how hybrid search often combines
    keyword and vector results.
    """
    raise NotImplementedError("your turn")


def recall_at_k(retrieved, relevant, k):
    """Return the share of relevant ids found in the first k retrieved ids.

    Return 0.0 if relevant is empty.
    """
    raise NotImplementedError("your turn")


def reciprocal_rank(retrieved, relevant):
    """Return 1 / rank of the first relevant id, or 0.0 if none was retrieved."""
    raise NotImplementedError("your turn")
