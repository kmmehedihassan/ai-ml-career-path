# Machine learning

## Foundations

### What is the difference between supervised, unsupervised and reinforcement learning?

<details>
<summary>Answer</summary>

- **Supervised:** learn from examples with answers, such as emails labelled spam or not.
- **Unsupervised:** find structure without answers, such as grouping customers.
- **Reinforcement:** learn by acting and receiving rewards, such as a game player.

LLMs are first trained with **self-supervised** learning: the label is simply the next token in the text.

</details>

### Explain the bias-variance trade-off.

<details>
<summary>Answer</summary>

Bias is error from being too simple. Variance is error from being too sensitive to the particular training data. On a dartboard, high bias is a tight cluster in the wrong place, and high variance is darts scattered everywhere. Making a model more flexible usually lowers bias and raises variance. You look for the point where validation error is lowest.

</details>

### How do you detect and fix overfitting?

<details>
<summary>Answer</summary>

**Detect:** training score is much better than validation score.

**Fix:** get more or cleaner data, simplify the model, add regularisation, stop training early, or use data augmentation. First check that validation data really resembles production data, because a gap can also come from a bad split.

</details>

### Why do we need separate validation and test sets?

<details>
<summary>Answer</summary>

You use validation data to make choices, so you slowly fit to it. The test set stays untouched and gives one honest estimate at the end. Validation is the practice exam and the test is the real one. If you peek at the test set and adjust, it has become a second validation set.

</details>

### What is data leakage? Give an example.

<details>
<summary>Answer</summary>

The model sees information in training that it won't have when predicting. Examples:

- Fitting a scaler on all the data before splitting
- A `treatment_given` column when predicting a disease
- The same patient in both training and test sets
- Randomly splitting time series, so the model trains on the future

The warning sign is a score that looks too good. Prevent it by splitting first, using pipelines, and asking for each column: "would I know this at prediction time?"

</details>

### What is cross-validation, and when should you not use plain k-fold?

<details>
<summary>Answer</summary>

Split the data into k parts, train on k−1, validate on the last, rotate and average. You get a steadier estimate than from one split. Don't use plain k-fold for time series (use forward-chaining splits), for repeated people or groups (use group k-fold), or without stratifying when classes are rare.

</details>

## Metrics

### Explain precision and recall with an example.

<details>
<summary>Answer</summary>

Imagine a fishing net. **Precision:** of everything you caught, how much is fish? **Recall:** of all the fish in the lake, how many did you catch?

- Precision = TP / (TP + FP). It matters when false alarms are costly, such as blocking real emails.
- Recall = TP / (TP + FN). It matters when misses are costly, such as cancer screening.

Moving the threshold usually trades one for the other.

</details>

### Why can accuracy be misleading?

<details>
<summary>Answer</summary>

If 1% of payments are fraud, a model that always says "not fraud" is 99% accurate and useless. With imbalanced classes, look at precision, recall, the precision-recall curve, or the actual cost of each kind of mistake.

</details>

### What does ROC AUC mean, and when would you prefer PR AUC?

<details>
<summary>Answer</summary>

ROC AUC is the chance that a random positive scores higher than a random negative. 0.5 is guessing and 1.0 is perfect ranking. When positives are very rare, ROC AUC can look great while most alerts are still wrong, because the false positive rate divides by a huge number of negatives. PR AUC focuses on the positives, so it is more revealing there.

</details>

### How do you choose between MAE and RMSE?

<details>
<summary>Answer</summary>

MAE is the average size of the error. RMSE squares errors first, so large ones count much more. Use RMSE when a big miss is especially bad, and MAE when outliers are mostly noise. Both are in the target's own units, which makes them easy to explain.

</details>

### What is calibration?

<details>
<summary>Answer</summary>

A model is calibrated if its probabilities match reality: among cases given 70%, about 70% happen. A model can rank well and still be badly calibrated. It matters when the probability feeds a decision, such as pricing. Check with a reliability plot, and fix with Platt scaling or isotonic regression on held-out data.

</details>

## Models

### How does gradient descent work?

<details>
<summary>Answer</summary>

You are on a foggy hill and want the valley, so you feel the slope and step downhill, again and again. The gradient is the slope and the learning rate is the step size. Too large and you jump over the valley; too small and you take forever. Mini-batch versions estimate the slope from a few examples, which is noisier but far cheaper.

</details>

### Why is it called logistic regression if it classifies?

<details>
<summary>Answer</summary>

It fits a linear function to the **log-odds**, then uses a sigmoid to turn that into a probability. The regression part is the probability, and classification happens when you apply a threshold. It is fast, explainable and a strong baseline.

</details>

### What is the difference between L1 and L2 regularisation?

<details>
<summary>Answer</summary>

Both punish large weights. **L1** adds the absolute values and can push weights to exactly zero, so it selects features. **L2** adds the squares and shrinks weights smoothly without usually reaching zero, which handles correlated features more gracefully. Scale your features first, or the penalty is unfair.

</details>

### How does a decision tree choose a split?

<details>
<summary>Answer</summary>

It tries many feature and threshold pairs and keeps the one that makes the child groups purest, measured by Gini impurity or entropy (or by variance for regression). It is greedy: best now, not best overall. Left alone it grows until it memorises the data, so limit depth or leaf size.

</details>

### Compare random forest and gradient boosting.

<details>
<summary>Answer</summary>

- **Random forest (bagging):** many deep trees trained independently on random samples, then averaged. Mainly lowers variance. Hard to get badly wrong.
- **Gradient boosting:** small trees added one after another, each correcting the current errors. Mainly lowers bias. Often more accurate, but needs more tuning and can overfit.

A forest is asking 500 people and averaging. Boosting is one student redoing only the questions they got wrong.

</details>

### Why do boosted trees often beat neural networks on tabular data?

<details>
<summary>Answer</summary>

Trees handle mixed types, different scales, odd distributions and useless columns with little preparation, and they work on modest data. Neural networks shine when raw inputs have structure to discover, as in images, audio and text. It is a tendency, not a law, so test both if the stakes are high.

</details>

### How does k-means work, and where does it fail?

<details>
<summary>Answer</summary>

Pick k centres, assign each point to the nearest one, move each centre to the mean of its points, and repeat. It struggles with long or uneven cluster shapes, very different sizes, outliers and unscaled features. Results depend on the start, so run it several times. Choose k with silhouette scores plus common sense about the use.

</details>

### What does PCA do?

<details>
<summary>Answer</summary>

It finds new axes, ordered by how much of the data's variance they capture, and lets you keep the first few. Think of choosing the best angle to photograph a 3D object. Use it for compression, noise reduction or plotting. Standardise features first, and remember that high variance doesn't always mean useful for your target.

</details>

## Practical questions

### How do you handle imbalanced classes?

<details>
<summary>Answer</summary>

In this order:

1. Choose the right metric, not accuracy.
2. Move the decision threshold to match the cost of each mistake.
3. Use class weights.
4. Resample the **training** data only, never validation or test.
5. Collect more positives, or treat it as anomaly detection.

Weights and resampling distort the predicted probabilities, so recalibrate if you need them.

</details>

### How do you handle missing values?

<details>
<summary>Answer</summary>

First ask **why** they are missing. A blank income field may itself be a signal. Options are dropping rows (if few and random), filling with the median or most common value, adding an "is missing" column, or using a model that accepts gaps, such as LightGBM. Learn fill values from the training set only.

</details>

### How do you encode categorical features?

<details>
<summary>Answer</summary>

- **One-hot** for a few categories.
- **Ordinal** when there is a real order, such as small, medium, large.
- **Target encoding** for many categories, computed out of fold to avoid leakage.
- **Embeddings** in neural networks.

Plan for categories you have never seen before, because production will have them.

</details>

### Which models need feature scaling?

<details>
<summary>Answer</summary>

Those based on distance or gradients: k-NN, k-means, SVM, PCA, neural networks and regularised linear models. Trees don't, because they only compare values with a threshold.

</details>

### Your model does well offline but badly in production. Why?

<details>
<summary>Answer</summary>

Check in this order:

1. **Training-serving skew:** features computed differently in the two places.
2. **Leakage** in the offline test.
3. **Drift:** the world changed.
4. **Sampling:** the training data never matched real users.
5. **Wrong metric:** offline score doesn't reflect the business goal.

Log the real production inputs and run the offline code on them. Differences show up quickly.

</details>

### When should you not use machine learning?

<details>
<summary>Answer</summary>

When a simple rule works, when you have no data or feedback, when every decision must be exactly explainable, or when mistakes are unacceptable and nobody can review them. Starting with a rule also gives you a baseline and collects data. Saying this in an interview shows maturity.

</details>

### What is a p-value?

<details>
<summary>Answer</summary>

The probability of seeing a result at least this extreme **if there were really no effect**. It is not the probability that the null hypothesis is true. A tiny p-value can also come with an effect too small to matter, so report the effect size and a confidence interval too.

</details>
