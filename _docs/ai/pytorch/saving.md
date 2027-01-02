---
title: "Saving and Loading"
description: "Save the weights and not the object, continue a stopped run to the last digit, fix names that don't match, and never open a stranger's file the careless way."
level: Beginner
time: 20 min
kind: guide
requires:
  python: [torch, safetensors]
prereqs:
  - /ai/pytorch/training/
next:
  - /ai/pytorch/pretrained/
---

## Why it matters

A network that took a night to train lives in memory. If the program ends, it's gone. Saving takes one line. The trouble begins later: half a year on, with a newer version of your code, on another computer, with a file that somebody else made.

## The mental model

### Step 1: The recipe and the ingredients

A model is a class (the recipe, in your code) plus its weights (the ingredients, in memory). Save only the weights. `model.state_dict()` gives you a plain dictionary from names to tensors.

```python
torch.save(model.state_dict(), "digits.pt")

model = DigitNet()                                   # the code makes an empty one
model.load_state_dict(torch.load("digits.pt"))       # the file fills it
model.eval()
```

You could also save the whole object with `torch.save(model, ...)`. That stores only the **path** to your class. Rename the file or the class, and it no longer opens. Since version 2.6, `torch.load` refuses such files unless you ask for it.

### Step 2: The names are the contract

`body.weight`, `head.bias`: the names come from the attributes in your class. Rename an attribute, and an old file no longer fits. `load_state_dict` compares both lists and complains. That is good. Don't switch it off without reading what it says.

### Step 3: Continuing needs more than weights

If you only want to **use** the model, the weights are enough. If you want to **continue** training, you also need what the optimiser has noted for each weight, where the schedule stands, the step, and the state of the random numbers.

## Stop and go on

```python
"""Stop a training run in the middle, and continue as if nothing had happened."""
import tempfile
from pathlib import Path

import torch
import torch.nn.functional as F
from torch import nn


def new_run() -> tuple[nn.Module, torch.optim.Optimizer, torch.optim.lr_scheduler.LRScheduler]:
    torch.manual_seed(0)
    model = nn.Sequential(nn.Linear(8, 32), nn.ReLU(), nn.Dropout(0.1), nn.Linear(32, 1))
    optimiser = torch.optim.AdamW(model.parameters(), lr=0.02)
    return model, optimiser, torch.optim.lr_scheduler.CosineAnnealingLR(optimiser, T_max=40)


def train(model, optimiser, schedule, x, y, first: int, last: int) -> float:
    for step in range(first, last):
        loss = F.mse_loss(model(x), y)
        optimiser.zero_grad()
        loss.backward()
        optimiser.step()
        schedule.step()
    return loss.item()


if __name__ == "__main__":
    make = torch.Generator().manual_seed(1)
    x = torch.randn(256, 8, generator=make)
    y = x[:, :1] * x[:, 1:2]
    print(f"never stopped:             {train(*new_run(), x, y, 0, 40):.6f}")

    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "run.pt"
        model, optimiser, schedule = new_run()
        train(model, optimiser, schedule, x, y, 0, 20)
        torch.save({"model": model.state_dict(), "optimiser": optimiser.state_dict(),
                    "schedule": schedule.state_dict(), "step": 20, "random": torch.get_rng_state()}, path)

        saved = torch.load(path)
        model, optimiser, schedule = new_run()
        model.load_state_dict(saved["model"])
        optimiser.load_state_dict(saved["optimiser"])
        schedule.load_state_dict(saved["schedule"])
        torch.set_rng_state(saved["random"])
        print(f"stopped and continued:     {train(model, optimiser, schedule, x, y, saved['step'], 40):.6f}")

        model, optimiser, schedule = new_run()
        model.load_state_dict(saved["model"])
        print(f"continued, weights only:   {train(model, optimiser, schedule, x, y, saved['step'], 40):.6f}")
```

```text
never stopped:             0.120297
stopped and continued:     0.120297
continued, weights only:   0.099890
```

The second line is the same as the first, down to the last digit. The third one is a different run: the optimiser starts without its notes, and the learning rate starts again from the top. Here it even ended a little lower. That is luck, and not a reason to do it. Large steps on a network that was already settling can just as well ruin it. And you can no longer repeat what you did.

`torch.get_rng_state()` is only the dice of the CPU. An NVIDIA card has its own, `torch.cuda.get_rng_state_all()`, and so do NumPy and Python's `random`. If your training uses them, save them too.

For long runs, two more habits help. Write to a new file first, and rename it when it is complete, so that a crash while saving doesn't take the last good copy with it. And test the restart **before** the long run: stop after 20 steps, continue, and compare.

## When the names do not match

```python
"""The names in the file and the names in the model do not match. Read what it says."""
import torch
from torch import nn


class Classifier(nn.Module):
    def __init__(self, classes: int) -> None:
        super().__init__()
        self.body = nn.Linear(8, 16)
        self.head = nn.Linear(16, classes)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.head(self.body(x).relu())


if __name__ == "__main__":
    old = Classifier(classes=1000).state_dict()
    new = Classifier(classes=3)
    try:
        new.load_state_dict(old)
    except RuntimeError as err:
        print(str(err).splitlines()[1].strip()[:110], "...")

    fits = {name: value for name, value in old.items() if value.shape == new.state_dict()[name].shape}
    print(new.load_state_dict(fits, strict=False))

    compiled = {f"_orig_mod.{name}": value for name, value in new.state_dict().items()}     # saved from torch.compile(model)
    print("strict=False with wrong names:", new.load_state_dict(compiled, strict=False).missing_keys, "- nothing was loaded")
    print(new.load_state_dict({name.removeprefix("_orig_mod."): value for name, value in compiled.items()}))
```

```text
size mismatch for head.weight: copying a param with shape torch.Size([1000, 16]) from checkpoint, the shape in ...
_IncompatibleKeys(missing_keys=['head.weight', 'head.bias'], unexpected_keys=[])
strict=False with wrong names: ['body.weight', 'body.bias', 'head.weight', 'head.bias'] - nothing was loaded
<All keys matched successfully>
```

Three different situations:

1. **A different head.** The old network knew 1000 classes, yours has 3. Leave out what doesn't fit, load the rest with `strict=False`, and **look at the list** that comes back. `head` should be missing, and nothing else.
2. **`strict=False` with wrong names.** Nothing was loaded, there was no error, and your "pretrained" model is a random one. This is the most expensive mistake on this page. If all the names are missing, print the first three of both sides.
3. **`_orig_mod.` or `module.` in front of each name.** The file was saved from a compiled model or from one that ran on several GPUs. Take the prefix off.

## A model file can be a program

The old format is based on Python's `pickle`. While such a file is being opened, it can call any function. In this one it is `print`:

```python
"""A model file from a stranger can be a program. The safe loader refuses it."""
import pickle
import tempfile
from pathlib import Path

import torch


class Trap:
    """Asks the loader to call print. It could ask for anything."""
    def __reduce__(self):
        return print, ("    this line was printed by the FILE",)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "great_model.pt"
        torch.save({"weights": torch.ones(2), "notes": Trap()}, path)
        print("weights_only=False:")
        torch.load(path, weights_only=False)
        print("the default:")
        try:
            torch.load(path)
        except pickle.UnpicklingError as err:
            print("    UnpicklingError:", str(err).splitlines()[0][:60], "...")
```

```text
weights_only=False:
    this line was printed by the FILE
the default:
    UnpicklingError: Weights only load failed. This file can still be loaded, to  ...
```

It could have been a function that sends your keys to somebody. The default (`weights_only=True`) allows only tensors and simple values. If a guide on the internet tells you to set it to `False` to get rid of the error, ask yourself how well you know the author of the **file**.

For exchange there is a better format, `safetensors`. It holds numbers and nothing else, it opens faster, and you can look inside without loading everything. Nearly all models on Hugging Face use it.

```python
"""safetensors: a file that holds numbers and nothing else."""
import tempfile
from pathlib import Path

import torch
from safetensors import safe_open
from safetensors.torch import load_file, save_file
from torch import nn

model = nn.Sequential(nn.Linear(8, 16), nn.ReLU(), nn.Linear(16, 3))
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "model.safetensors"
    save_file(model.state_dict(), path, metadata={"trained on": "digits, 30 December"})
    print(model.load_state_dict(load_file(path)))
    with safe_open(path, framework="pt") as f:          # look inside without loading everything
        print(f.metadata(), list(f.keys()))
        print("one tensor:", f.get_slice("0.weight").get_shape())
```

```text
<All keys matched successfully>
{'trained on': 'digits, 30 December'} ['0.bias', '0.weight', '2.bias', '2.weight']
one tensor: [16, 8]
```

## Mistakes that bite

- **No `eval()` after loading.** A new model is in training mode. With dropout or batch normalisation it then gives slightly different, worse answers, and you suspect the file.
- **Saved on a GPU, opened without one.** `torch.load(path, map_location="cpu")` works everywhere. Then move the model.
- **`best = model.state_dict()` as a backup.** Those are the live weights, and they keep changing. `copy.deepcopy` makes a real copy. Saving to a file does too.
- **Only the weights in the file.** Half a year later nobody knows how large the network was, how the inputs were scaled, or which number is which class. Put the settings, the class names, and the mean and spread into the same dictionary.
- **Only the last version kept.** Keep the best one and the last one.

## Your turn

You find `model_final2.pt` on an old disk. You don't know what is in it. What is your first line of code, and what can you find out without having the class?

<details class="check" markdown="1">
<summary>An answer</summary>

```python
saved = torch.load("model_final2.pt", map_location="cpu")      # weights_only stays True
for name, value in saved.items():
    print(name, tuple(value.shape) if torch.is_tensor(value) else type(value).__name__)
```

If it opens, the names tell you how the network was built, and the shapes tell you the rest. `0.weight (128, 64)` was an `nn.Linear(64, 128)`. A shape with four numbers was a convolution. The last `weight` tells you the number of classes. If one of the values is a dictionary itself, it was a file for continuing, and the weights are one level down.

If it doesn't open, it contains more than numbers. Then you need the old code, and a reason to trust the file.

</details>

## Check yourself

<details class="check">
<summary>What is the difference between saving a state_dict and saving the model?</summary>
<p>The first holds names and numbers, and fits any code that has the same names. The second also ties the file to one class in one place of your project. If that place changes, the file is lost.</p>
</details>

<details class="check">
<summary>You load with strict=False and the accuracy is at the level of a guess. What happened?</summary>
<p>Probably none of the names matched, so nothing was loaded. Print the two lists that <code>load_state_dict</code> returns. A prefix such as <code>module.</code> is the usual reason.</p>
</details>

<details class="check">
<summary>A run that you continued learns worse for the first few hundred steps than before the stop. What was probably missing?</summary>
<p>The state of the optimiser. AdamW keeps two numbers for each weight, from which it works out how far to go. Without them it has to collect that experience again, and the first steps are badly measured.</p>
</details>
