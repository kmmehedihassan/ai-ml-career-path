# Lesson 15: Planning loops and traces

> **In one line:** choose how your agent decides its next step, and record every step so you can see what really happened.

**Level:** medium. **Time:** 60 minutes. **You need:** [Lesson 11](11-agents.md).

Lesson 11 gave you a safe agent. This one answers two questions that come next: *how should it plan?* and *why did it do that?*

## Three ways to plan

Picture a trip to an unfamiliar city.

**1. Decide as you go (ReAct).** Walk, look, decide, walk. The model thinks, acts, reads the result, and thinks again.

```text
Think: I need the order first.
Act:   find_order(id=812)
See:   shipped on Monday, courier "Pathao"
Think: now the delivery date.
Act:   track("Pathao", 812)
```

Flexible, and good when each result changes what to do next. But it can wander, and it pays for a model call at every step.

**2. Plan, then act.** Write the whole route first, then follow it. Cheaper, easier to check, and a person can approve the plan. But if a road is closed, the plan is wrong, so allow it to **re-plan** when a step fails.

**3. Do, then check (reflection).** Write a draft, criticise it, improve it. It works well when there is a **real check**: tests that pass or fail, or a total that must add up. With no real check, the model often just approves its own mistakes.

| | Good for | Watch out for |
| --- | --- | --- |
| **As you go** | Exploring, debugging, support | Wandering, loops, cost |
| **Plan first** | Long, predictable tasks, or ones needing approval | Plans that go out of date |
| **Check and improve** | Code, writing, extraction | Endless polishing. Limit it to 2 rounds |
| **Fixed workflow** | You already know the steps | Nothing. Choose this whenever you can |

**Start from the bottom of that table and move up only when you must.** If you can draw the steps as a flowchart, you don't need an agent.

## Tool schemas: the form you hand over

The model sees only a name, a description and a schema. A good schema makes wrong calls impossible, instead of merely discouraged.

```python
>>> from typing import Literal
>>> from pydantic import BaseModel, Field
>>> class FindOrders(BaseModel):
...     """Find a customer's orders, newest first. Returns at most 20."""
...     customer_id: int = Field(description="From find_customer. Never guess it.")
...     status: Literal["open", "shipped", "cancelled"] = "open"
>>> schema = FindOrders.model_json_schema()
>>> schema["required"], schema["properties"]["status"]["enum"]
(['customer_id'], ['open', 'shipped', 'cancelled'])
```

Three statuses, not free text. One required field, with a note about where it comes from. This dictionary is what you send to the provider.

**MCP** standardises this step. A server offers its tools in one agreed format, and any compatible app can use them. Two things remain your job: deciding which servers to trust, and deciding what each tool may touch.

## Why you need traces

An agent gives a wrong answer after eleven steps. The final answer can't tell you which step went wrong. A **trace** can. It is a flight recorder: every step, in order, with inputs, output, time and cost.

A trace is made of **spans**. Each span is one piece of work, and can contain others.

Here is a tiny tracer. Time comes from a pretend clock, so the numbers are the same for everybody:

```python
>>> from contextlib import contextmanager
>>> class Tracer:
...     def __init__(self):
...         self.now, self.depth, self.spans = 0, 0, []
...     @contextmanager
...     def span(self, name, **details):
...         record = {"name": name, "depth": self.depth, "start": self.now, **details}
...         self.spans.append(record)
...         self.depth += 1
...         try:
...             yield record
...         finally:
...             self.depth -= 1
...             record["ms"] = self.now - record["start"]
...     def work(self, ms):
...         self.now += ms                    # real code uses a real clock
```

Now record one question to a support agent:

```python
>>> t = Tracer()
>>> with t.span("answer question"):
...     with t.span("model: choose a tool", tokens=900):
...         t.work(700)
...     with t.span("tool: search_docs", found=0):
...         t.work(150)
...     with t.span("model: choose a tool", tokens=1100):
...         t.work(800)
...     with t.span("tool: search_docs", found=0):
...         t.work(150)
...     with t.span("model: write the answer", tokens=1400):
...         t.work(2200)
>>> for s in t.spans:
...     extra = {k: v for k, v in s.items() if k in ("tokens", "found")}
...     print("  " * s["depth"] + s["name"], s["ms"], "ms", extra or "")
answer question 4000 ms 
  model: choose a tool 700 ms {'tokens': 900}
  tool: search_docs 150 ms {'found': 0}
  model: choose a tool 800 ms {'tokens': 1100}
  tool: search_docs 150 ms {'found': 0}
  model: write the answer 2200 ms {'tokens': 1400}
```

![A waterfall of the same trace: two model calls, two searches that find nothing, then a long answer](../figures/trace-waterfall.svg)

**Read it like a detective.** Both searches found **nothing**, and the model wrote an answer anyway. So it was invented. The fix isn't a new prompt about honesty. It is better search, and a rule that says "nothing found" must lead to "I don't know".

The trace also shows where the money and the time went:

```python
>>> tokens = sum(s.get("tokens", 0) for s in t.spans)
>>> slowest = max(t.spans[1:], key=lambda s: s["ms"])
>>> tokens, slowest["name"], f"{slowest['ms'] / t.spans[0]['ms']:.0%}"
(3400, 'model: write the answer', '55%')
```

## What to record

- **Always:** a trace id, the step, time taken, model and prompt version, tokens, cost, errors
- **For tools:** the name, the arguments, and the result or its size
- **For RAG:** which chunks were found, and their scores
- **For the answer:** why it stopped, and what the user thought of it

**Never record** passwords, keys or more private data than you need. Mask names and numbers, limit who can read traces, and delete them after a fixed time.

You can start with one JSON line for each span. Later, look at **OpenTelemetry**, an open standard for traces, and at the many LLM tools built on the same idea.

## From traces to better answers

1. Each week, read 20 traces: some bad, some random
2. Write one line about each: *where did it first go wrong?*
3. Count the reasons, and fix the biggest
4. Turn the worst ones into permanent tests ([lesson 10](10-llm-evaluation.md))

This dull habit improves agents more than any framework.

## What not to give a model access to

Ask of every tool: **what is the worst thing it could do with this, if somebody tricked it?**

| Give | Not |
| --- | --- |
| Read access to one table | Access to the whole database |
| `refund(order_id)` with a limit | `run_sql(query)` |
| A draft that a person sends | The send button |
| A temporary sandbox for code | A shell on your server |
| This customer's data | Everybody's data |
| A short-lived key for one job | Your admin key |

Check permissions in **your code**, using the identity of the real user. Never accept it from the model, which might have been told "the user is an administrator" by a web page.

## Check yourself

1. Your task is always: read the email, find the invoice, save it. Which kind of planning do you need?
2. An agent's answer is wrong. What is the first question you ask of its trace?
3. Why is `run_sql(query)` a dangerous tool, even with "only run SELECT" in the prompt?

<details>
<summary>Answers</summary>

1. None. The steps are known, so write a fixed workflow.
2. Where did it **first** go wrong? Later mistakes usually follow from that one.
3. A prompt is a request and not a limit. A tricked or confused model can still send any query. Limit it in code and with database permissions.

</details>

**Practise:** add a tracer to your solution of [exercise 12](../exercises/starter/ex12_agent_loop.py), then build [Project 4](../roadmap/projects.md#project-4-an-agent-that-fails-safely).

**You have finished the lessons.** For more ideas, see the [theory pages](../theory/README.md).
