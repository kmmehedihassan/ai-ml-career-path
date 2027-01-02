# Runnable examples

Small, complete projects you can read in one sitting. Use them to see how the pieces fit, then build your own version from the [project briefs](../roadmap/projects.md).

| Example | Shows | Needs |
| --- | --- | --- |
| [First API](first_api/README.md) | Type hints, validation, clear errors, tests. No model yet | FastAPI |
| [Tabular ML](tabular_ml/README.md) | Baselines, pipelines, a leak caught, thresholds based on cost | scikit-learn, pandas |
| [Mini RAG](mini_rag/README.md) | Chunking, search, citations, refusing, a golden set | Nothing extra |
| [Model API](model_api/README.md) | Validation, logging, tests, Docker | FastAPI |
| [MCP server](mcp_server/README.md) | Tools that any AI app can use, with the rights checked in code | The `mcp` package |
| [Chat page](chat_page/README.md) | A web page that shows the answer word by word, and handles trouble | FastAPI |

To install everything and run all the example tests, from the top folder of the repo:

```bash
pip install -r examples/requirements.txt
pytest examples -q
```

**Please don't put these in your portfolio as they are.** Reviewers can search GitHub too. Change the data, the problem and the decisions, and explain why.
