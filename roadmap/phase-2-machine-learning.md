# Phase 2: Machine learning, step by step

**Weeks 9 to 16.** At the end you can train a model, judge it honestly and say where it fails.

Everything you need is here. If you like a second explanation, [Google's ML Crash Course](https://developers.google.com/machine-learning/crash-course) covers the same ideas with videos. It is optional.

## Week 9: What learning means

**The idea:** find a pattern in old examples that still works on new ones.

- [ ] **Learn, 1 h:** [How machines learn](../theory/01-how-machines-learn.md)
  - **How:** Read it once. Then move the slider in [overfitting](https://kmmehedihassan.github.io/ai-ml-career-path/play) and say what you see
  - **Done when:** you can explain overfitting with an exam as the example
- [ ] **Learn, 2 h:** [Honest evaluation](../lessons/04-honest-evaluation.md)
  - **How:** Run the leakage example yourself. Change the number of columns, and watch the false score grow
  - **Done when:** you can name three ways data leaks
- [ ] **Practise, 1 h:** List three ways data could leak in a project about exam results
  - **How:** For each column ask: would I know this on the day I make the prediction?
  - **Done when:** at least one of them surprised you
- [ ] **Build, 5 h:** [Exercise 04](../exercises/README.md)
  - **How:** Draw ten numbers on paper, and split them by hand first
  - **Done when:** every test is green
- [ ] **Explain, 1 h:** Why do we hide some data from the model?
  - **How:** Write to a teacher who gives the same questions in class and in the exam
  - **Done when:** it takes five sentences or fewer

**Move on when:** you can name three ways data leaks.

## Week 10: Rolling downhill

**The idea:** measure the error, find the slope, take a small step. Repeat.

- [ ] **Learn, 2 h:** [Gradient descent by hand](../lessons/02-gradient-descent.md)
  - **How:** Do the first three steps with a pencil, and compare with the page
  - **Done when:** your third number matches
- [ ] **Practise, 1 h:** Play with the [learning rate](https://kmmehedihassan.github.io/ai-ml-career-path/play)
  - **How:** Find one that is too small, one that is too big, and one that is just right
  - **Done when:** you can say what "too big" looks like
- [ ] **Learn, 1 h:** The first half of [linear models](../theory/02-linear-models.md)
  - **How:** Stop at logistic regression. That is next week
  - **Done when:** you can say what one weight means for a house price
- [ ] **Build, 5 h:** [Exercise 05](../exercises/README.md)
  - **How:** Print the loss every 10 steps. It must go down
  - **Done when:** every test is green
- [ ] **Explain, 1 h:** Explain the learning rate to someone who cooks
  - **How:** Think of adding salt: a pinch, or a handful
  - **Done when:** they smile, and understand

**Move on when:** you can explain the learning rate.

**Feeling lost in symbols?** This is the second dip. Replace each symbol with a number from lesson 2 and it becomes arithmetic.

## Week 11: Yes or no

**The idea:** turn a score into a probability, then choose where to cut.

- [ ] **Learn, 2 h:** The second half of [linear models](../theory/02-linear-models.md)
  - **How:** Work out the chance for a score of 0, 2 and −2 with the formula
  - **Done when:** you can draw the S-curve from memory
- [ ] **Practise, 1 h:** Move the [threshold](https://kmmehedihassan.github.io/ai-ml-career-path/play)
  - **How:** Find the place where nobody sick is missed. Look at the price you pay
  - **Done when:** you can say what gets worse when something gets better
- [ ] **Build, 6 h:** [Exercise 06](../exercises/README.md)
  - **How:** It is exercise 05 with two changes: the S-curve, and another loss
  - **Done when:** every test is green
- [ ] **Explain, 1 h:** Change `l2` in your solution, and write down what happens to the weights
  - **How:** Try 0, 0.1, 1 and 10. Put the results in a small table
  - **Done when:** you can finish the sentence "More L2 makes the weights..."

**Move on when:** you know what L2 does to weights.

## Week 12: Is it any good?

**The idea:** the right metric depends on what each mistake costs.

- [ ] **Learn, 2 h:** [Metrics without confusion](../lessons/03-metrics.md)
  - **How:** Draw the 2 by 2 table yourself, and fill in the numbers from the page
  - **Done when:** you can calculate precision and recall without the page
- [ ] **Learn, 2 h:** [Probability and information](../theory/03-probability-and-information.md)
  - **How:** Do the rare-disease example with 1,000 people on paper. Then use the [demo](https://kmmehedihassan.github.io/ai-ml-career-path/play)
  - **Done when:** you know why most positive tests can be wrong
- [ ] **Build, 4 h:** [Exercise 03](../exercises/README.md)
  - **How:** Start with the edge: what should precision be when the model never says yes?
  - **Done when:** every test is green
- [ ] **Explain, 2 h:** Choose a metric for a cancer test, a spam filter and a film recommender
  - **How:** For each one ask: which mistake hurts more, and who gets hurt?
  - **Done when:** you have one sentence of reason for each

**Move on when:** you can choose a metric for a rare-disease test.

## Week 13: Twenty questions

**The idea:** one tree memorises, and many trees together are wise.

- [ ] **Learn, 2 h:** [From one tree to boosting](../lessons/05-trees-and-boosting.md)
  - **How:** Play "twenty questions" with a friend first. A tree does exactly this
  - **Done when:** you can say what boosting looks at in each round
- [ ] **Learn, 2 h:** [scikit-learn: your first model](../basics/15-scikit-learn.md)
  - **How:** Run every example. Then change the model in part 1, and compare the scores
  - **Done when:** both tasks are solved
- [ ] **Learn, 1 h:** [Classic algorithms](../theory/04-classic-algorithms.md)
  - **How:** For each one, write down only when it is a good choice
  - **Done when:** you have three lines
- [ ] **Build, 4 h:** [Exercise 07](../exercises/README.md)
  - **How:** Find the best split for five numbers by hand, before you write code
  - **Done when:** every test is green
- [ ] **Explain, 1 h:** Compare bagging and boosting in four sentences
  - **How:** A crowd that votes, and a student who repairs yesterday's mistakes
  - **Done when:** you can say which one overfits more easily

**Move on when:** you can compare the two.

## Week 14: Groups without labels

**The idea:** similar things can be grouped, even if nobody tells you the names.

- [ ] **Learn, 2 h:** [Clustering and PCA](../theory/05-clustering-and-pca.md)
  - **How:** Press the button of the [k-means demo](https://kmmehedihassan.github.io/ai-ml-career-path/play) one step at a time, while you read
  - **Done when:** you can say the two steps that k-means repeats
- [ ] **Build, 4 h:** [Exercise 08](../exercises/README.md)
  - **How:** Print the centres after each round. They must stop moving
  - **Done when:** every test is green
- [ ] **Practise, 3 h:** Cluster the data of your week 7 project
  - **How:** Scale the columns first. Try 2, 3, 4 and 5 groups with `KMeans` from scikit-learn
  - **Done when:** every group has a name that makes sense, or you admit that there is none
- [ ] **Explain, 1 h:** Draw a shape that k-means gets wrong
  - **How:** It looks for round groups. What isn't round?
  - **Done when:** you drew two different ones

**Move on when:** you can say when k-means fails.

## Week 15: A project that can be trusted

**The idea:** most of the work is before and after the model.

- [ ] **Learn, 1 h:** [Features](../theory/06-features.md)
  - **How:** Stop at the picture of the clock. Why isn't 23 far away from 1?
  - **Done when:** you have two ideas for columns in your own project
- [ ] **Practise, 2 h:** Run the [churn example](../examples/tabular_ml/README.md), and change one thing
  - **How:** Find the leak that was put there on purpose, before you read where it is
  - **Done when:** you can explain why the first score was too good
- [ ] **Build, 1 h:** Choose your data, and fill in the [design page](../templates/design-doc.md)
  - **How:** One page. Who will use the prediction, and what will they do differently?
  - **Done when:** the page names one number that means success
- [ ] **Build, 6 h:** Start [project 2](projects.md#project-2-a-prediction-model-you-can-trust)
  - **How:** In this order: split, silly model, simple model. Nothing else yet
  - **Done when:** you have a baseline number written down

**Move on when:** you have a baseline number written down.

## Week 16: Finish project 2

**The idea:** read your mistakes, because they tell you what to do next.

- [ ] **Build, 3 h:** Try one stronger model and two new features
  - **How:** Change one thing at a time, and compare with cross-validation. Keep only what helps
  - **Done when:** you have a small table of what you tried
- [ ] **Practise, 3 h:** Read 20 wrong predictions, and name the patterns
  - **How:** Print the rows. Put each one in a pile: bad data, rare case, missing column, wrong label
  - **Done when:** you know the biggest pile
- [ ] **Practise, 1 h:** Use the test set, once
  - **How:** Close your eyes, press run, and write the number down, even if you don't like it
  - **Done when:** it is in the README
- [ ] **Explain, 2 h:** Write the README, with what didn't work
  - **How:** Use [the template](../templates/project-readme.md). Put the most important sentence first
  - **Done when:** a stranger understands the result in 30 seconds
- [ ] **Practise, 1 h:** The [quiz](https://kmmehedihassan.github.io/ai-ml-career-path/quiz), topic "ML basics"
  - **How:** Say each answer out loud before you look
  - **Done when:** you did 15 questions

**Move on when:** you beat the baseline and can say where the model fails.

**You can now:** do the core work of a junior data scientist, honestly.

**Next:** [Phase 3: deep learning](phase-3-deep-learning.md)
