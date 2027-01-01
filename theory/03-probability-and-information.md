# Probability and information

> **In one line:** probability measures how unsure we are, and information theory measures how surprised we are.

**Level:** medium. **Time:** 7 minutes.

These ideas explain where the famous loss functions come from. They weren't invented at random.

## Common shapes of randomness

| Distribution | Describes | Example |
| --- | --- | --- |
| **Bernoulli** | One yes or no | Did this user click? |
| **Binomial** | How many yeses in n tries | Clicks from 100 visitors |
| **Poisson** | How many events in a period | Calls per hour |
| **Normal** | A value pushed by many small causes | Heights, measurement error |
| **Exponential** | Waiting time until the next event | Minutes until the next call |

Many things are **not** normal. Incomes, city sizes and video views have a long tail, where a few giants dominate the average.

## Maximum likelihood: which story fits best?

You find a bent coin, flip it 10 times and see 7 heads. What is its chance of heads? Try some stories and ask how likely each makes what you saw:

```python
>>> from math import comb
>>> def likelihood(p):
...     return round(comb(10, 7) * p**7 * (1 - p)**3, 3)
>>> {p: likelihood(p) for p in (0.3, 0.5, 0.7, 0.9)}
{0.3: 0.009, 0.5: 0.117, 0.7: 0.267, 0.9: 0.057}
```

0.7 explains the evidence best. Choosing the parameters that make the observed data most likely is called **maximum likelihood estimation (MLE)**. Training most models is exactly this.

And it explains the losses:

- Assume errors follow a normal curve → MLE gives **mean squared error**
- Assume yes/no outcomes → MLE gives **cross-entropy**

## Bayes: start with a belief, then update

MLE has a weakness. Flip a coin twice, get two heads, and it says "this coin always lands heads". You wouldn't believe that, because you already know most coins are fair.

**Bayes' rule** mixes what you knew before with what you see now:

`new belief ∝ old belief × how well it explains the evidence`

- **Prior:** the belief before the evidence
- **Likelihood:** how well each story explains the evidence
- **Posterior:** the belief afterwards

A simple version is to imagine you had already seen some flips. Pretend 5 heads and 5 tails came first:

```python
>>> round((2 + 5) / (2 + 10), 2)        # two heads in two flips, plus the imagined ones
0.58
>>> round((200 + 5) / (200 + 10), 2)     # 200 heads in 200 flips
0.98
```

With little evidence the prior keeps you sensible. With a lot of evidence the data wins. Regularisation works the same way: L2 is like a prior belief that weights are probably small.

## Entropy: the average surprise

Your friend says "the sun rose today". No surprise, no information. "It snowed in Dhaka" is a huge surprise and a lot of information. So **rare events carry more information**: `surprise = −log₂(probability)`, measured in bits.

**Entropy** is the average surprise, so it measures uncertainty:

```python
>>> from math import log2
>>> def entropy(*ps):
...     return round(sum(-p * log2(p) for p in ps), 2)
>>> entropy(0.5, 0.5)            # a fair coin
1.0
>>> entropy(0.9, 0.1)            # a predictable coin
0.47
>>> entropy(0.25, 0.25, 0.25, 0.25)    # four equal options
2.0
```

![Left: seven heads in ten flips is best explained by a coin with a 0.7 chance of heads. Right: entropy is highest for a fair coin](../figures/likelihood-and-entropy.svg)

Think of it as the average number of yes/no questions you need. Four equal options need two questions. Decision trees can use this: a good split is one that lowers entropy most, called **information gain**.

## Cross-entropy: surprise when your beliefs are wrong

Suppose the world follows P but you believe Q. **Cross-entropy** is your average surprise. It is lowest when your beliefs match reality, so lowering it pushes the model towards the truth.

```python
>>> def cross_entropy(truth, belief):
...     return round(sum(-p * log2(q) for p, q in zip(truth, belief)), 2)
>>> weather = (0.8, 0.2)                       # really sunny 80% of the time
>>> cross_entropy(weather, (0.8, 0.2))         # correct beliefs
0.72
>>> cross_entropy(weather, (0.5, 0.5))         # no idea
1.0
>>> cross_entropy(weather, (0.1, 0.9))         # confidently wrong
2.69
```

**Confidently wrong is punished hardest.** This is the loss used to train classifiers and LLMs.

**KL divergence** is the *extra* surprise: cross-entropy minus entropy. It is 0 when the beliefs are perfect. It isn't a true distance, because swapping P and Q changes the answer.

**Perplexity** is a friendly version used for language models: 2 to the power of the cross-entropy in bits. A perplexity of 8 means the model is as unsure as if it were choosing among 8 equal words.

## Say it in an interview

> "Cross-entropy is the negative log-likelihood of the right labels. Minimising it is maximum likelihood, and it punishes confident mistakes most."

## Check yourself

1. Which has higher entropy: a fair die or a fair coin?
2. Why can a model with 90% accuracy have a terrible cross-entropy?
3. What does a prior do when you have very little data?

<details>
<summary>Answers</summary>

1. The die. It has more equally likely outcomes, so more uncertainty.
2. On the 10% it gets wrong, it may be extremely confident, and that is punished heavily.
3. It stops you from jumping to extreme conclusions.

</details>

**Practise:** [exercise 09](../exercises/starter/ex09_softmax.py), and the [statistics questions](../interview/08-statistics.md).

**Next:** [Classic algorithms](04-classic-algorithms.md)
