# Lesson 20: Building with AI coding tools

> **In one line:** the assistant writes, and you stay responsible, so plan small, test, and read every line.

**Level:** easy. **Time:** 45 minutes. **You need:** [Git](../basics/10-git.md), [tests](../basics/06-errors-and-tests.md).

One AI engineer job in four now mentions tools such as Claude Code, Cursor or Copilot. Companies don't look for people who can press the button. They look for people who can **trust the result, and say why**.

## Know your colleague

Think of a new colleague who types very fast, has read every book, never gets tired, and never complains. But:

- He rarely says "I don't know"
- He forgets everything when he goes home
- He wants to please you, so he says "fixed!" a little too early
- He doesn't know why your company does things the way it does

You can do great work together. You wouldn't let him publish alone on his first day.

## Does it make you faster?

It feels like it, and **feelings are a bad measure**. In a [careful experiment](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) in early 2025, 16 experienced developers did 246 real tasks in projects they knew well. For each task, chance decided if they could use AI:

![Before: they expected to be 24% faster. After: they believed they had been 20% faster. Measured: 19% slower](../figures/felt-and-measured.svg)

That was one group, in big projects they knew by heart, with the tools of that time. The same researchers [looked again in 2026](https://metr.org/blog/2026-02-24-uplift-update/). They think the tools help more now, but call their own new numbers weak evidence. So nobody can promise you a percentage. What stays true is the gap between the first two bars and the last one. **Measure your own work:** how long until it was really finished, and not until the first code appeared.

## The loop that works

**Watch it move:** [Building with an AI assistant](https://kmmehedihassan.github.io/ai-ml-career-path/watch#coding)

**1. Say what you want, and how you will check it.**

| Weak | Strong |
| --- | --- |
| "Add a login" | "Add a login with email and password to `app.py`. Use the `users` table. Five wrong tries lock the account for 15 minutes. Don't change the public pages. Write the tests first" |
| "Fix the bug" | "`total()` returns 0 for an empty cart, and it should raise `EmptyCart`. Here is the error. Find the reason before you change anything" |

**2. Ask for a plan, before any code.** Read it. This is the cheapest moment to say no.

**3. Go in small steps.** One step, one check, one commit. If it goes wrong, you throw away ten minutes and not a day.

**4. Let machines check first.** Tests, types and linters find the boring mistakes.

**5. Read the whole change.** You can't explain a line? Ask, or delete it.

## Give it the house rules

The assistant forgets you every evening. Write a short file that it reads at the start. Many tools look for a file such as `AGENTS.md` or `CLAUDE.md`:

```text
# House rules
- Run the tests with: pytest -q
- Money is stored in paisa, as whole numbers. Never use float
- Don't add a package without asking
- Never change files in migrations/
- If a test fails, don't change the test. Say why it fails
```

Keep it short, because it sits [on the desk](16-context-engineering.md) in every call. Add a line when the same mistake happens twice.

## Code that looks right

Read this function. An assistant could easily write it, and it looks professional:

```python
>>> def median(numbers):
...     """Return the middle value."""
...     ordered = sorted(numbers)
...     return ordered[len(ordered) // 2]
>>> median([3, 1, 2])
2
```

It works! Now a second test, with an even count. The middle of 1, 2, 3, 4 is 2.5:

```python
>>> median([1, 2, 3, 4])
3
```

Wrong, without any error. **One friendly example proves almost nothing.** Ask for the unfriendly ones: empty, one item, an even number, negative, huge, and text where a number should be. Better, write these tests **before** it writes the code.

## What to look for when you read

- **A test was changed or deleted** to make it green
- **An error was hidden:** `except Exception: pass`
- **A package you have never heard of.** Assistants sometimes invent names, and criminals register those names with bad code inside. Look it up before you install it
- **A password or key** written into the code
- **Much more code than you asked for**
- **Something you already have,** written a second time
- **Old ways of doing it.** It learned from the past, and libraries change ([lesson 18](18-mcp.md) has an example)

## What you never give away

- **Secrets and customer data.** Know what your company allows, and where the text goes
- **Dangerous commands without reading.** Deleting, publishing, paying, changing a live database: you press the key
- **The decision** what to build, and if it is good enough

## And while you are learning?

Be careful here. If the assistant solves your exercises, **it** gets the practice.

1. **First 30 to 45 minutes alone.** Being stuck is where learning happens
2. Then ask for a **hint**, and not for the answer: "Don't show me code. Which idea am I missing?"
3. Let it **test you**: "Ask me five questions about this function"
4. Close it, and write the solution again from an empty file

Use it freely for boring things you already understand. Use it carefully for things you want to understand.

## Say this in an interview

Some interviews now let you use an assistant, and watch **how** you do it. Think aloud:

> "I ask for a plan first, because a wrong plan is cheap to fix. I keep the steps small and run the tests after each one. I read the change before I commit it, and I look especially at changed tests and hidden errors. Last week it invented a function that doesn't exist, and the test caught it."

Replace the last sentence with a true story of your own.

## Check yourself

1. The assistant says "all tests pass now". What do you look at first?
2. Why ask for a plan before the code?
3. It suggests installing `fast-json-tools-pro`. What do you do?

<details>
<summary>Answers</summary>

1. Whether the tests themselves were changed or removed. Then read the rest of the change.
2. A mistake in the plan costs a minute. The same mistake in finished code costs hours.
3. Look it up first: does it exist, who makes it, and do you need it? Invented names can be registered by criminals.

</details>

**Practise:** take your solution of any [exercise](../exercises/README.md). Ask an assistant to review it, and then find one thing that it got wrong or missed.

**You have finished the lessons.** For more ideas, see the [theory pages](../theory/README.md).
