# AI engineer: short job prep

For an interview that is close. Two hours a day is enough. More time? Use the [four-week plan](README.md).

**The job in one line:** build reliable products on top of models that somebody else trained.

**What they really check:** can you find out *why* an LLM system fails, and prove that your fix worked?

## Can you explain these?

Be honest. Tick only what you could say out loud, without notes, in two minutes.

- [ ] **How an LLM writes:** tokens, temperature, and why it makes things up ([lesson 7](../lessons/07-tokens-and-sampling.md))
- [ ] **RAG from start to finish:** chunk, search, rerank, answer with sources ([lesson 9](../lessons/09-rag.md))
- [ ] **Debugging RAG:** was the right passage in the prompt? ([lesson 9](../lessons/09-rag.md#measure-retrieval-by-itself))
- [ ] **Evaluation:** golden sets, failure groups, checking an LLM judge ([lesson 10](../lessons/10-llm-evaluation.md))
- [ ] **Agents and tools:** the loop, limits, and when not to use one ([lesson 11](../lessons/11-agents.md))
- [ ] **Prompt injection:** why no prompt fixes it, and what does ([lesson 11](../lessons/11-agents.md#prompt-injection-the-risk-you-must-be-able-to-explain))
- [ ] **LLM APIs:** timeouts, retries, streaming, a backup ([lesson 14](../lessons/14-calling-an-llm-api.md))
- [ ] **Cost and speed:** where the tokens and the seconds go ([how an LLM is served](../theory/13-how-an-llm-is-served.md))
- [ ] **Python and APIs:** type hints, async, validation, clear errors ([lesson 13](../lessons/13-python-for-backends.md))

## Twelve questions to practise first

1. [How does an LLM generate text?](04-llm-rag-agents.md)
2. [Why do LLMs hallucinate, and how do you reduce it?](04-llm-rag-agents.md)
3. [Walk through a RAG pipeline.](04-llm-rag-agents.md)
4. [Why combine keyword and vector search?](04-llm-rag-agents.md)
5. [Your RAG system gives wrong answers. How do you debug it?](04-llm-rag-agents.md)
6. [RAG, fine-tuning or a better prompt: how do you choose?](04-llm-rag-agents.md)
7. [How do you evaluate something with no single right answer?](04-llm-rag-agents.md)
8. [What is an agent, and how does it differ from a workflow?](04-llm-rag-agents.md)
9. [What is prompt injection?](04-llm-rag-agents.md)
10. [How do you cut LLM cost and latency?](04-llm-rag-agents.md)
11. [How do you call an LLM API reliably?](04-llm-rag-agents.md)
12. [Users say the chatbot "got worse", but nothing was deployed. How do you investigate?](09-scenarios.md)

In a terminal: `python quiz.py --topic ai-engineer -n 12`

## Three-day plan

- [ ] **Day 1:** Tick the list above. Study your two weakest topics, then practise the twelve questions out loud
- [ ] **Day 2:** Do [design 1](06-system-design.md#design-1-a-customer-support-assistant) with a 40-minute timer. Do [exercise 12](../exercises/README.md)
- [ ] **Day 3:** Practise your introduction and your best project. Repeat the questions you missed. Stop early and sleep

## Seven-day plan

- [ ] **Day 1:** Tick the list above. Read the job post, and match each duty to something you have done
- [ ] **Day 2:** Lessons [9](../lessons/09-rag.md) and [10](../lessons/10-llm-evaluation.md). Questions 1 to 6 out loud
- [ ] **Day 3:** Lesson [11](../lessons/11-agents.md). Questions 7 to 12 out loud
- [ ] **Day 4:** Coding without help: [exercise 11](../exercises/README.md), then [exercise 12](../exercises/README.md)
- [ ] **Day 5:** [Design 1](06-system-design.md#design-1-a-customer-support-assistant) and [design 4](06-system-design.md#design-4-invoice-data-extraction), with a timer
- [ ] **Day 6:** One full mock with a real person: [script B](11-mock-interviews.md#script-b-ai-engineer-60-minutes)
- [ ] **Day 7:** Fix one weak point from the mock. Prepare your questions for them. Rest

## Fourteen-day plan

- [ ] **Days 1–2:** Tick the list above. Lessons [7](../lessons/07-tokens-and-sampling.md) and [9](../lessons/09-rag.md)
- [ ] **Days 3–4:** Lesson [10](../lessons/10-llm-evaluation.md). Run the [mini RAG](../examples/mini_rag/README.md), and explain its results table
- [ ] **Days 5–6:** Lesson [11](../lessons/11-agents.md). [Exercise 12](../exercises/README.md) and [exercise 20](../exercises/README.md)
- [ ] **Days 7–8:** Python and [coding patterns](10-coding-patterns.md): one problem a day, talking while you type
- [ ] **Days 9–10:** Three [system designs](06-system-design.md), out loud, with a timer
- [ ] **Days 11–12:** Two mocks with [script B](11-mock-interviews.md#script-b-ai-engineer-60-minutes), and five [stories](07-behavioural.md)
- [ ] **Days 13–14:** Repeat every question you missed. Practise your project in two minutes. Rest

## More than two weeks? The ten steps, in order

Each step builds on the one before it. Don't tick a step because you read about it. Tick it when you **built** something with it.

- [ ] **1. Python and backends:** type hints, Pydantic, async, FastAPI. Ship one API before you touch a model ([lesson 13](../lessons/13-python-for-backends.md), [first API](../examples/first_api/README.md))
- [ ] **2. ML basics:** splits, overfitting, precision and recall, and what an accuracy number hides ([lesson 3](../lessons/03-metrics.md), [lesson 4](../lessons/04-honest-evaluation.md))
- [ ] **3. How LLMs work:** tokens, attention, context windows, sampling, hallucination ([lesson 7](../lessons/07-tokens-and-sampling.md), [lesson 8](../lessons/08-attention.md))
- [ ] **4. LLM APIs:** streaming, structured output, tool calls, retries ([lesson 14](../lessons/14-calling-an-llm-api.md), [exercise 20](../exercises/README.md))
- [ ] **5. RAG:** chunking, embeddings, hybrid search, reranking, on your own messy documents ([lesson 9](../lessons/09-rag.md), [lesson 17](../lessons/17-better-search.md), [lesson 19](../lessons/19-real-documents.md), [project 3](../roadmap/projects.md#project-3-a-rag-assistant-with-an-evaluation-set))
- [ ] **6. Evaluation:** golden sets, LLM judges, error analysis. Before agents, not after ([lesson 10](../lessons/10-llm-evaluation.md))
- [ ] **7. Agents:** tool schemas, context, memory, MCP, planning, and when a plain workflow is enough (lessons [11](../lessons/11-agents.md), [15](../lessons/15-planning-and-tracing.md), [16](../lessons/16-context-engineering.md) and [18](../lessons/18-mcp.md))
- [ ] **8. Fine-tuning:** LoRA, QLoRA, SFT and DPO. Only when prompts and RAG stop improving your scores ([how an LLM is made](../theory/12-how-an-llm-is-made.md))
- [ ] **9. Serving and cost:** batching, quantisation, prompt caching, cost per request ([how an LLM is served](../theory/13-how-an-llm-is-served.md))
- [ ] **10. Operations and security:** traces, guardrails, prompt injection, and what not to give a model access to ([lesson 15](../lessons/15-planning-and-tracing.md#what-not-to-give-a-model-access-to), [responsible AI](../theory/18-responsible-ai.md))

## Your two-minute project

They will ask about one project in depth. Fill this in, with your own true numbers:

> I built **[what]** for **[who]**. The hard part was **[problem]**. I tested it on **[how many]** real questions. The first version got **[score]**. Most failures came from **[cause]**, so I changed **[one thing]**, and it reached **[score]**. It still fails at **[weakness]**, and next I would **[step]**.

**No numbers yet?** That is your most useful evening: write 20 test questions for your project and run them.

## On the day

- Ask about users and the cost of mistakes **before** you name a tool.
- Bring up evaluation before they do.
- If you don't know, say so, and reason out loud.
- Ask them: "How do you know whether the system is doing well today?"
