# scikit-learn: your first model

> **In one line:** every model has the same two buttons: `fit` to learn, and `predict` to use.

**Level:** medium. **Time:** 75 minutes. **You need:** [pandas](14-pandas.md) and [honest evaluation](../lessons/04-honest-evaluation.md).

![Old examples with answers go into fit, and a trained model comes out. New examples without answers go into predict, and guesses come out](../figures/fit-predict.svg)

## 1. The whole thing in eight lines

```python
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0, stratify=y)

model = RandomForestClassifier(random_state=0)
model.fit(X_train, y_train)
print(X_train.shape, X_test.shape)
print("right on new data:", round(model.score(X_test, y_test), 2))
```

- `X` holds the questions: one row for each patient, one column for each measurement.
- `y` holds the answers.
- `train_test_split` hides 20% of the rows. The model never sees them while it learns, so they are an honest exam.
- `stratify=y` keeps the same share of sick people in both parts.
- `random_state=0` makes the shuffle the same each time, so that you can repeat your result.

## 2. First, a silly model

A score means nothing alone. Compare it with a model that doesn't look at the data:

```python
from sklearn.datasets import load_breast_cancer
from sklearn.dummy import DummyClassifier
from sklearn.model_selection import train_test_split

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0, stratify=y)

silly = DummyClassifier(strategy="most_frequent").fit(X_train, y_train)
print(round(silly.score(X_test, y_test), 2))
```

```text
0.63
```

Always saying "benign" is right 63% of the time. That is your **baseline**. A model with 65% has learned almost nothing, even if 65% sounds fine.

## 3. Real tables need preparation

Models want numbers, without holes. A **pipeline** does the preparation and the model in one object:

```python
import pandas as pd
from sklearn.compose import make_column_transformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

people = pd.DataFrame({
    "age": [25, 47, None, 35, 52, 23],
    "city": ["Dhaka", "Khulna", "Dhaka", "Sylhet", "Khulna", "Dhaka"],
    "bought": [0, 1, 0, 0, 1, 0],
})
prepare = make_column_transformer(
    (make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), ["age"]),
    (OneHotEncoder(handle_unknown="ignore"), ["city"]),
)
model = make_pipeline(prepare, LogisticRegression())
model.fit(people[["age", "city"]], people["bought"])

new = pd.DataFrame({"age": [50, 24], "city": ["Khulna", "Barishal"]})
print(model.predict(new))
```

```text
[1 0]
```

- `SimpleImputer` fills the holes.
- `StandardScaler` gives the columns a similar size.
- `OneHotEncoder` makes one yes/no column for each city. Barishal is new, so it is ignored and nothing crashes.

**Why a pipeline, and not by hand?** Because it learns the median and the mean from the training rows **only**. If you calculate them on all the data first, the exam has leaked into the lessons. That is the most common mistake beginners make.

## 4. One exam can be lucky

**Cross-validation** gives five exams, each with a different part hidden:

```python
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_breast_cancer(return_X_y=True)
model = make_pipeline(StandardScaler(), LogisticRegression())
scores = cross_val_score(model, X, y, cv=5)
print(scores.round(2))
print(f"{scores.mean():.2f}, give or take {scores.std():.2f}")
```

If two models differ by less than the "give or take", you don't know which one is better yet.

## 5. What kind of mistakes?

```python
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_breast_cancer(return_X_y=True)
y = 1 - y                                   # now 1 means cancer
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0, stratify=y)
model = make_pipeline(StandardScaler(), LogisticRegression()).fit(X_train, y_train)

guess = model.predict(X_test)
print(confusion_matrix(y_test, guess))
print(classification_report(y_test, guess, target_names=["healthy", "cancer"]))
```

Look at **recall** for cancer first. A patient you miss costs far more than one extra check. [Lesson 3](../lessons/03-metrics.md) explains these numbers by hand.

If you need to catch more, don't change the model. Move the line: `model.predict_proba(X_test)[:, 1] > 0.3`.

## 6. Two models to compare first

| Model | When |
| --- | --- |
| `LogisticRegression` in a pipeline | Always try it first. Simple, fast, and you can explain it |
| `HistGradientBoostingClassifier` | Usually the strongest for tables. It accepts missing values |

For predicting a **number** instead of a group, use `Ridge` and `HistGradientBoostingRegressor`.

## Your turn

### Your turn: Fix the leak

This code scales **all** the data before the split, so the test set has already helped. Put the scaler in a pipeline, and print the type of its first step.

```python
from sklearn.datasets import load_wine
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_wine(return_X_y=True)
X = StandardScaler().fit_transform(X)       # the leak
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0, stratify=y)

model = make_pipeline(LogisticRegression())
model.fit(X_train, y_train)
print(type(model[0]).__name__, len(model))
```

It should print:

```text
StandardScaler 2
```

<details><summary>Show one answer</summary>

```python
from sklearn.datasets import load_wine
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_wine(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0, stratify=y)

model = make_pipeline(StandardScaler(), LogisticRegression())
model.fit(X_train, y_train)
print(type(model[0]).__name__, len(model))
```

</details>

### Your turn: Beat the baseline

Print the score of the silly model, and then whether the tree is at least 0.2 better.

```python
from sklearn.datasets import load_wine
from sklearn.dummy import DummyClassifier
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = load_wine(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0, stratify=y)

silly = 0
tree = 0

print(round(silly, 1))
print(tree - silly > 0.2)
```

It should print:

```text
0.4
True
```

<details><summary>Show one answer</summary>

```python
from sklearn.datasets import load_wine
from sklearn.dummy import DummyClassifier
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = load_wine(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0, stratify=y)

silly = DummyClassifier().fit(X_train, y_train).score(X_test, y_test)
tree = DecisionTreeClassifier(random_state=0).fit(X_train, y_train).score(X_test, y_test)

print(round(silly, 1))
print(tree - silly > 0.2)
```

</details>

## Check yourself

1. What do `fit` and `predict` do?
2. Why do you train a silly model first?
3. Why put the scaler inside a pipeline?

<details>
<summary>Answers</summary>

1. `fit` learns from examples with answers. `predict` guesses the answers for new examples.
2. It shows what you get without learning anything, so you know whether your score is good.
3. Then it learns only from the training rows, and nothing from the test set leaks in.

</details>

**Next:** [PyTorch: the training loop](16-pytorch.md)
