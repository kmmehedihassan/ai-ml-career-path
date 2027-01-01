# Phase 4: LLMs, RAG and agents, step by step

**Weeks 21 to 26.** At the end you can build an LLM system, prove how good it is, and keep it safe.

You need access to a model. A small open model on your own computer costs nothing. A hosted API costs a little, so **set a spending limit before your first call**.

## Week 21: How an LLM writes

**The idea:** it predicts one piece of text at a time, and never checks whether it is true.

- [ ] **2 h:** Work through [lesson 7](../lessons/07-tokens-and-sampling.md)
- [ ] **1 h:** Read [how an LLM is made](../theory/12-how-an-llm-is-made.md)
- [ ] **1 h:** Work through [lesson 14](../lessons/14-calling-an-llm-api.md)
- [ ] **3 h:** Do [exercises 15 and 20](../exercises/README.md)
- [ ] **3 h:** Write a script that turns messy text into checked JSON, using a real model, with a timeout and retries

**Move on when:** your code validates every model output, and survives a timeout.

## Week 22: Search by meaning

**The idea:** similar meanings sit close together, and exact codes don't.

- [ ] **1 h:** Read [embeddings](../theory/11-embeddings.md)
- [ ] **6 h:** Do [exercises 11 and 16](../exercises/README.md)
- [ ] **2 h:** Compare keyword and vector search on ten questions of your own
- [ ] **1 h:** Write down two questions each one wins

**Move on when:** you know when keyword search wins.

## Week 23: An open-book exam

**The idea:** find the right page first, then answer from it.

- [ ] **2 h:** Read [lesson 9](../lessons/09-rag.md)
- [ ] **1 h:** Run the [mini RAG](../examples/mini_rag/README.md) and read its failures
- [ ] **2 h:** Write 50 test questions for your own documents, 10 with no answer. Do this **first**
- [ ] **5 h:** Start [project 3](projects.md#project-3-a-rag-assistant-with-an-evaluation-set)

**Move on when:** it says "I don't know" when it should.

## Week 24: Prove it

**The idea:** change one thing, measure, and keep what helps.

- [ ] **2 h:** Work through [lesson 10](../lessons/10-llm-evaluation.md)
- [ ] **2 h:** Read 30 bad answers and count the reasons
- [ ] **4 h:** Fix the biggest group. Measure again
- [ ] **2 h:** Write the results table, including what made it worse

**Move on when:** you have a number, and a change that improved it.

**This is the most important week for AI engineer interviews.** Don't rush it.

## Week 25: Give it tools

**The idea:** the model asks, and your code decides.

- [ ] **2 h:** Read [lesson 11](../lessons/11-agents.md)
- [ ] **3 h:** Do [exercise 12](../exercises/README.md)
- [ ] **1 h:** Read [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [ ] **1 h:** Work through [lesson 15](../lessons/15-planning-and-tracing.md)
- [ ] **3 h:** Start [project 4](projects.md#project-4-an-agent-that-fails-safely) with two tools, a step limit and a trace

**Move on when:** your agent cannot loop forever.

## Week 26: Make it safe

**The idea:** limits belong in code, not in the prompt.

- [ ] **1 h:** Read [responsible AI](../theory/18-responsible-ai.md)
- [ ] **1 h:** Read [how an LLM is served](../theory/13-how-an-llm-is-served.md), and estimate your project's cost
- [ ] **2 h:** Attack your own agent with a hidden instruction in a document
- [ ] **5 h:** Finish project 4: limits, approvals, traces and 20 test tasks
- [ ] **1 h:** `python quiz.py --topic llm`

**Move on when:** you can say when **not** to use an agent.

**You can now:** do the core work of a junior AI engineer.

**Next:** [Phase 5: ship it](phase-5-ship-it.md)
