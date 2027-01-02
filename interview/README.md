# Interview preparation

**Interview soon?** Use the short prep for your role: [AI engineer](ai-engineer-prep.md) or [ML engineer](ml-engineer-prep.md). Each has a self-check, twelve questions, and plans for 3, 7 or 14 days.

Want to practise talking? Try a [mock interview](https://kmmehedihassan.github.io/ai-ml-career-path/mock), alone and out loud.

New to programming? Warm up with the [starter questions](00-starter.md) first.

## What the rounds look like

Companies differ, so ask the recruiter for the list of rounds. A common set is:

| Round | What it tests | Prepare with |
| --- | --- | --- |
| Recruiter call | Motivation, communication, logistics | [Behavioural](07-behavioural.md) |
| Coding | Python, data structures, sometimes SQL | [Patterns](10-coding-patterns.md), [Python and SQL](01-python-sql.md), [exercises](../exercises/README.md) |
| ML or LLM knowledge | Whether you understand your tools | [ML](02-machine-learning.md), [deep learning](03-deep-learning.md), [LLMs](04-llm-rag-agents.md), [statistics](08-statistics.md) |
| Scenarios | Judgment when something goes wrong | [Scenario questions](09-scenarios.md) |
| Take-home or live build | Building **and measuring** something small | [Projects](../roadmap/projects.md) |
| System design | Trade-offs, production thinking | [MLOps](05-mlops.md), [system design](06-system-design.md) |
| Project deep dive | Whether you really did it | Your own projects |
| Behavioural | How you work with people | [Behavioural](07-behavioural.md) |

For applied AI roles, [one guide to 2026 interviews](https://www.techinterview.org/post/3233476824/ai-engineer-interview-rag-agents-evals/) says evaluation is where candidates fall short most often. Be the person who brings up measurement first.

## What to focus on

| Topic | AI engineer | ML engineer |
| --- | --- | --- |
| Python and coding | High | High |
| SQL | Medium | High |
| Classic ML | Medium | High |
| Statistics | Low to medium | Medium to high |
| Deep learning | Medium | High |
| LLMs, RAG, agents | High | Medium |
| MLOps | Medium | High |
| System design | High | High |

## The four-week plan

About 10 hours a week.

| Week | Focus | Do |
| --- | --- | --- |
| 1 | Coding and SQL | 10 easy or medium problems; redo exercises 01–04 and 13 from memory |
| 2 | Knowledge | `python quiz.py -n 15` each day; study what you miss with the [theory pages](../theory/README.md) and [memory tricks](../theory/memory-tricks.md) |
| 3 | Design and projects | One design walkthrough every other day, out loud, with a 40-minute timer |
| 4 | Mock interviews | Three full [mocks](11-mock-interviews.md) with a real person; prepare five stories |

**Only two days left?** Take the three-day plan for [AI engineers](ai-engineer-prep.md#three-day-plan) or [ML engineers](ml-engineer-prep.md#three-day-plan). Re-read the job post and match each duty to something you have done. Practise your introduction and your best project. Then run the quiz on your weakest topic, and sleep.

## How to answer a technical question

1. **Define** it in one sentence.
2. **Explain** how it works, with a small example.
3. **Trade-off:** say when it fails or what it costs.
4. **Experience:** say where you used it, if you did.

Example: *"What is overfitting?"*

> It's when a model learns the noise in its training data, so it does well there and badly on new data. Like a student who memorises past papers and fails a new exam. I spot it from the gap between training and validation scores. More data, a simpler model or regularisation help. In my churn project the gap was 0.15, and limiting tree depth brought it down to 0.04.

Use your own numbers, never these.

**When you don't know:** "I haven't used that. I'd expect it to work like X, because of Y. Is that close?" Honest reasoning scores. Bluffing gets noticed.

## In a coding round

1. Repeat the problem back and ask about edge cases.
2. Say your plan before you type.
3. Write the simple version first, then improve it.
4. Test it by hand on a small example and an empty one.
5. State the time and space cost.

If AI tools are allowed, say how you check their output. If you aren't sure they are allowed, ask.

## Questions to ask them

- How do you know whether the model is doing well today?
- What did the last person in this role find hardest?
- What would a great first three months look like?
- Who decides when a model is ready to ship?
