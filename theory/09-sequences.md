# Sequences: from RNNs to transformers

> **In one line:** older models read one word at a time and forgot the beginning. Attention fixed the forgetting.

**Level:** medium. **Time:** 6 minutes.

You may never build an RNN. Interviewers still ask, because the story explains **why** transformers look the way they do.

## Order matters

"Dog bites man" and "man bites dog" have the same words. In text, sound, prices and DNA, order carries meaning, and the length changes each time.

## RNN: reading with one small notepad

A **recurrent neural network** reads one item at a time. After each word it updates a small notepad, the **hidden state**, then moves on:

`new notes = f(old notes, current word)`

The same function is used at every step, so it can read text of any length.

**Problem 1: it forgets.** The notepad has a fixed size and is rewritten at every word. By word 100, word 1 is almost gone. In training, the gradient is multiplied once per step, so it fades (or explodes):

```python
>>> [round(0.9 ** steps, 5) for steps in (5, 20, 100)]
[0.59049, 0.12158, 3e-05]
```

![A signal that keeps 90% at each step is almost gone after 40 steps. Attention reaches any distance in one step](../figures/rnn-memory.svg)

**Problem 2: it is slow.** Word 50 must wait for words 1 to 49, so a GPU, which loves doing thousands of things at once, sits idle.

## LSTM: a notepad with rules

An **LSTM** adds a second, long-term memory and three **gates**, each a value from 0 (closed) to 1 (open):

- **Forget gate:** what to rub out. *New subject, so drop the old one.*
- **Input gate:** what to write down. *This name looks important.*
- **Output gate:** what to use right now.

The trick is that memory is changed by **adding**, not by multiplying through a layer each time, so the gradient survives much longer. It is like a conveyor belt running past the workers: things stay on the belt unless somebody removes them.

A **GRU** is a simpler version with two gates and often similar results.

Still, it reads in order, and everything must fit in a fixed-size memory.

## Attention: keep the whole book open

Translating a long sentence, an older model squeezed the whole sentence into one vector and then wrote the translation from it. Imagine reading a page once, closing the book and translating from memory.

**Attention** said: leave the book open. When writing each word, look back at all the source words and focus on the relevant ones. See [lesson 8](../lessons/08-attention.md) for the sums.

Then in 2017 a paper asked: if attention works so well, do we need the RNN at all? Its title was "Attention Is All You Need", and the model was the **transformer**.

## What changed

| | RNN / LSTM | Transformer |
| --- | --- | --- |
| Reads | One at a time | All at once |
| Path from word 1 to word 100 | 99 steps | 1 step |
| Training on GPUs | Slow | Very fast |
| Cost as text grows | In line with length | With length **squared** |
| Knows the order | Naturally | Must be told |
| Memory when generating | Small and fixed | Grows with length |

Look at the last rows: transformers aren't better at everything. That is why researchers keep working on **state space models** such as Mamba, which bring back a fixed-size memory in a form that trains quickly, and on hybrids that mix both.

## Which one today?

- **Text:** a transformer, nearly always pretrained.
- **A small device or an endless stream of sensor data:** a GRU or a small CNN can be the right choice.
- **Sales forecasts:** start with simple methods ([time series](15-time-series.md)).

## Say it in an interview

> "RNNs compress the past into a fixed-size state, so they lose long-range detail, and they can't be parallelised across time. Transformers connect any two positions directly with attention and train in parallel. The price is quadratic cost and the need for positional information."

## Check yourself

1. Why do gradients fade in a plain RNN?
2. What are the three LSTM gates for?
3. Name one thing at which an RNN beats a transformer.

<details>
<summary>Answers</summary>

1. They are multiplied at each time step, and repeated multiplying by numbers below 1 goes to zero.
2. What to forget, what to write, and what to output.
3. Constant memory on very long or endless streams.

</details>

**Next:** [Inside a transformer](10-inside-a-transformer.md)
