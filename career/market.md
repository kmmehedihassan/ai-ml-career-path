# What the market asks for

**Counted at the start of January 2027** from 32,121 open jobs at 257 companies. Of those, 332 different jobs at 117 companies were really for an AI engineer, and 227 at 75 companies for an ML engineer.

You don't have to read all of this. Three sentences are enough:

1. Companies don't look for people who can call a model. They look for people who can **keep an AI product working**, and prove it.
2. An AI engineer is a **software engineer first**. Web code and APIs are asked for far more often than PyTorch.
3. Few posts are for juniors, so **finished work has to speak for you**. [Eight pieces of work](cv-works.md) shows what to build.

## What they ask for

![Chart comparing how often each skill is mentioned in AI engineer and ML engineer job posts. AI engineers: agents 83%, production 83%, APIs 66%, Python 59%. ML engineers: production 81%, Python 73%, PyTorch or TensorFlow 47%](../figures/market-skills.svg)

Look at the long lines, because they show where the two jobs differ:

| | AI engineer | ML engineer |
| --- | --- | --- |
| Agents | **83%** | 37% |
| APIs and backend | **66%** | 27% |
| TypeScript, JavaScript or a front end | **45%** | 5% |
| PyTorch or TensorFlow | 5% | **47%** |
| Fine-tuning | 13% | **24%** |
| A degree is mentioned | 27% | **55%** |

And where they are the same: **production** (83% and 81%), watching a system while it runs (53% and 48%) and **evaluation** (52% and 43%).

### Four things that may surprise you

- **Evaluation is asked for more often than RAG** (52% against 37%). A study that compared 2025 with 2026 found the share of employers who mention evaluation growing from 5% to 17% ([Hirewake](https://hirewake.com/blog/hiring-ai-engineers-2027)). [Lesson 10](../lessons/10-llm-evaluation.md) is for you.
- **LangChain or LangGraph appear in only 13%.** Learn the ideas first, and a framework when a job needs it.
- **Clear writing and speaking: 53%.** As often as evaluation, and easy to forget when you plan your week.
- **Working directly with customers: 31%.** One job in ten is called "forward deployed" or "deployment" engineer: somebody who sits with the customer and makes the product work there.

## How much experience?

![Bars for the years of experience that 221 posts ask for. 48 ask for three years or less, 65 ask for five, and 35 ask for eight](../figures/market-years.svg)

- Two posts in three name a number, and the most common is **five years**. Only 48 of 221 ask for three or less.
- In the title, **14 of 332** say intern, junior, associate or new graduate. That is 4%. Others count 3% ([Hirewake](https://hirewake.com/blog/hiring-ai-engineers-2027)) and 6% ([8bitconcepts](https://8bitconcepts.com/research/q2-2026-entry-level-ai-gap.html)).

That is hard, and it is better to know it now. So what do you do?

1. **Don't search for "junior AI engineer".** Search for software engineer, backend, full stack or support engineer in a company that **has** an AI product. Move across from inside.
2. **Years are a wish.** If you can show most of what the post asks for, and it says three years, apply with two.
3. **Experience can be made.** A tool that ten people use every week is experience, even if nobody paid you.

## From Bangladesh

**Remote is smaller than it looks.** 108 of the 332 jobs say remote, but almost all of them name a city, a country or a region. Only **two** were open to the whole world, and both were at one company. 15 were in Asia, all in India or Singapore.

**Local jobs look different.** Here are four AI engineer posts from Dhaka, read one by one: [one](https://orbitsq.com/careers), [two](https://bssoln.com/career/ai-engineer/), [three](https://career.nymphsolutions.com/jobs-vacancies/ai-engineer/) (closed at the end of 2025) and [four](https://thecvguy.net/bank-jobs/prime-bank-ai-engineer-2026/), from a bank. Four posts are an impression, and not a statistic.

| | In four Dhaka posts | In the big count |
| --- | --- | --- |
| Vector databases | all four | 19% |
| LangChain or something similar | three of four | 13% |
| Evaluation | two of four, as a short mention | 52% |
| Experience | 1+, 3+, 3 to 5, and 6+ years | most often 5 |

What to do with that:

- **For a local job,** have one RAG project with LangChain or LlamaIndex and a real vector database, because the posts ask for them by name. Then talk about **evaluation** in the interview. It shows that you can judge your own work.
- **For a remote job,** check the country **before** you write anything. Look for "APAC", "Asia" or "worldwide", or for companies that hire contractors.
- **Freelancing** is a third door. A small paid project for a real business gives you the customer story that one post in three asks for.

## What to do with your week

| If the posts you like ask for | Learn it here | Prove it with |
| --- | --- | --- |
| Agents, tools, MCP | [Lesson 11](../lessons/11-agents.md), [lesson 15](../lessons/15-planning-and-tracing.md), [lesson 18](../lessons/18-mcp.md) | [Work 2](cv-works.md#work-2-an-agent-with-a-brake) |
| Evaluation, RAG | [Lesson 9](../lessons/09-rag.md), [lesson 10](../lessons/10-llm-evaluation.md), [lesson 17](../lessons/17-better-search.md) | [Work 1](cv-works.md#work-1-an-assistant-that-can-prove-its-answers) |
| Prompting, context engineering | [Lesson 16](../lessons/16-context-engineering.md) | [Work 2](cv-works.md#work-2-an-agent-with-a-brake) |
| AI coding tools | [Lesson 20](../lessons/20-ai-coding-tools.md) | A true story about a mistake you caught |
| Production, APIs, Docker, monitoring | [Basics 18](../basics/18-a-solid-api.md) to 21 | [Work 3](cv-works.md#work-3-a-service-that-stays-up) |
| TypeScript, React | [Basics 22](../basics/22-a-page-for-your-model.md) | [Work 4](cv-works.md#work-4-a-page-that-people-can-use) |
| Cost and speed | [How an LLM is served](../theory/13-how-an-llm-is-served.md) | [Work 5](cv-works.md#work-5-half-the-cost-the-same-quality) |
| Customers | [Getting hired](getting-hired.md) | [Work 6](cv-works.md#work-6-one-real-customer) |
| PyTorch, fine-tuning | [Basics 16](../basics/16-pytorch.md), [how an LLM is made](../theory/12-how-an-llm-is-made.md) | [Work 7](cv-works.md#work-7-a-small-model-that-beats-a-big-prompt) |

**Not sure where you stand?** The [CV tool](https://kmmehedihassan.github.io/ai-ml-career-path/cv) finds your gaps, compares you with a job post and helps you repair your CV.

## How this was counted, and what it can't tell you

Everything was counted from the public job boards that companies publish on Greenhouse, Ashby and Lever. You can repeat it in a minute:

```bash
python market/collect_jobs.py
python market/count_jobs.py
```

- **Same job in five cities counts once,** and no company counts more than eight times.
- **"About us" texts are removed,** because every post of an AI company contains the word AI.
- **It is a list of words.** "Python" in a post may be a must, or nice to have. A skill written in other words is missed.
- **It leans towards American technology companies and startups,** because they use these boards. Banks, factories and local companies are mostly missing.
- **It counts open posts,** and not who was hired.

Other counts point the same way, each with its own limits: [9,760 posts from Built In](https://github.com/alexeygrigorev/ai-engineering-field-guide/blob/main/role/02-skills.md) in 2026 found Python in 72%, agents in 41% and RAG in 40%. [557 positions](https://hirewake.com/blog/hiring-ai-engineers-2027) in December 2026 found agents in 70%, evaluation in 43% and retrieval in 41%.

**Next:** [eight pieces of work that make your CV stronger](cv-works.md)
