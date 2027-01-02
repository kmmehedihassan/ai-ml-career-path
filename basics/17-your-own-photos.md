# Teach a model your own photos

> **In one line:** borrow a network that has already learned to see, and teach it only your question.

**Level:** medium. **Time:** 90 minutes. **You need:** [PyTorch](16-pytorch.md), and a [Google Colab](https://colab.research.google.com/) notebook with a free GPU.

![A big trained network with its first layers locked. Only the last small layer is new, and it learns ripe or unripe](../figures/transfer.svg)

## Why borrow?

A network that starts from nothing needs a very large number of photos. But its first layers learn things that help with *every* photo: edges, corners, colours, textures. So take a network that was trained on more than a million photos, keep those layers, and replace only the last one. It is called **transfer learning**, and 100 photos can be enough.

It is like a cook who learns a new dish. Nobody has to teach them how to hold a knife.

## 1. Your photos

Choose two or three things that look different: ripe and unripe mangoes, two kinds of leaves, clean and dirty dishes. Put the photos in folders. The folder's name is the label:

```text
photos/
  train/
    ripe/      35 photos
    unripe/    35 photos
  test/
    ripe/      15 photos
    unripe/    15 photos
```

**The trap:** if you photograph all ripe mangoes on a table and all unripe ones on grass, the model learns *table or grass*. Mix places, light and distances in both groups. And never put two photos of the **same mango** in both train and test. That is [leakage](../lessons/04-honest-evaluation.md).

Zip the folder, upload it to Colab, and run `!unzip photos.zip`. Under **Runtime → Change runtime type**, choose a GPU.

## 2. Load them

```python no-run
import torch
from torch import nn
from torch.utils.data import DataLoader
from torchvision import models, transforms
from torchvision.datasets import ImageFolder

weights = models.ResNet18_Weights.DEFAULT
prepare = weights.transforms()          # the same preparation it was trained with
more = transforms.Compose([transforms.RandomHorizontalFlip(), transforms.RandomRotation(15), prepare])

train = ImageFolder("photos/train", transform=more)
test = ImageFolder("photos/test", transform=prepare)
train_loader = DataLoader(train, batch_size=16, shuffle=True)
test_loader = DataLoader(test, batch_size=16)
print(train.classes)
```

Flipping and turning gives the model slightly different photos each time, as if you had more of them. It is called **augmentation**. Only use changes that could really happen: an upside-down mango is fine, but an upside-down letter is a different letter.

## 3. Lock the old, add the new

```python no-run
device = "cuda" if torch.cuda.is_available() else "cpu"
model = models.resnet18(weights=weights)
for p in model.parameters():
    p.requires_grad = False                                   # lock everything
model.fc = nn.Linear(model.fc.in_features, len(train.classes))  # a new last layer, not locked
model = model.to(device)
print(sum(p.numel() for p in model.parameters() if p.requires_grad), "weights to learn")
```

With two groups that is 1,026 weights, out of about 11 million. That is why 70 photos can be enough.

## 4. Train: the same five lines

```python no-run
loss_fn = nn.CrossEntropyLoss()
optimiser = torch.optim.Adam(model.fc.parameters(), lr=0.001)

def score(loader):
    model.eval()
    right = 0
    with torch.no_grad():
        for xb, yb in loader:
            right += (model(xb.to(device)).argmax(1).cpu() == yb).sum().item()
    return right / len(loader.dataset)

losses = []
for epoch in range(10):
    model.train()
    for xb, yb in train_loader:
        optimiser.zero_grad()
        loss = loss_fn(model(xb.to(device)), yb.to(device))
        loss.backward()
        optimiser.step()
        losses.append(loss.item())
    print(epoch, round(score(test_loader), 2))
```

Choosing the best epoch by looking at the test score is a small cheat, because the test set then helps to choose. For a real project, keep a third folder called `validation`.

## 5. Read the curve

```python no-run
import matplotlib.pyplot as plt

plt.plot(losses)
plt.xlabel("step")
plt.ylabel("loss")
plt.show()
```

Going down and then flat: good. Jumping up and down wildly: a smaller learning rate. Flat from the start: a bug, or labels that don't fit.

## 6. Look at the mistakes

This teaches you more than the score.

```python no-run
model.eval()
for path, label in test.samples:
    image = prepare(test.loader(path)).unsqueeze(0).to(device)
    with torch.no_grad():
        chance = model(image).softmax(1)[0]
    guess = chance.argmax().item()
    if guess != label:
        print(path, "→", test.classes[guess], f"{chance[guess]:.0%} sure")
```

Open five of them. Are they dark? Far away? Is something else in the picture? The pattern tells you which photos to take next, and that usually helps more than a bigger model.

## Want more?

With a few hundred photos, unlock the last block too, with a learning rate 10 times smaller, so that you don't destroy what it knows:

```python no-run
for p in model.layer4.parameters():
    p.requires_grad = True
optimiser = torch.optim.Adam([
    {"params": model.layer4.parameters(), "lr": 0.0001},
    {"params": model.fc.parameters(), "lr": 0.001},
])
```

## Check yourself

1. Why are 100 photos enough here, but not for a new network?
2. All your ripe mangoes are on a table. What goes wrong?
3. Why does the new photo need the same preparation as the training photos?

<details>
<summary>Answers</summary>

1. The borrowed layers can already see edges, colours and textures. Only the small last layer has to learn.
2. The model may learn the table and not the ripeness. It fails on a ripe mango on grass.
3. The network learned from numbers of a certain size and scale. Different numbers are like a different language to it.

</details>

**Next:** [A solid API](18-a-solid-api.md)
