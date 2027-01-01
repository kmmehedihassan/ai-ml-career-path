# Lesson 8: Attention by hand

> **In one line:** how each word decides which earlier words matter.

**Level:** medium. **Time:** 60 minutes. **You need:** [Lesson 7](07-tokens-and-sampling.md), NumPy.

"Explain attention" is one of the most common deep learning interview questions. After this page you can do it with three words and some small numbers.

## The problem

> The **cat** sat because **it** was tired.

To understand "it", the model must look back at "cat". Attention lets every token look at other tokens and collect what it needs.

## Three roles

Each token creates three vectors from its embedding, using three learned matrices:

| Vector | Question it answers | In a library |
| --- | --- | --- |
| **Query** | What am I looking for? | Your search |
| **Key** | What do I contain? | The label on the spine |
| **Value** | What do I give if chosen? | The pages inside |

## Work it through

Take three tokens: `cat`, `sat`, `it`. Use tiny 2-number vectors chosen by hand. Read the first number as "is an animal" and the second as "is an action".

```python
>>> import numpy as np
>>> K = np.array([[3.0, 0.0],     # cat: an animal
...               [0.0, 3.0],     # sat: an action
...               [1.0, 0.0]])    # it: weakly animal-like
>>> V = np.array([[10.0, 0.0],
...               [0.0, 10.0],
...               [1.0, 1.0]])
>>> q = np.array([2.0, 0.0])      # "it" asks: which animal?
```

**Step 1.** Compare the query with each key, using dot products:

```python
>>> scores = K @ q
>>> scores.tolist()
[6.0, 0.0, 2.0]
```

**Step 2.** Divide by √d, where d is the vector length (2 here). Without it, long vectors give huge scores and softmax becomes almost all-or-nothing, which stops learning.

```python
>>> scaled = scores / np.sqrt(2)
>>> scaled.round(2).tolist()
[4.24, 0.0, 1.41]
```

**Step 3.** Softmax turns scores into shares of attention:

```python
>>> weights = np.exp(scaled) / np.exp(scaled).sum()
>>> weights.round(2).tolist()
[0.93, 0.01, 0.06]
```

"it" spends 93% of its attention on "cat".

**Step 4.** Blend the values using those shares:

```python
>>> (weights @ V).round(1).tolist()
[9.4, 0.2]
```

The new meaning of "it" is now almost the meaning of "cat". That is attention.

## The formula is the same four steps

```text
Attention(Q, K, V) = softmax(Q Kᵀ / √d) V
                     step 3   1     2   4
```

## No peeking: the causal mask

A text generator must not see the future while training. So we set the score of every later token to minus infinity before softmax, which gives it a share of exactly 0.

```python
>>> np.tril(np.ones((3, 3))).astype(int).tolist()
[[1, 0, 0], [1, 1, 0], [1, 1, 1]]
```

Row 1 (`cat`) sees only itself. Row 3 (`it`) sees everything up to itself.

![A grid showing how much each word looks at each earlier word. The word it gives 93% to cat. Later words are hidden](../figures/attention-heatmap.svg)

**Play with it:** [Choose a word and see what it looks at](https://kmmehedihassan.github.io/ai-ml-career-path/play#attention)

## Building a transformer from here

- **Multi-head:** run several attentions side by side. One may follow grammar while another follows names. Then join the results.
- **Position:** attention ignores order, so position information must be added. Many models use rotary embeddings (RoPE).
- **Feed-forward layer:** a small network applied to each token after attention.
- **Residual connections and normalisation:** keep training stable.
- **Repeat** that block dozens of times.

## The cost

Every token compares with every earlier one, so the work grows with the **square** of the length:

```python
>>> [n * n for n in (1_000, 2_000, 4_000)]
[1000000, 4000000, 16000000]
```

Double the text, four times the comparisons. That is why long contexts are costly, and why a **KV cache**, which stores old keys and values, is essential when generating.

## Check yourself

1. Explain query, key and value to somebody who doesn't code.
2. Why scale by √d?
3. What breaks if you forget the causal mask when training a text generator?

<details>
<summary>Answers</summary>

1. Use the library: your search, the labels on the spines, the pages inside.
2. It keeps scores at a healthy size so softmax isn't all-or-nothing and gradients survive.
3. The model sees the answer during training. Training loss looks wonderful and generation is poor.

</details>

**Practise:** [exercise 10](../exercises/starter/ex10_attention.py).

**Next:** [Lesson 9: RAG from first principles](09-rag.md)
