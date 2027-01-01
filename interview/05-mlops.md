# MLOps

### What is MLOps, in one minute?

<details>
<summary>Answer</summary>

The practices that keep ML systems working after the demo. It is DevOps plus two extra moving parts: **data** and **models**. Ordinary software breaks when someone changes the code. An ML system can also break when nobody changes anything, because the world did.

</details>

### What should you version?

<details>
<summary>Answer</summary>

Code, data (or a snapshot reference), the model, configuration, environment and, for LLM systems, prompts and evaluation sets. The test: can you rebuild the exact model that made a decision six months ago?

</details>

### What is the difference between data drift and concept drift?

<details>
<summary>Answer</summary>

- **Data drift:** the inputs change. More mobile users arrive this year.
- **Concept drift:** the relationship changes. The same spending pattern used to be normal and now signals fraud.

Data drift can be seen from inputs alone. Concept drift needs real outcomes, which often arrive late.

</details>

### What do you monitor in production?

<details>
<summary>Answer</summary>

Four layers:

1. **System:** latency, errors, cost
2. **Data:** missing values, ranges, new categories
3. **Model:** prediction distribution, and quality once labels arrive
4. **Business:** the result you actually care about

Alert only on things somebody will act on.

</details>

### Compare batch and real-time prediction.

<details>
<summary>Answer</summary>

**Batch** computes predictions on a schedule and stores them. It is simple, cheap and easy to retry, but can be stale. **Real-time** computes on request, so it is fresh but needs low latency and high availability. A nightly churn list is batch, and card fraud is real-time. Choose batch unless freshness clearly matters.

</details>

### How do you release a new model safely?

<details>
<summary>Answer</summary>

Offline evaluation → **shadow** (runs on real traffic, but users don't see it) → **canary** (a small share of users) → full release, with quick rollback ready. Use an A/B test to measure business impact. Shadow tells you it is stable, and only an A/B test tells you it is better for users.

</details>

### What is training-serving skew, and how do you prevent it?

<details>
<summary>Answer</summary>

Features are computed one way in training and another way in production, for example pandas versus a rewritten SQL query. Share the same code, log the features used at serving time, and compare them with training. A feature store helps larger teams but is overkill for one model.

</details>

### When should you retrain?

<details>
<summary>Answer</summary>

On a schedule if change is steady, or when a monitored metric drops. Either way, the new model must beat the current one on a fixed test set and a recent one before release. Retraining on bad data automatically just ships the bad data faster.

</details>

### What tests does an ML project need?

<details>
<summary>Answer</summary>

- **Code:** unit tests for feature functions
- **Data:** schema, ranges, uniqueness
- **Model:** beats the baseline, and works for important subgroups
- **Behaviour:** changing a name shouldn't change a loan decision
- **Service:** the API handles bad input

</details>

### Why use Docker?

<details>
<summary>Answer</summary>

It packages your code with its dependencies, so it runs the same on your laptop and the server. An **image** is the recipe and a **container** is the running dish. It shares the host's kernel, so it is lighter than a virtual machine. Keep secrets out of images and pin your versions.

</details>
