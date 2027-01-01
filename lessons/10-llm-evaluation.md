# Lesson 10: Evaluating LLM systems

> **In one line:** how to prove that an LLM system works.

**Level:** medium. **Time:** 60 minutes. **You need:** [Lesson 3](03-metrics.md), [Lesson 9](09-rag.md).

Many people can build an LLM demo. Far fewer can prove it works. If you learn one thing from this repo for AI engineering interviews, make it this.

## The loop

```mermaid
flowchart LR
    A[Collect real examples] --> B[Read the failures]
    B --> C[Name and count them]
    C --> D[Fix the biggest group]
    D --> E[Re-run all tests]
    E --> A
```

Most beginners skip steps 2 and 3 and change the prompt until it "feels better".

## Step 1: Build a small golden set

Start with 30 to 50 examples in a file. Good ones come from real users, support tickets and your own attempts to break it. Cover:

- Common questions, in users' real wording, typos included
- Hard ones, such as comparing two documents
- **Questions with no answer**, which test whether it admits it
- Attacks and rude messages

## Step 2: Read failures, then count them

Open 30 bad answers and write a short note on each. Then group the notes:

| Failure | Count |
| --- | --- |
| The right page wasn't retrieved | 14 |
| Ignored a date in the source | 8 |
| Right answer, wrong format | 5 |
| Invented a detail | 3 |

Now you know what to do on Monday: fix retrieval. A new prompt would have touched the wrong problem.

## Step 3: Choose the cheapest check that works

1. **Code.** Is it valid JSON? Is the cited page real? Is the total right? Free, instant and never moody.
2. **Comparison with a reference answer.** Good when there is one right answer.
3. **LLM judge.** For tone, faithfulness and completeness.
4. **People.** The most trusted and the slowest. Use them to check the judge.

Ask a judge **narrow yes/no questions**. "Is every claim supported by the sources?" works better than "Rate this from 1 to 10".

## Step 4: Check the judge

Label 50 answers yourself and compare. Raw agreement can mislead, so look at **Cohen's kappa**, which removes agreement by luck.

Say you marked 45 good and 5 bad, and a lazy judge calls everything good:

```python
>>> agreement = 45 / 50
>>> by_luck = (45/50) * (50/50) + (5/50) * (0/50)
>>> kappa = (agreement - by_luck) / (1 - by_luck)
>>> agreement, round(kappa, 2)
(0.9, 0.0)
```

90% agreement, and a kappa of 0. The judge has learned nothing. Always check how many of the **bad** answers it catches.

## Step 5: Is the improvement real?

Version A passed 38 of 50 and version B passed 41 of 50. Is B better? Estimate the uncertainty in one score:

```python
>>> import math
>>> def margin(passed, n):
...     p = passed / n
...     return round(1.96 * math.sqrt(p * (1 - p) / n), 2)
>>> 41 / 50, margin(41, 50)
(0.82, 0.11)
```

![An 82% score is uncertain by 11 points with 50 questions, 5 points with 200, and 2 points with 1,000](../figures/margin-of-error.svg)

0.82 ± 0.11. Three extra passes out of 50 could easily be luck. Either test on more examples, or compare the two versions **question by question**: if B fixed 5 and broke 2, read those 7.

## Step 6: Keep watching after launch

Offline tests can't imagine everything users do. So in production:

- Save traces: the question, what was retrieved, the answer, cost and time. Mask private data.
- Collect signals: thumbs down, rephrased questions, requests for a human.
- Review a random sample each week, not only complaints.
- Turn every serious failure into a permanent test.

## Say this in an interview

> "I'd start with about 50 real questions, including some with no answer. I'd measure retrieval and answers separately, read the failures and group them, and fix the biggest group. For quality that code can't check I'd use an LLM judge, after confirming it agrees with human labels. Then I'd run the set on every change, so we catch regressions before users do."

## Check yourself

1. Why include questions that have no answer?
2. Your judge agrees with people 92% of the time. What else do you ask?
3. You change the prompt and the score goes from 80% to 84% on 50 questions. Do you ship it?

<details>
<summary>Answers</summary>

1. Otherwise you never notice that the system invents answers.
2. How many of the bad answers it catches, or its kappa.
3. Not on that evidence alone. It is only 2 questions. Look at which ones changed, or test more.

</details>

**Practise:** the [mini RAG example](../examples/mini_rag/README.md) has a golden set and an evaluation script you can change.

**Next:** [Lesson 11: Agents that don't run away](11-agents.md)
