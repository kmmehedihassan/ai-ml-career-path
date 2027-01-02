# Lesson 16: Context engineering

> **In one line:** the model knows only what is on its desk right now, so decide on purpose what you put there.

**Level:** medium. **Time:** 50 minutes. **You need:** [Lesson 11](11-agents.md), [Lesson 14](14-calling-an-llm-api.md).

Imagine an exam where you may use everything that fits on a small desk. You can't bring the library. What do you take, and what do you throw away when the desk is full?

That desk is the **context window**. Prompt engineering is writing one good note. Context engineering is running the whole desk, for a task that takes fifty steps. More than one AI engineer job in three asks for prompting or context engineering.

## What is on the desk?

Everything the model can use in one call, counted in tokens:

| Part | Who puts it there | Typical mistake |
| --- | --- | --- |
| Rules (system prompt) | You | Ten pages of "never do..." |
| Tool descriptions | You, or an [MCP server](18-mcp.md) | 40 tools, and the task needs 3 |
| Documents | Your search | 20 chunks, because more feels safer |
| Conversation | The user and the model | Never cleaned |
| Tool results | Your tools | A whole file, when one line was needed |

Count it. Most people are surprised:

```python
>>> desk = {"rules": 1500, "tool descriptions": 9000, "documents": 12000, "conversation": 14000, "tool results": 61000}
>>> used = sum(desk.values())
>>> used, f"{used / 128000:.0%}"
(97500, '76%')
>>> max(desk, key=desk.get)
'tool results'
```

![A bar of 128,000 tokens. Tool results take almost half of it, and the rules are a thin slice at the start](../figures/context-desk.svg)

In agents, the biggest part is usually **tool results**, and not the prompt that everybody polishes.

## Why not just use a bigger window?

**1. A full desk makes the model worse.** As the window fills, models get worse at finding the right detail in it. This is called [context rot](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents). It happens before the limit, and there is no error message.

**2. You pay for the whole desk at every step.** The model remembers nothing, so each step sends everything again. Here is an agent that starts with 10,000 tokens and adds 3,000 at every step:

```python
>>> def total_read(steps, start=10_000, added=3_000, keep=None):
...     total = 0
...     for step in range(steps):
...         results = step if keep is None else min(step, keep)
...         total += start + added * results
...     return total
>>> total_read(10), total_read(40)
(235000, 2740000)
```

Four times as many steps cost **almost twelve times** as much. Now keep only the last three results:

```python
>>> total_read(40, keep=3)
742000
>>> f"{1 - total_read(40, keep=3) / total_read(40):.0%} less"
'73% less'
```

One small rule, and three quarters of the reading is gone.

**Watch it move:** [The model's desk fills up](https://kmmehedihassan.github.io/ai-ml-career-path/watch#window)

## Five moves that keep the desk clean

**1. Fetch late.** Don't load every document at the start. Give the model names, paths or links, and a tool to open them. You don't carry all your books to the exam if the shelf is beside you.

**2. Return less.** A tool should return what the next decision needs: 20 rows and "480 more exist", not 500 rows.

**3. Throw away.** Old tool results are the safest thing to delete. The model can ask again.

```python
>>> def clear_old_results(messages, keep=2):
...     old = [m for m in messages if m["role"] == "tool"][:-keep]
...     return [{**m, "content": "[cleared, call the tool again if needed]"} if m in old else m for m in messages]
>>> chat = [
...     {"role": "user", "content": "Why did sales fall?"},
...     {"role": "tool", "content": "9,000 rows of March"},
...     {"role": "tool", "content": "9,000 rows of April"},
...     {"role": "tool", "content": "Dhaka: -38% in April"},
... ]
>>> [m["content"] for m in clear_old_results(chat)]
['Why did sales fall?', '[cleared, call the tool again if needed]', '9,000 rows of April', 'Dhaka: -38% in April']
```

**4. Summarise, and start again.** When the desk is nearly full, write a summary and continue with a clean one. This is **compaction**. Keep the goal, the decisions and their reasons, exact names and numbers, and the open questions. Drop the raw results and the wrong turns.

**5. Write it down.** What must survive goes into a file or a database: `notes.md` with the plan and what is finished. The desk is for thinking. Paper is for remembering.

## Helpers with their own desk

A **sub-agent** is a helper with an empty desk and one clear question: "Read these 30 files, and tell me where the price is calculated." It reads 60,000 tokens and returns 300. Your main agent's desk stays clean.

It isn't free. You pay for the helper's reading, and the helper knows only what you told it. Use one when the **reading is long and the answer is short**. Don't use one when the work needs the whole story, such as writing one consistent text.

## Order matters: what stays the same goes first

Providers can reuse the beginning of a prompt they have just read. This is **prompt caching**, and it makes that part much cheaper and faster ([how it works](../theory/13-how-an-llm-is-served.md)). But it works only up to the **first difference**:

```python
>>> from os.path import commonprefix
>>> def reused(before, after):
...     return len(commonprefix([before.split(), after.split()])) / len(after.split())
>>> rules = "You answer questions about our shop . " * 20
>>> bad = [f"Time is {t} . {rules} Question {t}" for t in ("10:01", "10:02")]
>>> good = [f"{rules} Time is {t} . Question {t}" for t in ("10:01", "10:02")]
>>> f"{reused(*bad):.0%}", f"{reused(*good):.0%}"
('1%', '97%')
```

The same words, in another order. The clock at the top destroyed the cache for everything behind it. So: **rules, tools, documents, conversation, and the newest thing last.**

## The test that needs no computer

Print the full context of one call. Give it to a friend who knows nothing about your project, and ask: **could you do the task with only this?**

- "What is a 'B2 ticket'?" Then the model doesn't know it either.
- "These two rules say the opposite." The model saw that too.
- "Why are there 400 lines about delivery?" Good question.

Ten minutes of this is often worth more than a day of changing words in the prompt.

## Say this in an interview

> "I treat the context as a budget. I log how many tokens each part takes, I fetch documents late, I clear old tool results, and I compact before the window is full. I keep the stable part first, so caching works. And I measure it: after each change I run the same test questions, because a shorter context is only better if the answers stay right."

## Check yourself

1. Your agent works well for ten steps and gets confused after thirty. What do you look at first?
2. Why does a date at the top of the system prompt cost money?
3. When is a sub-agent a bad idea?

<details>
<summary>Answers</summary>

1. What fills the context at step thirty. Old tool results are the usual suspect: clear them, or summarise.
2. It changes with each call, so the cached beginning ends there, and everything behind it is read again at the full price.
3. When the work needs the whole story, or when the question and the answer are both short. The helper sees only what you tell it.

</details>

**Practise:** print the context of step 1 and of the last step in your [project 4](../roadmap/projects.md#project-4-an-agent-that-fails-safely), and count the tokens of each part.

**Next:** [Lesson 17: Search that finds the right page](17-better-search.md)
