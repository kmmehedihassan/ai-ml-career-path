# Mini RAG, with evaluation

A complete retrieval system over a made-up library's rules. `rag.py` is about 100 lines, needs no API key and has no dependencies. Read [Lesson 9](../../lessons/09-rag.md) first.

```bash
cd examples/mini_rag
python rag.py "How much is a replacement card?"
python evaluate.py
python evaluate.py --failures
```

## What's here

| File | Job |
| --- | --- |
| `docs/` | Five short policy files |
| `rag.py` | Chunking, BM25 search, prompt building, refusing |
| `golden_set.json` | 25 test questions; 5 have no answer in the documents |
| `evaluate.py` | Compares settings and prints the failures |

## Results

| Setting | Recall@3 | Correct | Refused when it should |
| --- | --- | --- | --- |
| 1. Text only | 95% | 90% | 80% |
| 2. + headings in chunks | 95% | 90% | 80% |
| 3. + simple stemming | 100% | 95% | 80% |
| 4. + refuse weak matches | 100% | 90% | 100% |

What to notice:

- **Headings didn't help here.** It is standard advice, and on this data it changed nothing. Measure on your own data.
- **Setting 4 is a trade-off, not a win.** It now refuses everything it should, but it also refuses "Where can I work in silence?", which it used to answer. Which is worse for your users?
- **"My book got wet" still fails.** The page says "water damage". Keyword search can't connect *wet* and *water*, which is the job of vector search.
- **These scores are a little too kind.** The refusal limit of 2.5 was chosen while looking at these same 25 questions. In real work, tune on one set and report on another.

## Make it yours

1. Add vector search with any embedding model and merge the lists with [exercise 11](../../exercises/starter/ex11_retrieval.py). Does the "wet" question pass now?
2. Replace `quote_answer` with a real LLM call that sends `build_prompt()`. The answers will be reworded, so `must_contain` may be too strict. What would you check instead?
3. Swap `docs/` for documents you know well, and write 30 questions of your own. Now it is the start of [Project 3](../../roadmap/projects.md#project-3-a-rag-assistant-with-an-evaluation-set).

**How "generation" works here:** it only quotes the best section. That keeps the example free, and it shows that most of a RAG system isn't the LLM.
