---
title: "Project: The Worker With No Tokens"
description: "Launch two real training processes and compare their gradients against a single-process result. Diagnose uneven work, empty shards and reduced precision."
kind: list
level: Advanced
time: 60 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/distillation/token-budget/
next:
  - /ai/distillation/caching-teacher-scores/
---

One worker gets four answer tokens. Another gets one. Each machine reports a plausible loss. The [single-process rehearsal](/ai/distillation/token-budget/) predicted a wrong gradient if each worker gives its own mean the same weight. Would a real training framework correct that for us?

This time launch two independent processes and exchange gradients through PyTorch. Use [workers.py](/assets/labs/llm/workers.py) and [token_budget.py](/assets/labs/llm/token_budget.py) together. Start on one Linux machine with a recent PyTorch build containing distributed support. Two CPUs are sufficient. Use a terminal in the folder containing both files.

## Predict the message each worker sends

**DistributedDataParallel** (DDP) keeps a model replica in each process. In the default configuration the backward pass combines gradients and divides by the number of processes. There is no reason for the framework to know how many answer tokens your loss used.

A **rank** is a worker's index in the group. We use one host, so local and global ranks coincide. Imagine gradients of 10 on rank 0's only token and 1 on each of rank 1's four tokens. What must each rank send so their average equals the five-token mean?

**Hint.** First total the five contributions on paper. Work backwards through the reducer's final division by two.

<details class="check" markdown="1">
<summary>Work backwards from 2.8</summary>

The total is 14. We want 14/5. Sending the local averages gives (10 + 1)/2 = 5.5. Sending the sums divided by five gives (2 + 0.8)/2 = 1.4. First multiply those two contributions by the world size, the number of workers. The messages are now 4 and 1.6, averaging to 2.8.

All workers must learn the global count. `dist.all_reduce(count)` replaces the local count with the sum on every participating process. It is a **collective**. If one process skips it, the others can wait until a timeout.

</details>

## Establish a reference without any communication

Run the first command on its own. The driver constructs a two-input, two-output layer, initialises its weights to zero and compares its gradient against the earlier five-token calculation. PyTorch stores the weight rows by output, so transpose its gradient before comparing.

```bash
python workers.py
python -m torch.distributed.run --standalone --nproc-per-node=2 workers.py
```

The second command starts two copies of the program and supplies their ranks through the environment. Gloo carries the CPU messages. The first printed number is the split point. Only rank zero prints the error, but both run the assertions. If you only have a notebook, save the two files and start a separate terminal process for this experiment.

## Implement the update before reading the output

Use the local **sum** of KL terms. Write a conditional for zero global count. Do you need the same conditional for zero local count? Complete your function before comparing with this one.

```python
def step(model, ids, device, mixed, wrong):
    x, q = (v.to(device) for v in example())
    count = torch.tensor(len(ids), device=device)
    if dist.is_initialized():
        dist.all_reduce(count)
    if not count.item():
        return None
    size = dist.get_world_size() if dist.is_initialized() else 1
    model.zero_grad(set_to_none=True)
    with torch.autocast(device.type, dtype=torch.bfloat16, enabled=mixed):
        logits = model(x[ids])
    loss = F.kl_div(logits.float().log_softmax(1), q[ids], reduction="sum")
    factor = 1 / max(1, len(ids)) if wrong else size / count.item()
    (loss * factor).backward()
    return next(model.parameters()).grad.T.detach().cpu()
```

When only one rank has no tokens, its input shape is (0, 2). The empty sum still belongs to the layer's computation graph and supplies zero gradient. It must call backward like its peer. When the entire group has no work, both processes know this **after** the reduction. Both can skip the step. In a training loop skip the optimiser and learning-rate scheduler too. An optimiser carrying momentum might move parameters even with zero new gradients.

For a real network that rejects zero-length inputs, supply a valid dummy forward and multiply its finite loss by zero. Check whether that forward changes running statistics. Never simulate this bug by leaving one process waiting indefinitely.

## Read the evidence

The program alternates two rules. `global` uses the corrected weight. `local` deliberately uses each rank's own mean. A one-process success cannot separate them.

| Token counts | Global maximum absolute error | Local maximum absolute error |
| --- | ---: | ---: |
| 1 and 4 | about 0.000000015 | 0.0825 |
| 0 and 5 | 0 | 0.1100 |

**Break it on purpose.** Remove `size` from `size / count.item()` by replacing it with 1. The corrected path now fails. Print the full gradient before the assertion. A uniform factor of one half points towards double averaging. The local-mean failure can change individual entries by different factors.

Before scaling up, have every rank take one identical SGD step, then compare the weights with `-0.1 * reference.T` for learning rate 0.1. Restore zero weights before the next case. This catches a misplaced optimiser call that a gradient-only test cannot see.

<details class="check" markdown="1">
<summary>Check the actual weight change on both ranks</summary>

**Hint.** `step` computes a gradient. It has no call that changes the weights. Restore `size / count.item()`, make a copy named `update.py` and insert the following immediately after `got = step(...)`, indented to the same level as `got`. Keep it outside the rank-zero printing branch.

```python
if not wrong and not mixed:
    optimiser = torch.optim.SGD(model.parameters(), lr=0.1)
    optimiser.step()
    torch.testing.assert_close(layer.weight.detach().cpu(), -0.1 * reference.T)
    print(rank, layer.weight.detach().cpu().tolist())
    nn.init.zeros_(layer.weight)
```

Run `python -m torch.distributed.run --standalone --nproc-per-node=2 update.py`. Each rank should reach approximately `[[0.020, -0.022], [-0.020, 0.022]]` twice, even the rank with no local tokens. Its peer provided the information through the reduction. The later cases depend on restoring the zero starting point. This fresh optimiser suffices for plain SGD. To compare a stateful optimiser, reload the same starting optimiser state too.

If you kept `1 / count.item()` instead, the first gradient row would read (−0.10, 0.10). The first new weight would be 0.010. Halving the learning rate as well would compound the error.

</details>

## Spend precision where it helps

Run the CPU command again with `--bf16` after `workers.py`. The layer can use bfloat16, a compact format with fewer significant bits than a 32-bit float. Cast its output back to float32 before the logarithm and summation. On a CPU supporting this path the maximum errors in the two corrected runs were about 0.000703. The faulty local runs still missed by over 0.08.

This tolerance belongs to this tiny fixture. Compare a real batch in full precision, plot the errors by sequence length and compare the resulting update and validation scores. A faster kernel is useful only if its errors leave the decision intact.

## Move the same test to two GPUs

Use a Linux host with two visible NVIDIA GPUs, a CUDA-enabled PyTorch build and support for NCCL, NVIDIA's library for messages between GPUs. The following is a hardware exercise. The reference measurements above came from CPU runs.

```bash
python -c "import torch; print(torch.cuda.device_count(), torch.distributed.is_nccl_available())"
python -m torch.distributed.run --standalone --nproc-per-node=2 workers.py --cuda
python -m torch.distributed.run --standalone --nproc-per-node=2 workers.py --cuda --bf16
```

Run the final command only on devices supporting bfloat16. Each rank selects its own local device before joining the group. If both allocate on GPU zero, inspect `LOCAL_RANK` and device selection before shrinking any batch.

The printed counter measures peak memory allocated through PyTorch on that device. It excludes some library and communication allocations. This tiny test includes startup. For a useful profile replace the fixture with one permitted batch of cached teacher scores. Warm up, synchronise, reset peak counters, then time a complete forward, backward and optimiser step. Synchronise again. Record both ranks and use the slower elapsed time for global tokens per second.

<details class="check" markdown="1">
<summary>Diagnose a memory incident without exhausting a machine</summary>

A device has 2 GiB free just before making a dense float32 copy of 4 × 2,048 × 128,000 scores. That copy alone needs about 3.91 GiB. A second replica on another device still faces the same problem if each receives this local shape.

First inspect the shapes and lifetimes. Chunk positions, accumulate **summed** losses with the original denominator and release each graph when possible. If a dense teacher archive is the bottleneck, test the [compressed cache](/ai/distillation/caching-teacher-scores/) against a dense sample. Reducing precision, reducing local token count and changing the objective are separate experiments.

</details>

For a failure that appears only with multiple workers, retain the smallest offending rank assignment, library versions and last collective reached by each rank. See the [DDP reference](https://docs.pytorch.org/docs/stable/generated/torch.nn.parallel.DistributedDataParallel.html) for assumptions about reduction and the [mixed precision guide](https://docs.pytorch.org/docs/stable/amp.html) before substituting float16, which can also need gradient scaling.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
launch one or two workers and create equal model replicas
sum valid counts across workers before deciding to skip
compare local means against globally weighted gradients
verify both uneven and empty partitions against a full-precision reference
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import os
import sys

import torch
import torch.distributed as dist
from torch import nn
from torch.nn import functional as F
from torch.nn.parallel import DistributedDataParallel as DDP

from token_budget import example, gradient


def step(model, ids, device, mixed, wrong):
    x, q = (v.to(device) for v in example())
    count = torch.tensor(len(ids), device=device)
    if dist.is_initialized():
        dist.all_reduce(count)
    if not count.item():
        return None
    size = dist.get_world_size() if dist.is_initialized() else 1
    model.zero_grad(set_to_none=True)
    with torch.autocast(device.type, dtype=torch.bfloat16, enabled=mixed):
        logits = model(x[ids])
    loss = F.kl_div(logits.float().log_softmax(1), q[ids], reduction="sum")
    factor = 1 / max(1, len(ids)) if wrong else size / count.item()
    (loss * factor).backward()
    return next(model.parameters()).grad.T.detach().cpu()


def run():
    gpu = "--cuda" in sys.argv
    mixed = "--bf16" in sys.argv
    rank = int(os.environ.get("LOCAL_RANK", 0))
    device = torch.device("cuda", rank) if gpu else torch.device("cpu")
    if gpu:
        torch.cuda.set_device(device)
        if mixed and not torch.cuda.is_bf16_supported():
            raise RuntimeError("This device needs the full precision run")
        torch.cuda.reset_peak_memory_stats()
    size = int(os.environ.get("WORLD_SIZE", 1))
    if size not in (1, 2):
        raise ValueError("Use one process or two local workers")
    if size == 2:
        dist.init_process_group("nccl" if gpu else "gloo")
    try:
        layer = nn.Linear(2, 2, bias=False, device=device)
        nn.init.zeros_(layer.weight)
        model = DDP(layer, device_ids=[rank] if gpu else None) if size == 2 else layer
        rows = list(range(5))
        reference = gradient([rows], "tokens")
        for split in (1, 0):
            ids = (rows[:split], rows[split:])[rank] if size == 2 else rows
            for wrong in (False, True):
                got = step(model, ids, device, mixed, wrong)
                error = float((got - reference).abs().max())
                if rank == 0:
                    print(split, "local" if wrong else "global", error, flush=True)
                if wrong and size == 2:
                    assert error > 0.01
                else:
                    assert error < (0.005 if mixed else 1e-6)
        assert step(model, [], device, mixed, False) is None
        if gpu:
            torch.cuda.synchronize()
            print(rank, "peak allocated bytes", torch.cuda.max_memory_allocated())
    finally:
        if dist.is_initialized():
            dist.destroy_process_group()


if __name__ == "__main__":
    torch.set_num_threads(1)
    run()
```

</div>
</div>
