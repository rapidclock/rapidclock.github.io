---
title: "Networks for Tables and Images"
description: "Turn weekdays into learned coordinates, slide small windows over a picture, clean up a dirty digit, and answer two questions with one network. What changes each time, and what stays the same."
level: Intermediate
time: 30 min
kind: guide
requires:
  python: [torch, sklearn]
prereqs:
  - /ai/pytorch/debugging/
next:
  - /ai/pytorch/sequences/
---

## Why it matters

The training loop stays the same from here on. What changes is the network, and the reason for a certain network is always a fact about the data. In a picture, neighbouring points belong together. Monday and Tuesday have more in common than Monday and Sunday. A network that knows such a fact needs fewer examples and fewer weights than one that has to find it out.

This page builds four networks. The theory behind them is elsewhere, and linked. Here you learn how to write them down in PyTorch.

## The mental model

### Step 1: Three parts

Nearly every network has the same three parts, and you can swap each of them on its own:

```text
input          ->  the way in        ->  the body           ->  the head           ->  scores
words, pixels      to vectors            mixes information      as many outputs
categories                                                      as the question needs
```

A picture network with a new head answers a new question. The same head on a different body still works, if the width fits.

### Step 2: The body follows the data

| Your data | What you know about it | The layers that use it |
| --- | --- | --- |
| rows of a table | nothing about the order of the columns | `nn.Linear` |
| pictures | neighbours belong together, and a cat is a cat anywhere | `nn.Conv2d` |
| text, sound, measurements over time | the order matters | attention, `nn.GRU`: [next page](/ai/pytorch/sequences/) |

### Step 3: Keep an eye on one number

You decide the width in the middle of a network. At the seam between two layers it has to match. Write the shape behind each line as a comment, as the programs below do. It takes ten seconds and saves the search later.

## A table with categories

Bike hires again. Weekday hires are people on their way to work. At the weekend it depends on the weather. The weekday is a category, so it can't go in as 0 to 6: Sunday isn't six times Tuesday.

`nn.Embedding(7, 2)` is a table with 7 rows and 2 columns. Row 5 stands for Saturday. The numbers in it are **weights**, so training moves them.

```python
"""A network for a table: categories become learned vectors, numbers go in as they are."""
import torch
import torch.nn.functional as F
from torch import nn

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
SKIES = ["sun", "cloud", "rain"]


def bike_hires(n: int) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
    """Weekday hires are commuters. Weekend hires depend on the weather."""
    day, sky, degrees = torch.randint(7, (n,)), torch.randint(3, (n,)), 30 * torch.rand(n)
    weekend = day >= 5
    outing = degrees * torch.tensor([14.0, 8.0, 1.0])[sky]
    commute = 250 + 2 * degrees - torch.tensor([0.0, 10.0, 60.0])[sky]
    return day, sky, degrees, torch.where(weekend, outing, commute) + 10 * torch.randn(n)


class TableNet(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.day = nn.Embedding(7, 2)            # a table with 7 rows of 2 learned numbers
        nn.init.normal_(self.day.weight, std=0.01)   # all days start in the same place
        self.sky = nn.Embedding(3, 2)
        self.layers = nn.Sequential(nn.Linear(2 + 2 + 1, 64), nn.ReLU(), nn.Linear(64, 64), nn.ReLU(), nn.Linear(64, 1))

    def forward(self, day: torch.Tensor, sky: torch.Tensor, degrees: torch.Tensor) -> torch.Tensor:
        row = torch.cat([self.day(day), self.sky(sky), (degrees[:, None] - 15) / 10], dim=1)
        return 100 * self.layers(row).squeeze(1)     # hires are in the hundreds, layers like numbers near 1


if __name__ == "__main__":
    torch.manual_seed(0)
    *inputs, hires = bike_hires(3000)
    *new_inputs, new_hires = bike_hires(500)
    net = TableNet()
    optimiser = torch.optim.AdamW(net.parameters(), lr=5e-3)
    for _ in range(30):
        for rows in torch.randperm(len(hires)).split(128):
            loss = F.mse_loss(net(*[column[rows] for column in inputs]), hires[rows])
            optimiser.zero_grad()
            loss.backward()
            optimiser.step()

    with torch.inference_mode():
        off = (net(*new_inputs) - new_hires).abs().mean()
        print(f"always guessing the mean is off by {(new_hires - hires.mean()).abs().mean():.0f} hires, the network by {off:.0f}")
        for name, (a, b) in zip(DAYS, net.day.weight.tolist()):
            print(f"{name}  ({a:5.2f}, {b:5.2f})")
```

```text
always guessing the mean is off by 67 hires, the network by 8
Mon  ( 0.28,  0.23)
Tue  ( 0.29,  0.20)
Wed  ( 0.27,  0.23)
Thu  ( 0.28,  0.23)
Fri  ( 0.28,  0.23)
Sat  (-0.32, -0.19)
Sun  (-0.30, -0.20)
```

Nobody told the network what a weekend is. It moved five days to one place and two to another, because that made the predictions better. The same layer with 50,000 rows holds the words of a language model, and [Embeddings](/ai/neural-networks/embeddings/) shows where that leads.

An honest word about tables: for a few thousand rows, tree models such as gradient boosting are usually as good, faster, and need less care. Take a network if you have many rows, columns with thousands of categories, or text and pictures next to the numbers.

## Pictures

A dense layer has a weight of its own for each pixel. If the digit moves by one pixel, it meets completely different weights. A convolution slides one small window over the whole picture and uses the **same** weights everywhere.

```python
"""A dense network and a convolutional one read digits. Then the digits move by one pixel."""
import torch
import torch.nn.functional as F
from sklearn.datasets import load_digits
from torch import nn


def dense() -> nn.Module:
    return nn.Sequential(nn.Flatten(), nn.Linear(64, 128), nn.ReLU(), nn.Linear(128, 10))


def convolutional() -> nn.Module:
    return nn.Sequential(                                           # (batch, 1, 8, 8)
        nn.Conv2d(1, 16, kernel_size=3, padding=1), nn.ReLU(),      # (batch, 16, 8, 8)
        nn.MaxPool2d(2),                                            # (batch, 16, 4, 4)
        nn.Conv2d(16, 32, kernel_size=3, padding=1), nn.ReLU(),     # (batch, 32, 4, 4)
        nn.AdaptiveMaxPool2d(1), nn.Flatten(),                      # (batch, 32)
        nn.Linear(32, 10))


def fit(model: nn.Module, x: torch.Tensor, y: torch.Tensor) -> None:
    optimiser = torch.optim.AdamW(model.parameters(), lr=5e-3)
    for _ in range(20):
        for rows in torch.randperm(len(x)).split(64):
            loss = F.cross_entropy(model(x[rows]), y[rows])
            optimiser.zero_grad()
            loss.backward()
            optimiser.step()


if __name__ == "__main__":
    digits = load_digits()
    x, y = torch.tensor(digits.images, dtype=torch.float32)[:, None] / 16, torch.tensor(digits.target)
    print("a batch of pictures:", tuple(x.shape))
    torch.manual_seed(0)
    for name, model in [("dense", dense()), ("convolutional", convolutional())]:
        fit(model, x[:1200], y[:1200])
        with torch.inference_mode():
            right = [(model(seen).argmax(dim=1) == y[1200:]).float().mean().item()
                     for seen in (x[1200:], x[1200:].roll(1, dims=3))]
        weights = sum(p.numel() for p in model.parameters())
        print(f"{name:14} {weights:6,} weights   in place {right[0]:4.0%}   one pixel to the right {right[1]:4.0%}")
```

```text
a batch of pictures: (1797, 1, 8, 8)
dense           9,610 weights   in place  92%   one pixel to the right  53%
convolutional   5,130 weights   in place  94%   one pixel to the right  82%
```

One pixel to the right, and the dense network drops to 53%. The convolutional one drops too, but far less, with half as many weights. Nobody showed it digits that had moved.

How to read such a network:

- **`Conv2d(16, 32, 3, padding=1)`**: 16 channels go in and 32 come out, the window is 3 by 3, and the edge of 1 keeps height and width as they are. Without padding, the picture shrinks by 2.
- **`MaxPool2d(2)`** halves height and width. Now each window sees twice as much of the picture.
- **`AdaptiveMaxPool2d(1)`** turns each channel into one number, whatever the size of the picture. That makes the network work for other sizes too, and there is no size to calculate for the last layer.

For deeper networks add `nn.BatchNorm2d(channels)` after each convolution, and a way around each block (`x = x + block(x)`). [Convolutional Networks](/ai/neural-networks/convolutional-networks/) and [Choosing Layers](/ai/neural-networks/choosing-layers/) explain why. In practice, few people design an image network today. You take a [pretrained one](/ai/pytorch/pretrained/) and give it a new head.

## The answer is a picture

Not every network ends in a class. This one gets a dirty digit and should draw a clean one. In the middle there are only 12 numbers, so it can't simply copy the input. It has to learn what digits look like.

```python
"""An autoencoder squeezes a digit through 12 numbers and draws it again, without the dirt."""
import torch
import torch.nn.functional as F
from sklearn.datasets import load_digits
from torch import nn


def draw(*pictures: torch.Tensor) -> str:
    return "\n".join("   ".join("".join(2 * " .:oO@"[int(v.clamp(0, 1) * 5)] for v in row) for row in rows)
                     for rows in zip(*[p.reshape(8, 8) for p in pictures]))


if __name__ == "__main__":
    torch.manual_seed(0)
    x = torch.tensor(load_digits().data, dtype=torch.float32) / 16
    train, new = x[:1500], x[1500:]

    encoder = nn.Sequential(nn.Linear(64, 128), nn.ReLU(), nn.Linear(128, 12))
    decoder = nn.Sequential(nn.Linear(12, 128), nn.ReLU(), nn.Linear(128, 64), nn.Sigmoid())
    model = nn.Sequential(encoder, decoder)
    optimiser = torch.optim.AdamW(model.parameters(), lr=3e-3)
    for _ in range(60):
        for clean in train[torch.randperm(len(train))].split(64):
            dirty = clean + 0.35 * torch.randn_like(clean)
            loss = F.mse_loss(model(dirty), clean)      # the target is the clean picture
            optimiser.zero_grad()
            loss.backward()
            optimiser.step()

    with torch.inference_mode():
        dirty = new + 0.35 * torch.randn_like(new)
        cleaned = model(dirty)
        print(f"distance to the clean digit: dirty {F.mse_loss(dirty, new):.3f}, after the network {F.mse_loss(cleaned, new):.3f}")
        print("the digit as", tuple(encoder(dirty[10:11]).shape), "numbers\n")
        print("dirty              cleaned            original")
        print(draw(dirty[10], cleaned[10], new[10]))
```

```text
distance to the clean digit: dirty 0.122, after the network 0.025
the digit as (1, 12) numbers

dirty              cleaned            original
      ..OO::             ooOO               oooo
..oo  @@::             ..OO::             ..OO::
    @@oo               oooo               OO..
    ::OO               oooo..             @@::
    ::@@@@@@..         OOOOOOOO         ..@@OO@@OO
    oo..  ..@@         OO..  ::oo         @@    oooo
..  @@::..OOoo         oooo  oooo         OO::  ::oo
    ..  ::OO             ooOOOO..           oo@@@@..
```

Look at what is new: only the **target**. The loss compares the output with the clean picture, and no human wrote a single label. The dirt was added on the way in. Many large models are trained like that: break something, and let the network repair it. [Autoencoders](/ai/images/image-autoencoders/) go on from here.

## One network, two answers

A photo of a product: what is it, and what is it worth? Two networks would both have to learn to see. So share the body and give it two heads. `forward` may return a dictionary:

```python
"""One body, two heads: which digit is it, and how much ink was used?"""
import torch
import torch.nn.functional as F
from sklearn.datasets import load_digits
from torch import nn


class TwoHeads(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.body = nn.Sequential(nn.Linear(64, 128), nn.ReLU())
        self.digit = nn.Linear(128, 10)
        self.ink = nn.Linear(128, 1)

    def forward(self, x: torch.Tensor) -> dict[str, torch.Tensor]:
        shared = self.body(x)
        return {"digit": self.digit(shared), "ink": self.ink(shared).squeeze(1)}


if __name__ == "__main__":
    torch.manual_seed(0)
    digits = load_digits()
    x, y = torch.tensor(digits.data, dtype=torch.float32) / 16, torch.tensor(digits.target)
    ink = x.mean(dim=1)
    net = TwoHeads()
    optimiser = torch.optim.AdamW(net.parameters(), lr=3e-3)
    for _ in range(20):
        for rows in torch.randperm(1200).split(64):
            out = net(x[rows])
            loss = F.cross_entropy(out["digit"], y[rows]) + 10 * F.mse_loss(out["ink"], ink[rows])
            optimiser.zero_grad()
            loss.backward()                      # both losses send slopes into the shared body
            optimiser.step()
    with torch.inference_mode():
        out = net(x[1200:])
    print(f"digit right: {(out['digit'].argmax(dim=1) == y[1200:]).float().mean():.0%}")
    print(f"ink off by:  {(out['ink'] - ink[1200:]).abs().mean():.3f} (typical amount {ink.mean():.2f})")
```

```text
digit right: 92%
ink off by:  0.006 (typical amount 0.31)
```

The two losses are **added**, and one `backward()` does the rest. The 10 in front of the second one makes up for its small numbers. Without it, the body works almost only for the first question, and the ink is off by 0.011 instead of 0.006. Print both losses separately while you train, or you won't notice when one of them stands still.

## Mistakes that bite

- **Height, width, colour in the wrong order.** Photos from most libraries come as `(height, width, 3)`, and PyTorch wants `(3, height, width)`. `permute` moves the axes. `reshape` gives you coloured noise, and no error.
- **A single picture without a batch.** `Conv2d` accepts it. But `BatchNorm2d` stops with an error, and `flatten(1)` takes the 16 channels for 16 pictures. Add the batch with `unsqueeze(0)`.
- **A category that wasn't there in training.** `Embedding(7, 2)` with an 8th value stops with `index out of range in self`. Keep one row for "unknown", and hide a few known values during training so that this row learns something.
- **Large numbers as the target.** The hires are in the hundreds. The network above multiplies its output by 100, so that the layers can stay near 1. Without this it takes many more steps.
- **A softmax or a sigmoid out of habit.** Class scores stay raw. The sigmoid at the end of the decoder is right, because pixels lie between 0 and 1 and the loss there is `mse_loss`.

## Your turn

A network for colour pictures of 64 by 64 points: `Conv2d(3, 16, 5, stride=2)`, ReLU, `MaxPool2d(2)`, `Conv2d(16, 32, 3)`, ReLU, `Flatten()`, and `Linear(?, 10)`. Work out the question mark on paper. Then let PyTorch tell you.

<details class="check" markdown="1">
<summary>On paper, and with PyTorch</summary>

Without padding, the formula is (size − window) / stride, rounded down, plus 1. The first convolution: (64 − 5) / 2 = 29.5, so 29 + 1 = 30. Pooling halves that to 15. The second convolution: 15 − 3 + 1 = 13. So 32 channels of 13 by 13 arrive at the end, and that is 5,408 numbers.

`nn.LazyLinear(10)` leaves the number open until the first batch comes along:

```python
import torch
from torch import nn

net = nn.Sequential(nn.Conv2d(3, 16, 5, stride=2), nn.ReLU(), nn.MaxPool2d(2),
                    nn.Conv2d(16, 32, 3), nn.ReLU(), nn.Flatten(), nn.LazyLinear(10))
print(net(torch.zeros(1, 3, 64, 64)).shape, net[-1])
```

```text
torch.Size([1, 10]) Linear(in_features=5408, out_features=10, bias=True)
```

Run one batch through it as soon as you have built it. Until then, the layer has no weights, and if you count them or want to set them yourself, the program stops with an error.

</details>

## Check yourself

<details class="check">
<summary>Why not feed the weekday as a number from 0 to 6?</summary>
<p>A linear layer would then have to treat Sunday as six times Tuesday, and put Wednesday halfway between Monday and Friday. The numbers are only names. An embedding gives each day its own place, and training decides which days are close.</p>
</details>

<details class="check">
<summary>A convolution has 16 channels in, 32 out, and a window of 3 by 3. How many weights does it have, and how many for a picture that is twice as large?</summary>
<p>16 × 32 × 9 = 4,608, plus 32 for the bias: 4,640. For a larger picture exactly the same, because the window is reused everywhere. Only the calculation takes longer.</p>
</details>

<details class="check">
<summary>You have a network with two heads. The first answer gets better and the second doesn't move. What do you look at first?</summary>
<p>The size of the two losses. If one is 2.3 and the other 0.004, the shared body only listens to the first. Give the second one a factor so that both have a similar size, and print them separately.</p>
</details>

<details class="check">
<summary>What would the denoising network do with a picture of a letter, if it had only ever seen digits?</summary>
<p>It would draw something that looks like a digit. The 12 numbers in the middle only describe what it has seen. That can be useful: if the output is far from the input, the input was unusual. It is a simple way to find faulty parts or strange data.</p>
</details>
