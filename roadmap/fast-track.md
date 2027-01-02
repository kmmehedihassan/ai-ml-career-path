# The 12-week fast track

For people who **already write code for a living** and want to move into AI engineering. About 12 hours a week. If loops and functions are new to you, use the [full roadmap](README.md).

## Check first

You are ready if you can do these without help:

- [ ] Write a Python function with tests
- [ ] Call an API and handle its errors
- [ ] Use Git with a team
- [ ] Write a SQL query with a join and a GROUP BY

Missing one? Do its "Your turn" tasks in the [basics](../basics/README.md) first.

## The plan

| Week | Focus | Build or practise |
| --- | --- | --- |
| 1 | ML basics: splits, leakage, metrics | Lessons [3](../lessons/03-metrics.md) and [4](../lessons/04-honest-evaluation.md), exercises 03 and 04 |
| 2 | Classic models | Lessons [2](../lessons/02-gradient-descent.md) and [5](../lessons/05-trees-and-boosting.md), exercises 05–07 |
| 3 | How LLMs work | Lessons [7](../lessons/07-tokens-and-sampling.md) and [8](../lessons/08-attention.md), exercises 09, 10 and 15 |
| 4 | LLM APIs, prompts and structured output | Lessons [14](../lessons/14-calling-an-llm-api.md) and [20](../lessons/20-ai-coding-tools.md), exercises 19 and 20, then a small extraction tool |
| 5 | Search and RAG | Lesson [9](../lessons/09-rag.md), exercises 11 and 16 |
| 6 | **Evaluation** | Lesson [10](../lessons/10-llm-evaluation.md). Write 50 test questions for your own documents |
| 7 | Improve RAG with numbers | Lessons [17](../lessons/17-better-search.md) and [19](../lessons/19-real-documents.md). Finish [Project 3](projects.md#project-3-a-rag-assistant-with-an-evaluation-set) |
| 8 | Agents, context, MCP and safety | Lessons [11](../lessons/11-agents.md), [15](../lessons/15-planning-and-tracing.md), [16](../lessons/16-context-engineering.md) and [18](../lessons/18-mcp.md), exercise 12, [Project 4](projects.md#project-4-an-agent-that-fails-safely) |
| 9 | Ship and monitor | Lesson [12](../lessons/12-shipping.md), and [13](../lessons/13-python-for-backends.md) if FastAPI is new, exercises 17 and 18, deploy Project 3 |
| 10 | Capstone for a real user | [Project 6](projects.md#project-6-your-capstone), a small version |
| 11 | Interview knowledge and design | `python quiz.py -n 15` daily, three designs out loud |
| 12 | Mocks and applications | [Mock kit](../interview/11-mock-interviews.md), ten tailored applications |

## Where experienced developers go wrong

- **They skip evaluation** because the demo works. In normal software, passing once usually means passing again. Here it doesn't.
- **They reach for frameworks first.** Write one RAG system and one agent loop by hand, then use a framework and understand what it hides.
- **They hide their past.** You have shipped, debugged and been on call. Many ML candidates haven't. Put it at the top of your CV.

## Your story in interviews

> "I've spent four years building backend services. For the past three months I've focused on LLM systems. I built a RAG assistant for [users], and the hardest part was evaluation, where I found that [your finding]. I want a role where both sides matter."
