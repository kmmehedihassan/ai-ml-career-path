# Start here

Read this page once. It takes ten minutes, and it tells you where to begin, what to do each day, and what to ignore.

## Where do I begin?

Find the first line you can't honestly tick. That is your starting point.

| Can you... | If not, start at |
| --- | --- |
| Write a Python script with a loop and a function, without copying? | [Your first seven days](roadmap/first-week.md) |
| Put code on GitHub, and write a SQL query with a join? | [Week 5](roadmap/phase-1-foundations.md#week-5-git-and-the-terminal) |
| Load a CSV with pandas and say what a slope is? | [Week 7](roadmap/phase-1-foundations.md#week-7-numpy-and-pandas) |
| Split data, train a model and explain precision and recall? | [Week 9](roadmap/phase-2-machine-learning.md#week-9-what-learning-means) |
| Train a small neural network and read its loss curve? | [Week 17](roadmap/phase-3-deep-learning.md#week-17-one-neuron-then-many) |
| Build a RAG system and **measure** how good it is? | [Week 21](roadmap/phase-4-llms-rag-agents.md#week-21-how-an-llm-writes) |
| Put a model behind an API, with tests? | [Week 27](roadmap/phase-5-ship-it.md#week-27-a-model-behind-an-api) |
| All of it | [Week 31](roadmap/phase-6-get-hired.md#week-31-choose-a-problem-and-a-person) |

**Not sure?** Start one step earlier than you think. An easy week builds confidence, and a hard one in week 1 makes people quit.

## What the road looks like

![Two lines over 36 weeks. Real skill rises steadily. How it feels goes up and down, with dips at syntax errors, maths, backpropagation, deployment and interviews](figures/learning-curve.svg)

The blue line is what you can really do. The red line is how it feels. They are not the same, and the dips are normal:

- **Week 4:** every program breaks. That is what programming is.
- **Week 10:** symbols appear. Each one hides a simple idea.
- **Week 17:** backpropagation. Nobody understands it the first time.
- **Week 28:** it works on your computer and nowhere else.
- **Week 34:** the first interview goes badly. The third goes better.

When you reach a dip, don't change the plan. Slow down and keep going.

## How a step looks

Every week is a short list of steps, and each step has the same four parts:

| Part | Example from week 1 |
| --- | --- |
| **What** to do, and how long it takes | Learn, 1 hour: [Your first program](basics/01-your-first-program.md) |
| **How** to do it | Press Try it under each example, run it, and change one thing |
| **Done when** you can do this | Both tasks are solved |
| **Kind** | Learn, Practise, Build, Explain, or Apply |

On the [website](https://kmmehedihassan.github.io/ai-ml-career-path/) you see one step at a time, with a button that opens it and a button for the next one. So you never have to wonder what comes now.

## What depends on what

You don't need everything before you start the next thing. Follow the arrows.

```mermaid
flowchart LR
    P[Python] --> G[Git]
    P --> S[SQL]
    P --> N[NumPy and pandas]
    N --> M[Machine learning]
    M --> D[Deep learning]
    M --> E[Evaluation]
    D --> L[LLMs]
    L --> R[RAG]
    E --> R
    R --> A[Agents]
    P --> W[APIs and Docker]
    R --> C[Capstone]
    A --> C
    W --> C
    C --> J[Interviews]
```

Evaluation feeds into everything after it. It is the skill that most beginners skip and most interviewers ask about.

## How to study one week

![Bar chart of a ten-hour week: 4 hours learning, 5 hours building, 1 hour explaining](figures/study-week.svg)

1. **Learn (4 hours).** Read the week's lessons here. They show one small part at a time. Guess what each example prints before you look, and then run it. Keep a pencil in your hand.
2. **Build (5 hours).** Close it, and make the thing yourself.
3. **Explain (1 hour).** Write five lines as if to a friend. Where you get stuck is what to review.

A study session of 75 minutes:

| Minutes | Do |
| --- | --- |
| 0–5 | Without looking, write what you remember from last time |
| 5–30 | Learn one small thing |
| 30–70 | Use it in code |
| 70–75 | Write tomorrow's first step, so that starting is easy |

## Your first hour, right now

- [ ] Choose your starting point in the table above
- [ ] Choose your study days and times, and put them in your calendar
- [ ] Open that week and do **only the first step**
- [ ] Tell one person that you started

That is enough for today.

## Coming back tomorrow

Starting is easy. Coming back is the skill. Open the [Today page](https://kmmehedihassan.github.io/ai-ml-career-path/today) once a day and do **one** small thing. A bird named Doel will be pleased, and your mango tree grows a leaf. More in [study habits](roadmap/study-habits.md).

## What to ignore for now

- **Which laptop to buy.** Any computer from the last eight years or so is fine. Heavy work runs free in the cloud. No computer today? The [sandbox](https://kmmehedihassan.github.io/ai-ml-career-path/sandbox) and the [coding exercises](exercises/README.md) work in a phone browser.
- **Which framework is best.** Learn the idea once, and the next framework takes a weekend.
- **Finishing all the maths first.** Learn it when a week asks for it.
- **Today's AI news.** A new model every week changes very little in what you need to learn.
- **Other people's speed.** They started at a different place.

## When you get stuck

**Code does something strange?** Paste it into the [sandbox](https://kmmehedihassan.github.io/ai-ml-career-path/sandbox) and press **Step through**. Watch the line where a variable stops being what you expected.

1. Read the last line of the error out loud.
2. Make the smallest example that still fails.
3. Ask an AI assistant to **explain** the error, not to fix it.
4. After an hour, ask a person and show what you tried.
5. Still stuck? Take the next step anyway and come back tomorrow. Sleep helps more than you think.

**Next:** open [the week-by-week roadmap](roadmap/README.md).
