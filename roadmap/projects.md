# Project briefs

Each brief says what "done" means. Plan with the [one-page design template](../templates/design-doc.md), and look at the [runnable examples](../examples/README.md) to see the standard. Don't add features until the "done" list is complete.

## Project 1: Answer a question with data

**Weeks 7–8. Skills:** pandas, SQL, charts, writing.

Choose a question you care about, such as "does rain change bus delays in my city?". Find public data and answer it.

**Done when:**

- [ ] The question is one sentence
- [ ] Cleaning steps are in code, not done by hand
- [ ] You have three charts, each with a title that states its finding
- [ ] The README lists two reasons your answer could be wrong

## Project 2: A prediction model you can trust

**Weeks 15–16. Skills:** scikit-learn, metrics, error analysis.

Predict something tabular: house prices, late payments, crop yield. Avoid Titanic and Iris.

**Done when:**

- [ ] A simple baseline (the average, or the most common class) is measured first
- [ ] The test set is split off before any fitting. If the data has dates, split by time
- [ ] All preprocessing is inside a scikit-learn `Pipeline`
- [ ] You explain why your metric fits the problem
- [ ] You read 20 wrong predictions and describe the patterns
- [ ] The test set was used once, at the end

**Common trap:** a score that looks too good. Look for a column that wouldn't exist yet at the moment of prediction.

## Project 3: A RAG assistant with an evaluation set

**Weeks 23–24. Skills:** chunking, embeddings, search, evaluation.

Build a question-answering tool over documents you know well, such as your university's rules. Knowing them matters, because you must judge the answers.

**Done when:**

- [ ] You wrote 50 test questions ([sheet](../templates/golden-set.csv)) with the correct source page **before** tuning
- [ ] At least 10 of them have no answer in the documents
- [ ] You report recall@5 for retrieval **separately** from answer correctness
- [ ] Every answer cites its source
- [ ] A table shows at least three experiments, including one that made things worse

**Stretch:** compare keyword, vector and hybrid search on the same 50 questions.

## Project 4: An agent that fails safely

**Weeks 25–26. Skills:** tool calling, guardrails, tracing.

Build an agent with three to five tools that does one useful job, such as planning a study week from your calendar file.

**Done when:**

- [ ] There are limits on steps, time and cost
- [ ] Tool inputs are validated before the tool runs
- [ ] Anything that deletes, sends or pays asks a person first
- [ ] Every run saves a trace you can read
- [ ] You have 20 test tasks and report the success rate
- [ ] You tried a prompt injection inside a document and wrote down what happened

## Project 5: Ship and monitor a service

**Weeks 27–30. Skills:** FastAPI, Docker, CI, monitoring.

Turn Project 2, 3 or 4 into a service a stranger can use.

**Done when:**

- [ ] It has a public URL, or runs with one `docker` command
- [ ] Tests run automatically on every push
- [ ] No secrets are in the Git history
- [ ] Logs record latency, errors and cost, without private user data
- [ ] You broke it on purpose and noticed from the monitoring

## Project 6: Your capstone

**Weeks 31–33. Skills:** all of them.

Find one real person with one real problem: a shopkeeper, a teacher, a clinic. Talk to them before you write code.

**Done when:**

- [ ] You have notes from a conversation with the user
- [ ] You have a design page: the problem, two options, and why you chose one
- [ ] That person used it at least three times
- [ ] You changed something because of their feedback
- [ ] You recorded a two-minute demo

**Ideas:** a stock-shortage forecast for a small pharmacy; search over local-language news; invoice data extraction for a shop; a homework-feedback helper for a teacher.

For health, legal or money problems, keep a qualified person making the final decision, and say so in the product.
