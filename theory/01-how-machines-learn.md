# How machines learn

> **In one line:** learning means finding a pattern in old examples that still works on new ones.

**Level:** easy. **Time:** 6 minutes.

## Rules or examples?

To spot spam the old way, you write rules: "if it says *free money*, block it". Spammers change a letter and you write another rule, forever.

With machine learning you show the computer 10,000 emails marked *spam* or *fine*, and it finds the rules itself.

| | You provide | The computer produces |
| --- | --- | --- |
| Normal programming | Rules + data | Answers |
| Machine learning | Data + answers | Rules (the **model**) |

## The recipe, in four parts

Every ML method, from a straight line to an LLM, has the same four parts:

1. **Data:** the examples to learn from
2. **Model:** a shape with adjustable knobs, called **parameters**
3. **Loss:** a score for how wrong it is
4. **Optimiser:** a way to turn the knobs so the loss goes down

When you meet a new method, ask "what are its four parts?". It makes new papers much less scary.

## Kinds of learning

| Kind | Like | Example |
| --- | --- | --- |
| **Supervised** | A teacher with an answer key | House prices, spam |
| **Unsupervised** | Sorting a box of buttons with no instructions | Customer groups |
| **Self-supervised** | Covering a word in a book and guessing it | How LLMs are first trained |
| **Reinforcement** | Training a dog with treats | Games, robots |

Supervised problems come in two types. Predicting a **number** is regression (how many minutes?). Predicting a **category** is classification (spam or not?).

## The real goal: generalisation

Being right about old examples is easy. You could simply memorise them. What matters is being right about **new** ones. That is **generalisation**, and almost everything in ML exists to protect it.

Here are six points that follow a gentle curve with a little noise. We fit a straight line, a curve and a very bendy curve, then test on a point they haven't seen:

```python
>>> import numpy as np
>>> x = np.array([0, 1, 2, 3, 4, 5])
>>> y = np.array([0.2, 0.8, 4.3, 8.7, 16.4, 24.8])     # roughly x squared
>>> for degree in (1, 2, 5):
...     curve = np.polyfit(x, y, degree)
...     train_error = np.abs(np.polyval(curve, x) - y).mean()
...     print(degree, round(float(train_error), 2), round(float(np.polyval(curve, 7)), 1))
1 2.2 31.6
2 0.26 48.9
5 0.0 -48.1
```

![The same six points with a straight line, a gentle curve and a very bendy curve. Only the gentle curve reaches the true next point](../figures/three-fits.svg)

**Play with it:** [Bend the curve yourself](https://kmmehedihassan.github.io/ai-ml-career-path/play#overfitting)

The columns are: bendiness, average training error, and the guess for `x = 7`, where the truth is about 49.

- **Line (1):** too simple. It is wrong everywhere. This is **underfitting**, or high **bias**.
- **Curve (2):** small training error and a good guess.
- **Very bendy (5):** training error is zero, and the guess is far off. It learned the noise. This is **overfitting**, or high **variance**.

Zero training error was the **worst** sign of the three.

## Bias and variance, with a story

Three students prepare for an exam:

- One learns a single sentence and uses it for every question. **High bias.**
- One memorises last year's paper, including the spelling mistakes. **High variance.**
- One understands the ideas. **Good balance.**

## Is there a best algorithm?

No. An idea called the **no free lunch theorem** says that, averaged over *every possible* problem, no method beats the others. Real problems have structure, so some methods do win on some kinds of data. That is why we test, and why good engineers don't have a favourite algorithm.

## Say it in an interview

> "Learning means adjusting parameters to lower a loss on training data, but the goal is generalisation. I compare training and validation error: both high means underfitting, and a big gap means overfitting."

## Check yourself

1. Name the four parts of any ML method.
2. "How many bikes will be rented tomorrow?" Regression or classification?
3. A model has zero training error. Good news?

<details>
<summary>Answers</summary>

1. Data, model, loss, optimiser.
2. Regression, because the answer is a number.
3. Not by itself. Look at the error on data it hasn't seen.

</details>

**Next:** [Linear models](02-linear-models.md)
