# Responsible AI

> **In one line:** ask who could be hurt, measure it, explain it, and leave a person able to say no.

**Level:** easy. **Time:** 7 minutes.

This isn't a soft topic. A biased or leaky model costs real people money, jobs or health, and more interviews include it.

## Where unfairness comes from

Usually nobody meant harm. It slips in:

| Source | Example |
| --- | --- |
| **History** | Past hiring favoured men, so the model learns to |
| **Who is in the data** | Few dark-skinned faces, so more mistakes on them |
| **The wrong stand-in** | Using *money spent* on care to mean *how sick*, when poorer people spend less |
| **Feedback** | More police sent to one area, so more crime is recorded there |

**Removing the sensitive column isn't enough.** Postcode, school or first name can give away the same information. These are **proxies**.

## Measure by group

An average hides problems. Two groups, and a model that decides who gets a loan:

```python
>>> groups = {"A": dict(tp=80, fn=20, fp=10, tn=90), "B": dict(tp=25, fn=25, fp=5, tn=45)}
>>> for name, g in groups.items():
...     total = sum(g.values())
...     print(name,
...           "approved", round((g["tp"] + g["fp"]) / total, 2),
...           "good customers approved", round(g["tp"] / (g["tp"] + g["fn"]), 2))
A approved 0.45 good customers approved 0.8
B approved 0.3 good customers approved 0.5
```

![Good customers approved: 80% in group A and 50% in group B](../figures/fairness-groups.svg)

In group A, 80% of the people who would repay get a loan. In group B, 50% do. Same model, unequal chances.

## Fairness has several meanings

- **Demographic parity:** each group is approved at the same rate.
- **Equal opportunity:** among people who *would* repay, each group is approved at the same rate.
- **Calibration:** "80% sure" means the same thing for each group.

**You usually can't have them all.** When groups differ in their true rates, it has been shown mathematically that some of these conflict. So it is a choice about values, to be made openly with legal and affected people, not silently in a notebook.

**What you can do:** collect better data, give examples weights, adjust thresholds (check the law first, as treating groups differently can itself be illegal), or not build it.

## Explaining a decision

Some models explain themselves: small trees and linear models. For others:

- **Permutation importance:** shuffle a column. How much worse is the model? *Overall view.*
- **SHAP:** shares the credit for **one** prediction among the features. Like splitting a taxi fare fairly between passengers who got off at different places.
- **Counterfactual:** "if your income were 5,000 higher, you would have been approved". Often the most useful for the person affected.

Two warnings. These explain **the model, not the world**: a high importance isn't a cause. And an LLM's own explanation of its answer may sound convincing without being what really happened inside.

## Privacy

- **Collect less.** Data you don't have can't leak.
- **Removing names isn't enough.** Birth date, postcode and sex together can identify many people.
- **Models can memorise.** LLMs have repeated private text from training data.
- **Federated learning:** the model travels to the phones, and the data stays there. Updates can still leak a little, so it is often combined with the next idea.
- **Differential privacy:** add measured noise, so that nobody can tell whether one person was in the data.

A nice example of that noise. Ask an embarrassing yes/no question, and tell people: *flip a coin; on heads, answer honestly; on tails, flip again and say yes for heads, no for tails.* Nobody's answer proves anything, but you can still find the true share:

```python
>>> true_share = 0.30
>>> yes_answers = 0.5 * true_share + 0.5 * 0.5
>>> yes_answers, round((yes_answers - 0.25) / 0.5, 2)
(0.4, 0.3)
```

40% say yes, and the sum recovers the real 30%.

## Security

Besides prompt injection ([lesson 11](../lessons/11-agents.md)):

- **Poisoning:** bad examples slipped into the training data
- **Adversarial examples:** tiny changes that fool a model, such as stickers on a road sign
- **Model stealing:** asking enough questions to copy it

## A short checklist before launch

- [ ] Who could be harmed, and how badly?
- [ ] Results measured for each important group
- [ ] People know they are dealing with AI
- [ ] A person can review and reverse an important decision
- [ ] Only needed data is kept, with a date for deletion
- [ ] Limits are written down, in a **model card**
- [ ] Somebody is responsible when it goes wrong, and can switch it off

Laws differ by country and change quickly. The EU AI Act, for example, sets duties based on risk. For anything about jobs, credit, health or children, ask a lawyer early.

## Say it in an interview

> "I check performance for each group, not only on average. Dropping a sensitive column doesn't remove bias, because of proxies. Different definitions of fairness conflict, so I'd agree on one with legal and the business, document it, and keep a human able to override."

## Check yourself

1. You removed gender, and the model still treats women worse. How is that possible?
2. A model is 95% accurate overall. What else do you ask?
3. SHAP says "age" matters most. Does age cause the outcome?

<details>
<summary>Answers</summary>

1. Other columns act as proxies, such as job title or hobbies.
2. How accurate it is for each group, and what its mistakes cost.
3. Not necessarily. It only shows what the model used.

</details>

**Back to:** [all theory pages](README.md)
