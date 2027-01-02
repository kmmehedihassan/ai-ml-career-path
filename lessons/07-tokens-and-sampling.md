# Lesson 7: How an LLM picks the next word

> **In one line:** it scores every possible next word, then picks one.

**Level:** easy. **Time:** 45 minutes. **You need:** [Lesson 1](01-maths-you-need.md).

An LLM does one thing: given some text, it gives a probability to every possible next token. Everything else is built around that.

## Text becomes tokens

Models don't read letters or words. They read **tokens**, which are common pieces of text. A frequent word may be one token, and a rare one may be several.

One way to build them is **byte-pair encoding**: start from single characters, find the pair that appears most, glue it together and repeat.

```text
l o w   l o w e r   l o w e s t
"l"+"o" is common  →  lo w   lo w e r   lo w e s t
"lo"+"w" is common →  low   low e r   low e s t
```

Consequences you will meet at work:

- **Cost and limits are counted in tokens.** A rough guide for English is 4 characters per token.
- **Other languages can cost more.** A tokenizer built mostly from English may split Bengali or Hindi text into many more pieces.
- **Spelling is hard for models.** They see pieces, not letters.

## Scores become probabilities: softmax

Suppose the text so far is "The tea is" and the model gives three raw scores, called **logits**:

```python
>>> import math
>>> logits = {"hot": 2.0, "cold": 1.0, "purple": -1.0}
>>> def softmax(scores, temperature=1.0):
...     e = {w: math.exp(s / temperature) for w, s in scores.items()}
...     return {w: round(v / sum(e.values()), 2) for w, v in e.items()}
>>> softmax(logits)
{'hot': 0.71, 'cold': 0.26, 'purple': 0.04}
```

Softmax makes every score positive and makes them add up to 1 (the rounding here hides a little).

**Watch it move:** [How an LLM writes](https://kmmehedihassan.github.io/ai-ml-career-path/watch#writing)

## Temperature: how adventurous to be

```python
>>> softmax(logits, temperature=0.5)     # careful
{'hot': 0.88, 'cold': 0.12, 'purple': 0.0}
>>> softmax(logits, temperature=2.0)     # adventurous
{'hot': 0.55, 'cold': 0.33, 'purple': 0.12}
```

![At temperature 0.5 hot gets 88%. At 1 it gets 71%. At 2 it gets 55% and the others rise](../figures/softmax-temperature.svg)

**Play with it:** [Turn the temperature up and down](https://kmmehedihassan.github.io/ai-ml-career-path/play#temperature)

Low temperature sharpens the choice. High temperature flattens it. Use low for extraction and code, and higher for ideas.

**Top-p** is a different tool: keep the smallest group of tokens that reaches probability p and ignore the rest. With `p = 0.9` here, "hot" and "cold" (0.97) stay and "purple" can never appear.

## Training: be less surprised

For each token, the loss is `−log(probability given to the right token)`.

```python
>>> round(-math.log(0.71), 2)     # expected it: small loss
0.34
>>> round(-math.log(0.04), 2)     # surprised: large loss
3.22
```

![Loss is near 0 when the right token got a high probability, and shoots up as that probability nears 0](../figures/surprise.svg)

Do that over trillions of tokens and the model must learn grammar, facts and some reasoning, because all of them help to predict the next token.

## Why hallucination is natural

Nothing in that loop checks whether a sentence is **true**. It produces likely text. When facts are missing, a likely-sounding answer is still likely text.

So engineers don't ask "how do I make it never wrong?". They ask "how do I supply facts, check the output and limit the damage?". The next lessons are about that.

## From predicting text to a helpful assistant

1. **Pretraining:** predict the next token on a huge amount of text.
2. **Instruction tuning:** learn from examples of good answers.
3. **Preference and reinforcement learning:** learn from comparisons between answers, and from tasks where the result can be checked, such as maths and code.

Many recent models also write out reasoning before the answer. That often helps on hard problems, and it costs extra tokens and time.

## Check yourself

1. Your app pulls dates from emails. Low or high temperature?
2. Why might the same question cost more in Bengali than in English?
3. A model answers confidently about a law that doesn't exist. Explain why in one sentence.

<details>
<summary>Answers</summary>

1. Low. You want the most likely answer, not variety.
2. The tokenizer may split Bengali into more tokens, and you pay per token.
3. It was trained to produce likely text, and a fake law can look very likely.

</details>

**Practise:** [exercise 09](../exercises/starter/ex09_softmax.py) and [exercise 15](../exercises/starter/ex15_bpe.py).

**Next:** [Lesson 8: Attention by hand](08-attention.md)
