# Features: helping the model see

> **In one line:** a model can only use what you show it, so show it the useful thing directly.

**Level:** easy. **Time:** 7 minutes.

On tables of data, better features often beat a better algorithm.

## The idea

You want to predict whether a flight is late. The raw column is `2026-12-31 18:45`. To a model that is a strange large number. To you it means New Year's Eve, evening rush, winter. **Feature engineering** is writing down what you see.

Good questions to ask: *What would an expert look at? What changed recently? Compared with what?*

| Raw | Useful feature |
| --- | --- |
| Timestamp | Hour, weekday, holiday, days since the last order |
| Price and area | Price per square metre |
| Two locations | Distance |
| Purchase history | Count and total in the last 30 days |
| Today's spending | Today compared with this person's own average |

That last pattern, **compared with their own normal**, is very strong in fraud and health problems.

## Numbers

**Scaling.** Put inputs on a similar footing:

- **Standardise:** subtract the mean, divide by the standard deviation. The usual choice.
- **Min-max:** squeeze into 0 to 1. One outlier squashes everybody else.
- **Robust:** use the median and the middle 50%. Good with outliers.

**Long tails.** For incomes or views, a log turns "ten times more" into equal steps:

```python
>>> import math
>>> [round(math.log10(views), 1) for views in (100, 1_000, 10_000, 1_000_000)]
[2.0, 3.0, 4.0, 6.0]
```

**Circles.** Hour 23 and hour 0 are neighbours, but as numbers they look far apart. Place the hours on a clock face with sine and cosine:

```python
>>> def clock(hour):
...     angle = 2 * math.pi * hour / 24
...     return math.sin(angle), math.cos(angle)
>>> round(math.dist(clock(23), clock(0)), 2), round(math.dist(clock(12), clock(0)), 2)
(0.26, 2.0)
```

![The 24 hours placed on a circle, where 23:00 sits next to 0:00](../figures/hour-clock.svg)

Now 23:00 is close to midnight, and noon is as far as possible.

## Categories

| Method | How | Use when |
| --- | --- | --- |
| **One-hot** | One 0/1 column per option | Few options |
| **Ordinal** | small = 1, medium = 2, large = 3 | There is a real order |
| **Target encoding** | Replace a city by the average target in that city | Hundreds of options |
| **Embedding** | Let a neural network learn a vector | Very many options, lots of data |

Don't number things that have no order. Cat = 1, dog = 2, bird = 3 tells a linear model that a dog is the average of a cat and a bird.

**Target encoding has two traps.** It can leak the answer, so calculate it on other folds. And rare cities are noisy, so pull them towards the overall average:

```python
>>> def smooth(city_average, n, overall=0.20, strength=10):
...     return round((city_average * n + overall * strength) / (n + strength), 2)
>>> smooth(1.0, n=1), smooth(1.0, n=1000)
(0.27, 0.99)
```

One customer who left doesn't prove that everyone in that town leaves. A thousand do.

## Missing values: ask why

| Why it is missing | Example | Danger |
| --- | --- | --- |
| **Completely at random** | A sensor lost power | Low |
| **Explained by other columns** | Young people skip the pension question | Medium, and you can model it |
| **Explained by the missing value itself** | High earners hide their income | High: filling in the average is simply wrong |

A safe habit: fill with the median **and** add a column "was missing". Sometimes the gap itself is the best clue.

## Rare classes

If 1% of cases are fraud, a model can ignore them and look great. In order of preference:

1. Use the right metric ([lesson 3](../lessons/03-metrics.md)).
2. Move the threshold.
3. Use class weights, so each rare mistake counts more.
4. Resample the training data. **SMOTE** invents new rare examples between existing ones. Try the simpler steps first, as it often adds little.

Never resample the test set. It must look like the real world.

## Fewer can be better

Useless features add noise, cost and things to break. Ways to choose:

- **Drop one and re-test.** Slow and honest.
- **Permutation importance:** shuffle one column and see how much the score falls. Measure it on validation data.
- **L1 regularisation:** lets the model drop them.

Careful: if two columns say the same thing, shuffling one barely hurts, so **both** look unimportant.

## Say it in an interview

> "I start from what an expert would look at, and I check each feature with one question: would I have this value at prediction time? All fitted steps go in a pipeline, so nothing leaks from validation data."

## Check yourself

1. Why is "month = 12" far from "month = 1" a problem, and what is the fix?
2. 40% of incomes are missing. Is filling in the average fine?
3. Your top feature is `account_closed_date` in a model that predicts who will leave. What do you think?

<details>
<summary>Answers</summary>

1. December and January are neighbours. Use sine and cosine.
2. Risky. Ask why they are missing, and add a "was missing" column.
3. Leakage. It is filled in after the customer leaves.

</details>

**Practise:** [exercise 04](../exercises/starter/ex04_data_prep.py) and the [churn example](../examples/tabular_ml/README.md).

**Next:** [Training neural networks well](07-training-neural-networks.md)
