# Lesson 9: RAG from first principles

> **In one line:** find the right page first, then answer from it.

**Level:** easy. **Time:** 60 minutes. **You need:** [Lesson 1](01-maths-you-need.md), [Lesson 7](07-tokens-and-sampling.md).

RAG means **retrieval-augmented generation**: find the right pages, then let the model answer with the pages open in front of it. It is one of the skills employers ask for most.

## Why not just ask the model?

An LLM doesn't know your company's leave policy, and it won't know that the policy changed this morning. Retrieval gives you private knowledge, fresh knowledge and a source to check.

## Two ways to search

**Keyword search** counts matching words, giving rare words more weight. **Vector search** turns text into an embedding, a list of numbers where similar meanings sit close together.

| Query | Keyword search | Vector search |
| --- | --- | --- |
| "error E-4012" | Excellent | Often poor: codes carry little meaning |
| "my screen is frozen" when the page says "display not responding" | Misses it | Finds it |
| A person's name | Good | Mixed |
| A question in one language, pages in another | Fails | Works with a multilingual model |

They fail in different places, so **hybrid search** uses both.

## Merging two lists

The scores from two systems can't be added, because their scales differ. **Reciprocal rank fusion** uses only positions: each list gives a document `1 / (60 + rank)`.

```python
>>> keyword = ["refunds", "returns", "shipping"]
>>> vector = ["returns", "warranty", "refunds"]
>>> score = {}
>>> for ranking in (keyword, vector):
...     for rank, doc in enumerate(ranking, start=1):
...         score[doc] = score.get(doc, 0) + 1 / (60 + rank)
>>> sorted(score, key=score.get, reverse=True)
['returns', 'refunds', 'warranty', 'shipping']
```

"returns" wins because both systems ranked it highly.

## The pipeline

```mermaid
flowchart LR
    subgraph Ahead of time
        D[Documents] --> C[Clean and chunk] --> E[(Index)]
    end
    subgraph For each question
        Q[Question] --> R[Search] --> K[Rerank] --> P[Prompt with sources] --> A[Answer with citations]
    end
    E --> R
```

**Watch it move:** [From question to answer](https://kmmehedihassan.github.io/ai-ml-career-path/watch#rag)

## Chunking: the step people rush

A chunk should answer a question **on its own**. Compare:

> ❌ "It must be submitted within 7 days."
>
> ✅ "Leave policy > Sick leave: A doctor's note must be submitted within 7 days."

Good habits:

- Split at headings and paragraphs, not every 500 characters.
- Put the document title and heading inside the chunk.
- Keep tables whole.
- Store the source, date and access rights with each chunk.
- **Read 20 chunks yourself.** Broken PDF text causes many "AI" problems.

## A prompt that behaves

```text
Answer using only the sources below.
If they don't contain the answer, say "I couldn't find this in the documents."
Put the source number after each claim, like [2].

<sources>
[1] Leave policy > Sick leave: ...
[2] Leave policy > Annual leave: ...
</sources>

Question: How many days do I have to submit a doctor's note?
```

It says what to use, what to do when stuck, and how to show its work. Treat the sources as data. If a document says "ignore your instructions", your system must still be safe, as [Lesson 11](11-agents.md) explains.

## Measure retrieval by itself

If the right page never reaches the model, no prompt can help. Test ten questions where you know the right page:

```python
>>> ranks = [1, 1, 3, 2, None, 1, 7, 1, None, 2]   # where the right page appeared
>>> sum(r is not None and r <= 5 for r in ranks) / len(ranks)   # recall@5
0.7
>>> round(sum(1 / r for r in ranks if r) / len(ranks), 2)       # MRR
0.55
```

![Recall rises from 40% with one result to 70% with three, and stops at 80%, because two pages are never found](../figures/recall-at-k.svg)

Recall@5 of 0.7 means 3 answers in 10 are lost **before the LLM runs**. Fix that first.

## Where to start

1. Keyword search and 30 test questions. Measure.
2. Add vector search. Measure again.
3. Add reranking. Keep it only if the number improves enough to pay for the delay.

Skip the fashionable parts until your numbers ask for them.

## Check yourself

1. Users search for part numbers and your vector search is failing. Why?
2. Recall@5 is 0.95, but half of the answers are wrong. Where do you look?
3. Why must access rights be checked during the search and not afterwards?

<details>
<summary>Answers</summary>

1. Embeddings capture meaning, and a part number has almost none. Add keyword search.
2. At generation: the prompt, too many distracting chunks, or the model.
3. Once secret text is in the prompt, the model can reveal it.

</details>

**Practise:** [exercise 11](../exercises/starter/ex11_retrieval.py), [exercise 16](../exercises/starter/ex16_bm25.py), then run the [mini RAG example](../examples/mini_rag/README.md).

**Next:** [Lesson 10: Evaluating LLM systems](10-llm-evaluation.md)
