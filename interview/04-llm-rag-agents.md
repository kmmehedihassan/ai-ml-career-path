# LLMs, RAG and agents

## How LLMs behave

### How does an LLM generate text?

<details>
<summary>Answer</summary>

It splits text into tokens, predicts a probability for every possible next token, picks one, adds it to the input and repeats. Everything it "says" comes from that loop. It isn't looking facts up unless you give it a tool or documents.

</details>

### What is a token, and why should an engineer care?

<details>
<summary>Answer</summary>

A piece of text, often part of a word. Price, speed and context limits are all counted in tokens. Languages that appear less in the tokenizer's training data, such as Bengali, often use more tokens for the same meaning, so they can cost more and fill the context faster. Measure it with the model's own tokenizer.

</details>

### What do temperature and top-p do?

<details>
<summary>Answer</summary>

**Temperature** reshapes the probabilities: low makes the likely token dominate, high spreads choices out. **Top-p** keeps only the smallest set of tokens whose probabilities add up to p. Use low temperature for extraction and higher for brainstorming. Even at 0, hosted models may not give identical output every time. Some newer models restrict these settings, so check the docs.

</details>

### Why do LLMs hallucinate, and how do you reduce it?

<details>
<summary>Answer</summary>

They are trained to produce likely text, not to check truth, and training often rewards guessing over saying "I don't know". To reduce it, supply sources with retrieval, ask for citations and check them, allow "not found" as an answer, use tools for maths and lookups, and measure the rate on a test set. You can reduce hallucination but not remove it, so design for mistakes.

</details>

### What is a context window? Is bigger always better?

<details>
<summary>Answer</summary>

The maximum number of tokens a model can handle at once, input and output together in many APIs. Bigger isn't automatically better. Long prompts cost more, run slower, and models can miss details buried in them. Send what is relevant, not everything you have.

</details>

### What is context engineering?

<details>
<summary>Answer</summary>

Deciding what the model sees at each step: rules, tools, documents, conversation and tool results. Prompt engineering writes one good instruction. Context engineering manages the whole window over a long task. The main moves: fetch documents only when they are needed, return less from tools, clear old tool results, summarise before the window is full, and save important facts outside. It matters because models get worse at finding details in a full window, and because every step pays for everything in it ([lesson 16](../lessons/16-context-engineering.md)).

</details>

### Your agent works for ten steps and gets confused after thirty. Why?

<details>
<summary>Answer</summary>

Look at what fills its context at step thirty. Usually old tool results push out or hide the goal. I would print the context, count the tokens of each part, then clear old results, make tools return less, and compact into a summary that keeps the goal, the decisions, exact names and the open questions. Then I would run the same test tasks again. Also check the other cause: errors add up, so at 95% per step, twenty steps succeed only 36% of the time.

</details>

### Why can the order of a prompt change its cost?

<details>
<summary>Answer</summary>

Prompt caching reuses the beginning of a prompt, but only up to the first difference. Stable parts go first: rules, tools, documents. What changes goes last. A date or a user's name at the top breaks the cache for everything behind it.

</details>

### How do you get reliable JSON from an LLM?

<details>
<summary>Answer</summary>

Use the provider's structured output or tool calling with a schema. Then validate it in code, for example with Pydantic. On failure, retry once with the error message, then fall back. Valid JSON can still contain wrong values, so check the meaning too: dates in range, totals that add up.

</details>

## RAG

### What is RAG, and why use it?

<details>
<summary>Answer</summary>

Retrieval-augmented generation: find relevant documents first, then ask the model to answer using them. It turns a closed-book exam into an open-book one. You get fresh and private knowledge, citations, and updates without retraining.

</details>

### Walk through a RAG pipeline.

<details>
<summary>Answer</summary>

**Ahead of time:** load documents → clean → split into chunks → embed → store with metadata.

**For each question:** optionally rewrite the query → retrieve by keyword and vector → filter by permissions → rerank → build the prompt → generate with citations → check and log.

Apply permissions **during retrieval**. Never fetch a secret document and hope the prompt keeps it private.

</details>

### How do you choose chunk size?

<details>
<summary>Answer</summary>

Small chunks match precisely but lose context. Large ones keep context but blur the meaning and waste tokens. Start with the document's own structure (headings, paragraphs) at a few hundred tokens with a little overlap. Then test two or three sizes on your evaluation set. "I measured it" is a better answer than any fixed number.

</details>

### Why combine keyword and vector search?

<details>
<summary>Answer</summary>

Vector search understands meaning: "car won't start" finds "engine failure". Keyword search (BM25) is better for exact strings such as error codes, names and part numbers. Hybrid search runs both and merges the lists, often with reciprocal rank fusion. You build that in [exercise 11](../exercises/starter/ex11_retrieval.py).

</details>

### What does a reranker do?

<details>
<summary>Answer</summary>

Retrieval embeds the query and documents **separately**, which is fast enough for millions of documents. A reranker reads the query and one candidate **together**, which is more accurate and slower. So you retrieve perhaps 50 and rerank down to 5. It can't rescue a document that retrieval never found.

</details>

### Your RAG system gives wrong answers. How do you debug it?

<details>
<summary>Answer</summary>

Ask one question first: **was the right passage in the prompt?**

- **No → retrieval problem.** Check parsing, chunking, filters, and keyword versus vector results.
- **Yes → generation problem.** Check the prompt, too much irrelevant text, or the model.

Take 30 failures and label each one by cause. Fix the largest group. Changing the prompt at random is the classic beginner mistake.

</details>

### A user asks "And for part-time staff?" and your search finds nonsense. What do you do?

<details>
<summary>Answer</summary>

The search sees only that half sentence. Before searching, a small model rewrites it into a complete question, using the last messages: "sick leave rules for part-time staff". Questions with two parts are split into two searches. Log the rewritten question, because a bad rewrite is a new way to fail ([lesson 17](../lessons/17-better-search.md)).

</details>

### How do you get reliable data out of messy PDFs?

<details>
<summary>Answer</summary>

Sort them first: text, scan, or tables. Use the cheapest tool that works for each kind, and a model that reads images only for the difficult ones. Keep table headers with their numbers. Then check by machine: empty pages, characters per page, sums that must add up. A model can misread a digit and still look right, so failed checks go to a person. Measure it alone, on facts that you looked up by hand, because no later step can repair lost text ([lesson 19](../lessons/19-real-documents.md)).

</details>

### How do you evaluate a RAG system?

<details>
<summary>Answer</summary>

Separately, in two parts:

- **Retrieval:** recall@k (did we find it?), MRR (how high was it?)
- **Answer:** correctness, faithfulness (is every claim supported by the sources?), and correct refusal when there is no answer

Start with 50 real questions, including some that have no answer. After launch, add user feedback and turn every serious failure into a test.

</details>

### RAG, fine-tuning or a better prompt: how do you choose?

<details>
<summary>Answer</summary>

- **Prompt first.** It is cheapest and fastest.
- **RAG** when the model lacks **knowledge** that is private, changing or must be cited.
- **Fine-tuning** when you need consistent **behaviour**, such as style, format or a narrow task, or want a small model to do a large one's job.

Fine-tuning is a poor way to add facts. The options also combine well.

</details>

## Evaluation

### How do you evaluate something with no single right answer?

<details>
<summary>Answer</summary>

Write down what "good" means as specific yes/no checks: cites a source, answers the question asked, makes no unsupported claim. Use code for whatever code can check. Use people on a sample, and an LLM judge for scale once it agrees with the people. Comparing two answers side by side is often easier than giving scores.

</details>

### What can go wrong with an LLM as a judge?

<details>
<summary>Answer</summary>

It may prefer longer answers, the first option shown, or text written in its own style, and its scores drift when the model changes. Give it a clear rubric with examples, swap the order of options, pin the model version, and compare it with human labels regularly. An unchecked judge is only an opinion.

</details>

## Agents

### What is an agent, and how does it differ from a workflow?

<details>
<summary>Answer</summary>

In a **workflow**, your code decides the steps. In an **agent**, the model decides which tool to use next, in a loop, until it is done. A workflow is a train on rails. An agent is a taxi driver choosing the route.

Use a workflow when you know the steps. Use an agent when you can't predict them and the value justifies the extra cost and risk.

</details>

### How does tool calling work?

<details>
<summary>Answer</summary>

You describe each tool with a name, purpose and input schema. The model replies with the tool name and arguments. **Your code**, not the model, runs it and returns the result, and the model continues. So treat those arguments as untrusted input: validate them and check permissions.

</details>

### What is MCP?

<details>
<summary>Answer</summary>

The Model Context Protocol is an open standard for connecting AI applications to tools and data. Like USB-C: write one server for your database, and any compatible application can use it. A server offers tools, resources and prompts. Since the version of July 2026, every request stands alone, so a server keeps no session. It standardises the connection, but you still need authentication, permissions inside every tool, and trust in the servers you connect ([lesson 18](../lessons/18-mcp.md)).

</details>

### Your agent loops forever. What do you do?

<details>
<summary>Answer</summary>

**Now:** limit steps, time and cost, and detect the same call repeated.

**Then read the trace.** Common causes are a tool returning a vague error, overlapping tools, no clear definition of "done", or a result too long for the context. Return errors the model can act on: "date must be YYYY-MM-DD" and not "failed". Try [exercise 12](../exercises/starter/ex12_agent_loop.py).

</details>

### How can an agent plan its steps?

<details>
<summary>Answer</summary>

- **As it goes (ReAct):** think, act, read the result, repeat. Flexible, but it can wander and costs a call for each step.
- **Plan first:** write the steps, then follow them, and re-plan when one fails. Easier to approve, but plans go out of date.
- **Do, then check:** draft, criticise, improve. Works when there is a real check, such as tests. Limit the rounds.

If you already know the steps, use a fixed workflow and skip planning altogether.

</details>

### When are multiple agents worth it?

<details>
<summary>Answer</summary>

When subtasks are independent, need different tools or permissions, or would overflow one context. The costs are more tokens, lost information in handovers, and harder debugging. Start with one agent and good tools, and split only when your tests show a limit.

</details>

## Production and safety

### What is a trace, and what do you put in it?

<details>
<summary>Answer</summary>

A record of every step for one request. Each step is a **span** with its input, output, time, tokens, cost, versions and errors, and spans can contain other spans. For RAG, add which chunks were found.

When an answer is wrong, the trace shows where it **first** went wrong: perhaps the search found nothing and the model answered anyway. Don't store secrets, mask private data, and delete old traces. OpenTelemetry is an open standard for them. There is a small one to read in [lesson 15](../lessons/15-planning-and-tracing.md).

</details>

### What is prompt injection?

<details>
<summary>Answer</summary>

Text in the model's input that tries to change its instructions. **Direct:** a user types "ignore your rules". **Indirect:** a web page or email hides a command that your agent reads.

No prompt fully prevents it. Limit the damage instead: give the least permissions needed, separate trusted instructions from untrusted content, require human approval for risky actions, and restrict where data can be sent. Be especially careful when one agent has private data, reads untrusted content **and** can send things out.

</details>

### How do you call an LLM API reliably?

<details>
<summary>Answer</summary>

Treat it as a slow service that sometimes fails:

1. A **timeout** on every call, and a shorter one for the first token if you stream
2. **Retries** only for errors that can pass (timeouts, 429, 5xx), with growing waits, jitter and a limit. Never for a 400
3. **Validation** of the output, and a check of why it stopped, because a length limit cuts JSON in half
4. A **backup** model that you have tested, and a clear message when everything fails
5. A **fixed model version**, a spending limit, and a log of each call

If a call triggers an action, give it an id so that a retry can't do it twice. More in [lesson 14](../lessons/14-calling-an-llm-api.md).

</details>

### When should you stream, and when not?

<details>
<summary>Answer</summary>

Stream when a **person** is reading. The total time is the same, but they see the first words in under a second instead of waiting for all of it. Don't stream when a **program** reads the output, or when it must be checked before anyone sees it, because you can't validate half an answer. Plan for a stream that breaks midway, and cancel the call when the user leaves.

</details>

### How do you work with AI coding tools, and why should we trust the result?

<details>
<summary>Answer</summary>

I say what I want and how I will check it, ask for a plan first, and go in small steps with tests after each one. I read the whole change before I commit it. I look especially at changed tests, hidden errors, unknown packages and secrets. The code has my name on it, so I must be able to explain every line. Then tell a true story about a mistake you caught ([lesson 20](../lessons/20-ai-coding-tools.md)).

</details>

### How do you cut LLM cost and latency?

<details>
<summary>Answer</summary>

Measure first, per step. Then:

- Send fewer tokens, and limit output length, which is often the slowest part
- Use a smaller model for easy requests
- Cache repeated prompt prefixes and repeated answers
- Run independent calls in parallel, and use batch APIs for work that can wait
- Stream the output, so it feels faster

Re-run your evaluation after each change. Cheap and wrong isn't a saving.

</details>

### What is LoRA?

<details>
<summary>Answer</summary>

A way to fine-tune by freezing the original weights and training small added matrices. It needs far less memory, and the result is a small file you can swap per task. **QLoRA** also loads the frozen model in 4-bit, so it fits on smaller GPUs. Data quality still matters more than the method.

</details>

### What is quantisation?

<details>
<summary>Answer</summary>

Storing weights with fewer bits, such as 4 instead of 16. The model uses less memory and often runs faster, usually with a small quality loss that grows at very low precision. Test on your own task, since the loss isn't even across tasks or languages.

</details>

### What is the KV cache?

<details>
<summary>Answer</summary>

When generating, each new token attends to all earlier ones. Their keys and values don't change, so they are stored instead of recomputed. Generation gets much faster but uses memory that grows with the length of the text and the number of users. That memory is often what limits how many users one GPU can serve.

</details>
