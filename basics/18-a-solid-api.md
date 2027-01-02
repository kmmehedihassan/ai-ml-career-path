# A solid API

> **In one line:** promise what goes out, say clearly what went wrong, and share things without repeating yourself.

**Level:** medium. **Time:** 60 minutes. **You need:** [lesson 13, Python for backends](../lessons/13-python-for-backends.md).

In week 8 you built a counter where people order. Now make it one that strangers can trust. Each example calls the API with a test client, so it runs in this page.

![A request passes three guards: is the input valid, who is asking, does it exist. Each guard answers with its own number, and only then the work starts](../figures/api-guards.svg)

## 1. Promise what goes out

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()

class UserOut(BaseModel):
    name: str
    city: str

@app.get("/users/1", response_model=UserOut)
def user():
    return {"name": "Mina", "city": "Dhaka", "password": "secret123"}

print(TestClient(app).get("/users/1").json())
```

```text
{'name': 'Mina', 'city': 'Dhaka'}
```

The function returned the password by mistake, and `response_model` **threw it away**. It is a safety net, and it also writes the documentation at `/docs` for you.

## 2. Say what went wrong

```python
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()
stock = {"tea": 5}

@app.get("/stock/{item}")
def how_many(item: str):
    if item not in stock:
        raise HTTPException(status_code=404, detail=f"We don't sell {item}")
    return {"item": item, "left": stock[item]}

client = TestClient(app)
print(client.get("/stock/tea").json())
answer = client.get("/stock/gold")
print(answer.status_code, answer.json())
```

```text
{'item': 'tea', 'left': 5}
404 {'detail': "We don't sell gold"}
```

The **status code** is for programs, and the message is for people:

| Code | Means | Whose fault? |
| --- | --- | --- |
| 200 | Fine | |
| 400, 422 | I can't read your order | the caller |
| 401, 403 | I don't know you, or you may not | the caller |
| 404 | We don't have that | the caller |
| 429 | Too many orders, slow down | the caller |
| 500 | Something broke in the kitchen | **you** |
| 503 | The kitchen is closed right now | **you** |

Never answer 200 with `{"error": "..."}` inside. A program will believe that everything went well.

## 3. Share with `Depends`

Many doors need the same guard. Write it once:

```python
from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()
KEYS = {"key-mina": "Mina"}

def who(x_api_key: str = Header()):
    if x_api_key not in KEYS:
        raise HTTPException(401, "Unknown key")
    return KEYS[x_api_key]

@app.get("/hello")
def hello(user: str = Depends(who)):
    return {"message": f"Hello {user}"}

client = TestClient(app)
print(client.get("/hello", headers={"X-API-Key": "key-mina"}).json())
print(client.get("/hello", headers={"X-API-Key": "wrong"}).status_code)
```

```text
{'message': 'Hello Mina'}
401
```

`Depends(who)` means: run `who` first, and give me its answer. In real life the keys come from the environment or a database, and never from the code.

## 4. Load the model once

A model takes seconds to load. Load it when the server **starts**, and not on every request:

```python
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.testclient import TestClient

ready = {}

@asynccontextmanager
async def lifespan(app):
    ready["model"] = lambda x: x * 2      # imagine: load a big file here
    print("model loaded")
    yield
    ready.clear()

app = FastAPI(lifespan=lifespan)

@app.get("/predict")
def predict(x: float):
    return {"result": ready["model"](x), "model_version": "2027-01-a"}

with TestClient(app) as client:
    print(client.get("/predict?x=4").json())
    print(client.get("/predict?x=10").json())
```

```text
model loaded
{'result': 8.0, 'model_version': '2027-01-a'}
{'result': 20.0, 'model_version': '2027-01-a'}
```

"model loaded" appears once, for two requests. Put the **model version** in every answer. When someone says "the answer was strange last Tuesday", you will know which model said it.

## 5. Are you alive?

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

print(TestClient(app).get("/health").json())
```

```text
{'status': 'ok'}
```

The platform that runs your API asks this every few seconds, and restarts it when no answer comes.

## Your turn

### Your turn: The right error

An age below 0 or above 120 should give a 400 with the message "Impossible age".

```python
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/ticket")
def ticket(age: int):
    return {"price": 0 if age < 5 else 40}

client = TestClient(app)
print(client.get("/ticket?age=30").json())
answer = client.get("/ticket?age=300")
print(answer.status_code, answer.json())
```

It should print:

```text
{'price': 40}
400 {'detail': 'Impossible age'}
```

<details><summary>Show one answer</summary>

```python
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/ticket")
def ticket(age: int):
    if not 0 <= age <= 120:
        raise HTTPException(400, "Impossible age")
    return {"price": 0 if age < 5 else 40}

client = TestClient(app)
print(client.get("/ticket?age=30").json())
answer = client.get("/ticket?age=300")
print(answer.status_code, answer.json())
```

</details>

## Check yourself

1. What does `response_model` protect you from?
2. An item doesn't exist. Which status code, and why not 200?
3. Where do you load the model, and why?

<details>
<summary>Answers</summary>

1. From sending out fields by accident, such as a password.
2. 404. Programs look at the code first, and 200 tells them that everything is fine.
3. Once, when the server starts. Loading it for each request would make every answer slow.

</details>

**Next:** [Docker: pack the kitchen](19-docker.md)
