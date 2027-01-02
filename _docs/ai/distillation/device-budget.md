---
title: "Project: Four Changes and a Thousand Bytes"
description: "Run a 96-row comparison of student width, distillation, low-rank adaptation, pruning and quantisation on two scanner conditions."
kind: list
level: Advanced
time: 65 min
lab: llm
requires:
  python: [numpy, torch]
prereqs:
  - /ai/distillation/handwritten-digits/
  - /ai/abliteration/fine-tuning-an-edit/
next:
  - /ai/distillation/privileged-inputs/
---

A scanner manufacturer changes the budget from 1,000 learned numbers to **1,000 bytes of model payload**. A new scanner also shifts each digit one column to the right. The team wants to distil, adapt, prune and quantise the model in one change. A single before-and-after score cannot tell them what to keep.

Download [device_grid.py](/assets/labs/llm/device_grid.py) beside [digits.py](/assets/labs/digits.py) and the archive from [the handwriting study](/ai/distillation/handwritten-digits/). Use that PyTorch and NumPy environment. The experiment uses the training archive only. Run `python device_grid.py` to check the wiring before running `python device_grid.py digits.zip > grid.txt`.

The output starts with a header. Each following line represents one combination of seed, width and four switches. The last number is a time in nanoseconds.

## Set two independent gates

The contract requires at least 550 of 600 clean images correct and at least 300 of their shifted counterparts correct. Both gates must pass for each of three seeds and the weight payload must fit. Choose these limits before inspecting the output. Reuse the old validation rows for engineering comparisons. A future release needs fresh examples from actual scanners.

Implement the shift yourself. Reshape a row of 64 measurements into eight rows of eight. Rolling the last axis wraps the last column around to the left edge. Would a misaligned scanner do that? Zero the new first column. A character touching the old right edge now loses ink. Shifting it back cannot reconstruct what fell off.

## Account for every byte

A width-12 network has two matrices. Count 64 × 12 entries in one and 12 × 10 in the other. The two biases have 12 and 10 entries. The uncompressed model needs 910 × 4 = 3,640 bytes. With signed byte weights, one float32 scale per matrix and float32 biases, calculate the new payload. Do the same for width eight.

<details class="check" markdown="1">
<summary>Check what you would have to ship</summary>

Width 12 needs 888 + 8 + 88 = 984 bytes. Width eight needs 592 + 8 + 72 = 672. The first leaves only 16 bytes for anything else if the budget later includes a header. This accounting assumes the reader already knows the shapes. It excludes preprocessing, container metadata and runtime allocations.

Removing the smallest quarter of the entries in each matrix leaves the same byte count in this dense format. A sparse format also needs a way to locate the remaining entries. Estimate whether a one-byte index beside every retained weight would save space before writing the encoder.

</details>

<details class="check" markdown="1">
<summary>Does the proposed sparse encoding help?</summary>

At width 12, pruning leaves 666 of 888 weights. Storing a byte of position and a byte of value for each costs 1,332 bytes before the scales and biases. At width eight the corresponding cost is 444 × 2 = 888 bytes, already larger than the entire 672-byte dense model. Even this optimistic count assumes that a byte can identify the position within a row and that row boundaries are free. Neither model gets smaller. The [bitmap](/ai/distillation/packing-a-student/) from the packing project would do better. One bit for each of the 888 weights takes 111 bytes, so the pruned model would need 111 + 666 + 8 + 88 = 873 bytes instead of 984.

</details>

## Let the old scanner teach the new one

Train the 96-unit teacher on clean training images. For each seed select 400 examples, keeping their order fixed across candidates. Give the initial student either hard labels or the original mixture of labels and teacher probabilities.

Keep the student frozen. Fit two small matrices to correct its **first layer**. The teacher sees a clean training image and the student sees a shifted copy of that same image. The [adapter project](/ai/abliteration/fine-tuning-an-edit/) introduced the trick of starting with zero change. This time use rank two and no geometric constraint.

```python
def adjust(net, x, guide, seed):
    torch.manual_seed(seed)
    w, bias = net[0].weight, net[0].bias
    a = torch.randn(2, 64).mul_(0.1).requires_grad_()
    b = torch.zeros(len(bias), 2, requires_grad=True)
    opt = torch.optim.Adam([a, b], lr=0.01)
    for _ in range(60):
        z = net[2](F.linear(x, w + b @ a, bias).relu())
        loss = F.kl_div(z.log_softmax(1), guide.softmax(1), reduction="batchmean")
        opt.zero_grad()
        loss.backward()
        opt.step()
    return w + (b @ a).detach()
```

For width 12 the 2 × 64 and 12 × 2 factors contain 152 trainable numbers. Their product has the same shape as the input weights. Merge the product into the base in floating point before pruning and rounding. Returning the merged weight lets the device reuse its existing architecture.

Which teacher information reaches a candidate that started on hard labels but later got an adapter? Call it a **label-trained base with teacher-guided adaptation**. It has seen the teacher. The initial training flag alone cannot identify a teacher-free pipeline.

## Build a crossed comparison

Each four-digit code switches on a particular operation. Change one bit at a time when estimating its contribution.

| Bit | Zero | One |
| --- | --- | --- |
| S | Initial training on labels | Initial training with distillation |
| A | Base weights | Merge the adapter trained on shifted images |
| P | Retain all weights | Zero the smallest quarter by magnitude per matrix |
| Q | Float32 weights | Round and store one signed byte per weight |

Two widths, sixteen settings and three seeds produce 96 rows. Stop before reading the results and predict which comparisons isolate adaptation, initial supervision and pruning. Inspect the code that checks the round trip.

```python
def compress(matrix, prune, quantise):
    w = matrix.clone()
    if prune:
        w.flatten()[w.flatten().abs().argsort()[:w.numel() // 4]] = 0
    if not quantise:
        return w, w.numel() * 4
    unit = w.abs().max().clamp_min(1e-8) / 127
    codes = (w / unit).round().clamp(-127, 127).to(torch.int8)
    restored = codes.float() * unit
    assert (restored - w).abs().max() <= unit / 2 + 1e-6
    return restored, codes.numel() + 4
```

The timing includes two ordinary dense float multiplications after decoding the stored weights. It measures one warmed CPU forward at a time. It cannot establish speed on an integer accelerator. Record the machine, thread count and spread of repeat measurements. Compare the storage and execution decisions separately.

## Read one matched comparison

Each cell contains correct clean and shifted counts out of 600. These are the width-12 results from one CPU environment.

| Setting | Seed 1 | Seed 2 | Seed 3 |
| --- | --- | --- | --- |
| 0001 | 575 / 245 | 553 / 188 | 564 / 238 |
| 1001 | 579 / 288 | 567 / 213 | 576 / 286 |
| 1101 | 485 / 383 | 480 / 317 | 520 / 375 |
| 1111 | 495 / 373 | 474 / 316 | 523 / 373 |

<details class="check" markdown="1">
<summary>Explain the failure before choosing another method</summary>

Compare 0001 with 1001. Initial distillation improved both counts on all three starts here. Compare 1001 with 1101. The adapter improved the shifted count on every start and damaged the original scanner on every start. It was trained only on shifted examples. Compare 1101 with 1111. In the dense format pruning saved no bytes, and it moved the clean result in opposite directions in seeds 1 and 2.

Read the unquantised rows too. Seed 1 with 1000 gives 579 / 287. Quantising to 1001 here moves only one net count on shifted inputs. Net counts can conceal compensating errors, so keep individual predictions when investigating a regression. The width-eight results also fail the contract. Reject all candidates in this run.

</details>

## Recover the earlier capability

**Break it on purpose.** Delete the zeroing of the wrapped column. Construct a fixture with exactly one bright cell at the right edge. The shifted image must be blank. The grid alone would not warn you. Without the zeroing its counts move by at most seven images, some up and some down. Add this test before trusting an improvement.

Now change only the adaptation data. Concatenate clean and shifted inputs and repeat the corresponding clean targets in the same order. This doubles the examples seen per update. For a matched control duplicate the shifted-only rows too. Keep the number of steps, subset and seed fixed. Decide whether to keep a single model or two separately versioned scanner profiles. Include the extra storage of serving both.

Report the full grid, the smallest acceptable model if any, one example that regressed, and a measurement needed on the physical scanner. In [the next project](/ai/distillation/privileged-inputs/) we will ask when the clean view can supply information unavailable at serving time.

<details class="check" markdown="1">
<summary>Review the mixed-input trial</summary>

Change the call to `adjust(net, torch.cat([x, shifted(x)]), guide.repeat(2, 1), seed)`. Repeating the whole table matches the two contiguous batches. Repeating each row twice would pair the wrong targets. For width 12 and setting 1101 our three clean / shifted counts were 564 / 402, 530 / 334 and 561 / 382. The second seed still misses the clean gate. Reporting just the first would reverse the decision.

</details>

<details class="check" markdown="1">
<summary>Check the scanner fixture, matched control and release decision</summary>

Put this in the main block after `torch.set_num_threads(1)`. A second row with the dot one cell earlier guards against a broken implementation that blanks every image.

```python
    edge = torch.zeros(2, 64)
    edge[0, 7] = 1
    edge[1, 6] = 1
    expected = torch.zeros_like(edge)
    expected[1, 7] = 1
    torch.testing.assert_close(shifted(edge), expected)
```

For the control, use `adjust(net, shifted(x).repeat(2, 1), guide.repeat(2, 1), seed)`. Save each grid under a different name. Width 12, setting 1101 gave 485 / 383, 480 / 317 and 520 / 375. Switching one copy back to clean images raised the clean counts at the same update size. Still, **no single setting passed all three starts** in the mixed grid. For example seed 2 missed by 20 clean images at 1101.

To find an individual regression, save `previous = predict(v).argmax(1)` when `flags == "1001"` inside `sweep`. At 1101 compute `lost = (previous == truth) & (predict(v).argmax(1) != truth)`. Print `v[lost][0].reshape(8, 8)` if any were lost. Keep the image's index in the original validation order so another person can inspect the same scan.

Two separately stored width-12 profiles would need 1,968 bytes. Even two width-eight profiles need 1,344. Under one shared 1,000-byte allowance, keep the current deployment. If each scanner stores only its own profile, qualify each against its actual input and measure the full path from capture through decoding on the device. The warmed CPU numbers cannot establish that latency.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
split training and validation rows before generating shifted copies
train baseline and distilled students at two widths
merge a low-rank correction then test pruning and rounding separately
report payload, two quality gates and warmed single-row timing per candidate
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import sys
from time import perf_counter_ns

import torch
from torch.nn import functional as F

from digits import fit, read


def shifted(x):
    z = x.reshape(-1, 8, 8).roll(1, 2)
    z[:, :, 0] = 0
    return z.flatten(1)


def adjust(net, x, guide, seed):
    torch.manual_seed(seed)
    w, bias = net[0].weight, net[0].bias
    a = torch.randn(2, 64).mul_(0.1).requires_grad_()
    b = torch.zeros(len(bias), 2, requires_grad=True)
    opt = torch.optim.Adam([a, b], lr=0.01)
    for _ in range(60):
        z = net[2](F.linear(x, w + b @ a, bias).relu())
        loss = F.kl_div(z.log_softmax(1), guide.softmax(1), reduction="batchmean")
        opt.zero_grad()
        loss.backward()
        opt.step()
    return w + (b @ a).detach()


def compress(matrix, prune, quantise):
    w = matrix.clone()
    if prune:
        w.flatten()[w.flatten().abs().argsort()[:w.numel() // 4]] = 0
    if not quantise:
        return w, w.numel() * 4
    unit = w.abs().max().clamp_min(1e-8) / 127
    codes = (w / unit).round().clamp(-127, 127).to(torch.int8)
    restored = codes.float() * unit
    assert (restored - w).abs().max() <= unit / 2 + 1e-6
    return restored, codes.numel() + 4


def sweep(x, y, v, truth, width, seed, teacher):
    order = torch.randperm(len(x), generator=torch.Generator().manual_seed(seed))[:400]
    x, y = x[order], y[order]
    guide = teacher(x)
    for soft in (False, True):
        net = fit(x, y, width, seed, guide if soft else None)
        base = net[0].weight
        merged = adjust(net, shifted(x), guide, seed)
        for adapt in (False, True):
            for prune in (False, True):
                for quantise in (False, True):
                    w, size = compress(merged if adapt else base, prune, quantise)
                    u, extra = compress(net[2].weight, prune, quantise)
                    total = size + extra + 4 * (width + 10)

                    def predict(t):
                        return F.linear(F.linear(t, w, net[0].bias).relu(), u, net[2].bias)

                    if not any([adapt, prune, quantise]):
                        torch.testing.assert_close(predict(v), net(v))
                    hits = [int((predict(t).argmax(1) == truth).sum()) for t in (v, shifted(v))]
                    for _ in range(10):
                        predict(v[:1])
                    times = []
                    for _ in range(100):
                        start = perf_counter_ns()
                        predict(v[:1])
                        times.append(perf_counter_ns() - start)
                    flags = "".join(str(int(k)) for k in (soft, adapt, prune, quantise))
                    print(seed, width, flags, total, *hits, sorted(times)[94])


if __name__ == "__main__":
    torch.set_num_threads(1)
    if len(sys.argv) == 2:
        x, y = read(sys.argv[1], "tra")
    else:
        y = torch.arange(1200) % 10
        x = F.one_hot(y, 64).float()
        print("Repeated symbols only")
    order = torch.randperm(len(y), generator=torch.Generator().manual_seed(7))
    learn, check = order[:-600], order[-600:]
    print("seed width SAPQ bytes clean shifted p95_ns")
    for seed in (1, 2, 3):
        teacher = fit(x[learn], y[learn], 96, seed)
        for width in (8, 12):
            sweep(x[learn], y[learn], x[check], y[check], width, seed, teacher)
```

</div>
</div>
