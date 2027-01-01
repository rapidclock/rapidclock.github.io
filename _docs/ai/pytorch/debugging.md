---
title: "Finding the Bug"
description: "A broken network doesn't crash. It learns a little less. Read the error messages that do come, examine eight sick training runs, and take home a check-up that finds half of them in a second."
level: Intermediate
time: 30 min
kind: guide
requires:
  python: [torch, sklearn]
prereqs:
  - /ai/pytorch/training/
next:
  - /ai/pytorch/tables-and-images/
---

## Why it matters

If you forget a comma, Python tells you the line. If you forget `optimiser.zero_grad()`, nothing happens. The script runs to the end, the loss goes down, and the model is worse than it could be. You will think that the task is hard, or that you need more data.

So debugging in PyTorch starts one step earlier than usual. First you have to notice that there **is** a bug.

## The mental model

### Step 1: Loud faults and quiet faults

A loud fault stops the program: shapes that don't fit, two devices, a label that is out of range. You fix those in a minute. A quiet fault leaves the shapes intact and does the wrong thing. For quiet faults there is only one method: know what a **healthy** run looks like, and compare.

### Step 2: What healthy looks like

- The first loss is about what a blind guess costs. For K classes, that is `log(K)`.
- A single batch can be learnt by heart, down to nearly zero.
- The same input gives the same answer twice in `eval` mode.
- Every weight gets a slope, and every weight moves.
- The training loss and the validation loss stay close to each other.

Each of these takes one line to check. The first four are in the tool below. For the last one, you need a training run.

### Step 3: Make it small, then change one thing

Take 32 examples, one layer, no dropout, no schedule, a fixed seed. Get that to work. Then put things back one at a time. It feels slow, and it is still faster than staring at the full script.

## The loud ones

Nine messages, each caused on purpose. Say what you think is wrong before you look at the table below them.

```python
"""The messages you will meet in the first month, caused on purpose."""
import torch
import torch.nn.functional as F
from torch import nn

if __name__ == "__main__":
    layer, w = nn.Linear(64, 10), torch.ones(3, requires_grad=True)

    def twice() -> None:
        loss = (w ** 2).sum()
        loss.backward()
        loss.backward()

    def changed() -> None:
        y = w.exp()
        y += 1
        y.sum().backward()

    broken = {
        "image not flattened": lambda: layer(torch.ones(32, 8, 8)),
        "numbers from NumPy": lambda: layer(torch.ones(32, 64, dtype=torch.float64)),
        "labels as floats": lambda: F.cross_entropy(torch.ones(4, 10), torch.ones(4)),
        "class 10 of ten": lambda: F.cross_entropy(torch.ones(1, 10), torch.tensor([10])),
        "word 50 of fifty": lambda: nn.Embedding(50, 8)(torch.tensor([50])),
        "backward twice": twice,
        "changed in place": changed,
        "nothing to learn": lambda: torch.ones(3).sum().backward(),
        "to NumPy, recorded": lambda: w.numpy(),
    }
    for name, work in broken.items():
        try:
            work()
        except (RuntimeError, IndexError, ValueError) as err:
            message = str(err).splitlines()[0].split(". ")[0]
            print(f"{name}\n    {type(err).__name__}: {message}")
```

```text
image not flattened
    RuntimeError: addmm: mat1 and mat2 shapes cannot be multiplied (256x8 and 64x10)
numbers from NumPy
    RuntimeError: mat1 and mat2 must have the same dtype, but got Double and Float
labels as floats
    RuntimeError: expected target dtype to be Long or Byte, but got Float
class 10 of ten
    IndexError: Target 10 is out of bounds.
word 50 of fifty
    IndexError: index out of range in self
backward twice
    RuntimeError: Trying to backward through the graph a second time (or directly access saved tensors after they have already been freed)
changed in place
    RuntimeError: one of the variables needed for gradient computation has been modified by an inplace operation: [torch.FloatTensor [3]], which is output 0 of Exp, is at version 1; expected version 0 instead
nothing to learn
    RuntimeError: element 0 of tensors does not require grad and does not have a grad_fn
to NumPy, recorded
    RuntimeError: Can't call numpy() on Tensor that requires grad
```

| Message | What it wants to say | Fix |
| --- | --- | --- |
| `mat1 and mat2 shapes cannot be multiplied (256x8 and 64x10)` | the layer wants 64 numbers per row and got 8. The first pair is your data, the second is the layer | `x.flatten(1)` |
| `must have the same dtype, but got Double and Float` | 64-bit numbers from NumPy | `.float()` |
| `expected target dtype to be Long or Byte` | labels for `cross_entropy` are whole numbers | `.long()` |
| `Target 10 is out of bounds` | labels run from 1 to 10, or there are more classes than outputs | count from 0 |
| `index out of range in self` | a word number that is larger than the embedding table | look at `ids.max()` |
| `backward through the graph a second time` | something from the last step is still in this one | `.detach()` it |
| `modified by an inplace operation` | `y += 1` overwrote a value that the way back needs | `y = y + 1` |
| `does not require grad` | nothing in the calculation is being learnt, or the loss was made under `no_grad` | look where it got cut off |
| `Can't call numpy()` | NumPy can't keep the record | `.detach().numpy()` |

On a GPU, a label out of range gives a message about a **device-side assert**, far away from the real line. Run the same batch on the CPU and you get the message from the table.

## The quiet ones

Here are nine training runs on the handwritten digits. One is healthy. Each of the others has one thing wrong, and not one of them stops with an error. This is all you get to see. The two losses are that of the very first batch and that of the last one:

```text
healthy  loss     2.35 ->     0.11   train  99%   test  92%
A        loss     2.35 ->     1.08   train  90%   test  85%
B        loss     2.30 ->     2.22   train  21%   test   9%
C        loss     2.31 ->     1.52   train  98%   test  92%
D        loss     2.30 ->     2.26   train   9%   test   8%
E        loss     2.35 ->     2.41   train  10%   test  10%
F        loss     2.31 ->     1.44   train  88%   test  82%
G        loss   423.85 ->     0.74   train  96%   test  87%
H        loss     2.35 ->     0.11   train  96%   test  89%
```

Make a guess for each before you open the answers. Look at the first loss, at the last loss, and at the gap between training and test.

<details class="check" markdown="1">
<summary>A: loss 1.08 at the end, 90% in training and 85% in the test</summary>

`optimiser.zero_grad()` is missing. The slopes of all batches so far are added up, so each step points to where the network **should have gone long ago**. It learns, but like a shopping trolley with a stuck wheel.

</details>

<details class="check" markdown="1">
<summary>B: loss stays near 2.3, training 21%, test 9%</summary>

The labels don't belong to the pictures. Somebody shuffled one and not the other. The test is at a pure guess. The 21% in training is the part it has started to learn by heart. Whenever training creeps up and the test stays at guessing, look at ten examples **with your own eyes**, straight before they go into the model.

</details>

<details class="check" markdown="1">
<summary>C: 98% and 92%, but the loss stops at 1.52</summary>

A softmax too many: one at the end of the network, and `cross_entropy` does another. After the first, all scores lie between 0 and 1. The best that the second can make of (1, 0, 0, ...) is 23%, and that costs 1.46. The loss **can't** go lower.

The accuracy looks fine here because the task is easy. On a harder one, learning gets very slow. And if you use the percentages, they are nonsense.

</details>

<details class="check" markdown="1">
<summary>D: 9% and 8%, the loss hardly moves</summary>

The layers were replaced **after** the optimiser was made. It carefully updates the old ones, which nobody uses any more. This often happens with pretrained models: `model.fc = nn.Linear(512, 10)` comes too late. First build the model completely, then make the optimiser.

</details>

<details class="check" markdown="1">
<summary>E: 10% and 10%, the loss is above 2.3</summary>

The learning rate is 0.5, and it should be about 0.003. The very first steps threw the weights so far away that every input gets the same answer. A loss **above** the blind guess means that the network is sure of itself, and wrong.

</details>

<details class="check" markdown="1">
<summary>F: 88% and 82%, the loss is still at 1.44</summary>

Two of its three layers sit in a plain Python list. `parameters()` doesn't see them, so they keep their random starting weights. Only the last layer learns. It is surprising how far one layer gets on top of random ones, and that is what makes this hard to notice. Use `nn.ModuleList`.

</details>

<details class="check" markdown="1">
<summary>G: the first loss is 424</summary>

The inputs weren't scaled. They go up to 1600 instead of 1. The network recovers here and still ends up behind. If the first loss is far above `log(K)`, look at `x.mean()` and `x.std()` before anything else.

</details>

<details class="check" markdown="1">
<summary>H: the same loss as the healthy one, but 96% and 89%</summary>

It is the healthy network. Nobody called `model.eval()` before measuring, so dropout switched off half of it during the test. Nothing is wrong with the training. Ask it twice and you get two different answers, and that is the test for this fault.

</details>

The program behind the table is short. Each fault is one `if`:

<details class="check" markdown="1">
<summary>The nine runs as a program</summary>

```python
"""Nine training runs. One is healthy. Each of the others has one line wrong."""
import sys

import torch
import torch.nn.functional as F
from sklearn.datasets import load_digits
from torch import nn


def load() -> tuple[torch.Tensor, torch.Tensor]:
    digits = load_digits()
    return torch.tensor(digits.data, dtype=torch.float32) / 16, torch.tensor(digits.target)


def network() -> nn.Sequential:
    return nn.Sequential(nn.Linear(64, 128), nn.ReLU(), nn.Dropout(0.5), nn.Linear(128, 10))


class ListNet(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.hidden = [nn.Linear(64, 128), nn.Linear(128, 128)]
        self.out = nn.Linear(128, 10)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        for layer in self.hidden:
            x = F.relu(layer(x))
        return self.out(x)


def run(patient: str) -> str:
    torch.manual_seed(0)
    x, y = load()
    if patient == "B":
        y = y[torch.randperm(len(y))]
    if patient == "G":
        x = x * 16 * 100
    train_x, train_y, test_x, test_y = x[:1200], y[:1200], x[1200:], y[1200:]

    model = ListNet() if patient == "F" else network()
    optimiser = torch.optim.AdamW(model.parameters(), lr=0.5 if patient == "E" else 3e-3)
    if patient == "D":
        model[3] = nn.Linear(128, 10)
        model[0] = nn.Linear(64, 128)
    losses = []
    for epoch in range(15):
        model.train()
        for rows in torch.randperm(len(train_x)).split(64):
            scores = model(train_x[rows])
            if patient == "C":
                scores = scores.softmax(dim=1)
            loss = F.cross_entropy(scores, train_y[rows])
            if patient != "A":
                optimiser.zero_grad()
            loss.backward()
            optimiser.step()
            losses.append(loss.item())
    if patient != "H":
        model.eval()
    with torch.inference_mode():
        right = [(model(a).argmax(dim=1) == b).float().mean().item() for a, b in ((train_x, train_y), (test_x, test_y))]
    return f"loss {losses[0]:8.2f} -> {losses[-1]:8.2f}   train {right[0]:4.0%}   test {right[1]:4.0%}"


if __name__ == "__main__":
    for patient in sys.argv[1:] or ["healthy", *"ABCDEFGH"]:
        print(f"{patient:8} {run(patient)}")
```

</details>

## A check-up to take home

Four of those eight can be found before the real training: C, D, F and G. They are in the model, in the optimiser or in the data. This function asks seven questions about any classifier. Copy it into your project, and call it once before the first long run. Faults in your own loop, such as A, E and H, it can't see.

```python
"""Seven questions to ask any classifier before you train it for real. Takes about a second for a small network."""
import copy
import math

import torch
import torch.nn.functional as F
from sklearn.datasets import load_digits
from torch import nn


def checkup(model: nn.Module, optimiser: torch.optim.Optimizer, x: torch.Tensor, y: torch.Tensor) -> list[str]:
    """x and y are ONE batch of about 32 examples. Returns what looks wrong. The model stays as it was."""
    notes = []
    for name, part in model.named_modules():
        for key, value in vars(part).items():
            if not key.startswith("_") and isinstance(value, list) and any(isinstance(v, nn.Module) for v in value):
                notes.append(f"layers in a plain list: {name + '.' if name else ''}{key}. Use nn.ModuleList")

    held = {id(p) for group in optimiser.param_groups for p in group["params"]}
    if lost := [name for name, p in model.named_parameters() if p.requires_grad and id(p) not in held]:
        notes.append(f"the optimiser does not hold: {', '.join(lost)}")

    if x.is_floating_point() and x.abs().max() > 20:
        notes.append(f"inputs up to {x.abs().max():.0f}. Scale them to about 1")

    model = copy.deepcopy(model).eval()
    if not torch.equal(model(x), model(x)):
        notes.append("two different answers for the same input in eval mode")

    scores = model(x)
    first, guess = F.cross_entropy(scores, y).item(), math.log(scores.shape[1])
    if abs(first - guess) > 0.5 * guess:
        notes.append(f"the first loss is {first:.1f}, a blind guess would cost {guess:.1f}")

    trial = torch.optim.AdamW(model.parameters(), lr=3e-3)
    for _ in range(200):
        loss = F.cross_entropy(model(x), y)
        trial.zero_grad()
        loss.backward()
        trial.step()
    if idle := [name for name, p in model.named_parameters() if p.requires_grad and (p.grad is None or not p.grad.any())]:
        notes.append(f"no slope arrives at: {', '.join(idle)}")
    if loss.item() > 0.1 * guess:
        notes.append(f"cannot learn {len(x)} examples by heart: the loss stays at {loss.item():.2f}")
    return notes


class ListNet(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.hidden = [nn.Linear(64, 128), nn.Linear(128, 128)]
        self.out = nn.Linear(128, 10)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        for layer in self.hidden:
            x = F.relu(layer(x))
        return self.out(x)


if __name__ == "__main__":
    digits = load_digits()
    x, y = torch.tensor(digits.data[:32], dtype=torch.float32) / 16, torch.tensor(digits.target[:32])

    def network(*end: nn.Module) -> nn.Sequential:
        torch.manual_seed(0)
        return nn.Sequential(nn.Linear(64, 128), nn.ReLU(), nn.Dropout(0.5), nn.Linear(128, 10), *end)

    replaced = network()
    old_optimiser = torch.optim.AdamW(replaced.parameters())
    replaced[3] = nn.Linear(128, 10)
    patients = {"healthy": (network(), None, x), "a ReLU at the end": (network(nn.ReLU()), None, x), "a plain list": (ListNet(), None, x),
                "layer replaced later": (replaced, old_optimiser, x), "raw pixels, x 100": (network(), None, x * 1600)}
    for name, (model, optimiser, batch) in patients.items():
        print(name)
        for note in checkup(model, optimiser or torch.optim.AdamW(model.parameters()), batch, y) or ["nothing found"]:
            print("   -", note)
```

```text
healthy
   - nothing found
a ReLU at the end
   - cannot learn 32 examples by heart: the loss stays at 0.94
a plain list
   - layers in a plain list: hidden. Use nn.ModuleList
   - cannot learn 32 examples by heart: the loss stays at 1.05
layer replaced later
   - the optimiser does not hold: 3.weight, 3.bias
raw pixels, x 100
   - inputs up to 1600. Scale them to about 1
   - the first loss is 255.8, a blind guess would cost 2.3
```

It works on a copy, so your model stays as it was. It doesn't know about shuffled labels. No tool does: only looking at examples helps there.

## Where does the nan come from?

`nan` means "not a number". It spreads: one in a weight, and after the next step all of them are `nan`. Three causes make up nearly all cases: steps that are too large, `log(0)`, and a square root of exactly 0. The last one is sneaky, because the loss itself looks fine:

```python
"""The loss is a normal number, and one step later every weight is nan. Who did it?"""
import warnings

import torch
from torch import nn


def distance(model: nn.Module, pair: torch.Tensor, tiny: float = 0.0) -> torch.Tensor:
    a, b = model(pair)
    return (((a - b) ** 2).sum() + tiny).sqrt()         # how far apart are two photos of the same person?


if __name__ == "__main__":
    warnings.simplefilter("ignore")                     # the detector warns that it is slow
    torch.manual_seed(0)
    model = nn.Linear(4, 3)
    twins = torch.ones(2, 4)                            # by accident, the same photo twice

    loss = distance(model, twins)
    loss.backward()
    print("loss:", loss.item(), "  slopes:", model.weight.grad[0].tolist())

    with torch.autograd.detect_anomaly():
        try:
            distance(model, twins).backward()
        except RuntimeError as err:
            print("detector:", err)

    model.zero_grad()
    distance(model, twins, tiny=1e-12).backward()
    print("with a tiny number under the root:", model.weight.grad[0].tolist())
```

```text
loss: 0.0   slopes: [nan, nan, nan, nan]
detector: Function 'PowBackward0' returned nan values in its 0th output.
with a tiny number under the root: [0.0, 0.0, 0.0, 0.0]
```

The detector names the operation where the first `nan` turned up, here the square. The slope of a root at 0 is infinite, and infinity times 0 is `nan`. A tiny number under the root solves it. Switch the detector on only while you search. It makes everything a lot slower.

For large steps, try a tenth of the learning rate. If the `nan` goes away, that was it. Then `clip_grad_norm_` keeps it away.

## Looking inside

Python's own tools work, because a model is ordinary Python. Put `breakpoint()` in the middle of `forward`, and look at `x.shape`, `x.mean()` and `x.std()` right there. No other trick will help you as often.

If the model isn't yours, a **hook** lets you look in from the outside. [Building Models](/ai/pytorch/models/) has one that prints the shape after each layer. Print `y.std()` instead of the shape, and you'll see at which layer the numbers explode or die out.

## Mistakes that bite

- **Changing five things at once.** It works now, and you don't know why. Or it doesn't, and you know even less.
- **Comparing runs with different seeds.** Fix it with `torch.manual_seed(0)` while you search. Once you have found the fault, check with several seeds.
- **Trusting a loss that goes down.** Seven of the eight sick runs above had one, even if two of them barely moved.
- **`try: ... except: pass` around the data loading.** Broken files are skipped in silence, and one day that is half of them. Count them, and print the number.
- **Blaming PyTorch.** It happens, but about once in a thousand bugs. Look at your labels first.

## Your turn

{% include drill.html id="pytorch-fault" %}

And one without any code. A colleague's network with 5 classes starts with a loss of 1.61, goes down to 0.02 in training, and has 20% accuracy in the test. The check-up finds nothing. What do you look at, and in which order?

<details class="check">
<summary>An answer</summary>
<p>1.61 is <code>log(5)</code>, so the start is right, and 0.02 shows that it can learn. 20% in the test is a pure guess. So training and test don't agree about something. First, the labels of the test set: a different order of the class names is very common, when each folder was numbered on its own. Second, the preparation: are the test pictures scaled and turned in the same way? Third, <code>eval()</code> with batch normalisation. And if the training labels had been random, a large enough network would show the same picture: it learns them by heart. So the last step is to look at ten training examples with their labels.</p>
</details>

## Check yourself

<details class="check">
<summary>The message says "mat1 and mat2 shapes cannot be multiplied (32x512 and 256x10)". Which layer is wrong, and what are two ways to fix it?</summary>
<p>The layer is an <code>nn.Linear(256, 10)</code>, and it gets rows of 512 numbers. Either it should be <code>nn.Linear(512, 10)</code>, or the layer before it should hand over 256.</p>
</details>

<details class="check">
<summary>Why is a test with one batch so useful, although the result is worthless as a model?</summary>
<p>It separates two questions. If the network can't even learn 32 examples by heart, the fault is in the code, not in the amount of data or the difficulty of the task. It takes seconds, so you can repeat it after each change.</p>
</details>

<details class="check">
<summary>Which faults of the eight would you notice from the training loss alone?</summary>
<p>B, D and E, because it hardly moves, and G, because of its start. A, C and F look like a hard task. H is invisible: its training loss is that of the healthy run.</p>
</details>

<details class="check">
<summary>Your loss is fine for 900 steps and is nan at step 901. What would you store so that you can find the cause tomorrow?</summary>
<p>The batch and the weights from just before. Check <code>loss.isfinite()</code> in each step, and if it fails, save both and stop. Then you can repeat step 901 alone, on the CPU, with the detector switched on.</p>
</details>
