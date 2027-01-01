# Clustering and PCA

> **In one line:** with no answers to learn from, you can still group similar things and squeeze out what is repeated.

**Level:** easy. **Time:** 7 minutes.

## Clustering: tidy a messy drawer

Nobody gives you labels. You put spoons with spoons because they look alike. The catch is that "alike" depends on you. By colour? By size? **The features you choose decide the groups you get.**

### k-means

1. Drop k flags at random places.
2. Each point walks to its nearest flag.
3. Move each flag to the middle of its crowd.
4. Repeat until the flags stop moving.

![Three flags start in the wrong places, and after a few moves each sits in the middle of its own group](../figures/kmeans-steps.svg)

**Play with it:** [Move the flags one step at a time](https://kmmehedihassan.github.io/ai-ml-career-path/play#k-means)

It is fast and simple. It also assumes round groups of similar size, needs you to choose k, and can get stuck with a bad start. So run it several times, and use k-means++ for smarter starting flags (scikit-learn's default).

### How many groups?

- **Elbow:** plot the error against k and look for the bend. Often there isn't a clear one.
- **Silhouette:** for each point, compare the distance to its own group with the distance to the next nearest group. Near 1 is good, 0 is on the border, and negative suggests the wrong group.

```python
>>> def silhouette(own, nearest_other):
...     return round((nearest_other - own) / max(own, nearest_other), 2)
>>> silhouette(own=1, nearest_other=8), silhouette(4, 4), silhouette(6, 3)
(0.88, 0.0, -0.5)
```

- **Use:** if marketing can handle only 4 campaigns, k is 4. That is a respectable reason.

### When groups aren't round

| Method | How it thinks | Good when |
| --- | --- | --- |
| **k-means** | Nearest flag | Round groups, large data |
| **DBSCAN** | Crowds: keep walking while neighbours are close | Odd shapes, outliers. No k needed |
| **HDBSCAN** | DBSCAN that copes with different densities | Real, messy data |
| **Hierarchical** | Join the two closest, again and again, like a family tree | Small data, when you want to see levels |
| **Gaussian mixture** | Soft groups: "70% A, 30% B" | Overlapping, oval groups |

**A warning.** Clustering *always* returns groups, even from pure noise. Check that they make sense, stay similar when you re-run on a different sample, and lead to a useful action.

## PCA: find the best camera angle

You photograph a teapot. From above, it is a circle and could be anything. From the side, you see the spout and the handle. Both photos are 2D, but one keeps far more information.

**PCA** finds the angle that keeps the most spread (**variance**), then the next best angle at a right angle to the first, and so on. These directions are the **principal components**.

Here are five people with height in cm and in inches. Two columns, but really one fact:

```python
>>> import numpy as np
>>> cm = np.array([150, 160, 170, 180, 190])
>>> inches = np.array([59, 63, 67, 71, 75])
>>> X = np.column_stack([cm, inches]).astype(float)
>>> X = (X - X.mean(axis=0)) / X.std(axis=0)
>>> variance = np.linalg.svd(X, compute_uv=False) ** 2
>>> (variance / variance.sum()).round(2).tolist()
[1.0, 0.0]
```

The first direction holds all of the information, so you can drop the second column and lose nothing.

![A stretched cloud of points. One arrow along its length holds 96% of the spread, and the other holds 4%](../figures/pca-direction.svg)

### How to use it

- **Standardise first**, or the column with the biggest numbers wins.
- Keep enough components for, say, 95% of the variance.
- Fit on the training data only.

### What it can't do

- It only finds **straight** directions, so it can't unroll a curved shape.
- **High variance isn't the same as useful.** PCA never sees your target. The quiet column it throws away could be the one that predicts it.
- New columns are mixtures, such as "0.6 × age + 0.3 × income", so they are hard to explain.

### t-SNE and UMAP: for pictures only

They make beautiful 2D maps of complex data by keeping neighbours together. But distances **between** groups and the sizes of groups can mislead, and settings change the picture. Use them to explore, not as proof.

## Say it in an interview

> "PCA finds orthogonal directions of maximum variance. I standardise first and fit it on training data only. I use it for compression or noise, but I remember that variance isn't the same as predictive value."

## Check yourself

1. k-means gives different groups each time you run it. Why?
2. Your data has two half-moon shapes. Which method do you try?
3. You run PCA on salary (tens of thousands) and age (tens) without scaling. What happens?

<details>
<summary>Answers</summary>

1. Random starting positions. Run it several times and keep the best, and ask whether real groups exist.
2. DBSCAN or HDBSCAN. k-means would cut the moons in half.
3. The first component is almost entirely salary.

</details>

**Practise:** [exercise 08](../exercises/starter/ex08_kmeans.py).

**Next:** [Features](06-features.md)
