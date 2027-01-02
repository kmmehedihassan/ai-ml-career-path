# Checks that run themselves

> **In one line:** each time you push, a computer at GitHub runs your tests, so you can't forget.

**Level:** easy. **Time:** 60 minutes. **You need:** [errors and tests](06-errors-and-tests.md) and [Git](10-git.md).

![You push, GitHub starts a fresh computer, installs your project and runs the tests. Green can be merged, red is stopped](../figures/ci-line.svg)

This is called **continuous integration**, or CI. A test that you have to remember is a test that you will forget on the day it matters.

## 1. Tests for an API

You don't need a running server. The test client calls your app directly:

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

app = FastAPI()

class Order(BaseModel):
    item: str
    count: int = Field(gt=0, le=100)

@app.post("/orders")
def order(o: Order):
    return {"total": o.count * 15}

client = TestClient(app)

def test_a_normal_order():
    answer = client.post("/orders", json={"item": "tea", "count": 2})
    assert answer.status_code == 200
    assert answer.json() == {"total": 30}

def test_zero_is_refused():
    assert client.post("/orders", json={"item": "tea", "count": 0}).status_code == 422

def test_a_missing_field_is_refused():
    assert client.post("/orders", json={"item": "tea"}).status_code == 422

for test in (test_a_normal_order, test_zero_is_refused, test_a_missing_field_is_refused):
    test()
    print("ok:", test.__name__)
```

```text
ok: test_a_normal_order
ok: test_zero_is_refused
ok: test_a_missing_field_is_refused
```

On your computer, leave out the last three lines. `pytest` finds and runs the tests.

**Test the bad input more than the good.** Good input works already, because you tried it yourself.

## 2. Tell GitHub to run them

Make this file in your repository, with exactly this path: `.github/workflows/tests.yml`

```yaml
name: tests
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip
      - run: pip install -r requirements.txt pytest httpx
      - run: pytest
```

Read it from the top:

- **on:** when? On each push and each pull request.
- **runs-on:** where? On a fresh Linux computer that disappears afterwards.
- **steps:** what? Get the code, get Python, install, test.

Push it, and open the **Actions** tab of your repository. A yellow dot means working, green means fine, and red means something is broken.

**Spaces matter in YAML.** If GitHub says the file is invalid, count the spaces at the start of the lines. And never use Tab.

## 3. See it catch you

1. `git switch -c break-it`
2. Change `* 15` into `* 16`.
3. Commit, push, and open a pull request.
4. Watch it turn red. Open the log, and find the line with `assert`.

Under **Settings → Rules** you can forbid merging while a check is red. Now a tired Friday evening can't break your project.

## 4. What about ML?

A model has no single right answer, so test the things that must always be true:

- The output has the right **shape**, and chances are between 0 and 1.
- The same input gives the same output.
- A small, fixed set of examples scores **at least** as well as last time, such as `assert accuracy > 0.85`.
- An obvious case is right: a mail full of "FREE MONEY" is spam.

For an LLM system, run your question set each time the prompt changes. [Lesson 10](../lessons/10-llm-evaluation.md) shows how.

**Keep it fast.** If the tests take 20 minutes, people stop waiting for them. Put slow ones in a job that runs every night.

## Check yourself

1. Why does CI use a fresh computer each time?
2. Which is more useful: ten tests with good input, or five with bad input?
3. How can you test a model that has no single right answer?

<details>
<summary>Answers</summary>

1. It has nothing installed by accident, so it shows whether your project really lists all it needs.
2. Usually the five with bad input. You already know that good input works.
3. Test what must always hold: shapes, ranges, same input same output, and a minimum score on fixed examples.

</details>

**Next:** [Put it online, and watch it](21-going-live.md)
