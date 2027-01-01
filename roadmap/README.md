# The 36-week roadmap

Planned for about **10 hours a week**, or 360 hours in total. That is an estimate. With 5 hours a week, expect around 70 weeks. With 20, perhaps 18 to 20. Nobody is checking your speed.

Every week follows the same pattern: **learn** (4 hours), **build** (5 hours), **explain** (1 hour). For "explain", write a few lines in your own words, as if teaching a friend. Where you get stuck is what you haven't understood yet.

Links and prices are in [resources.md](resources.md). Project briefs are in [projects.md](projects.md).

## Phase 1: Foundations (weeks 1–8)

| Week | Learn | Build | You can move on when |
| --- | --- | --- | --- |
| 1 | Variables, conditions, loops (CS50P 0–2) | A number-guessing game | You can write a loop without looking it up |
| 2 | Exceptions, libraries, tests (CS50P 3–5) | [Exercise 01](../exercises/README.md) | You know why tests exist |
| 3 | Files, regular expressions (CS50P 6–7) | A script that tidies a messy folder | You can read and write CSV and JSON |
| 4 | Classes (CS50P 8) | A command-line expense tracker | You can explain `self` |
| 5 | Git and the terminal | Put weeks 1–4 on GitHub | You can branch, merge and fix a conflict |
| 6 | SQL: joins, grouping, window functions | [Exercise 02](../exercises/README.md) | You can explain LEFT and INNER JOIN |
| 7 | NumPy and pandas; vectors and matrices | Explore a dataset that interests you | You know what shape `X @ w` has |
| 8 | Derivatives, probability, mean and variance | [Project 1](projects.md#project-1-answer-a-question-with-data) | You can explain a slope to a friend |

**How much maths do you need?** Enough to read a formula and say what each part does. Learn the rest when a topic asks for it. Many beginners quit because they try to finish all the maths first.

## Phase 2: Machine learning (weeks 9–16)

| Week | Learn | Build | You can move on when |
| --- | --- | --- | --- |
| 9 | What ML is; train, validation and test sets; leakage | Exercise 04 | You can name three ways data leaks |
| 10 | Linear regression and gradient descent | Exercise 05 | You can explain the learning rate |
| 11 | Logistic regression, regularisation | Exercise 06 | You know what L2 does to weights |
| 12 | Metrics: precision, recall, F1, ROC AUC | Exercise 03 | You can choose a metric for a rare disease test |
| 13 | Trees, random forests, gradient boosting | Exercise 07 | You can compare bagging and boosting |
| 14 | Clustering, PCA | Exercise 08 | You can say when k-means fails |
| 15–16 | scikit-learn pipelines, cross-validation, error analysis | [Project 2](projects.md#project-2-a-prediction-model-you-can-trust) | You beat a baseline and can say where the model fails |

## Phase 3: Deep learning (weeks 17–20)

| Week | Learn | Build | You can move on when |
| --- | --- | --- | --- |
| 17 | Neurons, backpropagation (Karpathy, lecture 1) | Your own tiny autograd | You can do backprop by hand on a small graph |
| 18 | PyTorch: tensors, datasets, the training loop | Train on FashionMNIST | You can write the loop from memory |
| 19 | Overfitting, dropout, normalisation, transfer learning | Fine-tune an image model on your own photos | You can read a loss curve |
| 20 | Softmax, attention, transformers | Exercises 09 and 10 | You can explain attention without equations |

No GPU? Google Colab and Kaggle both offer free notebooks with limited GPU time.

## Phase 4: LLMs, RAG and agents (weeks 21–26)

| Week | Learn | Build | You can move on when |
| --- | --- | --- | --- |
| 21 | Tokens, sampling, prompting, structured output | A script that extracts JSON from messy text | You validate every model output |
| 22 | Embeddings, vector search, hybrid search | Exercise 11 | You know when keyword search wins |
| 23 | RAG: chunking, reranking, citations | Start [Project 3](projects.md#project-3-a-rag-assistant-with-an-evaluation-set) | It answers "I don't know" when it should |
| 24 | Evaluation: golden sets, LLM judges, error analysis | Finish Project 3 | You have a number, and a change that improved it |
| 25 | Tool calling, agents, MCP | Exercise 12 | Your agent cannot loop forever |
| 26 | Safety: prompt injection, permissions, cost. Fine-tuning basics | [Project 4](projects.md#project-4-an-agent-that-fails-safely) | You can say when **not** to use an agent |

Low budget? Small open models run on a laptop with a tool such as Ollama. Hosted APIs need only small amounts for these projects, but set a spending limit first.

## Phase 5: Ship it (weeks 27–30)

| Week | Learn | Build | You can move on when |
| --- | --- | --- | --- |
| 27 | HTTP, REST, FastAPI, input validation | Wrap Project 2 or 3 in an API | Bad input returns a clear error |
| 28 | Docker | Put the API in a container | It runs on another computer |
| 29 | Tests, GitHub Actions, logging | Tests run on every push | A broken change is caught before release |
| 30 | Cloud basics, monitoring, drift | [Project 5](projects.md#project-5-ship-and-monitor-a-service) | You would know within an hour if it broke |

Learn **one** cloud. The ideas carry over to the others.

## Phase 6: Specialise and get hired (weeks 31–36)

Pick one track for weeks 31–33:

| AI engineer track | ML engineer track |
| --- | --- |
| Advanced retrieval and reranking | Feature engineering at scale |
| Agent evaluation and tracing | Experiment tracking and pipelines |
| Latency, caching and cost control | Model serving, drift and retraining |
| Fine-tuning a small open model with LoRA | A/B tests and recommender systems |

Then:

- **Weeks 31–33:** the [capstone](projects.md#project-6-your-capstone), built for a real user
- **Weeks 33–36:** the [four-week interview plan](../interview/README.md), with applications running alongside ([getting hired](../career/getting-hired.md))

## When you get stuck

1. Read the whole error message, last line first.
2. Shrink the problem to the smallest example that still fails.
3. Search the exact error text.
4. Ask an AI assistant to **explain**, not to solve. Then close it and write the code yourself.
5. Still stuck after an hour? Ask a person, and show what you tried.

**About AI coding tools:** use them, since employers will expect it. But in this roadmap, write the exercises by hand. Many interviews still ask you to code and reason without help, and you can't review code you couldn't have written.
