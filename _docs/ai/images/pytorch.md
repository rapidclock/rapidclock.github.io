---
title: "PyTorch for This Track"
description: "From here on the models are too big to differentiate by hand. Meet the library nearly everyone uses: arrays that remember where they came from, gradients in one call, and the ten-line loop that trains everything from this page to a frontier model."
level: Intermediate
time: 18 min
kind: guide
requires:
  python: [torch]
prereqs:
  - /ai/math/numpy/
  - /ai/neural-networks/autograd/
  - /ai/neural-networks/training-in-practice/
next:
  - /ai/images/vision-transformers/
---

## Why it matters

Until now every gradient on this track was written by hand. That was the point: you know what training *is*. It does not scale. An image generator has a dozen kinds of layer, and one wrong sign in a backward pass costs you a day.

PyTorch does two jobs. It works out gradients for you, and it runs the arithmetic on a GPU. Nothing else in it is magic, and after [Build an Autograd Engine](/ai/neural-networks/autograd/) you could write a small version yourself.

This page is the quick version: just enough to read the programs that follow. To learn the library properly, with data loading, debugging, pretrained models, fine-tuning and Apple chips, go through the [PyTorch section](/ai/pytorch/). If you have done that, skip this page.

Most programs in the image and multimodal sections use it. Install it with `pip install torch`. On Linux without a graphics card, take [the line for it](/ai/pytorch/#install-it). It downloads a tenth as much. Everything on the concept pages runs on a laptop without a GPU, in about a minute or less. The last digits of a trained network's numbers may differ from the ones shown, because another processor rounds differently.

## The mental model

A **tensor** is a NumPy array with two extra abilities.

**It can live on a GPU.** `x.to("cuda")` copies it there, and arithmetic on it then happens there. Both sides of an operation must be in the same place.

**It can remember its history.** Set `requires_grad=True` and every operation on the tensor is recorded: this came from a matrix product, that from a square. Call `.backward()` on the final number and PyTorch walks the record in reverse, applying the chain rule at each step. This is called **autograd**, and it is exactly the bookkeeping you did by hand:

```text
gradient by hand:    [-3.2769 -0.4124 -1.4213]
gradient by PyTorch: [-3.2769 -0.4124 -1.4213]
```

The first line is the formula from [Linear Regression](/ai/ml/linear-regression/), `2 / n * X.T @ error`. The second is one call.

What to translate from NumPy:

| NumPy | PyTorch | Watch for |
| --- | --- | --- |
| `np.array(...)` | `torch.tensor(...)` | Python floats come out in 32 bits. A NumPy array keeps its 64, and a layer refuses those: add `.float()` |
| `axis=1` | `dim=1` | the same idea |
| `x.transpose(0, 2, 1)` | `x.permute(0, 2, 1)` | |
| `x.reshape(...)` | `x.view(...)` or `x.reshape(...)` | `view` never copies, and fails if it would have to |
| `x.astype(np.float32)` | `x.float()` | |
| `rng.normal(size=3)` | `torch.randn(3)` | seed with `torch.manual_seed` |

## One fact that surprises everyone

Work out the same loss again, call `backward()` again, and look at the gradient. (The loss has to be worked out again because PyTorch throws the record away after `backward()`. A second call on the same loss stops with an error.)

```python
loss = ((torch.tensor(x) @ tw - torch.tensor(y)) ** 2).mean()
loss.backward()
print("called again:       ", tw.grad.numpy().ravel().round(4), "(added, not replaced)")
```

```text
called again:        [-6.5539 -0.8248 -2.8427] (added, not replaced)
```

It doubled. **PyTorch adds each new gradient to the old one.** That is useful when a batch is too big for memory: run it in pieces, let the gradients add up, then step once. It also means that a training loop has to clear them itself. Delete the line that does, and training still runs, only worse. In this page's program the final accuracy falls from 99% to 93%, with no error to tell you why. (With other seeds it jumps about from pass to pass and ends between 84% and 98%.)

## Data, model, loop

Three pieces make up every training script. This one learns to tell an inner ring of points from an outer one.

**The data** answers two questions: how many examples are there, and what is number `i`? A `DataLoader` turns that into shuffled batches, using several processes if you ask for them.

```python
class Rings(torch.utils.data.Dataset):
    """Points in two rings: class 0 inside, class 1 outside."""
    def __init__(self, n, seed):
        rng = np.random.default_rng(seed)
        self.y = rng.integers(0, 2, n)
        angle, radius = rng.uniform(0, 2 * np.pi, n), 1 + self.y + rng.normal(0, 0.2, n)
        self.x = np.stack([radius * np.cos(angle), radius * np.sin(angle)], axis=1).astype(np.float32)

    def __len__(self):
        return len(self.y)

    def __getitem__(self, i):
        return self.x[i], self.y[i]
```

**The model** is a class. Layers created in `__init__` register their weights automatically, so `model.parameters()` finds them all. `forward` says what to do with the input. You never write the backward pass.

```python
class Net(nn.Module):
    def __init__(self, width=32):
        super().__init__()
        self.hidden = nn.Linear(2, width)
        self.drop = nn.Dropout(0.1)
        self.out = nn.Linear(width, 2)

    def forward(self, x):
        return self.out(self.drop(F.relu(self.hidden(x))))
```

**The loop** is the same for a ring classifier and for an image generator. Learn it by heart:

```python
torch.manual_seed(0)
train = torch.utils.data.DataLoader(Rings(2000, seed=1), batch_size=64, shuffle=True)
test = torch.utils.data.DataLoader(Rings(1000, seed=2), batch_size=250)
model = Net().to(DEVICE)
opt = torch.optim.AdamW(model.parameters(), lr=3e-3)
print(f"\n{sum(p.numel() for p in model.parameters())} weights, accuracy before training {accuracy(model, test):.0%}")
for epoch in range(8):
    for xb, yb in train:
        loss = F.cross_entropy(model(xb.to(DEVICE)), yb.to(DEVICE))
        opt.zero_grad()                        # forget the last batch's gradients
        loss.backward()                        # work out this batch's
        opt.step()                             # move the weights
print(f"accuracy after 8 passes {accuracy(model, test):.0%}")
```

```text
162 weights, accuracy before training 49%
accuracy after 8 passes 99%
```

Forward, forget, backward, step. The rest of this section changes the model and the loss, and hardly touches these lines.

## Measuring and saving

```python
@torch.no_grad()
def accuracy(model, loader):
    model.eval()                                   # dropout off
    right = sum((model(x.to(DEVICE)).argmax(1).cpu() == y).sum().item() for x, y in loader)
    model.train()                                  # and on again
    return right / len(loader.dataset)
```

Two switches, and they do different things. `model.eval()` changes how some layers *behave*: dropout stops dropping, and batch normalisation uses its stored averages. `torch.no_grad()` stops *recording*, which saves memory and time. For measuring you want both. Afterwards, `model.train()` turns the layers back.

```python
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "checkpoint.pt"
    torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "epoch": 8}, path)
    again = Net().to(DEVICE)
    again.load_state_dict(torch.load(path, map_location=DEVICE, weights_only=True)["model"])
print(f"accuracy of a new model with the saved weights {accuracy(again, test):.0%}")
```

A checkpoint is a dictionary. Save the optimiser as well as the model: Adam's running averages are part of the state, and a run resumed without them jumps. `weights_only=True` matters for files from strangers. The older format can run code while it loads, so a model file is a program you are about to execute ([Poisoning and Backdoors](/ai/safety/poisoning-and-backdoors/)).

## Making it fast

In order of effect for the effort:

1. **Use the GPU.** Pick the device once at the top of the script, as below, and send the model and every batch there. On an Apple laptop the device is called `mps`.
2. **Feed it properly.** A GPU that is idle part of the time is probably waiting for data. Raise `num_workers`, or decode the images once in advance. In image work the data loader is often what holds everything up.
3. **Use 16-bit numbers.** Wrap the forward pass in `torch.autocast("cuda", dtype=torch.bfloat16)`. On a recent NVIDIA card this is often about twice as fast, for nearly no loss. It is called **mixed precision**: the weights stay in 32 bits and the heavy arithmetic runs in 16. So the values that are kept for the way back need half the memory.
4. **Compile.** `model = torch.compile(model)` fuses operations. The first step takes seconds to minutes, and the rest are usually quicker.

The last two are switches to try out, not promises. On the GPU of an Apple laptop, bfloat16 made training slower and compiling brought nothing. [Making It Faster](/ai/pytorch/faster/) has the timings.

```python
DEVICE = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"
```

Time it with care. A GPU accepts work and returns at once, so a naive timer measures the queueing. Call `torch.accelerator.synchronize()` before reading the clock.

## The complete program

```python
"""The whole of a PyTorch training script: tensors, gradients, a model, the loop, and a checkpoint."""
import tempfile
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

DEVICE = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"

class Rings(torch.utils.data.Dataset):
    """Points in two rings: class 0 inside, class 1 outside."""
    def __init__(self, n, seed):
        rng = np.random.default_rng(seed)
        self.y = rng.integers(0, 2, n)
        angle, radius = rng.uniform(0, 2 * np.pi, n), 1 + self.y + rng.normal(0, 0.2, n)
        self.x = np.stack([radius * np.cos(angle), radius * np.sin(angle)], axis=1).astype(np.float32)

    def __len__(self):
        return len(self.y)

    def __getitem__(self, i):
        return self.x[i], self.y[i]

class Net(nn.Module):
    def __init__(self, width=32):
        super().__init__()
        self.hidden = nn.Linear(2, width)
        self.drop = nn.Dropout(0.1)
        self.out = nn.Linear(width, 2)

    def forward(self, x):
        return self.out(self.drop(F.relu(self.hidden(x))))

@torch.no_grad()
def accuracy(model, loader):
    model.eval()                                   # dropout off
    right = sum((model(x.to(DEVICE)).argmax(1).cpu() == y).sum().item() for x, y in loader)
    model.train()                                  # and on again
    return right / len(loader.dataset)

def main() -> None:
    rng = np.random.default_rng(0)
    x, w = rng.normal(size=(5, 3)), rng.normal(size=(3, 1))
    y = rng.normal(size=(5, 1))
    by_hand = 2 * x.T @ (x @ w - y) / 5            # the gradient of the mean squared error, from Linear Regression
    tw = torch.tensor(w, requires_grad=True)
    loss = ((torch.tensor(x) @ tw - torch.tensor(y)) ** 2).mean()
    loss.backward()
    print("gradient by hand:   ", by_hand.ravel().round(4))
    print("gradient by PyTorch:", tw.grad.numpy().ravel().round(4))
    loss = ((torch.tensor(x) @ tw - torch.tensor(y)) ** 2).mean()
    loss.backward()
    print("called again:       ", tw.grad.numpy().ravel().round(4), "(added, not replaced)")

    torch.manual_seed(0)
    train = torch.utils.data.DataLoader(Rings(2000, seed=1), batch_size=64, shuffle=True)
    test = torch.utils.data.DataLoader(Rings(1000, seed=2), batch_size=250)
    model = Net().to(DEVICE)
    opt = torch.optim.AdamW(model.parameters(), lr=3e-3)
    print(f"\n{sum(p.numel() for p in model.parameters())} weights, accuracy before training {accuracy(model, test):.0%}")
    for epoch in range(8):
        for xb, yb in train:
            loss = F.cross_entropy(model(xb.to(DEVICE)), yb.to(DEVICE))
            opt.zero_grad()                        # forget the last batch's gradients
            loss.backward()                        # work out this batch's
            opt.step()                             # move the weights
    print(f"accuracy after 8 passes {accuracy(model, test):.0%}")

    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "checkpoint.pt"
        torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "epoch": 8}, path)
        again = Net().to(DEVICE)
        again.load_state_dict(torch.load(path, map_location=DEVICE, weights_only=True)["model"])
    print(f"accuracy of a new model with the saved weights {accuracy(again, test):.0%}")

if __name__ == "__main__":
    main()
```

It prints:

```text
gradient by hand:    [-3.2769 -0.4124 -1.4213]
gradient by PyTorch: [-3.2769 -0.4124 -1.4213]
called again:        [-6.5539 -0.8248 -2.8427] (added, not replaced)

162 weights, accuracy before training 49%
accuracy after 8 passes 99%
accuracy of a new model with the saved weights 99%
```

## Mistakes that bite

- **Forgetting `zero_grad()`.** Training runs and is mysteriously poor.
- **Applying softmax before `F.cross_entropy`.** It expects raw scores and does the softmax itself. Do it twice and the network still learns, only more slowly, and its loss gets stuck far too high. This page's program still reaches 99%, but the loss ends at 0.39 instead of 0.16. With two classes it can never fall below 0.31.
- **Measuring in training mode.** Dropout is still on, so the score is too low and changes every time.
- **Keeping the loss tensor.** `total += loss` keeps the recorded history of every step, and memory climbs. It is worst in a measuring loop without `no_grad`, where no `backward()` empties the record: megabytes with every batch, until the job dies. Write `total += loss.item()`.
- **Mixing up `view` and `permute`.** `view` re-reads the same numbers in a new shape and `permute` moves axes. Use the wrong one and the shapes agree while the picture is scrambled. Plot one example after any reshape.
- **A plain Python list of layers.** `self.layers = [...]` hides them from `parameters()`, so they never train. Use `nn.ModuleList`.

## Check yourself

<details class="check">
<summary>Your GPU has room for 8 images and the recipe says a batch of 64. What do you do?</summary>
<p>Run eight batches of 8, calling <code>(loss / 8).backward()</code> after each, then one <code>opt.step()</code> and one <code>zero_grad()</code>. The gradients add up to the gradient of the batch of 64. This is gradient accumulation. It is not identical if the model uses batch normalisation, which looks at each small batch separately.</p>
</details>

<details class="check">
<summary>You freeze the first half of a network by setting requires_grad to False. What happens to memory, and what happens to the second half?</summary>
<p>Nothing needs to be recorded for the frozen part, so memory and time fall. The second half trains as before. This is how a pretrained image encoder is used inside a larger model.</p>
</details>

<details class="check">
<summary>Accuracy on the test set changes every time you run the evaluation, with the same weights. What did you forget?</summary>
<p><code>model.eval()</code>. Dropout is still switching off random units.</p>
</details>

<details class="check">
<summary>Resuming from a checkpoint, the loss jumps up and takes 500 steps to recover. The weights loaded correctly. What is missing?</summary>
<p>The optimiser's state, and possibly the learning-rate schedule. Adam restarts with empty averages, so its first steps are badly scaled.</p>
</details>
