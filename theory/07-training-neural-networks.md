# Training neural networks well

> **In one line:** the basic loop is easy. Everything here keeps it stable, fast and honest.

**Level:** medium. **Time:** 8 minutes.

Read [lesson 6](../lessons/06-neural-networks.md) first for how backpropagation works.

## Optimisers: walking down a foggy valley

Plain gradient descent only knows the slope under its feet. In a long narrow valley, it bounces from wall to wall and hardly moves along the floor.

- **SGD:** step downhill using a small batch of examples. Noisy, cheap, and it works.
- **Momentum:** a heavy ball instead of a hiker. Side-to-side bounces cancel out, and steady progress builds speed.
- **RMSProp:** smaller steps in directions that are steep, bigger steps where it is flat.
- **Adam:** momentum and RMSProp together. A very good default.
- **AdamW:** Adam with weight decay done properly. The usual choice for transformers.

Here is a narrow valley, 50 times steeper in one direction than the other. Lower is better:

```python
>>> def train(momentum, lr=0.03, steps=60):
...     x, y, vx, vy = 10.0, 1.0, 0.0, 0.0
...     for _ in range(steps):
...         vx = momentum * vx + x              # gentle slope: x
...         vy = momentum * vy + 50 * y         # steep slope: 50 * y
...         x, y = x - lr * vx, y - lr * vy
...     return round(0.5 * x**2 + 25 * y**2, 3)
>>> train(momentum=0.0), train(momentum=0.7)
(1.293, 0.0)
```

![Plain steps bounce between the walls of a narrow valley. With momentum, the path reaches the middle](../figures/momentum-paths.svg)

Same learning rate and same number of steps. Momentum ends up far lower.

## The learning rate schedule

The most important setting of all. A common plan:

1. **Warm-up:** start tiny and grow for the first few percent of training, because early gradients are wild.
2. **Cruise and cool down:** reduce it slowly, often along a cosine curve, to settle into the valley.

It is like parking a car: start gently, drive, then slow down to fit the space.

## Starting weights

- **All zeros:** every neuron computes the same thing and gets the same update for ever. They are clones. You need randomness to break the symmetry.
- **Too large or too small:** signals explode or fade as they pass through the layers:

```python
>>> import numpy as np
>>> def signal_after_30_layers(scale):
...     rng = np.random.default_rng(0)
...     x = rng.normal(size=256)
...     for _ in range(30):
...         x = rng.normal(size=(256, 256)) * scale @ x
...     return f"{x.std():.0e}"
>>> signal_after_30_layers(0.03), signal_after_30_layers(1 / 256 ** 0.5), signal_after_30_layers(0.12)
('3e-10', '1e+00', '4e+08')
```

The middle one uses `1 / √(inputs)` and stays healthy. That is the idea behind **Xavier** initialisation. **He** initialisation adjusts it for ReLU.

## Normalisation: reset the volume at each layer

Imagine a game of whispers in which each person speaks a bit louder than the one before. By the end, everyone is shouting. Normalisation resets the volume after each person.

| | Averages over | Used in |
| --- | --- | --- |
| **Batch norm** | The examples in the batch, for each feature | CNNs |
| **Layer norm** | The features of one example | Transformers |
| **RMSNorm** | Like layer norm, without subtracting the mean. Cheaper | Many recent LLMs |

Batch norm behaves differently in training and in use, so forgetting `model.eval()` is a classic bug.

## Residual connections: keep the original

`output = x + layer(x)`

An editor marks changes on your essay instead of rewriting it from nothing. If a layer has nothing useful to add, it can output zero and the text passes through untouched. It also gives the gradient a straight road back to the early layers. This is what made networks with a hundred or more layers practical.

## Fighting overfitting

| Method | Picture |
| --- | --- |
| **More data** | The best cure, when you can get it |
| **Data augmentation** | Flip, crop or recolour a photo. It is still a cat |
| **Dropout** | The team trains with random players missing, so nobody is irreplaceable |
| **Weight decay** | A small fee for large weights |
| **Early stopping** | Take the cake out when it is ready, not when the timer ends |
| **Label smoothing** | Say "90% cat", not "100% cat", to avoid overconfidence |

Be careful with augmentation: flip a 6 and you may get a 9, and flipping text in a photo makes nonsense.

## Batch size

- **Small:** noisy steps, little memory. The noise can even help.
- **Large:** smooth and fast on big hardware. Usually needs a higher learning rate and warm-up.

Out of memory? Use **gradient accumulation**: add up the gradients of 4 batches of 8, then take one step, which acts like a batch of 32. **Mixed precision** uses 16-bit numbers for most of the work, which saves memory and is faster on modern GPUs.

## Reading the loss curve

![Three pairs of loss curves. Healthy: both fall together. Overfitting: validation rises again. Underfitting: both stay high](../figures/loss-curves.svg)

| You see | It means | Do |
| --- | --- | --- |
| Falls, then flat, both close together | Healthy, or underfitting if too high | Maybe a bigger model |
| Training falls, validation rises | Overfitting | Stop earlier, regularise |
| Jagged and not falling | Learning rate too high | Divide it by 3 to 10 |
| Falls very slowly | Learning rate too low | Multiply it by 3 |
| Suddenly NaN | Explosion | Clip gradients, lower the rate, check the data |
| Validation *below* training | Often normal | Dropout is on in training and off in validation |

## Say it in an interview

> "I first overfit one small batch to prove the code works. Then I find the learning rate, because nothing else matters until it is right. I start with AdamW, warm-up and a cosine schedule, and add regularisation only when I see a gap."

## Check yourself

1. Why can't all the weights start at zero?
2. You have 8 GB of GPU memory and need an effective batch of 64, but only 16 fit. What do you do?
3. What does a residual connection give the gradient?

<details>
<summary>Answers</summary>

1. All neurons in a layer would stay identical.
2. Accumulate gradients over 4 batches of 16.
3. A direct path back that doesn't shrink at every layer.

</details>

**Next:** [How computers see](08-computer-vision.md)
