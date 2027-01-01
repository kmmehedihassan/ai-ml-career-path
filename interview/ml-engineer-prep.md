# ML engineer: short job prep

For an interview that is close. Two hours a day is enough. More time? Use the [four-week plan](README.md).

**The job in one line:** train models that solve a real problem, and keep them working in production.

**What they really check:** can you be trusted when a score looks good, and when it suddenly doesn't?

## Can you explain these?

Be honest. Tick only what you could say out loud, without notes, in two minutes.

- [ ] **Overfitting and bias-variance:** how you see it, and how you fix it ([how machines learn](../theory/01-how-machines-learn.md))
- [ ] **Leakage and splits:** three ways data leaks, and how to split by time or group ([lesson 4](../lessons/04-honest-evaluation.md))
- [ ] **Metrics:** precision, recall, ROC AUC, and the cost of each mistake ([lesson 3](../lessons/03-metrics.md))
- [ ] **Trees and boosting:** why they win on tables ([lesson 5](../lessons/05-trees-and-boosting.md))
- [ ] **Neural networks:** backpropagation, and debugging a loss that won't fall ([lesson 6](../lessons/06-neural-networks.md))
- [ ] **Features:** encoding, missing values, rare classes ([features](../theory/06-features.md))
- [ ] **Production:** skew, drift, monitoring, safe releases ([MLOps questions](05-mlops.md))
- [ ] **SQL and Python:** joins, window functions, clean code ([Python and SQL](01-python-sql.md))

## Twelve questions to practise first

1. [Explain the bias-variance trade-off.](02-machine-learning.md)
2. [What is data leakage? Give an example.](02-machine-learning.md)
3. [Explain precision and recall with an example.](02-machine-learning.md)
4. [What does ROC AUC mean, and when would you prefer PR AUC?](02-machine-learning.md)
5. [Compare random forest and gradient boosting.](02-machine-learning.md)
6. [How do you handle imbalanced classes?](02-machine-learning.md)
7. [Explain backpropagation.](03-deep-learning.md)
8. [Your loss isn't going down. How do you debug it?](03-deep-learning.md)
9. [Your model does well offline but badly in production. Why?](02-machine-learning.md)
10. [What is the difference between data drift and concept drift?](05-mlops.md)
11. [Why can a JOIN give you too many rows?](01-python-sql.md)
12. [Your model's accuracy dropped from 92% to 78% overnight. What do you do?](09-scenarios.md)

In a terminal: `python quiz.py --topic ml-engineer -n 12`

## Three-day plan

- [ ] **Day 1:** Tick the list above. Study your two weakest topics, then practise the twelve questions out loud
- [ ] **Day 2:** Do [design 2](06-system-design.md#design-2-payment-fraud-detection) with a 40-minute timer. Do [exercise 03](../exercises/README.md)
- [ ] **Day 3:** Practise your introduction and your best project. Repeat the questions you missed. Stop early and sleep

## Seven-day plan

- [ ] **Day 1:** Tick the list above. Read the job post, and match each duty to something you have done
- [ ] **Day 2:** Lessons [3](../lessons/03-metrics.md) and [4](../lessons/04-honest-evaluation.md). Questions 1 to 6 out loud
- [ ] **Day 3:** Lessons [5](../lessons/05-trees-and-boosting.md) and [6](../lessons/06-neural-networks.md). Questions 7 to 12 out loud
- [ ] **Day 4:** Coding without help: [exercise 02](../exercises/README.md), then [exercise 06](../exercises/README.md)
- [ ] **Day 5:** [Design 2](06-system-design.md#design-2-payment-fraud-detection) and [design 3](06-system-design.md#design-3-product-recommendations), with a timer
- [ ] **Day 6:** One full mock with a real person: [script A](11-mock-interviews.md#script-a-ml-knowledge-45-minutes)
- [ ] **Day 7:** Fix one weak point from the mock. Prepare your questions for them. Rest

## Fourteen-day plan

- [ ] **Days 1–2:** Tick the list above. Lessons [3](../lessons/03-metrics.md) and [4](../lessons/04-honest-evaluation.md)
- [ ] **Days 3–4:** Lesson [5](../lessons/05-trees-and-boosting.md). Run the [churn example](../examples/tabular_ml/README.md), and explain why 0.95 was a warning
- [ ] **Days 5–6:** Lesson [6](../lessons/06-neural-networks.md). [Exercise 06](../exercises/README.md) and [exercise 08](../exercises/README.md)
- [ ] **Days 7–8:** SQL and [coding patterns](10-coding-patterns.md): one problem a day, talking while you type
- [ ] **Days 9–10:** [MLOps questions](05-mlops.md), and two [system designs](06-system-design.md) with a timer
- [ ] **Days 11–12:** Two mocks with [script A](11-mock-interviews.md#script-a-ml-knowledge-45-minutes), and five [stories](07-behavioural.md)
- [ ] **Days 13–14:** Repeat every question you missed. Practise your project in two minutes. Rest

## Your two-minute project

They will ask about one project in depth. Fill this in, with your own true numbers:

> I predicted **[what]** for **[who]**, using **[how much data]**. A simple baseline got **[score]**. I chose **[metric]** because **[which mistake costs more]**. My best model was **[model]**, with **[score]** on data it had never seen. I checked for leakage by **[how]**. It is weakest on **[group or case]**, and next I would **[step]**.

**No baseline yet?** That is your most useful evening: measure the simplest possible rule on your test set.

## On the day

- Ask how the data was collected and split **before** you choose a model.
- Name a baseline first, and a metric that matches the cost.
- If you don't know, say so, and reason out loud.
- Ask them: "How do you find out when a model gets worse?"
