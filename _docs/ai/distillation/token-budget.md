---
title: "Workshop: When a Training Batch No Longer Fits"
description: "Split a distillation update across uneven batches and workers. Catch a silent change in token weights and build a reference test before moving to expensive hardware."
kind: list
level: Advanced
time: 35 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/distillation/sampling-the-student/
next:
  - /ai/distillation/two-workers/
---

You have a training job that fits on a colleague's GPU. On yours it runs out of memory. You split each batch in two, accumulate gradients and take one step. The job runs. The student changes. You set the random seed, turn off dropout and try again. The difference remains.

We will reproduce the failure on a CPU with five answer tokens. Save [token_budget.py](/assets/labs/llm/token_budget.py) and use the same PyTorch environment as [the rollout lab](/ai/distillation/sampling-the-student/). The program simulates the arithmetic of two workers in one process. A real distributed run also has communication and synchronisation costs.

## Count the memory that moves

A frozen teacher produces a table of scores. With four sequences, 2,048 positions each, 128,000 vocabulary entries and two bytes per value, just that table takes 2,097,152,000 bytes. A separate student table of the same shape doubles this. Converting both to 32-bit for a stable loss can raise the peak further. The model, gradients, optimiser state and saved activations still need room.

Draw the lifetime of each table. A frozen teacher can run without a backward graph. If the examples and prefixes are fixed you can precompute its scores, trading GPU memory and teacher time for storage and reads. If the [student generates new prefixes](/ai/distillation/learning-from-mistakes/), an old archive cannot supply every target. Shorter pieces of work become attractive.

A **microbatch** is one piece processed before an optimiser step. **Gradient accumulation** adds contributions from multiple backward calls. It saves memory when each piece's graph can be freed before the next piece is built.

## A bug you can compute on paper

After masking prompts and padding, the first microbatch has one answer token and the second has four. Their individual losses are 9 and then 1, 1, 1, 1. What number should you report per answer token?

**Hint.** Draw five boxes, put one loss in each, then erase the line separating the microbatches. Would you still give the first box half the page?

<details class="check" markdown="1">
<summary>Locate the accidental weighting</summary>

All five targets cost 13 in total, giving 2.6 per token. Averaging the two means gives (9 + 1) / 2 = 5. That gives the lone token half the entire update. Each of the other four gets an eighth. The same weights apply to their gradients.

Weighting each reply equally can be intentional. Then you must know where each reply begins and ends. Arbitrary memory boundaries are a poor substitute for that information.

</details>

## Build a reference before optimising

Start with a two-number representation per position and a two-way teacher. Pretend the mask and next-token shift have already been applied. Row numbers identify eligible answer positions. The student starts with zero weights so each prediction is initially 0.5, 0.5.

```python
import torch
from torch.nn import functional as F


def example():
    x = torch.tensor([[1., 0.], [0., 1.], [1., 1.], [1., -1.], [-1., 1.]])
    q = torch.tensor([[0.9, 0.1], [0.2, 0.8], [0.4, 0.6], [0.8, 0.2], [0.1, 0.9]])
    return x, q
```

Look at row zero. The first output needs to rise from 0.5 towards 0.9. Its slope with respect to the first weight is −0.4. In the all-token mean this row contributes −0.08. Giving its microbatch half the weight would give −0.2 from this one row alone.

Write `gradient`. Accept lists of row numbers, create one weight tensor and visit all the groups. Use the sum of the class contributions and the sum over tokens. Divide by the total eligible count for the correct implementation. Deliberately reproduce the other implementation for comparison.

<details class="check" markdown="1">
<summary>Inspect the two backward calls</summary>

```python
def gradient(groups: list[list[int]], mode: str) -> torch.Tensor:
    x, q = example()
    total = sum(map(len, groups))
    if not total:
        raise ValueError("No answer tokens")
    w = torch.zeros(2, 2, requires_grad=True)
    for ids in groups:
        if not ids:
            continue
        logp = F.log_softmax(x[ids] @ w, dim=1)
        loss = F.kl_div(logp, q[ids], reduction="sum")
        if mode == "tokens":
            (loss / total).backward()
        else:
            (loss / (len(ids) * len(groups))).backward()
    return w.grad
```

PyTorch adds into `w.grad` by default. Do not zero the gradient between pieces. In a real job clear it before each accumulation window, clip only the complete gradient if required, then take **one** optimiser step. Stepping after each piece would let the next group see different parameters.

</details>

If working from the fragments, append the main block from “In code”. Run `python token_budget.py`. The program compares the actual gradients, not just the displayed loss.

```text
all five at once        mean of two means       sum over five
−0.2000   0.2000        −0.2750   0.2750        −0.2000   0.2000
 0.2200  −0.2200         0.1375  −0.1375         0.2200  −0.2200
```

**Break it on purpose.** Move the weight creation into the loop. The returned gradient now contains only the last group's contribution. Its first row becomes (−0.12, 0.12) for the split version with the correct denominator. Try replacing the singleton by two positions and the second group by three. The correct version still matches the reference. An equal-sized test alone can hide the bug.

<details class="check" markdown="1">
<summary>Check the split and track what stays in memory</summary>

**Hint.** Put `w` back above the loop first. A row number here selects a *position* even when the same vocabulary ID occurs twice. Repartition the five positions without dropping or repeating any of them.

Save this as `repartition.py` beside the restored program and run `python repartition.py`.

```python
import torch
from token_budget import gradient

full = gradient([list(range(5))], "tokens")
for groups in ([[0, 1], [2, 3, 4]], [[2, 3, 4], [0, 1]]):
    pooled = gradient(groups, "tokens")
    torch.testing.assert_close(pooled, full)
    torch.testing.assert_close(-0.1 * pooled, -0.1 * full)
    print(gradient(groups, "batches"))
```

The faulty result starts with the **correct** row (−0.2, 0.2) by coincidence. The second row is about (0.2083, −0.2083). An assertion on just the first weight would pass. Multiplying the complete gradient by −0.1 simulates plain gradient descent from zero with that learning rate.

For a memory sketch, draw a bar for the weights and accumulated gradients across both pieces. Draw the first piece's teacher scores, student scores and saved activations underneath. End those bars after backward and releasing references. Start the next piece's bars there. Keeping both computation graphs alive until a single final backward would overlap those bars and lose much of the saving. The toy program keeps all five inputs and targets resident, so it tests the weighting only.

</details>

## Put the pieces on different workers

A common data-parallel setup runs a copy of the model per worker and averages gradients. Suppose worker A has one eligible position and B has four. If both send a local mean, the average recreates the wrong middle table. The program demonstrates that with the list named `local`.

For a system that **averages** gradients over two workers, first obtain the total valid count across all workers and all pieces in the update. Each worker should backpropagate its local loss **sum** multiplied by 2/5. Averaging the two results divides by two, leaving the global sum divided by five. With a reducer that sums, omit the factor of two. Verify your framework's convention with a one-step reference run.

What if a worker gets only padding? It must still take part in the same collectives, the exchanges that every worker has to join. Use a graph-connected zero contribution on that worker. If the global count is zero, all workers skip the step together. The local program's `continue` skips empty pieces within one process. Copying that branch around a distributed backward call on only one worker can leave the other waiting forever.

## Move the verified update to a training job

Run one change at a time on a saved minibatch.

1. **Accumulation.** Freeze dropout, sample order, shift and answer mask. Compare the complete gradient and the next weights with the unsplit run.
2. **Mixed precision.** Use a lower precision for supported matrix operations. Keep sensitive probability reductions in float32. With float16 loss scaling, keep the scale fixed across the window and unscale once before clipping. Check non-finite values and skipped updates.
3. **Memory.** Warm up, reset peak counters, time a complete update and synchronise the accelerator before stopping the clock. Record peak allocated memory and eligible tokens per second. A low peak obtained by skipping long answers is a data change.
4. **Multiple workers.** Log local and global valid counts. Verify the final partial window too. Use the [PyTorch distributed documentation](https://docs.pytorch.org/docs/stable/generated/torch.nn.parallel.DistributedDataParallel.html) to check reducer behaviour and synchronisation.

## Diagnose a real handoff

An engineer reports that increasing worker count improves the score on short replies and degrades long ones. They batched similar lengths together. Give a test that could falsify the weighting explanation.

<details class="check" markdown="1">
<summary>Replay the same five positions with different ownership</summary>

Compare `gradient([[0], [1, 2, 3, 4]], "tokens")` with `gradient([[1, 2, 3, 4], [0]], "tokens")`, then try `[[0, 1], [2, 3, 4]]`. All should match the unsplit reference within floating-point tolerance. Repeat with a captured real batch and fixed targets. If gradients and a complete optimiser step agree, investigate differing data order, truncation, dropout and checkpoint state before attributing the score change to weighting.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
establish a reference update on five valid tokens
accumulate uneven pieces with correct and incorrect denominators
simulate two workers that return local means
check pooled gradients and an empty piece
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import torch
from torch.nn import functional as F


def example():
    x = torch.tensor([[1., 0.], [0., 1.], [1., 1.], [1., -1.], [-1., 1.]])
    q = torch.tensor([[0.9, 0.1], [0.2, 0.8], [0.4, 0.6], [0.8, 0.2], [0.1, 0.9]])
    return x, q


def gradient(groups: list[list[int]], mode: str) -> torch.Tensor:
    x, q = example()
    total = sum(map(len, groups))
    if not total:
        raise ValueError("No answer tokens")
    w = torch.zeros(2, 2, requires_grad=True)
    for ids in groups:
        if not ids:
            continue
        logp = F.log_softmax(x[ids] @ w, dim=1)
        loss = F.kl_div(logp, q[ids], reduction="sum")
        if mode == "tokens":
            (loss / total).backward()
        else:
            (loss / (len(ids) * len(groups))).backward()
    return w.grad


if __name__ == "__main__":
    full = gradient([[0, 1, 2, 3, 4]], "tokens")
    split = [[0], [1, 2, 3, 4]]
    wrong = gradient(split, "batches")
    correct = gradient(split, "tokens")
    print(full, wrong, correct, sep="\n")
    assert not torch.allclose(wrong, full)
    torch.testing.assert_close(correct, full)
    local = [gradient([part], "tokens") for part in split]
    combined = sum(g * len(part) for g, part in zip(local, split)) / 5
    torch.testing.assert_close(combined, full)
    torch.testing.assert_close(sum(local) / 2, wrong)
    torch.testing.assert_close(gradient([[], *split], "tokens"), full)
    print("Accumulation and weighted replicas agree")
```

</div>
</div>
