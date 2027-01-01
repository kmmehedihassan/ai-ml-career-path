# Coding exercises

Twenty small exercises that build the pieces behind ML and AI systems. They use Python and NumPy only, so there are no API keys and no GPU.

| # | Exercise | Difficulty | You will understand | Week |
| --- | --- | --- | --- | --- |
| 01 | [Text tools](starter/ex01_text_tools.py) | easy | Dictionaries, chunking for RAG | 2 |
| 02 | [SQL](starter/ex02_sql.py) | medium | Joins, window functions | 6 |
| 03 | [Metrics](starter/ex03_metrics.py) | easy | Precision, recall, F1, ROC AUC | 12 |
| 04 | [Data prep](starter/ex04_data_prep.py) | easy | Splitting and scaling without leakage | 9 |
| 05 | [Linear regression](starter/ex05_linear_regression.py) | medium | Gradient descent | 10 |
| 06 | [Logistic regression](starter/ex06_logistic_regression.py) | medium | Log loss, L2, thresholds | 11 |
| 07 | [Tree split](starter/ex07_tree_split.py) | medium | Gini impurity | 13 |
| 08 | [k-means](starter/ex08_kmeans.py) | medium | Clustering, empty clusters | 14 |
| 09 | [Softmax](starter/ex09_softmax.py) | medium | Temperature, cross-entropy, stability | 20 |
| 10 | [Attention](starter/ex10_attention.py) | hard | The core of a transformer | 20 |
| 11 | [Retrieval](starter/ex11_retrieval.py) | easy | Cosine search, rank fusion, recall@k | 22 |
| 12 | [Agent loop](starter/ex12_agent_loop.py) | medium | Tool calling, error handling, step limits | 25 |
| 13 | [Coding patterns](starter/ex13_coding_patterns.py) | medium | Hash maps, sliding windows, intervals, top-k | Any, and before interviews |
| 14 | [Autograd](starter/ex14_autograd.py) | hard | How PyTorch calculates gradients | 17 |
| 15 | [BPE tokenizer](starter/ex15_bpe.py) | medium | How text becomes tokens | 21 |
| 16 | [BM25](starter/ex16_bm25.py) | medium | Keyword search | 22 |
| 17 | [Drift](starter/ex17_drift.py) | medium | Noticing when data changes | 30 |
| 18 | [A/B testing](starter/ex18_ab_testing.py) | easy | p-values, intervals, sample size | 30 |
| 19 | [Reliability](starter/ex19_reliability.py) | medium | Retries with backoff, a TTL cache | 29 |
| 20 | [Structured output](starter/ex20_structured_output.py) | medium | Parsing, validating and repairing LLM replies | 21 |

## How it works

**In your browser, with nothing to install:** open an exercise on the [website](https://kmmehedihassan.github.io/ai-ml-career-path/exercises/), write your code and press "Run the tests". It works on a phone too. Your code is saved in that browser.

**On your own computer,** which is closer to real work, from the top folder of the repo:

```bash
# 1. Edit exercises/starter/ex05_linear_regression.py
# 2. Mark your work
pytest exercises/tests/test_ex05.py

# See everything you have left
pytest exercises -q
```

Every test fails until you write the code. That is expected.

## Rules worth following

1. Read the docstring twice. The edge cases are in there.
2. Write down the expected answer for a tiny input before you code.
3. Try for at least 45 minutes before you open [`solutions/`](solutions).
4. If you read a solution, close it, wait a day and write it again from memory.

To check that the reference solutions pass:

```bash
EX_TARGET=solutions pytest exercises -q
```

On Windows PowerShell, use `$env:EX_TARGET="solutions"; pytest exercises -q`, then `Remove-Item Env:EX_TARGET` to go back.
