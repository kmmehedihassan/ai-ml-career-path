# Lesson 17: Search that finds the right page

> **In one line:** most wrong RAG answers are wrong searches, and each kind of wrong search has its own repair.

**Level:** medium. **Time:** 50 minutes. **You need:** [Lesson 9](09-rag.md), [Lesson 10](10-llm-evaluation.md).

Your first RAG system answers seven questions out of ten. What about the other three? Don't change the prompt. First ask the question that saves weeks: **was the right page in front of the model?**

## Find the kind of failure

Take 20 wrong answers, and sort them:

| What happened | Example | Repair |
| --- | --- | --- |
| The question needs the chat before it | "And for part-time staff?" | Rewrite the question |
| Two questions in one | "Compare leave in Dhaka and Khulna" | Split it |
| Other words than the page | "my money" and "refund" | Search by meaning **and** by words |
| The right page was number 14 | You sent only the first 5 | Rerank |
| The chunk makes no sense alone | "It rose by 3%." What rose? | Add context to chunks |
| An old version won | The policy of 2023 | Filter by date |
| The page was never found | A scanned PDF without text | [Read the document better](19-real-documents.md) |

Count the piles, and repair the biggest one. That is [error analysis](10-llm-evaluation.md), used on search.

## Repair 1: rewrite the question

People talk in half sentences. A search engine sees only the half:

| The user writes | You should search for |
| --- | --- |
| "And for part-time staff?" | sick leave rules for part-time staff |
| "It's broken again" (after talking about a printer) | printer HP-22 paper jam repeated |
| "Compare leave in Dhaka and Khulna" | 1. leave policy Dhaka  2. leave policy Khulna |

A small, cheap model does this well: give it the last few messages, and ask for one complete question, or a list. Log the rewritten question, because a bad rewrite is a new way to fail.

## Repair 2: rerank

Think of a library. The **first search** is a librarian who knows roughly where things are. He brings 50 books in a second. The **reranker** is a reader who opens every book with your question in hand. She is far better, and far slower.

So why not let the reader do everything?

```python
>>> chunks, ms_each = 100_000, 5
>>> chunks * ms_each / 1000 / 60           # minutes to read everything, for one question
8.333333333333334
>>> 50 * ms_each / 1000                    # seconds to read only the best 50
0.25
```

Fast and rough first, slow and careful second. You will meet this pattern everywhere.

**Watch it move:** [Finding the best page](https://kmmehedihassan.github.io/ai-ml-career-path/watch#ranking)

Here are ten test questions, with the place of the right page before and after reranking. `None` means that the first search didn't find it:

```python
>>> before = [1, 4, 2, None, 9, 3, 1, None, 7, 5]
>>> after = [1, 1, 1, None, 2, 1, 1, None, 1, 3]
>>> def recall(ranks, k):
...     return sum(r is not None and r <= k for r in ranks) / len(ranks)
>>> recall(before, 3), recall(after, 3)
(0.4, 0.8)
>>> recall(before, 10)
0.8
```

Recall@3 doubled. But look at the last line: **a reranker can never find what the first search missed.** 0.8 is the ceiling. To go higher, repair the first search.

## Repair 3: chunks that make sense alone

> "It rose by 3% compared with the quarter before."

What rose? In which company? In the document it was clear, because you had read the page above. The chunk has lost it. Add one or two sentences before you build the index:

> **From the 2025 report of Padma Textiles, chapter on sales, second quarter.** It rose by 3% compared with the quarter before.

You can take them from the title and the headings, or let a cheap model write them. Anthropic [measured this](https://www.anthropic.com/research/contextual-retrieval) on several sets of documents. They counted how often the right chunk was **missing** from the first 20:

![Failed searches fall from 5.7% to 3.7% with context, to 2.9% with word search added, and to 1.9% with reranking](../figures/failed-searches.svg)

Each step helped, and together they removed two failures out of three. Your documents are different, so measure your own. But the order is a good plan.

## Repair 4: filters, before the search

"What is our leave policy?" has one right answer for an employee in Dhaka in 2026, and twelve similar wrong ones. Store facts about each chunk, and use them **before** you compare meanings:

```python
>>> chunks = [
...     {"text": "Leave: 14 days", "office": "Dhaka", "year": 2026, "for": {"staff"}},
...     {"text": "Leave: 10 days", "office": "Dhaka", "year": 2023, "for": {"staff"}},
...     {"text": "Salary bands", "office": "Dhaka", "year": 2026, "for": {"hr"}},
... ]
>>> def allowed(chunk, user):
...     return chunk["office"] == user["office"] and chunk["year"] == 2026 and user["role"] in chunk["for"]
>>> [c["text"] for c in chunks if allowed(c, {"office": "Dhaka", "role": "staff"})]
['Leave: 14 days']
```

The last condition is about **rights**. Secret pages must be removed before the search, and never "after the model has seen them".

## How many chunks should you send?

More chunks find more, and distract more. Try 3, 5, 10 and 20 on your test questions, and look at the **answers**, not only at the recall. Often the curve rises and then falls.

And ask the question that few people ask: **do you need search at all?** If all your documents together have fewer than about 200,000 tokens, some 500 pages, you can put everything into the prompt and let [caching](16-context-engineering.md#order-matters-what-stays-the-same-goes-first) make it affordable. No search can't find the wrong page.

## Let the model search again

A person rarely searches once. They look, learn a better word, and search again. Give the model a search **tool** instead of a fixed pipeline, and it can do the same.

It finds more in hard questions: "Which of our suppliers changed their prices twice?" It also costs more, takes longer, and needs the [brakes of an agent](11-agents.md). Use the simple pipeline for simple questions.

## The order that works

1. 30 test questions with the right page. No number, no progress
2. Words **and** meaning together
3. Chunks with their context, and filters
4. Rewrite the questions that need the chat
5. Rerank
6. Only then: a model that searches again

After each one: measure, and keep it only if the number pays for the delay.

## Check yourself

1. Recall@50 is 0.95 and recall@5 is 0.6. Which repair do you try?
2. Recall@50 is 0.6. Will a reranker help?
3. A user asks: "And in Khulna?" Your search returns nonsense. Why, and what do you do?

<details>
<summary>Answers</summary>

1. Reranking. The right page is found, but it stands too low.
2. Only a little. 0.6 is the ceiling, so repair the first search: words and meaning, better chunks, rewritten questions.
3. The search doesn't see the chat before it. Rewrite the question into a complete one, such as "leave policy in Khulna".

</details>

**Practise:** [exercise 16](../exercises/starter/ex16_bm25.py), and then sort 20 wrong answers of your own [project 3](../roadmap/projects.md#project-3-a-rag-assistant-with-an-evaluation-set) with the table at the top.

**Next:** [Lesson 18: MCP, one plug for every tool](18-mcp.md)
