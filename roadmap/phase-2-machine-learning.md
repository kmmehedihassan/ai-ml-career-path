# Phase 2: Machine learning, step by step

**Weeks 9 to 16.** At the end you can train a model, judge it honestly and say where it fails.

Your main course for this phase is [Google's ML Crash Course](https://developers.google.com/machine-learning/crash-course). The lessons here explain the same ideas a second way, by hand.

## Week 9: What learning means

**The idea:** find a pattern in old examples that still works on new ones.

- [ ] **1 h:** Read [how machines learn](../theory/01-how-machines-learn.md)
- [ ] **2 h:** Read [lesson 4](../lessons/04-honest-evaluation.md), and run the leakage example yourself
- [ ] **2 h:** Crash Course: datasets, generalization and overfitting
- [ ] **4 h:** Do [exercise 04](../exercises/README.md)
- [ ] **1 h:** List three ways data could leak in a project about exam results

**Move on when:** you can name three ways data leaks.

## Week 10: Rolling downhill

**The idea:** measure the error, find the slope, take a small step. Repeat.

- [ ] **2 h:** Do the sums in [lesson 2](../lessons/02-gradient-descent.md) on paper
- [ ] **1 h:** Crash Course: linear regression
- [ ] **1 h:** Read the first half of [linear models](../theory/02-linear-models.md)
- [ ] **5 h:** Do [exercise 05](../exercises/README.md)
- [ ] **1 h:** Explain the learning rate to someone who cooks

**Move on when:** you can explain the learning rate.

**Feeling lost in symbols?** This is the second dip. Replace each symbol with a number from lesson 2 and it becomes arithmetic.

## Week 11: Yes or no

**The idea:** turn a score into a probability, then choose where to cut.

- [ ] **1 h:** Crash Course: logistic regression
- [ ] **2 h:** Finish [linear models](../theory/02-linear-models.md)
- [ ] **6 h:** Do [exercise 06](../exercises/README.md)
- [ ] **1 h:** Change `l2` in your solution and write down what happens to the weights

**Move on when:** you know what L2 does to weights.

## Week 12: Is it any good?

**The idea:** the right metric depends on what each mistake costs.

- [ ] **2 h:** Work through [lesson 3](../lessons/03-metrics.md)
- [ ] **1 h:** Crash Course: classification
- [ ] **2 h:** Read [probability and information](../theory/03-probability-and-information.md)
- [ ] **4 h:** Do [exercise 03](../exercises/README.md)
- [ ] **1 h:** Choose a metric for a cancer test, a spam filter and a film recommender. Say why

**Move on when:** you can choose a metric for a rare-disease test.

## Week 13: Twenty questions

**The idea:** one tree memorises, and many trees together are wise.

- [ ] **2 h:** Read [lesson 5](../lessons/05-trees-and-boosting.md)
- [ ] **1 h:** Read [classic algorithms](../theory/04-classic-algorithms.md)
- [ ] **4 h:** Do [exercise 07](../exercises/README.md)
- [ ] **2 h:** Train a random forest and a boosting model on your week 7 data
- [ ] **1 h:** Compare bagging and boosting in four sentences

**Move on when:** you can compare the two.

## Week 14: Groups without labels

**The idea:** similar things can be grouped, even if nobody tells you the names.

- [ ] **2 h:** Read [clustering and PCA](../theory/05-clustering-and-pca.md)
- [ ] **4 h:** Do [exercise 08](../exercises/README.md)
- [ ] **3 h:** Cluster your own data. Give each group a name, or admit that you can't
- [ ] **1 h:** Draw a shape that k-means gets wrong

**Move on when:** you can say when k-means fails.

## Week 15: A project that can be trusted

**The idea:** most of the work is before and after the model.

- [ ] **2 h:** Run the [churn example](../examples/tabular_ml/README.md) and change one thing
- [ ] **1 h:** Read [features](../theory/06-features.md)
- [ ] **1 h:** Choose your data and fill in the [design page](../templates/design-doc.md)
- [ ] **6 h:** Start [project 2](projects.md#project-2-a-prediction-model-you-can-trust): a split, a baseline, and one simple model

**Move on when:** you have a baseline number written down.

## Week 16: Finish project 2

**The idea:** read your mistakes, because they tell you what to do next.

- [ ] **3 h:** Try one stronger model and two new features. Keep only what helps
- [ ] **3 h:** Read 20 wrong predictions and name the patterns
- [ ] **1 h:** Use the test set, once
- [ ] **2 h:** Write the README, including what didn't work
- [ ] **1 h:** `python quiz.py --topic ml`

**Move on when:** you beat the baseline and can say where the model fails.

**You can now:** do the core work of a junior data scientist, honestly.

**Next:** [Phase 3: deep learning](phase-3-deep-learning.md)
