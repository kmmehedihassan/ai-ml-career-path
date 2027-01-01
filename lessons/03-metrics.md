# Lesson 3: Metrics without confusion

> **In one line:** choose the number that matches what each mistake costs.

**Level:** easy. **Time:** 45 minutes. **You need:** [Lesson 1](01-maths-you-need.md).

Choosing the wrong metric is worse than choosing the wrong model. You can spend a month improving a number nobody cares about.

## The four outcomes

You build a spam filter and test it on 100 emails. 20 are really spam.

| | Filter says spam | Filter says fine |
| --- | --- | --- |
| **Really spam** | 15 (true positive, TP) | 5 (false negative, FN) |
| **Really fine** | 10 (false positive, FP) | 70 (true negative, TN) |

A memory trick: the **second** word is what the model said. The **first** word is whether it was right.

```python
>>> tp, fn, fp, tn = 15, 5, 10, 70
>>> accuracy = (tp + tn) / 100
>>> precision = tp / (tp + fp)
>>> recall = tp / (tp + fn)
>>> f1 = 2 * precision * recall / (precision + recall)
>>> accuracy, precision, recall, round(f1, 2)
(0.85, 0.6, 0.75, 0.67)
```

In words:

- **Accuracy 85%:** the share of all emails it got right.
- **Precision 60%:** when it says spam, it is right 60% of the time.
- **Recall 75%:** it catches 75% of the spam.
- **F1 0.67:** one number that stays low if either precision or recall is low.

## Why accuracy looked fine

A lazy filter that never says "spam" scores:

```python
>>> (0 + 80) / 100
0.8
```

80% for doing nothing. Our filter's 85% is less impressive now. **Always compare with a lazy baseline.**

## The threshold is a business decision

Models output a probability. You choose where to cut. Here are ten emails, with model scores and the truth:

```python
>>> scores = [0.95, 0.90, 0.80, 0.70, 0.60, 0.40, 0.35, 0.30, 0.20, 0.10]
>>> truth  = [1,    1,    0,    1,    0,    1,    0,    0,    0,    0]
>>> def at(threshold):
...     said = [s >= threshold for s in scores]
...     hits = sum(t for t, s in zip(truth, said) if s)
...     return round(hits / sum(said), 2), round(hits / sum(truth), 2)
>>> at(0.85)     # strict: (precision, recall)
(1.0, 0.5)
>>> at(0.65)
(0.75, 0.75)
>>> at(0.35)     # relaxed
(0.57, 1.0)
```

Same model, three different products. If losing a real email is terrible, be strict. If you are screening for cancer and a follow-up test is cheap, be relaxed.

![Scores of normal mail and spam overlap. As the threshold rises, recall falls and precision rises](../figures/threshold-tradeoff.svg)

**Play with it:** [Drag the threshold](https://kmmehedihassan.github.io/ai-ml-career-path/play#threshold)

**Put a price on mistakes** to decide properly. If a missed fraud costs 100 and a false alarm costs 5, try every threshold and choose the cheapest one on validation data.

## Which metric, when?

| Situation | Start with |
| --- | --- |
| Balanced classes, equal costs | Accuracy |
| Rare positives | Precision, recall, PR AUC |
| False alarms hurt most | Precision at a fixed recall |
| Misses hurt most | Recall at a fixed precision |
| Ranking matters, not the cut-off | ROC AUC |
| Predicting a number | MAE, or RMSE if big misses are worse |
| Search results | Recall@k, MRR, NDCG |

## Check yourself

1. A model flags 50 payments and 10 are really fraud. There were 40 frauds in total. Find precision and recall.
2. You raise the threshold. What usually happens to precision and recall?
3. A fraud model has 99.5% accuracy. What is your first question?

<details>
<summary>Answers</summary>

1. Precision is 10/50 = 20%. Recall is 10/40 = 25%.
2. Recall falls or stays the same. Precision usually rises, but not always.
3. "What share of payments are fraud?" If it is 0.5%, doing nothing scores the same.

</details>

**Practise:** [exercise 03](../exercises/starter/ex03_metrics.py).

**Next:** [Lesson 4: Honest evaluation](04-honest-evaluation.md)
