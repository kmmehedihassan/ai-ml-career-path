# Recommendations and ranking

> **In one line:** guess what you will like from people like you, or from things like those you liked.

**Level:** easy. **Time:** 6 minutes.

## Three ways to recommend a film

1. **Popular:** everybody is watching it. No personal data needed, and a strong baseline.
2. **Content-based:** you liked two space films, so here is another. It looks at the **item**.
3. **Collaborative filtering:** people with your taste loved this. It looks at **behaviour** and knows nothing about the film.

The third can surprise you: people who buy tents also buy torches, and nobody needed to say why.

| | New user | New item | Surprises you |
| --- | --- | --- | --- |
| Popular | Works | Poor | No |
| Content-based | Needs a few likes | Works | Rarely |
| Collaborative | Fails | Fails | Yes |

The failures are the **cold start problem**. Real systems mix all three.

## Matrix factorisation: filling in the blanks

Make a huge table of users and films. Most cells are empty, because nobody has seen everything. Our job is to guess the blanks.

The idea is that taste comes from a few hidden factors. Say there are two: *action* and *romance*. Give each user and each film a score for both, and multiply:

```python
>>> import numpy as np
>>> users = {"Rafi": [5, 1], "Mita": [1, 5]}           # likes action, romance
>>> films = {"Explosions 3": [0.9, 0.1], "Love in Sylhet": [0.1, 0.9]}
>>> for name, taste in users.items():
...     print(name, {film: round(float(np.dot(taste, f)), 1) for film, f in films.items()})
Rafi {'Explosions 3': 4.6, 'Love in Sylhet': 1.4}
Mita {'Explosions 3': 1.4, 'Love in Sylhet': 4.6}
```

Nobody tells the model what the factors mean. It learns whatever numbers best explain the ratings it has. These are **embeddings** again: users and items on the same map.

## How big systems work

You can't score ten million items for each visit, so use a funnel:

1. **Retrieval:** pick a few hundred quickly. A common design is the **two-tower model**: one network makes a user vector, another makes item vectors, and nearest neighbours does the rest.
2. **Ranking:** score those carefully, using many features.
3. **Re-ranking:** add variety, remove items already bought, apply business rules.

Like hiring: scan many CVs fast, interview a few slowly, then think about the team.

## Likes are rare, clicks are noisy

- **Explicit feedback:** ratings and likes. Clear and rare.
- **Implicit feedback:** clicks, watch time, purchases. Plenty of it, and unclear.

Not clicking doesn't mean dislike. Perhaps you never saw it. And items at the top get clicked *because* they are at the top, which is **position bias**.

## Measuring a ranked list

- **Precision@k:** how many of the top k are good?
- **Recall@k:** how many of the good ones made the top k?
- **NDCG@k:** are the best ones at the **top**? Each position counts less than the one before.

```python
>>> from math import log2
>>> def ndcg(relevance):
...     score = lambda r: sum(x / log2(position + 2) for position, x in enumerate(r))
...     return round(score(relevance) / score(sorted(relevance, reverse=True)), 2)
>>> ndcg([3, 2, 0]), ndcg([2, 3, 0]), ndcg([0, 2, 3])
(1.0, 0.91, 0.65)
```

![A good result counts 100% in position 1, 63% in position 2, 39% in position 5 and 29% in position 10](../figures/rank-discount.svg)

Same three items each time. Only the order changed the score.

Offline scores only show whether you can predict the past, which was shaped by the *old* system. The real test is an **A/B test**.

## What can go wrong

- **Feedback loops:** we show it, so it gets clicks, so we show it more. Good new items never get a chance.
- **Filter bubbles:** you watch one cat video, and your world is now cats.
- **Wrong goal:** chase clicks and you get clickbait.

The cure for loops is **exploration**: sometimes show something uncertain in order to learn. Multi-armed bandits do that in a smart way ([next page](17-reinforcement-learning.md)).

## Say it in an interview

> "I'd use two stages: fast retrieval with a two-tower model, then a ranker with richer features. I start with popularity as a baseline, handle cold start with content features, correct for position bias, and judge with an A/B test on a long-term metric."

## Check yourself

1. A new product was added an hour ago. Which method can recommend it?
2. Why isn't "not clicked" the same as "disliked"?
3. NDCG rose offline and sales didn't move. Give one possible reason.

<details>
<summary>Answers</summary>

1. Content-based, using its description, category and photo.
2. The user may never have noticed it.
3. Offline data reflects what the old system showed, so better prediction of old clicks needn't mean new value.

</details>

**Next:** [Reinforcement learning](17-reinforcement-learning.md)
