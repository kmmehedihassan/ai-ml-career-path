# Scenario questions

"What would you do if..." questions test judgment. There is rarely one right answer, but there is a right **shape**: ask, check the cheapest likely cause first, fix, then stop it from happening again.

## Machine learning

### Your model's accuracy dropped from 92% to 78% overnight. What do you do?

<details>
<summary>Answer</summary>

Overnight means something **broke**, because the world rarely changes that fast.

1. Is the drop real? Check whether labels or the metric calculation changed.
2. What was released yesterday: code, a data pipeline, another team's table?
3. Compare yesterday's inputs with last week's: missing values, units, new categories.
4. Limit the damage: roll back or switch to the baseline.
5. Afterwards, add the check that would have caught it.

A **slow** decline over months suggests drift instead.

</details>

### Your model reaches 99% on the first try. What do you think?

<details>
<summary>Answer</summary>

I'm suspicious before I'm happy. I check the class balance, since 99% may be the lazy baseline. Then leakage: which feature matters most, and would I have it at prediction time? Then duplicates across training and test, and how the split was made. If it survives all that, the problem may simply be easy.

</details>

### The business wants 95% accuracy. You are at 88%. What do you say?

<details>
<summary>Answer</summary>

First ask where 95% comes from and what each mistake costs. Often the real need is different, such as "no more than 10 wrong refunds a day".

Then show options with a price: better labels, more features, or automating only the confident 70% at 97% and sending the rest to people. Also estimate the ceiling. If two experts agree with each other only 90% of the time, 95% against those labels means little.

</details>

### You have only 200 labelled examples. What now?

<details>
<summary>Answer</summary>

- Start from a pretrained model, or ask an LLM with a few examples.
- Use simple models with strong regularisation.
- Use cross-validation, because a tiny test set is noisy.
- Label **smart**: choose examples where the model is unsure (active learning).
- Use an LLM for draft labels, with people checking them.

Also ask whether 2 days of labelling would beat 2 weeks of clever modelling. It often does.

</details>

### Your A/B test shows more clicks but less revenue. Do you ship?

<details>
<summary>Answer</summary>

Not yet. Clicks were probably a stand-in for value, and the stand-in failed: perhaps clickbait items are pushing out useful ones. Check that the revenue drop is real and not noise, look at which users and products changed, and go back to the metric agreed before the test. If revenue was that metric, don't ship.

</details>

## LLM systems

### Users say the chatbot "got worse", but nothing was deployed. How do you investigate?

<details>
<summary>Answer</summary>

Something changed even if your code didn't:

1. Did the provider update the model behind the same name? Pin versions where possible.
2. Did the documents or the index change?
3. Did users change: a new language, a new kind of question?
4. Re-run the golden set and compare with last month's saved results.
5. Read 30 recent complaints and group them.

With no golden set from last month, you can't prove anything either way, and building one is step one.

</details>

### Your LLM feature costs five times the budget. What do you cut first?

<details>
<summary>Answer</summary>

Measure by step and by customer before cutting. Typical finds: a long system prompt sent every time (use prompt caching), too many retrieved chunks, history that is never trimmed, an agent retrying in loops, or a large model doing an easy job. Change one thing at a time and run the quality tests after each. Set a cost limit per user, so that this can't surprise you again.

</details>

### Legal asks, "Can you guarantee it will never give wrong advice?" What do you answer?

<details>
<summary>Answer</summary>

"No, and nobody honestly could." Then say what you **can** offer: answers only from approved documents, with citations; a refusal when the sources don't cover it; a person for high-risk topics; a measured error rate with the sample size; logs for audits; and a switch to turn it off. Let them decide with real numbers in front of them.

</details>

### Your agent emailed the wrong customer. What now?

<details>
<summary>Answer</summary>

1. **Stop it:** turn off the sending tool.
2. **Help the person affected:** tell your manager at once, and follow the privacy process if data was exposed.
3. **Find the cause** from the trace: wrong match, bad tool result or an injected instruction?
4. **Fix the design, not only the prompt:** a person approves each email, and the recipient must match the customer record.
5. **Add it as a test**, and write a blameless summary.

</details>

### A prompt works in English but fails in Bengali. What do you check?

<details>
<summary>Answer</summary>

Measure each language separately first, because an average hides this. Then look step by step: does retrieval find the right page with a Bengali query? Is the embedding model truly multilingual? Is the text cut off because it uses more tokens? Do users write in Latin letters (Banglish)? Options are a better multilingual model, translating the query for search only, and examples in the target language. Ask native speakers to judge the output.

</details>

## Working with people

### Your manager wants to launch a model you believe isn't ready. What do you do?

<details>
<summary>Answer</summary>

Bring evidence, not a feeling: "It fails on 1 in 8 refund questions, and here are five examples." Then offer a smaller, safer launch: one topic, 5% of users, or suggestions for staff only. If they still decide to go ahead, write down the risk, help to add monitoring and a way back, and do it well. If it could seriously hurt people, take it higher.

</details>

### A colleague says your project should just use a bigger model. How do you respond?

<details>
<summary>Answer</summary>

Test it. It takes an hour if you have an evaluation set. If the bigger model wins by enough to pay for its cost and delay, they were right and you saved weeks. If the failures come from retrieval, a bigger model won't fix them, and now you can show that kindly, with numbers.

</details>
