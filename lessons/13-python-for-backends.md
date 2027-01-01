# Lesson 13: Python for backends

> **In one line:** say what your functions expect, refuse bad data at the door, and don't stand still while you wait.

**Level:** easy. **Time:** 60 minutes. **You need:** functions, classes and dictionaries (weeks 1 to 4).

Most AI engineering is ordinary backend work with a model in the middle. Learn this part first, with no model at all. An API you have shipped makes every later project easier.

To run the examples on your computer: `pip install "fastapi[standard]" httpx`. On the [website](https://kmmehedihassan.github.io/ai-ml-career-path/lessons/13-python-for-backends), press **Try it** under any example. Nothing to install.

## 1. Type hints: labels on the boxes

You move house and write "kitchen, fragile" on a box. The label doesn't change what is inside. It tells whoever picks it up what to expect.

```python
>>> def total(prices: list[float], discount: float = 0) -> float:
...     return sum(prices) * (1 - discount)
>>> total([100, 50], discount=0.1)
135.0
```

Read it as: *prices is a list of numbers, discount is a number, and a number comes back.*

**The surprise:** Python doesn't check the labels when it runs.

```python
>>> def double(n: int) -> int:
...     return n * 2
>>> double("ha")                 # wrong type, and no error
'haha'
```

So why write them?

- Your editor completes names and underlines mistakes **before** you run anything
- A checker such as mypy or Pyright finds mismatches in the whole project
- The next reader doesn't have to guess
- Tools such as FastAPI read them, as you will see below

The ones you need most:

| Hint | Means |
| --- | --- |
| `str`, `int`, `float`, `bool` | The simple ones |
| `list[str]` | A list of strings |
| `dict[str, float]` | Names to numbers |
| `str \| None` | A string, or nothing. You must handle both |
| `Literal["low", "high"]` | Only one of these exact values |

## 2. Pydantic: a guard who does check

Inside your own code, labels are enough. At the **door**, where data arrives from strangers, files or an LLM, you need a guard.

```python
>>> from pydantic import BaseModel, Field, ValidationError
>>> class Expense(BaseModel):
...     item: str = Field(min_length=1)
...     amount: float = Field(gt=0)
...     category: str = "other"
>>> Expense(item="tea", amount="15")          # text "15" becomes a number
Expense(item='tea', amount=15.0, category='other')
```

Bad data is refused, with a reason for each problem:

```python
>>> try:
...     Expense(item="", amount=-5)
... except ValidationError as error:
...     for problem in error.errors():
...         print(problem["loc"][0], "->", problem["msg"])
item -> String should have at least 1 character
amount -> Input should be greater than 0
```

**The rule:** check once at the door, then trust the data inside. Checks scattered through the whole program are hard to read and easy to forget.

## 3. An API in fifteen lines

FastAPI puts both ideas together. It reads your type hints, uses Pydantic as the guard, and writes the documentation page for you.

```python
>>> from fastapi import FastAPI
>>> from fastapi.testclient import TestClient
>>> app = FastAPI()
>>> saved: list[Expense] = []
>>> @app.post("/expenses", status_code=201)
... def add(expense: Expense) -> Expense:
...     saved.append(expense)
...     return expense
>>> client = TestClient(app)
>>> reply = client.post("/expenses", json={"item": "bus", "amount": 30})
>>> reply.status_code, reply.json()
(201, {'item': 'bus', 'amount': 30.0, 'category': 'other'})
>>> client.post("/expenses", json={"item": "bus", "amount": -30}).status_code
422
```

You wrote no checking code, and a negative amount was still refused.

| Code | Means | Whose problem? |
| --- | --- | --- |
| 200, 201 | Done, created | Nobody's |
| 400, 422 | Your request is wrong | The caller's |
| 401, 403 | Who are you? You may not | The caller's |
| 404 | There is no such thing | The caller's |
| 429 | Too many requests, slow down | The caller's |
| 500, 503 | I broke, I'm overloaded | The server's |

## 4. Async: don't stand at the kettle

A bad cook puts the kettle on and stares at it. A good cook puts it on, and cuts vegetables while it heats. Still one cook. They just don't stand still.

An LLM call is a kettle: your program mostly **waits**. Here are three calls that each take 0.1 seconds:

```python
>>> import asyncio, time
>>> async def ask(question: str) -> str:
...     await asyncio.sleep(0.1)              # waiting for a slow service
...     return question.upper()
>>> async def one_by_one():
...     return [await ask(q) for q in ("a", "b", "c")]
>>> async def together():
...     return await asyncio.gather(ask("a"), ask("b"), ask("c"))
>>> def seconds(job):
...     start = time.perf_counter()
...     asyncio.run(job())
...     return time.perf_counter() - start
>>> seconds(one_by_one) > 0.29                # 0.1 + 0.1 + 0.1
True
>>> seconds(together) < 0.25                  # all three wait at the same time
True
```

![Three calls drawn as bars. One after another they end at 0.3 seconds. Together they all end at 0.1 seconds](../figures/async-timeline.svg)

- `async def` means "this function may pause"
- `await` means "pause here, and let others work until this is ready"
- `gather` starts several at once and waits for them all

**Three traps:**

1. **One blocking call freezes everybody.** `time.sleep()` or a slow calculation inside `async def` stops every other request. It is like a cook who locks the kitchen door.
2. **Async doesn't make calculation faster.** It only helps with waiting.
3. **Too many at once gets you blocked.** Limit it, for example to 10 at a time with `asyncio.Semaphore(10)`.

In FastAPI, if your code isn't async, simply write `def`. FastAPI runs it in a separate thread, so it won't block the others.

## Your first API, with no model

Turn the expense tracker from week 4 into an API. The [first API example](../examples/first_api/README.md) shows one way, in about 50 lines with tests. It has three endpoints: add an expense, list them, and show totals by category.

It sounds small. But it has everything you need later: a door, a guard, clear errors and tests. In week 27 you put a model behind the same door.

## Check yourself

1. You write `age: int` in a function and somebody passes "ten". What does Python do?
2. Where should you validate data: at the door, or in each function?
3. Your async API freezes for everybody when one user uploads a big file. What do you suspect?

<details>
<summary>Answers</summary>

1. Nothing at that moment. Hints aren't checked at run time. An error may appear later, somewhere confusing.
2. At the door, once. After that, trust it.
3. Blocking work inside an `async def`, such as processing the file there. Move it to a thread or a background job.

</details>

**Practise:** run the [first API example](../examples/first_api/README.md), then build your own.

**Next:** [Lesson 14: Calling an LLM API](14-calling-an-llm-api.md)
