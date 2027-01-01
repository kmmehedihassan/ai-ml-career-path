"""Exercise 16: BM25, the keyword search that vector search still has to beat."""

import math


class BM25:
    """Score tokenised documents against a tokenised query."""

    def __init__(self, docs, k1=1.5, b=0.75):
        self.docs, self.k1, self.b = docs, k1, b
        self.avg_len = sum(len(d) for d in docs) / len(docs)

    def idf(self, term):
        """Return ln(1 + (N - n + 0.5) / (n + 0.5)).

        N is the number of documents and n is how many contain the term.
        Rare words score high, common words score low.
        """
        n = sum(term in d for d in self.docs)
        return math.log(1 + (len(self.docs) - n + 0.5) / (n + 0.5))

    def score(self, query, index):
        """Return the BM25 score of document `index`.

        Sum over the query terms, with tf = count of the term in the document:

            idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * len(doc) / avg_len))

        k1 limits how much repetition helps. b penalises long documents.
        """
        doc = self.docs[index]
        norm = self.k1 * (1 - self.b + self.b * len(doc) / self.avg_len)
        total = 0.0
        for term in query:
            tf = doc.count(term)
            total += self.idf(term) * tf * (self.k1 + 1) / (tf + norm)
        return total

    def search(self, query, k=3):
        """Return up to k (index, score) pairs, best first.

        Leave out documents scoring 0. Break ties by the smaller index.
        """
        scored = [(i, self.score(query, i)) for i in range(len(self.docs))]
        scored = [pair for pair in scored if pair[1] > 0]
        return sorted(scored, key=lambda p: (-p[1], p[0]))[:k]
