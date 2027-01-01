# Lesson 12: From notebook to product

> **In one line:** what it takes before strangers can use your model.

**Level:** easy. **Time:** 60 minutes. **You need:** basic Python. The terms are explained as they appear.

A model in a notebook helps one person: you. This lesson covers the pieces that turn it into something other people can use.

## The map

```mermaid
flowchart LR
    U[User's app] -->|HTTP request| A[API]
    A --> M[Model]
    A --> L[(Logs)]
    L --> D[Dashboard and alerts]
    G[Git push] --> T[Tests in CI] --> I[Docker image] --> A
```

## API: a counter at a shop

You ask at the counter and something comes back. You never walk into the kitchen. An **API** is that counter for programs.

- **Endpoint:** one service at the counter, such as `/predict`
- **Request and response:** your order, and what you receive
- **JSON:** the language both sides speak
- **Status code:** how it went. 200 is fine, 422 means the input was wrong (FastAPI's choice), 500 means the server broke

Refuse bad input **at the counter**. An age of −5 should get a clear error, not a confident prediction.

## Docker: ship the whole kitchen

"It works on my machine" happens because machines differ. Docker packs your code with its exact libraries.

- **Dockerfile:** the recipe
- **Image:** the packed meal
- **Container:** the meal being served

Two rules from the start: pin versions, and never put a password or API key in an image.

## CI: a robot that checks every change

**Continuous integration** runs your tests on each push. If something fails, you hear about it before your users do. This repo does it too: see [`check.yml`](../.github/workflows/check.yml).

## How much traffic is it, really?

Do this sum before you design anything big. 100,000 requests a day, with peaks 5 times the average:

```python
>>> average = 100_000 / (24 * 60 * 60)
>>> round(average, 1), round(average * 5, 1)
(1.2, 5.8)
```

About 6 per second at the peak. One modest server may be plenty for a small model. You may not need Kubernetes, and saying so in an interview is a good sign.

## Averages hide pain

Ten response times in milliseconds:

```python
>>> times = [100, 110, 105, 95, 100, 120, 90, 105, 115, 3000]
>>> sum(times) / len(times)
394.0
>>> sorted(times)[len(times) // 2]
105
```

![5,000 simulated response times. The median is 108 ms, the average is 172 ms, and the slowest few take 700 ms or more](../figures/latency.svg)

The average (394) describes nobody. The median says most users are happy, and one waited 3 seconds. Watch **p95 and p99**, the times that 95% and 99% of requests stay under.

## Estimate the LLM bill first

Prices change, so the ones below are made up. Put in the current price from your provider's page:

```python
>>> requests, tokens_in, tokens_out = 10_000, 3_000, 400
>>> price_in, price_out = 1.00, 5.00      # per million tokens, example only
>>> daily = requests * (tokens_in * price_in + tokens_out * price_out) / 1_000_000
>>> daily, daily * 30
(50.0, 1500.0)
```

60% of this bill is input. Sending 3 good chunks and not 10 is often the easiest saving.

## Monitoring: the smoke alarm

ML fails **silently**. A broken model still returns neat numbers with status 200. So watch four layers:

1. **Service:** errors, slow requests
2. **Input:** missing values, strange ranges, drift
3. **Output:** is it suddenly predicting "yes" for everyone?
4. **Outcome:** did the prediction turn out right, once you know?

## Releasing without drama

1. **Shadow:** the new version runs on real requests, and nobody sees its answers.
2. **Canary:** 5% of users get it.
3. **Full release:** with a one-step way back.

Practise the way back **before** you need it.

## Before you call it done

- [ ] Somebody else ran it using only your README
- [ ] Bad input gets a clear error
- [ ] Secrets are in environment variables, not in Git
- [ ] Tests run on every push
- [ ] You can answer "is it working right now?" in one minute
- [ ] You know how to go back to the last version

## Check yourself

1. What is the difference between an image and a container?
2. Average latency is fine, but users complain. What do you check?
3. Your service has zero errors. Is the model fine?

<details>
<summary>Answers</summary>

1. The image is the packed recipe. The container is a running copy of it.
2. p95 and p99, and whether one group of users is affected.
3. Not necessarily. Wrong predictions also return status 200.

</details>

**Practise:** run the [model API example](../examples/model_api/README.md), then [exercise 17](../exercises/starter/ex17_drift.py), [18](../exercises/starter/ex18_ab_testing.py) and [19](../exercises/starter/ex19_reliability.py).

**Then:** build [Project 5](../roadmap/projects.md#project-5-ship-and-monitor-a-service).

**Next:** [Lesson 13: Python for backends](13-python-for-backends.md). You can read it as early as week 8.
