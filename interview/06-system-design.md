# System design

There is no single right answer. Interviewers watch how you handle an unclear problem and whether you think about failure.

## A method for any question

Use it for a 40-minute round:

| Step | Time | Do |
| --- | --- | --- |
| 1. Clarify | 5 min | Who uses it? What counts as success? How many users? How fast? What does a mistake cost? |
| 2. Frame | 5 min | Is ML needed? Inputs, outputs, and the metric offline **and** online |
| 3. Baseline | 3 min | The simplest thing that could work |
| 4. High-level design | 10 min | Draw the boxes: data → processing → model → serving → feedback |
| 5. Go deep | 10 min | One or two hard parts. Let the interviewer choose |
| 6. Failure and operations | 5 min | What breaks, how you notice, how you roll back |
| 7. Summary | 2 min | Main trade-off, and what you would do next |

**Most common mistake:** naming tools in the first minute. Ask questions first.

## Design 1: A customer support assistant

*"Design an assistant that answers customer questions from our help centre."*

**Clarify.** Suppose the answers are: 2,000 articles, 10,000 questions a day in two languages, a reply within 5 seconds, and wrong refund advice is expensive.

**Metrics.** Offline: recall@5 and answer correctness on 200 real past questions. Online: share of questions solved without a human, **and** how often customers come back about the same problem. Tracking only the first rewards an assistant that frustrates people into leaving.

**Baseline.** Good keyword search over the articles.

**Design.**

```mermaid
flowchart LR
    Q[Question] --> S[Safety and language check]
    S --> R[Hybrid retrieval]
    R --> K[Rerank]
    K --> G[LLM answer with citations]
    G --> C{Supported by sources?}
    C -->|yes| A[Reply]
    C -->|no| H[Human agent]
    A --> L[(Logs and feedback)]
    H --> L
```

**Go deep.**

- *Two languages:* test a multilingual embedding model on both languages separately. An average can hide one that fails.
- *Refunds:* the LLM explains the policy. Code looks up the order and applies the rules. Never let generated text decide money.
- *Stale articles:* re-index when an article changes, and store its version with each answer.

**What breaks.** The provider goes down (fall back to search results). An article is wrong (trace answers to sources). Someone attempts prompt injection (the assistant has read-only tools).

**Load check.** 10,000 a day is about 0.12 a second on average. Even at 10 times that for peaks, it is about 1 a second. The hard part here is quality, not scale. Saying so shows judgment.

## Design 2: Payment fraud detection

*"Design a system to block fraudulent card payments."*

**Clarify.** Decision within 100 ms, about 0.1% fraud, and labels arrive weeks later through customer complaints.

**Metrics.** Accuracy is useless at 0.1%. Use recall at a fixed precision, or money saved minus the cost of blocking real customers.

**Baseline.** Rules, such as a limit on attempts per minute. Keep some rules even after adding ML, because they are fast to change during an attack.

**Design.** Payment → real-time features (spend in the last hour, new device) plus stored features (customer history) → gradient boosting → three outcomes: approve, ask for extra verification, or block. Log everything.

**Go deep.**

- *Why boosted trees?* The data is tabular, they answer in milliseconds, and feature contributions help explain a decision.
- *Delayed labels:* recent "not fraud" examples may simply be unreported. Leave out the newest weeks or treat them carefully.
- *Hidden feedback loop:* you never learn whether a blocked payment was good. Allow a small, limited random sample through to keep learning, if the business accepts the cost.
- *Split by time*, never randomly.

**What breaks.** Fraudsters adapt, so watch for drift and retrain often. If the feature store is slow, fall back to rules. Check false blocks across regions and customer groups for unfairness.

## Design 3: Product recommendations

*"Design recommendations for an online shop's home page."*

**Clarify.** 1 million products, 5 million users, respond in 200 ms, goal is long-term purchases.

**Baseline.** Best sellers in the user's favourite category. It is hard to beat.

**Design.** You can't score a million products per request, so use stages:

1. **Candidates:** about 500 items from similar-user patterns, similar items and trending lists
2. **Ranking:** a model scores those 500 by chance of purchase
3. **Rules:** remove out-of-stock items, add variety, avoid repeats

**Go deep.**

- *New users:* popular items by region, then adapt within the session.
- *New products:* use description and image embeddings until clicks arrive.
- *Position bias:* items at the top get clicked because they are at the top. Record the position and correct for it.

**Metrics.** Offline NDCG@10, then an A/B test on purchases, with returns as a guardrail. Optimising clicks alone promotes clickbait.

## Design 4: Invoice data extraction

*"Extract supplier, date and total from scanned invoices."*

**Clarify.** 5,000 a day, hundreds of layouts, results within an hour, and errors in totals cost money.

**Baseline.** OCR plus rules for the five most common suppliers.

**Design.** Upload → queue → quality check → vision model or OCR plus LLM → structured output → **validation in code** → low confidence goes to a person → database. Corrections become new test cases.

**Go deep.**

- *Validation does most of the work:* line items must add up to the total, dates must be possible, and the supplier must exist.
- *Confidence:* don't just ask the model how sure it is. Combine validation results, agreement between two methods, and OCR quality.
- *Metric:* accuracy per field, plus the share of invoices processed with no human and no error.

**What breaks.** Duplicate uploads (hash the file), one bad file blocking the queue (retry, then set it aside), private data in logs (mask it).

## Design 5: Search over 10 million documents

*"Design semantic search for 10 million support articles and tickets."*

**Clarify.** 50 searches a second at peak, results within 300 ms, new documents searchable within 5 minutes, and users may only see their own company's documents.

**Do the sums early.** One 768-number embedding at 4 bytes per number is about 3 KB. For 10 million documents with one vector each:

- 10,000,000 × 768 × 4 bytes ≈ **31 GB** of vectors, plus the index
- With 3 chunks per document it is ≈ 92 GB
- Storing 1 byte per number cuts that by 4, for a small loss of accuracy

This sum tells you that the choice of chunking and precision decides your hardware bill.

**Baseline.** Keyword search in a standard search engine. It scales well and may be good enough.

**Design.** Writes: document → queue → chunk → embed in batches → index. Reads: query → embed → vector and keyword search in parallel, filtered by company → merge → rerank the top 50 → return 10.

**Go deep.**

- *Approximate search:* comparing with every vector is too slow. An index such as HNSW checks a small part and may miss a few true neighbours. Measure that miss rate against exact search on a sample.
- *Filters:* if a company owns 0.01% of documents, searching first and filtering later may return nothing. Filter inside the index or split it by company.
- *Time budget:* embed the query 30 ms, search 50 ms, rerank 120 ms, network 50 ms. That leaves 50 ms to spare.
- *Changing the embedding model:* old and new vectors can't be compared. Build a second index, test it, then switch.

**What breaks.** The embedding service goes down (fall back to keyword search). Deleted documents still appear (delete from the index too, and test it). One customer uploads a million files (limit each customer's share of the queue).

## Practise these

1. Duplicate-photo detection for a marketplace
2. Spam detection for a messaging app
3. Delivery-time prediction
4. A coding assistant for a private codebase
5. Demand forecasting for a small pharmacy
6. Content moderation in several languages

Use the seven steps, a timer and your voice. Reading designs feels productive. Saying them out loud is what prepares you.
