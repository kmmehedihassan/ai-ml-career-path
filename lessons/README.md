# Lessons

Twenty short lessons on the ideas that matter most, with small numbers you can check by hand. New to Python, SQL or scikit-learn? The [basics](../basics/README.md) come first.

| # | Lesson | Roadmap week |
| --- | --- | --- |
| 1 | [The maths you need](01-maths-you-need.md) | 7–8 |
| 2 | [Gradient descent by hand](02-gradient-descent.md) | 10 |
| 3 | [Metrics without confusion](03-metrics.md) | 12 |
| 4 | [Honest evaluation](04-honest-evaluation.md) | 9 |
| 5 | [From one tree to boosting](05-trees-and-boosting.md) | 13 |
| 6 | [A neural network by hand](06-neural-networks.md) | 17 |
| 7 | [How an LLM picks the next word](07-tokens-and-sampling.md) | 20–21 |
| 8 | [Attention by hand](08-attention.md) | 20 |
| 9 | [RAG from first principles](09-rag.md) | 22–23 |
| 10 | [Evaluating LLM systems](10-llm-evaluation.md) | 24 |
| 11 | [Agents that don't run away](11-agents.md) | 25–26 |
| 12 | [From notebook to product](12-shipping.md) | 27–30 |
| 13 | [Python for backends](13-python-for-backends.md) | 8 |
| 14 | [Calling an LLM API](14-calling-an-llm-api.md) | 21 |
| 15 | [Planning loops and traces](15-planning-and-tracing.md) | 25 |
| 16 | [Context engineering](16-context-engineering.md) | 25 |
| 17 | [Search that finds the right page](17-better-search.md) | 24 |
| 18 | [MCP, one plug for every tool](18-mcp.md) | 26 |
| 19 | [Real documents: PDFs, tables and scans](19-real-documents.md) | 23 |
| 20 | [Building with AI coding tools](20-ai-coding-tools.md) | 29 |

The numbers aren't the order. The **week** is: lesson 13 comes early, because a small API needs no model.

Want more ideas explained simply? See the [theory pages](../theory/README.md).

## How to study one

1. Read it with a pencil. Do the sums before you look at the output.
2. Type the code into a Python shell and change the numbers. Predict what will happen first.
3. Answer "Check yourself" out loud.
4. Do the linked exercise.
5. Tomorrow, explain the idea to someone in one minute.

In the code, lines starting with `>>>` are what you type, and the line below is what Python prints. Every example is run automatically, so if one is wrong, the build fails. You can run the check yourself:

```bash
pip install -r examples/requirements.txt
python check_lessons.py
```
