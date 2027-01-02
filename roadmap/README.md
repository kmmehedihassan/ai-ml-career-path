# The 36-week roadmap

This page is the map. For **what to do next**, open a phase, or let the [website](https://kmmehedihassan.github.io/ai-ml-career-path/) show you one step at a time:

| Weeks | Phase | At the end you can |
| --- | --- | --- |
| 1–8 | [Foundations](phase-1-foundations.md) | Answer a question with data, and build a small API |
| 9–16 | [Machine learning](phase-2-machine-learning.md) | Train a model and judge it honestly |
| 17–20 | [Deep learning](phase-3-deep-learning.md) | Read a loss curve and explain attention |
| 21–26 | [LLMs, RAG and agents](phase-4-llms-rag-agents.md) | Build an LLM system and prove how good it is |
| 27–30 | [Ship it](phase-5-ship-it.md) | Let strangers use your work |
| 31–36 | [Get hired](phase-6-get-hired.md) | Explain everything you built |

Planned for about **10 hours a week**, or 360 hours in total. That is an estimate. With 5 hours a week, expect around 70 weeks. With 20, perhaps 18 to 20. Nobody is checking your speed.

Every week follows the same pattern: **learn** (4 hours), **build** (5 hours), **explain** (1 hour). For "explain", write a few lines in your own words, as if teaching a friend. Where you get stuck is what you haven't understood yet.

Want the ideas behind the code? Each phase has matching [theory pages](../theory/README.md), written simply.

**First time here?** Read [Start here](../START-HERE.md), then do [your first seven days](first-week.md). **Already a developer?** See the [12-week fast track](fast-track.md). **Struggling to keep going?** Read [study habits](study-habits.md).

Every lesson you need is in this repo. Extra courses, if you like a second teacher, are in [resources.md](resources.md). Project briefs are in [projects.md](projects.md).

## Phase 1: Foundations (weeks 1–8)

| Week | Learn | Build | You can move on when |
| --- | --- | --- | --- |
| 1 | Variables, conditions, loops ([basics 1](../basics/01-your-first-program.md) to 3) | A number-guessing game | You can write a loop without looking it up |
| 2 | Functions, lists, dictionaries, errors, tests ([basics 4](../basics/04-functions.md) to 6) | [Exercise 01](../exercises/README.md) | You know why tests exist |
| 3 | Files, regular expressions ([basics 7](../basics/07-files.md) and 8) | A script that tidies a messy folder | You can read and write CSV and JSON |
| 4 | Classes ([basics 9](../basics/09-classes.md)) | A command-line expense tracker | You can explain `self` |
| 5 | Git and the terminal ([basics 10](../basics/10-git.md)) | Put weeks 1–4 on GitHub | You can branch, merge and fix a conflict |
| 6 | SQL: joins, grouping, window functions ([basics 11](../basics/11-sql.md) and 12) | [Exercise 02](../exercises/README.md) | You can explain LEFT and INNER JOIN |
| 7 | NumPy and pandas ([basics 13](../basics/13-numpy.md) and 14); vectors and matrices | [Project 1](projects.md#project-1-answer-a-question-with-data) | You know what shape `X @ w` has |
| 8 | Derivatives, probability ([Lesson 1](../lessons/01-maths-you-need.md)); type hints, Pydantic, FastAPI ([Lesson 13](../lessons/13-python-for-backends.md)) | Your [first API](../examples/first_api/README.md), with no model | You can explain a slope, and bad input gets a clear error |

**How much maths do you need?** Enough to read a formula and say what each part does. Learn the rest when a topic asks for it. Many beginners quit because they try to finish all the maths first.

## Phase 2: Machine learning (weeks 9–16)

**Theory:** [how machines learn](../theory/01-how-machines-learn.md) in week 9, [linear models](../theory/02-linear-models.md) in 10–11, [probability and information](../theory/03-probability-and-information.md) in 12, [classic algorithms](../theory/04-classic-algorithms.md) in 13, [clustering and PCA](../theory/05-clustering-and-pca.md) in 14, [features](../theory/06-features.md) in 15.

| Week | Learn | Build | You can move on when |
| --- | --- | --- | --- |
| 9 | What ML is; train, validation and test sets; leakage ([Lesson 4](../lessons/04-honest-evaluation.md)) | Exercise 04 | You can name three ways data leaks |
| 10 | Linear regression and gradient descent ([Lesson 2](../lessons/02-gradient-descent.md)) | Exercise 05 | You can explain the learning rate |
| 11 | Logistic regression, regularisation | Exercise 06 | You know what L2 does to weights |
| 12 | Metrics: precision, recall, F1, ROC AUC ([Lesson 3](../lessons/03-metrics.md)) | Exercise 03 | You can choose a metric for a rare disease test |
| 13 | Trees, random forests, gradient boosting ([Lesson 5](../lessons/05-trees-and-boosting.md)); [scikit-learn](../basics/15-scikit-learn.md) | Exercise 07 | You can compare bagging and boosting |
| 14 | Clustering, PCA | Exercise 08 | You can say when k-means fails |
| 15–16 | scikit-learn pipelines, cross-validation, error analysis | Read the [churn example](../examples/tabular_ml/README.md), then [Project 2](projects.md#project-2-a-prediction-model-you-can-trust) | You beat a baseline and can say where the model fails |

## Phase 3: Deep learning (weeks 17–20)

**Theory:** [training neural networks](../theory/07-training-neural-networks.md) in week 18, [computer vision](../theory/08-computer-vision.md) in 19, [sequences](../theory/09-sequences.md) and [inside a transformer](../theory/10-inside-a-transformer.md) in 20.

| Week | Learn | Build | You can move on when |
| --- | --- | --- | --- |
| 17 | Neurons, backpropagation ([Lesson 6](../lessons/06-neural-networks.md)) | Exercise 14, a tiny autograd | You can do backprop by hand on a small graph |
| 18 | PyTorch: tensors, datasets, the training loop ([basics 16](../basics/16-pytorch.md)) | Train on FashionMNIST | You can write the loop from memory |
| 19 | Transfer learning, augmentation, reading mistakes ([basics 17](../basics/17-your-own-photos.md)) | Fine-tune an image model on your own photos | You can read a loss curve |
| 20 | Softmax, attention, transformers ([Lesson 8](../lessons/08-attention.md)) | Exercises 09 and 10 | You can explain attention without equations |

No GPU? Google Colab and Kaggle both offer free notebooks with limited GPU time.

## Phase 4: LLMs, RAG and agents (weeks 21–26)

**Theory:** [how an LLM is made](../theory/12-how-an-llm-is-made.md) in week 21, [embeddings](../theory/11-embeddings.md) in 22, [how an LLM is served](../theory/13-how-an-llm-is-served.md) and [responsible AI](../theory/18-responsible-ai.md) in 26.

| Week | Learn | Build | You can move on when |
| --- | --- | --- | --- |
| 21 | Tokens, sampling, prompting, structured output ([Lesson 7](../lessons/07-tokens-and-sampling.md)); calling an API that fails ([Lesson 14](../lessons/14-calling-an-llm-api.md)) | Exercises 15 and 20 | You validate every model output |
| 22 | Embeddings, vector search, hybrid search | Exercises 11 and 16 | You know when keyword search wins |
| 23 | RAG: chunking, reranking, citations ([Lesson 9](../lessons/09-rag.md)); PDFs, tables and scans ([Lesson 19](../lessons/19-real-documents.md)) | Run the [mini RAG](../examples/mini_rag/README.md), then start [Project 3](projects.md#project-3-a-rag-assistant-with-an-evaluation-set) | It answers "I don't know" when it should |
| 24 | Evaluation: golden sets, LLM judges, error analysis ([Lesson 10](../lessons/10-llm-evaluation.md)); better search ([Lesson 17](../lessons/17-better-search.md)) | Finish Project 3 | You have a number, and a change that improved it |
| 25 | Tool calling, agents ([Lesson 11](../lessons/11-agents.md)); planning and traces ([Lesson 15](../lessons/15-planning-and-tracing.md)); context ([Lesson 16](../lessons/16-context-engineering.md)) | Exercise 12 | Your agent cannot loop forever |
| 26 | Safety: prompt injection, permissions, cost; MCP ([Lesson 18](../lessons/18-mcp.md)) | [Project 4](projects.md#project-4-an-agent-that-fails-safely) | You can say when **not** to use an agent |

Low budget? Small open models run on a laptop with a tool such as Ollama. Hosted APIs need only small amounts for these projects, but set a spending limit first.

## Phase 5: Ship it (weeks 27–30)

| Week | Learn | Build | You can move on when |
| --- | --- | --- | --- |
| 27 | A model behind your API ([Lesson 12](../lessons/12-shipping.md), [basics 18](../basics/18-a-solid-api.md)) | Read the [model API](../examples/model_api/README.md), then wrap Project 2 or 3 in one | Bad input returns a clear error |
| 28 | Docker ([basics 19](../basics/19-docker.md)) | Put the API in a container | It runs on another computer |
| 29 | Tests, GitHub Actions ([basics 20](../basics/20-automatic-checks.md)) | Exercise 19; tests run on every push | A broken change is caught before release |
| 30 | Going online, monitoring, drift ([basics 21](../basics/21-going-live.md)) | Exercises 17 and 18, then [Project 5](projects.md#project-5-ship-and-monitor-a-service) | You would know within an hour if it broke |

Learn **one** cloud. The ideas carry over to the others.

## Phase 6: Specialise and get hired (weeks 31–36)

**Theory, if your target job needs it:** [images](../theory/14-generative-models.md), [time series](../theory/15-time-series.md), [recommendations](../theory/16-recommendations.md), [reinforcement learning](../theory/17-reinforcement-learning.md).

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
