---
title: "Several GPUs"
description: "Two GPUs are two programs that agree with each other after every step. See it happen with two processes on an ordinary CPU, learn when to split the batch and when to split the model, and avoid the classic mistakes."
level: Advanced
time: 25 min
kind: guide
requires:
  python: [torch]
prereqs:
  - /ai/pytorch/faster/
next:
  - /ai/pytorch/shipping/
---

## Why it matters

There comes a point where one GPU isn't enough, because it takes too long, or because the model doesn't fit. Most people never get there, and if you are fine with one GPU, skip this page without a bad conscience. But the idea behind it is simpler than its reputation. And you can try it on a laptop, without a single GPU.

## The mental model

### Step 1: Several programs, not one

You don't write one program that uses four GPUs. You start the **same program four times**. Each of them has its own GPU and its own number, the `rank`, from 0 to 3. `world_size` is how many there are. They only meet when they exchange something.

### Step 2: Split the batch

Each program holds a full copy of the model and calculates the slopes for **its share** of the batch. Then they average the slopes, and all take the same step. At the start, program 0 sends its weights to all the others. From then on the copies stay the same, although only slopes are exchanged. That is `DistributedDataParallel`, DDP for short.

### Step 3: Or split the model

If the model doesn't even fit once, each program keeps only a **part of each weight**. Just before a layer is used, they put it together, and drop it again straight after. This is FSDP, fully sharded data parallel. It saves memory and costs a lot of traffic between the cards.

| Your problem | Take |
| --- | --- |
| it fits, but it is slow | DDP |
| it doesn't fit into one card | first [16 bits, pieces and checkpoints](/ai/pytorch/faster/), then FSDP |
| it fits and is fast enough | one GPU. Everything is easier |

## Two processes that act as one

Two programs on the CPU, each with half of the batch. For comparison, one that does it all alone. `gloo` is the way they talk on a CPU. For NVIDIA cards it is called `nccl`.

```python
"""Two processes, one model each, half the batch each. Together they are one big batch."""
import os
import tempfile

import torch
import torch.distributed as dist
import torch.multiprocessing as mp
import torch.nn.functional as F
from torch import nn
from torch.nn.parallel import DistributedDataParallel


def data() -> tuple[torch.Tensor, torch.Tensor]:
    make = torch.Generator().manual_seed(1)
    x = torch.randn(64, 8, generator=make)
    return x, (x[:, :1] * x[:, 1:2])


def network() -> nn.Module:
    torch.manual_seed(0)                                    # so that the single process below starts with the same weights
    return nn.Sequential(nn.Linear(8, 32), nn.ReLU(), nn.Linear(32, 1))


def train(model: nn.Module, x: torch.Tensor, y: torch.Tensor) -> None:
    optimiser = torch.optim.SGD(model.parameters(), lr=0.1)
    for _ in range(20):
        loss = F.mse_loss(model(x), y)
        optimiser.zero_grad()
        loss.backward()                                     # with DDP, the workers average their slopes here
        optimiser.step()


def worker(rank: int, world: int, meeting_place: str) -> None:
    dist.init_process_group("gloo", init_method=f"file://{meeting_place}", rank=rank, world_size=world)
    x, y = data()
    model = DistributedDataParallel(network())
    train(model, x[rank::world], y[rank::world])            # my share: every second row
    mine = torch.cat([p.detach().flatten() for p in model.parameters()])

    if rank == 0:
        alone = network()
        train(alone, x, y)                                  # one process, all 64 rows
        same = torch.cat([p.detach().flatten() for p in alone.parameters()])
        print(f"worker 0 saw {len(x[rank::world])} rows, one process alone saw {len(x)}")
        print("same weights after 20 steps:", torch.allclose(mine, same, atol=1e-5))
    dist.destroy_process_group()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        mp.spawn(worker, args=(2, os.path.join(folder, "meet")), nprocs=2)
```

```text
worker 0 saw 32 rows, one process alone saw 64
same weights after 20 steps: True
```

The same weights, down to rounding. That is the promise of DDP: **more machines, the same calculation**. The exchange happens inside `loss.backward()`, and the rest of the loop stays as it was.

In practice you don't start the processes yourself. `torchrun` does it, and tells each of them its number:

```text
torchrun --nproc-per-node=4 train.py
```

In the script, `dist.init_process_group("nccl")` then needs nothing else. The number of your GPU is in `os.environ["LOCAL_RANK"]`. The loader gets a `DistributedSampler`, so that each program sees other rows.

## A model in halves

The same with FSDP. Look at the shape: the matrix has 64 rows, and only 32 of them are here.

```python
"""A model that is too big for one worker: each keeps half of every weight."""
import os
import tempfile

import torch
import torch.distributed as dist
import torch.multiprocessing as mp
import torch.nn.functional as F
from torch import nn
from torch.distributed.device_mesh import init_device_mesh
from torch.distributed.fsdp import fully_shard


def worker(rank: int, world: int, meeting_place: str) -> None:
    dist.init_process_group("gloo", init_method=f"file://{meeting_place}", rank=rank, world_size=world)
    torch.manual_seed(0)
    model = nn.Sequential(nn.Linear(8, 64), nn.ReLU(), nn.Linear(64, 64), nn.ReLU(), nn.Linear(64, 1))
    mesh = init_device_mesh("cpu", (world,))                # "cuda" on a machine with GPUs
    for layer in (model[0], model[2], model[4]):
        fully_shard(layer, mesh=mesh)                       # fetched just before use, dropped straight after
    fully_shard(model, mesh=mesh)
    optimiser = torch.optim.AdamW(model.parameters(), lr=1e-2)      # after sharding, so it sees the shards

    x = torch.randn(256, 8, generator=torch.Generator().manual_seed(1))
    y = x[:, :1] * x[:, 1:2]
    for _ in range(200):
        loss = F.mse_loss(model(x[rank::world]), y[rank::world])
        optimiser.zero_grad()
        loss.backward()
        optimiser.step()
    if rank == 0:
        weight = model[2].weight
        print("the whole weight:", tuple(weight.shape), "  here:", tuple(weight.to_local().shape))
        print("it learns:", loss.item() < 0.1)
    dist.destroy_process_group()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        mp.spawn(worker, args=(2, os.path.join(folder, "meet")), nprocs=2)
```

```text
the whole weight: (64, 64)   here: (32, 64)
it learns: True
```

`fully_shard` goes around each large block first, and then around the whole model. The optimiser comes **after** that, because it should hold the parts and not the whole. To save such a model, all the parts have to come together. `torch.distributed.checkpoint` takes care of that, and it can load the file again on a different number of GPUs.

## What you will really get

We had no machine with several GPUs for this page. The programs above show that the method calculates correctly, not how fast it is. As for speed: four cards are never four times as fast. After each step, they all wait for the slowest one, and then for the exchange. The larger the model's calculation compared with its weights, the less that hurts. Large batches help.

If you train a transformer from Hugging Face, `accelerate` or its `Trainer` does all this from a settings file. Under the hood it is the same DDP and FSDP. On Apple computers, a Mac has only one GPU, so there is nothing to split.

## Mistakes that bite

- **All programs see the same data.** Without a `DistributedSampler`, four GPUs calculate the same thing four times. No error, no speed-up in what is learnt.
- **`sampler.set_epoch(epoch)` forgotten.** Then the order is the same in every epoch.
- **The batch size is per program.** `batch_size=64` on four GPUs is a batch of 256. The learning rate that was right for 64 is now rather small.
- **Everybody saves, everybody prints.** Four programs write to the same file at once. Put `if rank == 0:` in front.
- **One waits forever.** If only rank 0 goes into a function that exchanges something, it waits for the others until the time runs out. A program that hangs without a message nearly always has this cause.
- **The score of one share.** Each program measures only its own rows. Add up the right answers and the counts of all with `dist.all_reduce` before you divide.

## Your turn

In the first program, give worker 1 no half of its own: let both train on `x[0::2]`. What changes in the output, and what does that tell you?

<details class="check">
<summary>What happens</summary>
<p>The first line stays the same, and the second one says <code>False</code>. Both workers calculate the same slopes, and the average of two equal things is that thing. So you have trained with 32 rows instead of 64, at twice the cost. The loss still goes down, so in a real project only a comparison like this one would have shown it.</p>
</details>

## Check yourself

<details class="check">
<summary>Why do the copies of the model stay equal, although no weights are sent during training?</summary>
<p>They start with the same weights, because DDP hands out those of program 0 at the beginning. They all use the same averaged slopes, and the optimiser does the same thing with them everywhere. Equal start plus equal steps gives an equal end.</p>
</details>

<details class="check">
<summary>A model needs 30 GB for weights, slopes and the optimiser. You have four cards with 24 GB each. DDP or FSDP?</summary>
<p>Not DDP: each card would need the full 30 GB. First try whether 16-bit numbers or LoRA bring it below 24. Otherwise FSDP: each card holds about 7.5 GB, plus the layer that is just being used.</p>
</details>

<details class="check">
<summary>Training with two processes hangs after exactly one epoch. Where do you look?</summary>
<p>At the end of the epoch: the measuring and the saving. Probably only rank 0 does something there that all of them would have to take part in. Or one program has a batch more than the other and waits for a partner that has already finished.</p>
</details>
