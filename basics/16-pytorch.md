# PyTorch: the training loop

> **In one line:** clear, guess, measure, blame, step. Every neural network in the world is trained with these lines.

**Level:** medium. **Time:** 90 minutes. **You need:** [lesson 6, neural networks](../lessons/06-neural-networks.md) and [scikit-learn](15-scikit-learn.md).

PyTorch is too big for this page's sandbox. Open a free notebook on [Google Colab](https://colab.research.google.com/), where it is already installed, and paste the blocks there one after another. No GPU is needed for this lesson.

![Five boxes in a circle: clear the old slopes, guess, measure the loss, send the blame back, take a step](../figures/training-loop.svg)

## 1. A tensor is an array that can learn

It works like a NumPy array, with two extra powers: it can use a GPU, and it can work out slopes.

```python no-run
import torch

w = torch.tensor(3.0, requires_grad=True)
loss = (w * 2 - 10) ** 2        # how wrong are we?
loss.backward()                 # work out the slope
print(loss.item(), w.grad.item())
```

```text
16.0 -16.0
```

Check it by hand. The guess is 3 × 2 = 6, which is 4 away from 10, and 4² = 16. The slope is 2 × (6 − 10) × 2 = −16. It is negative, so w must go **up**. In lesson 6 you did this with a pencil. Here it is one line, for millions of weights.

## 2. Some data

Two moons: points in two curved groups that no straight line can separate.

```python no-run
import torch
from sklearn.datasets import make_moons
from torch.utils.data import DataLoader, TensorDataset

torch.manual_seed(0)
X, y = make_moons(1000, noise=0.2, random_state=0)
X = torch.tensor(X, dtype=torch.float32)
y = torch.tensor(y, dtype=torch.long)
train = TensorDataset(X[:800], y[:800])
loader = DataLoader(train, batch_size=32, shuffle=True)
```

The `DataLoader` hands out the data in shuffled groups of 32, called **batches**. One walk through all the data is an **epoch**.

## 3. The model

```python no-run
from torch import nn

model = nn.Sequential(
    nn.Linear(2, 32),      # 2 numbers in, 32 out
    nn.ReLU(),             # bend, or it stays a straight line
    nn.Linear(32, 2),      # one score for each group
)
print(sum(p.numel() for p in model.parameters()), "weights")
```

```text
162 weights
```

Count them: 2×32 + 32 for the first layer, and 32×2 + 2 for the second. 96 + 66 = 162.

## 4. The loop

Learn these lines by heart. Interviewers ask for them.

```python no-run
loss_fn = nn.CrossEntropyLoss()
optimiser = torch.optim.Adam(model.parameters(), lr=0.01)

for epoch in range(20):
    model.train()
    total = 0
    for xb, yb in loader:
        optimiser.zero_grad()           # 1. clear the old slopes
        scores = model(xb)              # 2. guess
        loss = loss_fn(scores, yb)      # 3. measure
        loss.backward()                 # 4. blame: a slope for each weight
        optimiser.step()                # 5. take a small step
        total += loss.item()
    if epoch % 5 == 0:
        print(f"epoch {epoch}: loss {total / len(loader):.3f}")
```

Forget line 1, and the slopes of all batches pile up. It is the most famous PyTorch bug, because nothing crashes. The model only learns badly.

`CrossEntropyLoss` wants the **raw scores**. Don't add a softmax yourself.

## 5. The exam

```python no-run
model.eval()
with torch.no_grad():
    guess = model(X[800:]).argmax(dim=1)
    print("right:", (guess == y[800:]).float().mean().item())
```

- `model.eval()` switches off parts that only belong in training, such as dropout.
- `torch.no_grad()` saves memory, because no slopes are needed.
- `argmax` picks the group with the highest score.

You should see about 0.95 or more.

## 6. Use a GPU

Move the model **and** every batch to the same place:

```python no-run
device = "cuda" if torch.cuda.is_available() else "cpu"
model = model.to(device)
# and inside the loop: xb, yb = xb.to(device), yb.to(device)
```

"Expected all tensors to be on the same device" means you forgot one of them.

## 7. Save and load

```python no-run
torch.save(model.state_dict(), "moons.pt")
model.load_state_dict(torch.load("moons.pt", weights_only=True))
```

Only load files you trust. `weights_only=True` stops a file from running hidden code.

## Now with pictures: FashionMNIST

60,000 small photos of clothes, in 10 groups. Only the data and the model change. **The loop stays the same.**

```python no-run
from torchvision import datasets
from torchvision.transforms import ToTensor

train = datasets.FashionMNIST("data", train=True, download=True, transform=ToTensor())
loader = DataLoader(train, batch_size=64, shuffle=True)

model = nn.Sequential(
    nn.Flatten(),               # 28 by 28 pixels become 784 numbers
    nn.Linear(784, 128), nn.ReLU(),
    nn.Linear(128, 10),
)
```

**Do this first: overfit one batch.** Take a single batch, and train on it 200 times. The loss must go almost to zero. If it doesn't, there is a bug, and training on all the data would only waste an hour:

```python no-run
xb, yb = next(iter(loader))
optimiser = torch.optim.Adam(model.parameters(), lr=0.001)
for step in range(200):
    optimiser.zero_grad()
    loss = loss_fn(model(xb), yb)
    loss.backward()
    optimiser.step()
print(loss.item())
```

Then make a new model and train it on everything, for 5 epochs. Expect roughly 85 to 88% on the test photos.

## When it doesn't learn

| You see | Try |
| --- | --- |
| The loss is `nan` | A smaller learning rate, 10 times less |
| The loss doesn't move | Check that labels and inputs belong together. Overfit one batch |
| Training is good, the exam is bad | More data, dropout, or stop earlier |
| A shape error | Print `xb.shape` before each layer |

More on this in [training neural networks well](../theory/07-training-neural-networks.md).

## Check yourself

1. Say the five lines of the loop, and what each one does.
2. What happens if you forget `zero_grad()`?
3. Why overfit one batch first?

<details>
<summary>Answers</summary>

1. `zero_grad` clears old slopes, the model guesses, the loss measures, `backward` finds the slopes, `step` changes the weights.
2. Slopes from earlier batches are added to the new ones, so the steps go in the wrong direction.
3. A correct model can always memorise one batch. If yours can't, there is a bug, and you found it in a minute.

</details>

**Next:** [Teach a model your own photos](17-your-own-photos.md)
