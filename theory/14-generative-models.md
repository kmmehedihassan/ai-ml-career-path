# How machines create images

> **In one line:** most image generators learn to remove noise, then start from pure noise and clean it until a picture appears.

**Level:** medium. **Time:** 7 minutes.

## Two kinds of model

- **Discriminative:** tells things apart. *Is this a cat?*
- **Generative:** learns what things look like, so it can make new ones. *Draw a cat.*

Recognising a good painting is easier than painting one, and the same is true here.

## Autoencoders: squeeze and rebuild

Describe a photo to a friend in ten words, and let them redraw it. To do well, you must pick the ten words that matter most.

- **Encoder:** image → short code
- **Decoder:** short code → image
- **Loss:** how different is the copy?

**Uses:** compression, removing noise, and finding odd cases. Train it only on normal products, and a broken one will be rebuilt badly. A high error raises the alarm.

It can't *create*, because random codes give rubbish. The map of codes has empty holes.

## VAE: fill the holes

A **variational autoencoder** describes each image as a small *cloud* instead of a point, and pushes all clouds towards the centre. The clouds overlap, the holes disappear, and any point gives a sensible image. Walk from "smiling" to "serious" and the face changes smoothly.

Its images tend to be blurry, because it averages several possible answers.

## GAN: the forger and the detective

Two networks compete:

- The **generator** forges paintings
- The **discriminator** tries to catch the fakes

Each makes the other better, until the fakes fool the detective. Results are sharp and **fast**, in one step.

But training is a fight that can go wrong:

- **Mode collapse:** the forger finds one painting that always fools the detective, and makes only that.
- **No balance:** if the detective becomes too good too early, the forger learns nothing.

## Diffusion: sculpting from noise

Drop ink into water and it spreads until the water is evenly grey. That direction is easy. Diffusion models learn to run the film **backwards**.

**Training:** take a real image, add a random amount of noise, and ask the network to predict the noise. That is an ordinary supervised problem with a simple squared error, so training is stable.

**Generating:** start with pure noise. Predict the noise, remove a little, repeat 20 to 50 times.

The mix of image and noise at each stage follows a simple recipe. `keep` is how much of the image is left:

```python
>>> import numpy as np
>>> pixel, noise = 1.0, -0.5
>>> def noisy(keep):
...     return np.sqrt(keep) * pixel + np.sqrt(1 - keep) * noise
>>> [round(float(noisy(keep)), 2) for keep in (1.0, 0.9, 0.5, 0.0)]
[1.0, 0.79, 0.35, -0.5]
```

![A smiling face fades into noise in five pictures: 100%, 90%, 50%, 15% and 0% of the image kept](../figures/noising.svg)

If the network guesses the noise correctly, you can solve for the clean pixel:

```python
>>> keep = 0.5
>>> round(float((noisy(keep) - np.sqrt(1 - keep) * noise) / np.sqrt(keep)), 2)
1.0
```

Real guesses are imperfect, which is why it takes many small steps instead of one jump.

### How does text control it?

The prompt becomes embeddings, and the image network looks at them through attention at each step: "what should this region look like, given *a red boat*?"

**Guidance:** predict once with the prompt and once without, then exaggerate the difference. Higher guidance follows the words more closely, with less variety and sometimes odd colours.

### Why "latent" diffusion?

Cleaning a million pixels many times is slow. So first squeeze the image with an autoencoder, run diffusion on the small code, and decode at the end. That made it possible on home computers.

**Flow matching** is a newer relative. It learns straighter paths from noise to image, so fewer steps are needed.

## Side by side

| | Quality | Variety | Speed | Training |
| --- | --- | --- | --- | --- |
| VAE | Blurry | Good | Fast | Easy |
| GAN | Sharp | Can collapse | Fast | Difficult |
| Diffusion | Excellent | Excellent | Slower, many steps | Stable |

## Is the result good?

**FID** compares the statistics of generated and real images, and lower is better. It needs thousands of images and can miss obvious faults such as six fingers. People still have the final word.

## Use it with care

Don't make images of real people without permission, label generated media, and check the licence of the model. Interviewers may ask about deepfakes, so have an opinion you can explain.

## Say it in an interview

> "Diffusion trains a network to predict the noise added to an image, which is a stable regression problem. To generate, it starts from noise and removes it step by step, guided by text through cross-attention. It gives more variety than GANs and is easier to train, at the price of more steps."

## Check yourself

1. How can an autoencoder find broken products?
2. What is mode collapse?
3. Why do diffusion models take many steps?

<details>
<summary>Answers</summary>

1. Train it on good products only. It rebuilds broken ones badly, so the error is high.
2. The generator makes only a few kinds of output, because they reliably fool the discriminator.
3. Each noise prediction is imperfect, so small corrected steps work better than one big jump.

</details>

**Next:** [Time series](15-time-series.md)
