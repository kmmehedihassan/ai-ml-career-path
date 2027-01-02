# Eight pieces of work that make your CV stronger

Each one answers something that employers [really ask for](market.md). **You need three, not eight.** Three finished works beat eight half ones.

The percentages say how many of 332 open AI engineer jobs mention it (1 January 2027).

## Choose your three

| You are | Do these three | Because |
| --- | --- | --- |
| A beginner, after week 30 | 1, 2, 3 | They cover most of what these posts ask for, and the roadmap builds exactly these |
| A backend or web developer | 1, 2, 5 | You can already ship. Show that you can measure an AI system |
| A data analyst or data scientist | 1, 3, 4 | You can already measure. Show that you can ship |
| An AI engineer with a year or two | 2, 5, 8 | Cost, safety and judgement separate you from juniors |
| Aiming for ML engineer | 3, 7, and [project 2](../roadmap/projects.md#project-2-a-prediction-model-you-can-trust) | PyTorch is in 47% of those posts, and production in 81% |

The [CV tool](https://kmmehedihassan.github.io/ai-ml-career-path/cv) chooses for you, from what you can already show.

**The rule for every work:** it has a link, a number, and something that **didn't** work. Without these three, it is only a claim.

## Work 1: An assistant that can prove its answers

**Asked for:** evaluation 52%, RAG 37%. **Time:** 2 weeks. **Brief:** [project 3](../roadmap/projects.md#project-3-a-rag-assistant-with-an-evaluation-set)

"Chat with your PDF" is a common project. The question is how often yours is **right**. That number is your work.

- [ ] 50 questions with answers, written **before** you build, 10 of them without an answer in the documents
- [ ] Search measured alone: how often is the right page among the first five?
- [ ] A table with at least three changes, and one of them made it worse
- [ ] It says "I don't know" when it should

**CV line:** Built an assistant over [n] pages of [what] for [whom]; [change] raised correct answers from [x]% to [y]% on [n] test questions.

**They will ask:** "How do you know that it improved, and wasn't lucky?"

## Work 2: An agent with a brake

**Asked for:** agents 83%, tools or MCP 39%, guardrails 27%. **Time:** 2 weeks. **Brief:** [project 4](../roadmap/projects.md#project-4-an-agent-that-fails-safely)

Everyone can show an agent that works once. Show one that **fails safely**.

- [ ] Limits on steps, time and money, in code and not in the prompt
- [ ] A person says yes before anything that can't be undone
- [ ] A trace of every step that you can read
- [ ] 20 tasks with a score, and a hidden instruction in a document that **doesn't** work

**CV line:** Built an agent with [n] tools that finishes [x] of [n] test tasks; limits on steps and cost, and approval for [risky action], are enforced in code.

**They will ask:** "When would you not use an agent?"

## Work 3: A service that stays up

**Asked for:** production 83%, APIs 66%, watching it 53%, Docker 20%, tests and CI 17%. **Time:** 1 week. **Brief:** [project 5](../roadmap/projects.md#project-5-ship-and-monitor-a-service)

Take work 1 or 2, and let strangers use it. "Production" is the most asked-for word of all, next to agents, and you can't learn it in a notebook.

- [ ] A public link that works on the day somebody clicks it
- [ ] Tests that run on every push
- [ ] One line in the log for each request, with time, cost and errors
- [ ] You switched it off on purpose, and the alarm reached you

**CV line:** Run [what] in production for [n] users since [month]; [x]% of answers in under [y] seconds, with alerts that caught [what happened].

**They will ask:** "Tell me about the last time it broke." Keep notes, because this is the best story you will have.

## Work 4: A page that people can use

**Asked for:** TypeScript, JavaScript or a front end 45%. **Time:** 3 to 5 days. **Start from:** [the chat page example](../examples/chat_page/README.md)

- [ ] The answer appears word by word
- [ ] Waiting, trouble and "I don't know" are all shown clearly
- [ ] The source is one click away
- [ ] "Helpful" and "Wrong" buttons, and the clicks go into your test questions
- [ ] No key in the browser

**CV line:** Built the web page for [what] with streaming and feedback buttons; [n] marked answers became test cases.

**They will ask:** "What did real users do that you didn't expect?"

## Work 5: Half the cost, the same quality

**Asked for:** cost and speed 30%, and evaluation 52%. **Time:** 1 week. **You need:** work 1 or 2

Every company that pays for a model cares about this, and it needs no new product: you improve one that you already have.

- [ ] Write down today's cost, time and quality for the same 50 questions
- [ ] Try these, **one at a time**: a shorter prompt, a smaller model for easy questions, prompt caching, fewer pages in the context
- [ ] Measure the quality again after each one. Cheaper and worse doesn't count
- [ ] A table that shows what you gave up

**CV line:** Cut the cost of each answer from [x] to [y] and the slowest 5% from [a] to [b] seconds, with no loss on a [n]-question test set.

**They will ask:** "What did you try that made it worse?"

## Work 6: One real customer

**Asked for:** working directly with customers 31%, end to end 46%. **Time:** 2 to 4 weeks. **Brief:** [project 6](../roadmap/projects.md#project-6-your-capstone)

A shop, a clinic, a coaching centre, your uncle's import business. Find one boring task, and make it shorter.

- [ ] You watched them do it the old way, with a clock
- [ ] They use yours without you in the room, for at least two weeks
- [ ] Before and after: minutes, mistakes or money
- [ ] Two sentences from them, with permission to show

**CV line:** Worked with [kind of business] to replace [task]; it now takes [y] instead of [x] minutes, and [n] people use it every [day or week].

**They will ask:** "What did they ask for, and what did they really need?"

**Be careful with their data.** Ask in writing what you may keep and what you may show. Names and phone numbers never go into a demo.

## Work 7: A small model that beats a big prompt

**Asked for in ML jobs:** PyTorch or TensorFlow 47%, fine-tuning 24%. **Time:** 2 weeks. **Learn first:** [PyTorch](../basics/16-pytorch.md), [how an LLM is made](../theory/12-how-an-llm-is-made.md)

- [ ] One narrow task, such as sorting messages into ten kinds, with at least 500 checked examples
- [ ] First, a good prompt with a big model. This is your **baseline**
- [ ] Then a small open model, fine-tuned with LoRA
- [ ] Compare quality, cost and time on examples that neither has seen

**If the prompt wins, that is a result too.** Write it down with the numbers. Knowing when **not** to fine-tune is the senior answer.

**CV line:** Fine-tuned [small model] on [n] examples for [task]; [x]% correct against [y]% for a prompted large model, at [z] of the cost.

**They will ask:** "How did you make sure that the test examples weren't in the training data?"

## Work 8: Something useful in public

**Asked for:** clear writing 53%, and your own public work, such as GitHub or open source, 22%. **Time:** 1 week, and then an hour now and then

Choose **one**:

- **A small repair in somebody else's project.** Start with the documentation of a tool you use: a wrong example, or a missing step. Then an open issue. A change that was accepted shows that strangers could work with you.
- **A test that others can use.** For example 200 Bangla questions with checked answers. Bangla has far fewer of these than English, so yours can be useful.
- **A story with a number.** "What broke when 50 people used my assistant". 800 words, one table, and the mistake is yours.

- [ ] It helps somebody who doesn't know you
- [ ] It has a link that you can put in the first third of your CV

**CV line:** Contributed [what] to [project], merged in [month]. Or: Published [what], used by [n] people.

**They will ask:** "How did you decide what to work on?"

## Put it on the CV

1. **The best work goes first,** above your education, until you have paid experience in the field.
2. **Two or three lines for each work.** What it does and for whom, one decision with its number, and how it runs.
3. **Use the words of the post,** where they are true. If it says "evaluation", don't write "quality checks".
4. **Only your own numbers.** Fill in the brackets above with what you measured. Interviewers ask about every number, and an invented one ends the conversation.
5. **Cut the list of tools.** Ten names you can be tested on today beat thirty.

Repair your lines one by one in the [CV tool](https://kmmehedihassan.github.io/ai-ml-career-path/cv), and start from the [template](../templates/cv.md).

**Next:** [getting hired](getting-hired.md)
