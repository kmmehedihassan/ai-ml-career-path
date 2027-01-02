# Lesson 14: Calling an LLM API

> **In one line:** treat the model as a brilliant colleague who is slow, sometimes unavailable, and now and then answers in the wrong format.

**Level:** medium. **Time:** 60 minutes. **You need:** [Lesson 7](07-tokens-and-sampling.md), [Lesson 13](13-python-for-backends.md).

Calling an LLM takes five lines. Calling it in a product that people rely on takes a little more. This lesson is about the difference, and it is what separates a demo from a service.

The examples use a pretend model, so you can run them free. The ideas are the same for every provider.

## What a request contains

| Part | Like | Notes |
| --- | --- | --- |
| **System prompt** | The job description | Rules and role. Keep it stable |
| **Messages** | The conversation so far | The model remembers nothing, so you send it every time |
| **Tools** | The phone list | What it may ask you to do |
| **Limits** | The budget | Maximum output tokens |
| **Model name** | Who answers | Use a fixed version, so it can't change under you |

Because the whole conversation is sent each time, a chat gets dearer as it grows. With 200 tokens added in every turn:

```python
>>> def tokens_sent(turns, each=200):
...     return sum(each * turn for turn in range(1, turns + 1))
>>> [tokens_sent(t) for t in (1, 10, 50)]
[200, 11000, 255000]
```

Fifty turns send 1,275 times as much as one turn, and not 50 times. Cut or summarise old messages, and cache the fixed part ([how an LLM is served](../theory/13-how-an-llm-is-served.md)).

**Always read why it stopped.** Providers return a reason: finished normally, wants a tool, or **hit the length limit**. In the last case the answer is cut off, and half a JSON object is a classic midnight bug.

## Streaming: show the first word early

A waiter who brings dishes as they are ready keeps you happy. One who waits until all ten are done doesn't, even if both finish at the same time.

```python
>>> def pretend_model(text):
...     for word in text.split():
...         yield word + " "                 # one piece at a time
>>> shown = ""
>>> for piece in pretend_model("Your order arrives on Tuesday"):
...     shown += piece                       # update the screen here
>>> shown.strip()
'Your order arrives on Tuesday'
```

![Two bars of eight seconds. Without streaming the user sees nothing until second 8. With streaming the first words appear after 0.6 seconds](../figures/streaming.svg)

The total time is the same. The wait *feels* ten times shorter. But streaming brings new questions:

- **It can break halfway.** Decide what the user sees then.
- **You can't check an answer that isn't finished.** For JSON, or anything that must be checked before it is shown, wait for the whole thing.
- **Let people stop it.** When the user closes the page, cancel the call, or you pay for words nobody reads.

Stream to people. Don't stream to programs.

## Timeouts: decide how long to wait

With no timeout, one stuck call can hold a user, a connection and a worker for minutes. Ask "how long until the user gives up?", and set the limit below that.

With streaming, use two limits: a short one for the **first** piece, and a longer one for the whole answer.

## Retries: only for the right errors

| Error | Retry? | Why |
| --- | --- | --- |
| Timeout, connection lost | Yes | Probably bad luck |
| 429, too many requests | Yes, after waiting | Obey `Retry-After` if it is sent |
| 500, 503 | Yes | Their problem, often short |
| 400, bad request | **No** | It will fail again in the same way |
| 401, bad key | **No** | Fix the key |
| An answer in the wrong format | Once or twice | Tell the model what was wrong |

Wait longer each time, and add some randomness, called **jitter**:

```python
>>> import random
>>> def waits(attempts, base=1, cap=20, rng=random.Random(0)):
...     return [round(rng.uniform(0, min(cap, base * 2 ** i)), 1) for i in range(attempts)]
>>> [min(20, 2 ** i) for i in range(6)]       # the longest wait allowed each time
[1, 2, 4, 8, 16, 20]
>>> waits(6)                                  # with jitter
[0.8, 1.5, 1.7, 2.1, 8.2, 8.1]
```

Why random? Imagine 500 clients failing in the same second. Without jitter they all come back in the same second, and knock the service over again.

**Careful with actions.** If a call *did* something, such as sending an email, a retry may do it twice. Give each action an id, and skip ids you have already handled. That makes it **idempotent**: safe to repeat.

## Structured output: ask, then check anyway

Most providers can force the answer into a schema. Use that. Then validate, because the right shape can hold wrong values.

```python
>>> from pydantic import BaseModel, Field, ValidationError
>>> class Ticket(BaseModel):
...     summary: str
...     priority: int = Field(ge=1, le=5)
>>> Ticket.model_validate_json('{"summary": "Cannot log in", "priority": 2}').priority
2
>>> try:
...     Ticket.model_validate_json('{"summary": "Cannot log in", "priority": 9}')
... except ValidationError as error:
...     print(error.errors()[0]["msg"])
Input should be less than or equal to 5
```

That message is useful twice: in your log, and sent back to the model so it can correct itself. You build this loop in [exercise 20](../exercises/starter/ex20_structured_output.py).

## Tool calls: a request, not an action

The model can't run anything. It sends a **request** with a name and arguments, and your code decides. So treat the arguments like input from a stranger: the tool must exist, the values must be valid, and this user must be allowed to do it.

## A plan B for everything

Put together, a call that survives a bad day:

```python
>>> def answer(question, models):
...     for name, model in models:
...         try:
...             return name, model(question)
...         except (TimeoutError, ConnectionError):
...             continue                       # in real code: retry first, and log it
...     return "none", "Sorry, I can't answer right now. Your question is saved."
>>> def broken(question):
...     raise TimeoutError
>>> answer("Where is my order?", [("main", broken), ("backup", lambda q: "Arriving Tuesday")])
('backup', 'Arriving Tuesday')
>>> answer("Where is my order?", [("main", broken), ("backup", broken)])
('none', "Sorry, I can't answer right now. Your question is saved.")
```

The last line matters most. **Everything can fail, so write the message the user sees when it does.** Test your prompts on the backup model too, because it will behave differently.

**Watch it move:** [When the model doesn't answer](https://kmmehedihassan.github.io/ai-ml-career-path/watch#plan-b)

## Before you call it done

- [ ] A timeout on every call
- [ ] Retries only for errors that can pass, with jitter and a limit
- [ ] Output checked before it is used
- [ ] A fixed model version, and a tested backup
- [ ] The reason for stopping is checked
- [ ] A spending limit, per user and per day
- [ ] The API key is in an environment variable, never in code or in the browser
- [ ] Each call logs the model, tokens, time and result ([lesson 15](15-planning-and-tracing.md))

## Check yourself

1. The API returns 400. Do you retry?
2. Your app shows nothing for nine seconds, then the full answer. What is the cheapest improvement?
3. An agent's "refund" tool timed out, and your code retried it. What can go wrong, and how do you prevent it?

<details>
<summary>Answers</summary>

1. No. The request itself is wrong, and will fail again.
2. Stream it. The total time stays the same, but people see progress at once.
3. Two refunds. The first may have worked even though the reply was lost. Send an id with each refund, so that a repeat is ignored.

</details>

**Practise:** [exercise 19](../exercises/starter/ex19_reliability.py) and [exercise 20](../exercises/starter/ex20_structured_output.py).

**Next:** [Lesson 15: Planning loops and traces](15-planning-and-tracing.md)
