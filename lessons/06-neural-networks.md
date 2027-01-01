# Lesson 6: A neural network by hand

> **In one line:** push numbers forward, then send the blame back.

**Level:** medium. **Time:** 60 minutes. **You need:** [Lesson 2](02-gradient-descent.md).

We will push numbers through a tiny network, then send the error back. Every framework does this, only with more numbers.

## One neuron

A neuron does three things: weight the inputs, add a bias, apply a bend.

```text
output = activation(w1*x1 + w2*x2 + b)
```

The bend (**activation**) matters. Without it, stacked layers collapse into a single straight line. ReLU is the simplest bend: negative becomes 0, positive passes through.

```python
>>> def relu(z):
...     return max(0.0, z)
>>> relu(-3.0), relu(2.5)
(0.0, 2.5)
```

![Three curves: ReLU is flat then straight, GELU is a smooth version, and sigmoid is an S between 0 and 1](../figures/activations.svg)

## Forward: make a prediction

One input, one hidden neuron, one output:

```text
x ──w1──► [relu] ──w2──► prediction
```

Let `x = 2`, `w1 = 0.5`, `w2 = 3`, and the right answer is 5.

```python
>>> x, w1, w2, target = 2.0, 0.5, 3.0, 5.0
>>> z = w1 * x
>>> h = relu(z)
>>> prediction = w2 * h
>>> loss = (prediction - target) ** 2
>>> z, h, prediction, loss
(1.0, 1.0, 3.0, 4.0)
```

We said 3, the answer was 5, so the loss is 4.

## Backward: who is to blame?

Start at the loss and walk back. At each step, multiply by the local slope. That is the **chain rule**.

| Step | Local slope | Running total |
| --- | --- | --- |
| loss → prediction | 2 × (3 − 5) = −4 | −4 |
| prediction → w2 | h = 1 | **−4** (slope for w2) |
| prediction → h | w2 = 3 | −12 |
| h → z | 1, because z > 0 | −12 |
| z → w1 | x = 2 | **−24** (slope for w1) |

```python
>>> d_prediction = 2 * (prediction - target)
>>> d_w2 = d_prediction * h
>>> d_h = d_prediction * w2
>>> d_z = d_h * (1 if z > 0 else 0)
>>> d_w1 = d_z * x
>>> d_w2, d_w1
(-4.0, -24.0)
```

Notice that the slope for `w1` **reused** the work already done for the layer after it. That reuse is what makes backpropagation fast.

## Update, and check that it helped

```python
>>> lr = 0.01
>>> w1, w2 = w1 - lr * d_w1, w2 - lr * d_w2
>>> round(w1, 2), round(w2, 2)
(0.74, 3.04)
>>> new_prediction = w2 * relu(w1 * x)
>>> round(new_prediction, 2), round((new_prediction - target) ** 2, 2)
(4.5, 0.25)
```

From 3 to 4.5 in one step. Loss went from 4 to 0.25.

## Now look at the PyTorch version

```text
optimizer.zero_grad()              # clear old slopes
loss = loss_fn(model(x), target)   # forward
loss.backward()                    # the table above, for every weight
optimizer.step()                   # w = w - lr * slope
```

Four lines, and you now know what each one does.

## What goes wrong

- **Dead neuron:** if `z` is negative for every input, ReLU's slope is always 0 and the neuron never learns. Leaky ReLU and GELU help.
- **Vanishing gradients:** multiply many slopes below 1 and little reaches the early layers.

```python
>>> f"{0.25 ** 20:.0e}"     # 20 layers, each with slope 0.25
'9e-13'
```

Residual connections give the gradient a shortcut around layers, which is a big reason very deep networks can be trained.

## Check yourself

1. Why must you call `zero_grad()` on every step?
2. In the example, if `z` were −1, what would the slope for `w1` be?
3. Your loss is NaN after 50 steps. Name two things to try.

<details>
<summary>Answers</summary>

1. PyTorch adds new slopes to the old ones, so without it you step using a mixture.
2. Zero, because ReLU's slope is 0 there.
3. Lower the learning rate and clip gradients. Also check the input for NaN or huge values.

</details>

**Practise:** [exercise 14](../exercises/starter/ex14_autograd.py) builds this properly.

**Next:** [Lesson 7: How an LLM picks the next word](07-tokens-and-sampling.md)
