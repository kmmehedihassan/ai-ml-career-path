# Classic algorithms

> **In one line:** three older methods, three different ways to think about a decision.

**Level:** medium. **Time:** 7 minutes.

You won't use these every day, but interviewers like them because each shows one idea very clearly. Trees have their own page: [lesson 5](../lessons/05-trees-and-boosting.md).

## k-nearest neighbours: ask the people next door

To guess a flat's rent, look at the 5 most similar flats and take the average. That is the whole algorithm.

There is no training. It simply stores everything, and does the work when you ask. So it is **quick to start and slow to answer**.

- **Small k (1):** copies the nearest neighbour, mistakes included. High variance.
- **Large k:** smooth, and blind to detail. High bias.
- **Scale your features.** Otherwise "income in taka" drowns "number of children" completely.

### Its enemy: too many dimensions

With many features, everything becomes about equally far away, so "nearest" loses its meaning. This is the **curse of dimensionality**. Here we place 500 random points and compare the nearest with the farthest:

```python
>>> import numpy as np
>>> def nearest_over_farthest(dimensions):
...     points = np.random.default_rng(0).random((500, dimensions))
...     distance = np.linalg.norm(points[1:] - points[0], axis=1)
...     return round(float(distance.min() / distance.max()), 2)
>>> [nearest_over_farthest(d) for d in (2, 10, 100, 1000)]
[0.01, 0.33, 0.72, 0.89]
```

![With more features, the nearest point is almost as far away as the farthest](../figures/distance-collapse.svg)

In 2 dimensions the nearest point is much closer than the farthest. In 1,000 it is hardly closer at all.

So why does vector search work with 768 numbers? Because real embeddings aren't random. Meaning sits on a much simpler shape inside that space.

**The idea lives on:** vector search in RAG is nearest neighbours with a clever index.

## Naive Bayes: count the clues

Is this message spam? Each word is a clue. Look at how often each word appears in spam and in normal mail, and multiply the clues together.

Say you have 100 spam and 100 normal messages. "free" appears in 40 spam and 5 normal. "meeting" appears in 2 spam and 30 normal. A message contains both:

```python
>>> spam = 0.5 * (40 / 100) * (2 / 100)
>>> normal = 0.5 * (5 / 100) * (30 / 100)
>>> round(spam / (spam + normal), 2)
0.35
```

"meeting" outweighs "free", so it is probably normal.

**Why "naive"?** It assumes that clues are independent. They aren't: "free" and "prize" travel together, so it counts the same evidence twice and becomes overconfident. Yet the *winner* is often still right, which is why it works better than it should.

**The zero problem.** If a word never appeared in spam, its chance is 0, and multiplying by 0 erases every other clue. The fix is to add 1 to every count, called **Laplace smoothing**.

**Use it** for a very quick text baseline with little data. Don't trust its probabilities.

## Support vector machines: the widest street

Many lines can separate two groups. An SVM picks the one with the **widest empty street** between them. A wide street leaves room for new points that land slightly off.

- **Margin:** the width of the street
- **Support vectors:** the points standing on the kerb. Only they decide where the street goes. Move any other point a little and nothing changes
- **C:** how strictly mistakes are punished. Small C gives a wider street and allows some errors. Large C gives a narrow street and risks overfitting

![Two groups of points with a wide empty street between them. Only the circled points touch the kerb](../figures/svm-street.svg)

### The kernel trick

Put red dots in the middle of a table and blue dots around them. No straight line separates them. Now lift each dot by its distance from the centre, and a flat sheet can slide between the two groups.

```python
>>> red, blue = np.array([-1, 0, 1]), np.array([-3, -2, 2, 3])      # mixed on a line
>>> (red ** 2).tolist(), (blue ** 2).tolist()                       # easy to split at 2.5
([1, 0, 1], [9, 4, 4, 9])
```

Adding a dimension made it easy. A **kernel** gives the same result without ever calculating the new dimensions, which saves a lot of work. The RBF kernel behaves as if there were infinitely many.

**Use it** on small or medium datasets with clear separation. It gets slow with hundreds of thousands of rows.

## Side by side

| | Think of | Training | Predicting | Needs scaling | Good for |
| --- | --- | --- | --- | --- | --- |
| k-NN | Asking neighbours | None | Slow | Yes | Few features, similar items |
| Naive Bayes | Counting clues | Very fast | Very fast | No | Text, little data |
| SVM | The widest street | Slow on big data | Medium | Yes | Medium data, clear gaps |
| Trees and boosting | Twenty questions | Medium | Fast | No | Tables |

## Say it in an interview

> "An SVM maximises the margin, and only the support vectors matter. Kernels let it draw curved boundaries by working in a higher-dimensional space without computing it directly."

## Check yourself

1. You set k to the size of the whole dataset. What does k-NN predict?
2. Why is naive Bayes "naive"?
3. You remove a point far from the SVM's street. What changes?

<details>
<summary>Answers</summary>

1. The same thing for everybody: the most common class, or the average.
2. It assumes that features are independent within each class.
3. Nothing, because it wasn't a support vector.

</details>

**Next:** [Clustering and PCA](05-clustering-and-pca.md)
