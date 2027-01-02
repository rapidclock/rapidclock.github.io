---
title: "Making It Faster"
description: "Find out what is slow before you change anything. Then 16-bit numbers, torch.compile, batches in pieces and checkpointing, with timings that show when each of them helps and when it hurts."
level: Intermediate
time: 30 min
kind: guide
requires:
  python: [torch]
prereqs:
  - /ai/pytorch/devices/
  - /ai/pytorch/fine-tuning/
next:
  - /ai/pytorch/several-gpus/
---

## Why it matters

A run that takes ten minutes gets repeated twenty times a day. One that takes ten hours gets one try, and you hope. Speed decides how much you can learn about your own problem.

The internet is full of switches that "make PyTorch twice as fast". Each of them does, for somebody. On this page we tried them on two real computers. One of the switches made training nearly three times faster on the first, and a hundred times slower on the second.

## The mental model

### Step 1: Something is waiting, and only that matters

In each step, three things take turns: the data loader, Python, and the arithmetic. If the loader takes 80% of the time, arithmetic that is twice as fast gives you a tenth. So first find out **who is waiting for whom**.

### Step 2: Two different problems

**Too slow** and **doesn't fit** are different problems with different cures. Some cures for memory cost time, such as checkpointing. 16-bit numbers may help with both.

### Step 3: Try them in this order

1. Is it the data loader? Run through it once without a model, and look at the clock.
2. Use the profiler to find the slow spot in your own code.
3. A larger batch, as long as it fits.
4. 16-bit numbers.
5. `torch.compile`.
6. Only then: more or bigger machines.

After each one, measure again. If it brings nothing, take it out.

## Where does the time go?

This model has a small check that somebody added last week and forgot:

```python
"""Where does the time go? Ask, before you change anything."""
import torch
from torch import nn
from torch.profiler import ProfilerActivity, profile, record_function


class Wasteful(nn.Module):
    """Does something slow that nobody asked for."""
    def __init__(self) -> None:
        super().__init__()
        self.layer = nn.Linear(256, 256)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        with record_function("the useful part"):
            x = self.layer(x)
        with record_function("the forgotten check"):
            for row in x:                                   # a Python loop over the batch
                if row.isnan().any():
                    raise ValueError("not a number")
        return x


if __name__ == "__main__":
    model, x = Wasteful(), torch.randn(2048, 256)
    model(x)                                                # the first call also sets things up
    with profile(activities=[ProfilerActivity.CPU]) as found:
        model(x)
    mine = {e.key: e.cpu_time_total for e in found.key_averages() if e.key.startswith("the ")}
    slowest = max(mine, key=mine.get)
    print("most of the time went into:", slowest)
    print("more than twice the rest:", mine[slowest] > 2 * min(mine.values()))
```

```text
most of the time went into: the forgotten check
more than twice the rest: True
```

`record_function` gives a part of your code a name, and the profiler adds up the time for each name. For a full table, print `found.key_averages().table(sort_by="cpu_time_total", row_limit=10)`. On an NVIDIA card add `ProfilerActivity.CUDA`.

The culprit is the usual one: a **Python loop over tensors**. 2,048 tiny jobs instead of one. `x.isnan().any()` does the same thing in a single call. When you see `for row in x`, look for a way without it.

## 16-bit numbers

Half the bits mean half the memory, and on the right chip more than twice the speed. But not everything should have 16 bits. A sum of many small values needs more. `autocast` decides that for each operation, and the weights themselves stay in 32 bits:

```python
with torch.autocast(device.type, dtype=torch.bfloat16):
    loss = F.cross_entropy(model(x), y)        # only the forward pass and the loss
loss.backward()                                # outside: it uses the same types by itself
```

There are two kinds. `bfloat16` has the range of 32-bit numbers and fewer digits. `float16` has more digits, but anything below about 0.00000006 becomes 0, and slopes are often that small. So `float16` needs a helper that makes the loss larger before the way back, and undoes it afterwards: `torch.amp.GradScaler`. If your chip can do `bfloat16`, use that and forget the helper.

## torch.compile

Normally, PyTorch does one operation after the other, as Python calls them. `torch.compile` watches your model once, joins the steps, and generates code for your chip:

```python
model = torch.compile(model)                   # the first step takes long, the rest should be faster
```

The first call takes seconds to minutes. For a script that runs for ten seconds, it is a loss. When a **second size** turns up, such as the smaller last batch, it compiles once more, this time for a size that may vary. After that, other sizes cost nothing. `drop_last=True` saves you that second wait. If there is a `print` or an `if` that depends on a number in the middle, the program gets cut into pieces at that point, and there is less to gain. `torch.compile(model, fullgraph=True)` stops with a message instead, and shows you where.

## What it did on two real machines

One training step, in milliseconds. ResNet-18 with 32 photos, and a language model with 10 million weights:

| | plain | bfloat16 | compiled | first compiled step |
| --- | --- | --- | --- | --- |
| **Server CPU** (4 cores, Xeon), ResNet | 1,652 | **580** | 1,341 | 15 s |
| the same, language model | 1,105 | **454** | 1,076 | 29 s |
| **M1 Max, CPU**, ResNet | 621 | 6,327 | 600 | 9 s |
| the same, language model | 381 | 38,755 | **334** | 14 s |
| **M1 Max, GPU**, ResNet | **90** | 110 | 115 | 9 s |
| the same, language model | **67** | 106 | 69 | 4 s |

No column wins everywhere. The Xeon has special instructions for bfloat16. The M1 Max doesn't, and its CPU does it by hand, a hundred times slower. On its GPU, plain is best, and `float16`, which isn't in the table, took exactly as long as plain. A newer Apple chip may give another picture, and so will an NVIDIA card, for which these two switches were mainly built. We had none to try. (The Mac was doing other work at the time, so don't read much into differences below 10%.)

The rule is short: **every switch needs a stopwatch, on the machine where it will run.** [bench_devices.py](/assets/labs/pytorch/bench_devices.py) measured this table. It runs on yours too.

## When it doesn't fit

### In pieces

The slopes add up until you clear them, and here that is useful. Four batches of 16 give exactly the same slopes as one of 64:

```python
"""A batch of 64 that doesn't fit, in four pieces of 16. The slopes come out the same."""
import torch
import torch.nn.functional as F
from torch import nn

if __name__ == "__main__":
    torch.manual_seed(0)
    model = nn.Sequential(nn.Linear(20, 64), nn.ReLU(), nn.Linear(64, 5))
    x, y = torch.randn(64, 20), torch.randint(5, (64,))

    F.cross_entropy(model(x), y).backward()
    at_once = [p.grad.clone() for p in model.parameters()]

    model.zero_grad()
    for x_piece, y_piece in zip(x.split(16), y.split(16)):
        loss = F.cross_entropy(model(x_piece), y_piece) / 4     # four means of 16 add up to four times the mean of 64
        loss.backward()
    in_pieces = [p.grad for p in model.parameters()]
    print("same slopes:", all(torch.allclose(a, b, atol=1e-6) for a, b in zip(at_once, in_pieces)))
```

```text
same slopes: True
```

Don't forget the `/ 4`. The one thing that isn't the same is batch normalisation, because it still sees only 16 examples at a time.

### Remember less

On the way forward, PyTorch keeps the values between the layers, because the way back needs them. In a deep network that is most of the memory. A checkpoint throws them away and works them out again when they are needed:

```python
"""Keep fewer values on the way forward, and work them out again on the way back."""
import torch
from torch import nn
from torch.utils.checkpoint import checkpoint


class Deep(nn.Module):
    def __init__(self, forget: bool) -> None:
        super().__init__()
        self.blocks = nn.ModuleList([nn.Sequential(nn.Linear(256, 1024), nn.GELU(), nn.Linear(1024, 256)) for _ in range(8)])
        self.forget = forget

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        for block in self.blocks:
            x = x + (checkpoint(block, x, use_reentrant=False) if self.forget else block(x))
        return x


def kept(model: nn.Module, x: torch.Tensor) -> float:
    """Megabytes that the forward pass keeps for the way back."""
    seen = {}

    def note(t: torch.Tensor) -> torch.Tensor:
        if not isinstance(t, nn.Parameter):
            seen[t.untyped_storage().data_ptr()] = t.untyped_storage().nbytes()
        return t

    with torch.autograd.graph.saved_tensors_hooks(note, lambda t: t):
        model(x).square().mean().backward()
    return sum(seen.values()) / 1e6


if __name__ == "__main__":
    x = torch.randn(512, 256, generator=torch.Generator().manual_seed(1))
    for forget in (False, True):
        torch.manual_seed(0)
        model = Deep(forget)
        size = kept(model, x)
        slope = model.blocks[0][0].weight.grad.norm().item()
        print(f"{'checkpoint' if forget else 'ordinary  '}  kept {size:5.1f} MB for the way back, first slope {slope:.4f}")
```

```text
ordinary    kept  54.0 MB for the way back, first slope 0.0811
checkpoint  kept   4.7 MB for the way back, first slope 0.0811
```

A tenth of the memory, and the same slopes. The price is time, up to about a third more (for this network we measured less than a fifth), because the forward pass of each block is calculated twice, the second time on the way back. Do it for the big blocks, not for every layer.

## Small things that cost nothing

- `F.scaled_dot_product_attention` instead of your own attention: it picks the fastest version that your chip has.
- `model(x.to(memory_format=torch.channels_last))`, and the model as well, for convolutions on a GPU or with bfloat16.
- `torch.set_float32_matmul_precision("high")` on NVIDIA cards since 2020: a little less exact, and a good deal faster.
- Load, decode and shrink the pictures **once**, and save the small version.
- Fewer `print(loss.item())`. The [page about devices](/ai/pytorch/devices/) shows what they cost.

## Mistakes that bite

- **Optimising without measuring.** In the first example, a faster GPU would have changed nothing.
- **`autocast` around `backward()`.** Only the forward pass and the loss belong inside.
- **`model.half()` for training.** That turns the weights themselves into 16 bits. Small steps then get rounded away, and it stops learning. `autocast` keeps them in 32.
- **A larger batch, the same learning rate.** Larger batches make fewer steps per epoch. Double the batch, and you usually need a higher rate or more epochs to get as far.
- **Saving a compiled model.** The names get `_orig_mod.` in front. Save `model._orig_mod.state_dict()`, or call `model.compile()`, which leaves the names alone.
- **Taking the time of the first step.** It includes all the preparation. Skip the first five.

## Your turn

Your training needs 210 ms for each step, with `num_workers=0`. The loader alone needs 150 ms per batch, and the model alone 60 ms. A colleague has got a GPU that is five times faster. How long will a step take? What would you do instead?

<details class="check">
<summary>An answer</summary>
<p>The model then needs 12 ms, and the step still needs at least 150, because it waits for the loader. It goes from 210 down to about 160. With four workers in the loader a batch is ready every 38 ms or so, if you have the cores. Then the old GPU with its 60 ms is the slow part, and a step takes 60 ms: three times faster, for free. After that, the new GPU is worth a thought.</p>
</details>

## Check yourself

<details class="check">
<summary>Why does checkpointing make training slower, although it does the same calculation?</summary>
<p>It doesn't do the same calculation. It does the forward pass of each block twice: once on the way forward, and again on the way back, because the values in between were thrown away.</p>
</details>

<details class="check">
<summary>You split a batch of 64 into four pieces and forget the division by 4. What happens?</summary>
<p>The slopes are four times too large. With plain SGD that is like four times the learning rate. AdamW hides most of it, because it works with relative sizes, but clipping would now cut much more often.</p>
</details>

<details class="check">
<summary>A model is compiled, and every tenth step takes 20 seconds. What is a likely reason?</summary>
<p>The compiler starts again, because something about the input is new. One new size is normal: after that, the compiled version takes other sizes too. If it keeps happening, perhaps somebody has set <code>dynamic=False</code>, or something else changes, such as the type of the numbers. Start the program with <code>TORCH_LOGS=recompiles</code> in front, and PyTorch prints the reason each time.</p>
</details>
