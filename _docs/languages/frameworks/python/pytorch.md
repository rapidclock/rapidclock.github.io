---
title: PyTorch
description: Neural networks and GPU arithmetic in Python. Tensors, automatic gradients and one complete example from raw data to a saved model, with links to the full PyTorch section of the AI track.
permalink: /languages/frameworks/python/pytorch/
level: Intermediate
time: 25 min
prereqs:
  - /languages/frameworks/python/numpy-scipy/
next:
  - /ai/pytorch/
requires:
  python: [torch]
---

## What it's for

PyTorch is NumPy with two additions. It can run the same arithmetic on a GPU, and it can tell you how to change any number to make a result better. The second one is what makes a program **learn**: you write a formula with thousands of unknown numbers, measure how wrong it is, and PyTorch works out which way to move each of them.

Most neural networks are written in it, from a network with a thousand weights to the large language models. You can also use it without any network, to fit a physical model or to move a heavy calculation to a graphics card.

This page is the short version. The [PyTorch section](/ai/pytorch/) of the AI track has fifteen pages with many more examples: data, training, debugging, pretrained models, fine-tuning, CPU, NVIDIA and Apple Silicon.

## The mental model

**A tensor is an array that knows three things.** Its `shape`, its `dtype` and its `device`. Two tensors work together only if all three fit. NumPy's decimals have 64 bits and PyTorch's layers want 32, so write `.float()` where the data comes in. See [Tensors](/ai/pytorch/tensors/).

**`backward()` finds the slopes.** Every calculation with a weight in it is recorded. `loss.backward()` walks back through the record and leaves in `weight.grad` how the loss would change if that weight went up a little. See [Gradients](/ai/pytorch/gradients/).

**A model is a class that holds weights.** Create the layers in `__init__`, use them in `forward`. PyTorch finds the weights by itself. See [Building Models](/ai/pytorch/models/).

**You write the training loop.** Predict, measure, clear the old slopes, `backward()`, `step()`. It is the same five lines in every project. See [Training](/ai/pytorch/training/).

**The device is one line.** Pick it at the top, send the model and each batch there. The rest of the program doesn't know whether it runs on a laptop's CPU or on a graphics card. See [CPU, NVIDIA GPU or Apple Silicon](/ai/pytorch/devices/).

## A complete example

A sensor listens to a machine. When a bearing wears out, it adds a small knock to the hum, every twenty readings. The knock is quieter than the hum itself, so a simple limit on the loudness doesn't find it well. A tiny network does.

```python
"""Listen to a machine: does its bearing knock? Data, network, training, saving and use, in one file."""
import tempfile
from pathlib import Path

import torch
import torch.nn.functional as F
from torch import nn


def record(n: int) -> tuple[torch.Tensor, torch.Tensor]:
    """n recordings of 128 readings. A worn bearing adds a small knock every 20 readings."""
    time = torch.arange(128)
    pitch, start = 0.2 + 0.6 * torch.rand(n, 1), 6.3 * torch.rand(n, 1)
    hum = 1.5 * torch.sin(pitch * time + start) + 0.4 * torch.randn(n, 128)
    worn = torch.rand(n) < 0.5
    first = torch.randint(20, (n, 1))                       # nobody knows when the first knock comes
    knock = 0.8 * ((time - first) % 20 == 0) - 0.8 * ((time - first) % 20 == 1)
    return hum + knock * worn[:, None], worn.long()


class Listener(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.windows = nn.Sequential(nn.Conv1d(1, 16, 5), nn.ReLU(), nn.Conv1d(16, 16, 5), nn.ReLU())
        self.verdict = nn.Linear(16, 2)

    def forward(self, x: torch.Tensor) -> torch.Tensor:     # (batch, 128) -> (batch, 2)
        found = self.windows(x[:, None, :])                 # (batch, 16, 120): what each window saw
        return self.verdict(found.mean(dim=2))              # the average over the whole recording


def share_right(model: nn.Module, x: torch.Tensor, y: torch.Tensor) -> float:
    model.eval()
    with torch.inference_mode():
        return (model(x).argmax(dim=1) == y).float().mean().item()


if __name__ == "__main__":
    device = torch.accelerator.current_accelerator() if torch.accelerator.is_available() else torch.device("cpu")
    torch.manual_seed(0)
    x, y = record(2000)
    new_x, new_y = record(1000)                             # never used for training
    loudest, limits = x.abs().amax(dim=1), torch.linspace(1, 5, 81)
    limit = max(limits, key=lambda level: ((loudest > level) == y).float().mean())
    print(f"best simple rule, louder than {limit:.2f}: {((new_x.abs().amax(dim=1) > limit) == new_y).float().mean():.0%} right")

    model = Listener().to(device)
    optimiser = torch.optim.AdamW(model.parameters(), lr=1e-2)
    for epoch in range(1, 9):
        model.train()
        for rows in torch.randperm(len(x)).split(64):
            loss = F.cross_entropy(model(x[rows].to(device)), y[rows].to(device))
            optimiser.zero_grad()
            loss.backward()
            optimiser.step()
        if epoch in (1, 2, 4, 8):
            print(f"epoch {epoch}: {share_right(model, new_x.to(device), new_y.to(device)):.0%} right")

    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "listener.pt"
        torch.save(model.state_dict(), path)
        again = Listener()                                  # as another program would do it tomorrow
        again.load_state_dict(torch.load(path, map_location="cpu"))
    again.eval()
    with torch.inference_mode():
        chance = again(new_x[:1]).softmax(dim=1)[0, 1]
    print(f"recording 0: worn with {chance:.0%}, and it is {'worn' if new_y[0] else 'fine'}")
    print("weights:", sum(p.numel() for p in again.parameters()))
```

```text
best simple rule, louder than 2.45: 72% right
epoch 1: 50% right
epoch 2: 91% right
epoch 4: 90% right
epoch 8: 93% right
recording 0: worn with 95%, and it is worn
weights: 1426
```

The best limit gets 72% right. The network has 1,426 weights, and after eight rounds through the data it is at 93%, in about two seconds on a CPU.

Three lines are worth a second look. `x[:, None, :]` adds the channel that `Conv1d` expects. `found.mean(dim=2)` is the reason why it doesn't matter **when** the first knock comes: small windows slide along the recording, and the average over all of them has no beginning and no end. And the last part loads the weights into a fresh model, as a second program would. It needs the class and the file, and `eval()` before the first question.

After the first round, the network is at 50%, no better than a coin. That is normal. If it is still there after eight, something is broken, and [Finding the Bug](/ai/pytorch/debugging/) is the page to read.

## Mistakes that bite

- **`zero_grad()` forgotten.** Slopes are added to the old ones. It still learns, only badly, and there is no error.
- **A softmax before `cross_entropy`.** The loss does that itself and wants the raw scores.
- **64-bit numbers from NumPy.** `mat1 and mat2 must have the same dtype, but got Double and Float`: write `.float()`. On an Apple GPU, 64-bit decimals don't exist at all.
- **`eval()` and `inference_mode()` mixed up.** The first changes how some layers behave, the second saves time and memory. When you use a model, you want both.
- **`x.to(device)` without `x =`.** For a tensor, that makes a copy and throws it away.
- **`.item()` in every step on a GPU.** Each one makes the CPU wait until the GPU is done.
- **`torch.load` with a stranger's file.** Keep the default `weights_only=True`. The old format can run code while it is opened.

## When to use it

Use PyTorch when something has to be learnt from examples and the input is a picture, a sound, a text or a long measurement. Use it to run or adapt a model that somebody else trained, and for large array calculations if you have a GPU.

It is the wrong tool for a table with a few thousand rows, where scikit-learn is quicker and often better, and for small calculations, where NumPy starts faster and takes up far less space on disk.

## Alternatives

| Option | Choose it when |
| --- | --- |
| [NumPy and SciPy](/languages/frameworks/python/numpy-scipy/) | You need arrays, but no learning and no GPU |
| scikit-learn | Tables, smaller datasets, classic machine learning in three lines |
| JAX | You like pure functions, or work on Google's TPUs |
| Keras | You want a ready-made training loop. It can run on top of PyTorch |
| Hugging Face `transformers` | You want to use a finished model. It is built on PyTorch |

## Check yourself

<details class="check">
<summary>What does PyTorch have that NumPy doesn't?</summary>
<p>It records the calculation and works out the slopes, and it runs on a GPU. On top of those come layers, optimisers and data loaders. The arithmetic with arrays is much the same.</p>
</details>

<details class="check">
<summary>In the example, why is the network tested on new recordings and not on the 2,000 it learnt from?</summary>
<p>A network can learn examples by heart. Only recordings that it has never seen show whether it has learnt what a knock sounds like.</p>
</details>

<details class="check">
<summary>What would happen if the last program forgot again.load_state_dict(...)?</summary>
<p>It would run without an error and answer with random weights, so about half of the answers would be right. Always check a loaded model with an example whose answer you know.</p>
</details>
