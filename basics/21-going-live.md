# Put it online, and watch it

> **In one line:** give your project an address, and write down enough to notice when it breaks.

**Level:** medium. **Time:** 90 minutes. **You need:** [Docker](19-docker.md).

![Your service writes one line for each request. The lines feed a small dashboard with three numbers: how many, how slow, how many errors](../figures/watch-service.svg)

## 1. Choose where it lives

You have a Docker image, so almost any platform can run it. For a first project, look for a free plan, and read what it does **not** include. Prices and limits change often.

[Hugging Face Spaces](https://huggingface.co/docs/hub/spaces-sdks-docker-first-demo) is a good first home for an ML demo, because people in the field look there:

1. Make an account, then a new **Space**, and choose **Docker**.
2. A Space is a Git repository. Put your `Dockerfile`, `requirements.txt` and `main.py` in it.
3. Spaces expect port **7860**, so change your last line to `--port 7860`.
4. In your Dockerfile, make the user with number 1000: `RUN useradd -m -u 1000 user`, then `USER user`.
5. Push. The **Logs** button shows the build. Then open your link and send it to a friend.

Keys belong in the Space's **Settings → Variables and secrets**, and your code reads them from the environment:

```python
import os

key = os.environ.get("MODEL_API_KEY")
print("key found" if key else "no key: set MODEL_API_KEY first")
```

```text
no key: set MODEL_API_KEY first
```

Stop with a clear message when a setting is missing. Don't wait until the first visitor finds out.

## 2. One line for each request

```python
import json
import time

from fastapi import FastAPI, Request
from fastapi.testclient import TestClient

app = FastAPI()

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    line = {"path": request.url.path, "status": response.status_code,
            "ms": round((time.perf_counter() - start) * 1000)}
    print(json.dumps({**line, "ms": "..."}))      # write line["ms"] in your own code
    return response

@app.get("/predict")
def predict(x: int):
    return {"result": x * 2}

client = TestClient(app)
client.get("/predict?x=1")
client.get("/predict?x=banana")
```

```text
{"path": "/predict", "status": 200, "ms": "..."}
{"path": "/predict", "status": 422, "ms": "..."}
```

A **middleware** wraps every request. One line as JSON is easy to search and count later. For an LLM, also log the tokens and the cost.

**Don't log what people typed,** unless you need it and told them. Names, phone numbers and health problems end up in logs, and stay there for years.

## 3. Three numbers to watch

Ask these of your log every day, or let a dashboard do it:

```python
import json

log = """{"status": 200, "ms": 80}
{"status": 200, "ms": 95}
{"status": 500, "ms": 20}
{"status": 200, "ms": 2400}
{"status": 200, "ms": 90}"""

lines = [json.loads(line) for line in log.splitlines()]
slow = sorted(line["ms"] for line in lines)
errors = sum(line["status"] >= 500 for line in lines)
print("requests:", len(lines))
print("errors:  ", f"{errors / len(lines):.0%}")
print("typical: ", slow[len(slow) // 2], "ms, slowest:", slow[-1], "ms")
```

```text
requests: 5
errors:   20%
typical:  90 ms, slowest: 2400 ms
```

Look at the slow ones, and not at the average. The average is 537 ms here, a time that **nobody** experienced.

Only 500 and above counts as your error. A 422 means somebody sent a wrong order.

## 4. ML can break while everything is green

The server answers in 80 ms with status 200, and the predictions are nonsense. Nothing crashed. So also watch:

- **What comes in.** Is the average age suddenly 12? [Exercise 17](../exercises/README.md) measures this.
- **What goes out.** Yesterday 5% were fraud, and today 60%.
- **What really happened,** as soon as you learn it.

## 5. Test the alarm

An alarm you never tested is a decoration.

1. Use a free service that opens your `/health` page every few minutes, and sends you an email when it fails.
2. Stop your app on purpose.
3. Write down how long it took until you knew.

Under an hour is a good first goal.

## 6. Before you share the link

- [ ] Bad input gives a clear error, and not a 500
- [ ] No key in the code, the image or the Git history
- [ ] A spending limit, if you call a paid model
- [ ] A limit on requests for each visitor
- [ ] The README says what it does, and what it can't do
- [ ] You know how to go back to the version before this one

## Check yourself

1. Where do secrets belong?
2. Why look at the slowest requests, and not at the average?
3. The server is fast and has no errors. How can your ML service still be broken?

<details>
<summary>Answers</summary>

1. In the environment of the platform. Never in the code, the image or Git.
2. A few very slow ones pull the average to a number that nobody experienced, and those people are the ones who leave.
3. The data that comes in may have changed, so the predictions are wrong, politely and quickly.

</details>

**Next:** [A page for your model](22-a-page-for-your-model.md)
