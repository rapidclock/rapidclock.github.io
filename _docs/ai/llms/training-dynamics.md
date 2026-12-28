---
title: "Optimisation and Training Dynamics"
description: "Follow one AdamW update, tune a transformer at a fixed token budget and find out how a run with clipped gradients still went wrong."
level: Advanced
time: 74 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/llms/model-pre-training/
  - /ai/llms/advanced-pre-training/
next:
  - /ai/llms/synthetic-data/
  - /ai/capstone/pre-training/
papers:
  - kingma-2014
  - yang-2022
---

## The problem

Two copies of our [weather model](/ai/llms/model-pre-training/#lab-3-can-you-trust-a-packed-batch) read the same 256 draws from twelve training reports in the same order. Both clip the gradient at 1. Both start with a gradient of length 1.393. After one update the first model scores **5.713** on validation and the second already scores **4.390**. Lower is better.

You have time to keep one job running. The second looks promising. But look at the matrix that turns hidden states into predictions. In one step its change was **118%** of the size of the original matrix. By the end this model scores 2.081, while the slow starter reaches 0.186.

How did the second model take such a large step with a speed limit in place, and what could you measure early enough to act?

## Building the idea

**Start with the [packed-batch lab](/ai/llms/model-pre-training/#lab-3-can-you-trust-a-packed-batch).** Its twelve training reports and four validation reports stay fixed. Our first question concerns the **optimiser**, the rule for converting gradients into changes to the parameters. We will change its settings while freezing the data. The Chicago and prose workshops at the bottom are return visits in the [experiment sequence](/ai/llms/#follow-the-pre-training-experiments).

Keep three kinds of number apart. A **parameter** is learned, such as one connection in the output matrix. A **hyperparameter** is a choice you make, such as a peak learning rate. The **optimiser state** is the accumulated history used to make the next change. Loading the parameter without that history is enough to make the same prediction immediately. The very next update can be different.

### Step 1: Separate the slope from the step

Imagine a single weight of 2. Increasing it a little would increase the loss. The gradient is +0.2. Ordinary gradient descent at a **learning rate** of 0.01 subtracts 0.002. Change the slope to +2 and you move ten times as far.

**Adam** asks two questions for each weight. Which way have the slopes usually pointed? How big have they been, even when the signs disagree? Start two memories at zero. For gradient `g` on update `t` the default calculation is

```text
m = 0.9   × old m + 0.1   × g
v = 0.999 × old v + 0.001 × g²
direction = (m / (1 − 0.9ᵗ)) / (√(v / (1 − 0.999ᵗ)) + 0.00000001)
```

The divisions inside the calculation correct for starting with zeros. On step one, `m = 0.02` and `v = 0.00004`. Correcting them gives 0.2 and 0.04. The resulting direction is almost exactly +1. Try it again with +2. Now clip that +2 to +1 and repeat. All three steps are essentially the same size. The tiny constant matters for gradients very close to zero.

**AdamW** also shrinks a weight by a fraction equal to rate times decay. At decay 0.1, the first weight becomes `2 − 0.01 × (1 + 0.1 × 2) = 1.988`. Adding a penalty to the gradient before Adam would put it into both memories. Keeping it separate makes the amount of shrinkage easier to reason about. The visual uses 0.1. Our transformer uses PyTorch's default 0.01 on every parameter for simplicity. Production recipes often exclude biases and normalisation scales. Check which tensors actually belong to each optimiser group, especially if embeddings and the output layer share weights.

Now suppose the first two gradients are +0.2 and the third is −2. Before the reversal, `m = 0.038`. Afterwards it is −0.1658. The next ordinary +0.2 leaves it at −0.12922. For a while the optimiser can keep moving against the latest evidence. The second memory keeps a record of that large square even longer.

<details class="check" markdown="1">
<summary>How did we get the powers of 0.9 and 0.999? Work through a second step.</summary>

Keep the gradient at +0.2. At step two the first memory contains `0.9 × 0.02 + 0.1 × 0.2 = 0.038`. The two observations received weights 0.09 and 0.1. Together they received 0.19, exactly `1 − 0.9²`. Dividing by 0.19 recovers 0.2. The missing 0.81 is the weight still attached to the initial zero.

Similarly `v = 0.999 × 0.00004 + 0.001 × 0.04 = 0.00007996`. Divide by `1 − 0.999² = 0.001999` and you get 0.04. The square root returns to the units of a gradient. This second memory tracks **squares**, including the contribution from the mean. It is different from variance, which measures spread *around* the mean. Here the gradient never varies but its square is still 0.04.

The correction removes the initial zero's weight. If the data suddenly changes it does not erase the old observations. This is why the step counter and both memories belong together in a checkpoint.

</details>

### Step 2: Measure what changed

A **norm** measures the size of an array. Square every entry, add the squares, then take the square root. A gradient with entries 3 and 4 has norm 5. Global **gradient clipping** at 1 multiplies every gradient in the model by 1/5. This keeps one unusual batch from dominating the memories. AdamW still transforms those gradients.

Measure the **update ratio** for a matrix by dividing the norm of the actual change by the norm of the old weights. If the old weights are 3 and 4 and the change is 0.03 and 0.04, the ratio is 0.05/5, or 1%. It includes decay and any adaptive scaling. Many tiny weights can each move a long way relative to their starting values on Adam's first step.

Log this per layer. One giant embedding table can hide an unstable projection in a network average. For a zero-initialised layer, record the absolute size until the denominator is meaningful. Compare the same layer at nearby times and against a healthy run. A universal threshold would flag legitimate changes in small new layers.

### Step 3: Decide how long a memory lasts

How much of an old observation remains after ten updates? The first memory retains `0.9¹⁰ ≈ 35%` of its old value. The second retains about 99%. With coefficient β the **half-life** is `log(0.5) / log(β)` updates. At 0.999 that is about 693 updates. The second moment can lag a rapid change in the data. A smaller β reacts faster and gives a noisier denominator.

Suppose each update scores 1,000 targets. Now each scores 4,000. The same β remembers four times as much text. To preserve the discount over the same amount of text, try `0.999⁴ ≈ 0.996006` at the larger batch. This matches one decay factor only. The square of a mean gradient differs from the mean of the squares. Treat this as a candidate for a pilot.

The same bookkeeping applies to weight decay. Ignoring gradients, two steps at rate 0.01 and decay 0.1 leave `0.999²` of the weight. One step leaves 0.999. Even with the same tokens and the same printed hyperparameters, changing the batch changes the cumulative shrinkage.

### Step 4: Find where a bigger batch stops helping

At a frozen checkpoint compute four independent, equally sized microbatch gradients for one weight. Suppose you see 3, −1, 3, −1. Their mean is 1. Each differs from it by 2. In a population where these two outcomes are equally likely the variance is 4. Averaging four independent draws reduces that variance to 1. The typical noise is now as large as the signal.

For vectors, replace squared differences with squared norms. The simple **gradient noise scale** is the sum of the coordinate variances divided by the squared norm of the true mean. Here it is four microbatches. Here is a way to estimate it when the true mean is unknown.

1. Keep weights fixed. Collect `k` independent mean gradients on equal-sized groups of `b` targets, before clipping. Disable dropout to isolate data noise. Take their average `G`.
2. Let `S` be the sum of the squared distances from `G` divided by `k − 1`. The estimated noise in the average is `S / k`. Subtract it from `||G||²` to estimate squared signal.
3. For positive signal, estimate the scale in targets as `b × S / signal`. If the signal estimate is zero or negative, collect more groups. With our four observations, `S = 16/3` and `1 − S/4` is negative. Even a tidy sample can be too small.
4. Repeat at early, middle and late checkpoints. Tokens from one document are correlated. Sample independent documents and report the grouping. You can accumulate the sum of gradients and the sum of their squared norms without storing every vector.

**Why subtract anything from the measured signal?** Even when two equally likely slopes are +1 and −1, the true mean is zero but a sample of two can give an average of +1, 0, 0 or −1. Squaring those averages gives 1, 0, 0 and 1, with mean 0.5. All of that apparent power came from sampling noise. The `S / k` term estimates just this contribution. A negative corrected estimate is a warning about evidence, not a negative physical variance.

For a positive example take four gradients 2, 4, 2, 4 from groups of 32 targets. The sample mean is 3, `S = 4/3` and the corrected signal is `9 − 1/3 = 26/3`. The scale estimate is `32 × 4/26 ≈ 4.9` targets. We never observed a batch that small. The defensible next step is to measure smaller groups with the same sampling rule before trusting that extrapolation.

The practical **critical batch size** is where increasing the batch starts giving much less reduction in the number of updates needed to reach a target loss. The [noise-scale study](https://arxiv.org/abs/1812.06162) gives a useful starting intuition. Curvature, adaptive updates and correlated examples can move that point. Measure it by sweeping batch sizes, retuning the rate at each and recording updates, targets and seconds to a preselected validation threshold. Mark runs that never reach it. A faster machine can favour a different choice even on exactly the same data.

### Step 5: Give the run a clock

Our 128 packs contain 5,232 scored targets. With one pack per update we take 128 steps. With four we take 32. A fixed 16-step warmup would occupy about an eighth of one run and half of the other.

Use cumulative scored targets instead. In **warmup** raise the rate linearly to its peak over 654 targets. The first pack has 38 targets. At a peak of 0.006 the first rate is `0.006 × 38/654 ≈ 0.000349`. Hold until 3,924 targets. During the final quarter reduce the rate linearly to a tenth of peak. These are choices to test. The code samples the schedule at the end of each batch, so larger batches take coarser steps.

Warmup limits how far the first few noisy estimates can move a newly initialised network. A **cooldown** reduces the size of the fluctuations near the end. Compare with cosine decay, which uses a smooth half-wave from peak to floor over the chosen decay interval. If the end date is uncertain, keep a stable section, save full checkpoints and try several cooldown lengths from one checkpoint. A comparison at a common end token count needs a branch that stays at peak for the extra time before a shorter cooldown.

## What people get wrong

- **“Clipped at one means no weight can move very far.”** Inspect the actual change after the optimiser and compare with the old scale.
- **“Four times the batch requires four times the rate.”** This assumes four successive gradients along a changing path add up like four gradients at one point.
- **“The loss spike must be a bad document.”** Replay that batch and an ordinary one from the same preceding checkpoint. If both fail, inspect state and arithmetic.
- **“The warmup fixed it because fewer steps clipped.”** In the experiment below the rescued high-rate run clips more often.

## Try it yourself

{% include viz.html type="adam-history" %}

1. Set **Update** to 1. Verify the weight of 1.988. Advance to 3 and then 4. At 4 the gradient is positive. Which sign does the Adam direction have?
2. Set **Clip at** to 0.2 and compare update 4. Work out whether one opposite gradient can reverse two earlier ones now.
3. Set **Warmup steps** to 10. The first rate is 0.001. Compare the direction and weight at update 4 with warmup at zero. Here we replay a fixed gradient sequence. In a network, moving to different weights changes future gradients too.

## Build it by hand

Save [packed_pretrain.py](/assets/labs/packed_pretrain.py) and [training_dynamics.py](/assets/labs/training_dynamics.py) together. Use Python 3.10+ and [PyTorch 2.6+ on CPU or GPU](/ai/llms/model-pre-training/#lab-3-can-you-trust-a-packed-batch). The second download is complete. Run the first command alone and read its first row. The second command changes both the peak rate and warmup to produce a failure. The third runs a comparison across 18 settings and initialisations. If rebuilding the file, use the imports and command-line wrapper under [In code](#in-code).

```bash
python training_dynamics.py --trace
python training_dynamics.py --trace --peak 0.12 --warmup 0
python training_dynamics.py
```

### Read a trace without guessing the units

A **seed** is a starting value for a random number generator. The network seed chooses initial weights. A separate seed, 42, fixes which reports arrive. A **pilot** is a short trial you can afford to repeat. A **sweep** runs a set of pilots with different choices. This program makes 128 packs with two reports per pack. Repeated draws explain why a small archive can supply 256 reports. One pack per update means 128 changes to the weights.

| Trace field | How to read the first normal step |
| --- | --- |
| `targets` | 38 answers have been scored, including ends and excluding positions marked to skip |
| `rate` | The actual learning rate at this point in warmup, about 0.00035 |
| `norm` | Length of the whole gradient **before** clipping, 1.393 |
| `move` | Relative change in just the output matrix **after** the update, 0.0034 or 0.34% |
| `entropy` and `rms` | Concentration of attention and the size of intermediate values on a fixed example, measured in Build 3 |
| `validation` | Mean loss on all valid targets of the four held-out reports **after** this step, in nats |

The summary at the end has a different header. `clipped` is the fraction of steps exceeding the threshold, `max_move` is the largest observed output ratio and `weather` isolates just the first byte of the condition. A model can improve `validation` by getting better at spelling `reports`. Check `weather` separately.

### Build 1: Freeze the reading order

```python
def stream(device):
    train, valid = data(None, device=device)
    rng = torch.Generator().manual_seed(42)
    pairs = torch.randint(len(train), (128, 2), generator=rng).tolist()
    packs = [pack([train[i], train[j]], device) for i, j in pairs]
    return packs, valid
```

This generator controls only the document order. Changing the network seed changes the initial weights. It leaves all pairs in place, including repeats. Keep the pack boundaries fixed so each update changes in size only through the number of packs contributing gradients.

### Build 2: Schedule one optimiser step

```python
def schedule(progress, warmup):
    if progress < warmup:
        return progress / warmup
    return max(0.1, 1 - 3.6 * max(0, progress - 0.75))
```

The last quarter must lose 0.9 of the peak. That gives the slope `0.9 / 0.25 = 3.6`. For each update, count valid targets across all its packs and divide the loss sums by that total. Call the optimiser once.

```python
targets = sum(sizes[i:i + batch])
seen += targets
rate = peak * schedule(seen / total, warmup)
opt.param_groups[0]["lr"] = rate
gradients(model, packs[i:i + batch], targets)
norm = clip_grad_norm_(model.parameters(), 1.0, error_if_nonfinite=True)
before = weight.detach().clone()
opt.step()
move = (weight.detach() - before).norm() / before.norm()
```

The returned norm is the value **before** clipping. Detaching stops gradient tracking. Cloning preserves the old numbers when the optimiser writes into the same memory.

### Build 3: Look inside the failing model

```python
@torch.no_grad()
def probe(model, report):
    x, weights, v = model.attention(*report[:3])
    row = weights[len("east reports ")]
    entropy = -(row * row.clamp_min(1e-30).log()).sum()
    residual = x + model.out(weights @ v)
    return entropy.item(), residual.square().mean().sqrt().item()
```

Always give the probe the same validation report. The row predicting the first weather byte can attend to 14 positions including the start marker. **Attention entropy** measures how spread out that row is. Equal attention gives `ln(14) ≈ 2.639` nats. All attention on one position gives zero. The small floor inside the log keeps a masked zero from producing an undefined product. **Root mean square** (RMS) measures the typical size of a number in the residual stream after adding attention, before the next normalisation. Compare this with the output weight ratio to see whether other parts of the model are changing too.

### Check it

- Expect 38 targets on the first step, then 5,232 overall. Check that both batch sizes finish on exactly the same reports.
- **Break it on purpose.** Replace `weight.detach().clone()` with `weight.detach()`. The two tensors now share storage. Every measured move becomes zero while the model keeps learning. Restore the clone.
- Run the sweep without flags. For each seed there should be two batch sizes times three peak rates. Append `--device cpu` for the reference backend. A single pilot accepts `--seed`, `--batch`, `--peak` and `--warmup`.

### Take it further

1. Separate high rate from missing warmup. Complete the two missing cells of the experiment in **The problem**.
2. A colleague wants the best weather score at any of the six settings. Choose using all three seeds and check the cost in overall validation loss.
3. The stream seed was fixed. Design a second test for sensitivity to order.

<details class="check" markdown="1">
<summary>Hints and solutions</summary>

1. Run `--trace --warmup 0` and `--trace --peak 0.12`. Compare rates within each warmup condition. The table below shows a much larger warmup effect at the higher peak.
2. Average the weather column within settings. Four packs at 0.012 win this comparison. Overall loss is roughly 0.288 against 0.189 for one pack at 0.012. Neither beats the uniform weather guess.
3. Generate the 128 pairs once, then permute their rows with a separate seeded generator. Reuse each permutation for every recipe. Changing the draw seed alone also changes which reports are repeated. Record effects separately for each order and initialisation.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
for each initialisation, batch size and peak rate:
    reset model and optimiser, replay the same packs
    for each group of packs:
        set the rate from cumulative target count
        accumulate, measure and clip the combined gradient
        save the old output matrix, step once and compare
        optionally inspect a fixed attention row and residual
    score all targets and the weather byte separately
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Save alongside packed_pretrain.py. Run with --trace to inspect a single pilot."""
import argparse
from time import perf_counter

import torch
from torch.nn.utils import clip_grad_norm_

from packed_pretrain import (choose_device, count, data, device_arg, evaluate,
                             fresh, gradients, pack, weather_loss)


def stream(device):
    train, valid = data(None, device=device)
    rng = torch.Generator().manual_seed(42)
    pairs = torch.randint(len(train), (128, 2), generator=rng).tolist()
    packs = [pack([train[i], train[j]], device) for i, j in pairs]
    return packs, valid


def schedule(progress, warmup):
    if progress < warmup:
        return progress / warmup
    return max(0.1, 1 - 3.6 * max(0, progress - 0.75))


@torch.no_grad()
def probe(model, report):
    x, weights, v = model.attention(*report[:3])
    row = weights[len("east reports ")]
    entropy = -(row * row.clamp_min(1e-30).log()).sum()
    residual = x + model.out(weights @ v)
    return entropy.item(), residual.square().mean().sqrt().item()


def pilot(device, seed, batch, peak, warmup, trace=False):
    torch.manual_seed(seed)
    model, opt = fresh(device)
    packs, valid = stream(device)
    sizes = list(map(count, packs))
    total = sum(sizes)
    seen = 0
    norms, moves = [], []
    weight = model.read[-1].weight
    if device != "cpu":
        getattr(torch, device).synchronize()
    start = perf_counter()
    for i in range(0, len(packs), batch):
        targets = sum(sizes[i:i + batch])
        seen += targets
        rate = peak * schedule(seen / total, warmup)
        opt.param_groups[0]["lr"] = rate
        gradients(model, packs[i:i + batch], targets)
        norm = clip_grad_norm_(model.parameters(), 1.0, error_if_nonfinite=True)
        before = weight.detach().clone()
        opt.step()
        move = (weight.detach() - before).norm() / before.norm()
        norms.append(norm)
        moves.append(move)
        if trace and (i == 0 or (i + batch) % 16 == 0):
            entropy, rms = probe(model, valid[0])
            print(f"{seen:5}  {rate:.5f}  {norm:.3f}  {move:.4f}  {entropy:.3f}  {rms:.2f}  {evaluate(model, valid):.3f}")
    if device != "cpu":
        getattr(torch, device).synchronize()
    elapsed = perf_counter() - start
    clipped = (torch.stack(norms) > 1).float().mean()
    largest = torch.stack(moves).max()
    if trace:
        print("seed packs peak targets steps clipped max_move validation weather time")
    print(f"{seed}  {batch}  {peak:.3f}  {seen}  {len(norms):3}  {clipped:.2f}  "
          f"{largest:.3f}  {evaluate(model, valid):.3f}  {weather_loss(model, valid):.3f}"
          f"  {elapsed:.3f}s")


def main():
    parser = argparse.ArgumentParser()
    device_arg(parser)
    parser.add_argument("--trace", action="store_true")
    parser.add_argument("--seed", type=int, help="Single pilot seed")
    parser.add_argument("--batch", type=int, choices=[1, 2, 4, 8], help="Packs per update for a single pilot")
    parser.add_argument("--peak", type=float, help="Peak rate for a single pilot")
    parser.add_argument("--warmup", type=float, default=0.125)
    args = parser.parse_args()
    if not 0 <= args.warmup <= 0.75 or (args.peak is not None and args.peak <= 0):
        parser.error("Use a positive peak and a warmup fraction between 0 and 0.75")
    torch.set_num_threads(1)
    device = choose_device(args.device)
    print("Device:", device)
    if args.trace or any(x is not None for x in (args.seed, args.peak, args.batch)):
        print("targets rate norm move entropy rms validation")
        pilot(device, args.seed or 0, args.batch or 1, args.peak or 0.006, args.warmup, True)
    else:
        print("seed packs peak targets steps clipped max_move validation weather time")
        for seed in range(3):
            for batch in (1, 4):
                for peak in (0.003, 0.006, 0.012):
                    pilot(device, seed, batch, peak, args.warmup)


if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### “Both runs look fine after the first step”

Here are the CPU traces for seed 0, one pack per step. Values are rounded. Hardware, PyTorch version and parallel reductions can change them, particularly in the unstable run.

| Peak | Warmup share | First move | First validation | Steps clipped | Final validation |
| --- | --- | --- | --- | --- | --- |
| 0.006 | 12.5% | 0.0034 | 5.713 | 20% | 0.186 |
| 0.006 | 0% | 0.0592 | 5.444 | 13% | 0.192 |
| 0.120 | 12.5% | 0.0688 | 5.400 | 52% | 0.237 |
| 0.120 | 0% | 1.1849 | 4.390 | 24% | 2.081 |

By target 640 the first run has attention entropy 2.212 and residual RMS 1.70. In the last they are effectively zero and 22.40 respectively. By 1,297 targets the latter RMS exceeds 72. Compare the first two rows at the lower rate, then the last two at the higher rate. Warmup makes a large difference at peak 0.120 and very little at 0.006. The 52% clipping rate is a reason to investigate. Using it alone to reject runs would favour the failed run over the rescued one.

**Work the comparison.** At peak 0.006, warmup reduces final loss by `0.192 − 0.186 = 0.006`. At peak 0.120, it reduces it by `2.081 − 0.237 = 1.844`. The difference between those two effects is 1.838 nats. This is an **interaction**. A conclusion about warmup depends on the rate used to test it. The original two runs changed both settings, so they could raise this question but could not answer it alone. Repeat the four combinations across seeds before transferring the finding.

A concentrated attention head may be doing something useful, such as copying a name. Inspect several examples and layers at matched lengths. If many heads sharpen together, inspect query and key norms and the spread of the permitted attention scores. Large dot products can saturate softmax and leave hardly any gradient for losing positions. Try a lower rate first. Then test [query and key normalisation](/ai/frontier/modern-transformer-stack/) in a separate branch. Keep the raw scores and entropy by head so you can test that explanation.

Another alarm is a growing output score scale. Add 100 to every logit. Softmax probabilities and ordinary cross-entropy stay the same, but the log of the sum of exponentials rises by 100. A small **z-loss** penalty on the square of this log normaliser discourages that drift. Compute it with stable `logsumexp` in full precision on scored positions. Log ordinary loss separately. The [PaLM report](https://arxiv.org/abs/2204.02311) describes this regulariser. It addresses the output distribution. It cannot directly repair a broken attention mask.

### “The larger batch runs faster but learns less”

The sweep gives these mean losses over seeds 0, 1 and 2, rounded from the printed rows. Each row spent 5,232 targets.

| Packs per step | Peak | Steps | All targets | Weather |
| --- | --- | --- | --- | --- |
| 1 | 0.003 | 128 | 0.291 | 2.038 |
| 1 | 0.006 | 128 | 0.201 | 2.025 |
| 1 | 0.012 | 128 | 0.189 | 2.145 |
| 4 | 0.003 | 32 | 1.905 | 3.195 |
| 4 | 0.006 | 32 | 0.820 | 2.646 |
| 4 | 0.012 | 32 | 0.288 | 1.778 |

At 0.003, grouping packs costs 96 updates. Retuning recovers much of the loss. At 0.012 the four-pack weather scores are 1.784, 1.709 and 1.840. All exceed the 1.386 cost of assigning equal probability to the four weather initials. A better optimiser cannot supply the held-out station associations. Revisit [what the data contains](/ai/llms/synthetic-data/) before increasing the budget.

For a GPU benchmark, first warm the device with a throwaway trial. Use the sweep without trace logging, repeat in different orders and report median seconds to a quality threshold. GPU operations queue asynchronously. The code waits before starting and stopping the clock. Its timer includes clipping and measuring changes but excludes packing and final evaluation. It accumulates packs sequentially. To test hardware utilisation, also batch equal-length packs along a new dimension, use batched attention with a separate mask per pack and check against the [reference gradients](/ai/llms/model-pre-training/#lab-3-can-you-trust-a-packed-batch). Measure peak memory and time including data loading separately.

### “Would the same batch size make sense later?”

Try a measurement on the three 17-byte training reports. Each has 18 targets. Imagine sampling one whole report uniformly, with replacement. Because we can enumerate this tiny population, we know its mean gradient exactly. Divide the sum of squared distances by three here. The earlier sample correction applies when we have only a sample of a larger population.

<details class="check" markdown="1">
<summary>Run the gradient measurement before training, halfway through and at the end</summary>

In a separate file next to the other two, import the functions with `from training_dynamics import *` for this exercise. Then paste the block below. Each measurement overwrites gradient buffers but leaves weights and optimiser state alone. The next training step clears the gradients.

```python
# Goes below the program from "In code".
def noise(model, reports):
    grads = []
    for report in reports:
        gradients(model, [report])
        grads.append(torch.cat([p.grad.flatten() for p in model.parameters()]))
    g = torch.stack(grads)
    centre = g.mean(0)
    variance = (g - centre).square().sum() / len(g)
    signal = centre.square().sum()
    return (variance / signal).item()


if __name__ == "__main__":
    torch.set_num_threads(1)
    torch.manual_seed(0)
    device = choose_device("auto")
    model, opt = fresh(device)
    train, _ = data(None)
    reports = [pack([s], device) for s in train if len(s.encode()) == 17]
    packs, _ = stream(device)
    total = sum(map(count, packs))
    seen = 0
    print(len(reports), count(reports[0]))
    print(0, round(noise(model, reports), 2))
    for step, batch in enumerate(packs, 1):
        seen += count(batch)
        opt.param_groups[0]["lr"] = 0.006 * schedule(seen / total, 0.125)
        gradients(model, [batch])
        clip_grad_norm_(model.parameters(), 1.0, error_if_nonfinite=True)
        opt.step()
        if step in (64, 128):
            print(step, round(noise(model, reports), 2))
```

At seed 0 on CPU the scale in reports was 0.17 initially, 1.74 at step 64 and 1.88 at step 128. Early on, even one report had less noise power than squared signal. Late in this run, averaging two independent draws would bring the ratio just below one. Try the other seeds. Inspect numerator and denominator to distinguish noisier examples from a shrinking common direction.

</details>

This estimate applies to a narrow length group. Extending it to the whole corpus requires handling different numbers of targets and how the loader samples them. Use it to propose a batch-size experiment, then compare time and tokens to the same quality threshold.

### “It only fails in low precision”

Save the failing batch IDs and restore the last healthy checkpoint, including optimiser, scheduler and random state. Compare the same next update in full precision and in the failing mode. Locate the first non-finite values in inputs, scores, loss, gradients and optimiser state in that order. For scaled FP16 training, accumulate with one scale, unscale once, check and clip, then step through the scaler. Log skipped steps. Track tokens read separately from tokens used in successful updates. If the rate clock advances on skipped steps you can spend warmup without training. BF16 has a wider exponent range and still rounds small changes. Keep sensitive reductions and optimiser state in full precision when diagnosing. The [mixed precision examples](https://docs.pytorch.org/docs/stable/notes/amp_examples.html) show the order of operations.

A useful 2026 case is [Nemotron 3 Super’s four-bit run](/ai/llms/advanced-pre-training/#get-to-four-bits-in-stages). Count exactly zero gradients by layer and compare the same batch against a higher-precision branch. In a sparse model, separate experts that received no tokens from active experts. A zero from an idle expert is expected. New zeros concentrated in active channels after a precision change deserve a closer look.

**Decision before changing the data.** You can now explain why the fastest first drop was misleading and why even the best weather column lost to an equal four-way guess. [Build a synthetic archive](/ai/llms/synthetic-data/) next. You will know in advance which examples are missing, so you can test whether adding verified data repairs a particular mistake. Return below after [Lab 5](/ai/llms/advanced-pre-training/#lab-5-how-much-model-can-you-afford).

## Workshop: Change one set of weights

Suppose the model almost fits on your laptop. AdamW's state pushes it over the limit. You could shrink the model, store less history, or change what the optimiser does to each matrix. Which option would you investigate first?

Use the [station files from Lab 4](/ai/llms/model-pre-training/#lab-4-what-did-the-model-learn-from-six-winters) and <a href="/assets/labs/optimiser_pilot.py" download>optimiser_pilot.py</a>. Run the following commands in that directory. They support the same `--device` choices. The first compares update rules. The second changes the network width.

```bash
python optimiser_pilot.py
python optimiser_pilot.py --transfer
```

### Identify exactly which parameters change hands

Open `partition`. The width-32 decoder has 31,586 parameters. Only four hidden matrices change optimiser in the first experiment. Write down their shapes before opening the table. PyTorch stores each linear map with the output dimension first.

| Matrix | Shape | Entries |
| --- | --- | --- |
| Combined queries, keys and values | 96 × 32 | 3,072 |
| Attention output | 32 × 32 | 1,024 |
| Feed-forward expansion | 128 × 32 | 4,096 |
| Feed-forward contraction | 32 × 128 | 4,096 |

The remaining 19,298 parameters keep AdamW at 0.006. This includes token and position embeddings and the vocabulary projection. Selecting every two-dimensional parameter would accidentally change all three. Every parameter belongs to one optimiser. Clear gradients once, differentiate one common loss, clip the joint gradient once, then step both optimisers. A production checkpoint needs both sets of state.

Each candidate gets the same first 80 batches, 14,720 targets, three rate choices and three initialisations. Here rates are constant and weight decay is zero for every method. This removes differences in shrinkage. AdamW with zero decay behaves like Adam. This experiment answers a narrower question than “which complete training recipe is best?” The earlier warmup runs have different schedules.

### Work out what each method remembers

**Stochastic gradient descent (SGD) with momentum.** Stochastic means each update uses a sampled batch as an estimate of the full gradient. Momentum carries part of earlier updates forward. With gradient +2 and velocity initially zero, set `velocity = 0.9 × velocity + gradient`. The first velocity is 2. A new gradient of −1 leaves +0.8. Multiply by the learning rate and subtract. There is one memory per entry. In a direction where gradients usually agree this can build speed. A single large coordinate can still dominate. Draw ten +2 updates and compare the tenth velocity with the first before borrowing a learning rate from Adam.

**AdamW.** Reuse the two memories from Step 1. In these four matrices, 12,288 entries times two memories times four bytes gives 98,304 bytes. PyTorch also holds a scalar step counter for each of the four matrices. Check the output of `trial` for the difference.

**Adafactor.** How much detail do we need about the typical squared gradient? Instead of remembering each square in a large matrix, keep one mean per row and one per column. The [Adafactor paper](https://arxiv.org/abs/1804.04235) derives a non-negative approximation. For a single update start with this matrix of squared gradients.

```text
squares          row means      reconstructed squares
 1   9               5                 5   5
 9   1               5                 5   5
column means 5, 5        overall mean 5
```

Reconstruct an entry by multiplying its row and column means and dividing by the overall mean. Every entry becomes 5. The row and column averages survive. The diagonal pattern vanishes. Dividing gradients of magnitudes 1 and 3 by √5 gives about 0.447 and 1.342 before any further scaling. Adam's first adaptive direction would give magnitudes close to 1 for both.

For the expansion matrix the estimate stores 128 + 32 numbers instead of 4,096. Across all four maps that is 512 numbers plus four counters. The [PyTorch implementation](https://docs.pytorch.org/docs/stable/generated/torch.optim.Adafactor.html) also uses a time-dependent second moment, clips the RMS of the proposed update and scales the step using parameter size. Its rate is capped by an inverse square root of step count. Comparing only the printed learning rates would miss those differences. The implementation can still materialise a full temporary matrix.

**Muon.** Consider a momentum matrix with diagonal entries 10 and 1 and zeros elsewhere. It stretches one input direction ten times as much as the other. The ideal orthogonal factor would stretch both by one. In the workshop, `orthogonalise` divides by the matrix norm, then performs five polynomial iterations. For a diagonal matrix each diagonal entry follows this scalar rule.

```text
x ← 3.4445x − 4.775x³ + 2.0315x⁵
```

Start from `10/√101` and `1/√101`. After five rounds the program gives about 0.7020 and 0.7087. They are nearly equal and neither is 1. This finite approximation trades accuracy for a small number of matrix products. For a general matrix the powers must act on its directions. Cubing each entry separately would give a different answer.

Trace the line `a = x @ x.T`. If the matrix is 128 by 32, first transpose so this intermediate is 32 by 32. The subsequent products with x apply the polynomial to the singular values, the stretch factors along perpendicular directions. Transpose the result back. In `step`, `m.lerp_(p.grad, 0.05)` keeps 95% of the old momentum and adds 5% of the new gradient. The next line combines 5% of the gradient with 95% of the updated momentum. This Nesterov-style combination gives the newest evidence a direct contribution as well as its effect on the memory. Finally scale the rate by `√max(1, rows/columns)`. Check which of the four maps receives twice the nominal rate. The weights themselves are never forced to be orthogonal.

This teaching implementation uses float32 and a single combined query-key-value matrix. Splitting that matrix into three before orthogonalisation changes the result. Test that choice separately. With sharded matrices, doing the transformation on a local slice can also change the direction. Measure the cost of assembling the matrix or using a distributed implementation.

### Make the choice under a memory constraint

Here is the best **mean** validation loss within each three-rate grid on CPU. Pick the rate using the mean, then retain all three scores at that rate. Choosing each seed's best rate separately would overstate what one deployable setting achieved.

| Hidden update | Rates tried | Selected | Seed 0 | Seed 1 | Seed 2 | Mean | Hidden state bytes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Momentum SGD | .03, .1, .3 | .03 | .854 | .833 | .790 | .826 | 49,152 |
| AdamW | .003, .01, .03 | .003 | .834 | .816 | .808 | .819 | 98,320 |
| Adafactor | .01, .03, .1 | .1 | .840 | .785 | .797 | .807 | 2,064 |
| Muon | .01, .03, .1 | .01 | .848 | .813 | .797 | .819 | 49,152 |

If the shortfall is 60,000 bytes of persistent state, only Adafactor frees enough of these four matrices. If the allocation fails while constructing attention scores, this table alone cannot tell you whether the change fits. Measure peak allocated memory across forward, backward and the first optimiser step, after starting each candidate in a fresh process. Include the common AdamW group, gradients, activations and temporary buffers.

The loss gap between Adafactor and AdamW is about 0.012. Adafactor loses on seed 0. All four selected rates lie at a search boundary. Extend each grid in the winning direction before claiming superiority. Compare time to a predeclared target on a longer stream with a tuned warmup. In particular, the five matrix iterations in Muon and the reductions in Adafactor have different costs on different devices.

### Transfer the learning rate before seeing the large run

Use `--transfer`. Commit to a rate from width 16 before reading the rows for widths 32 and 64. This time both branches use AdamW with no decay and a constant rate. Both start with zero linear biases and a zero output projection. At the first backward pass the hidden layers receive zero gradient through that projection. At the second they can receive signal. Compare the two width-16 rows at each rate. If they disagree, fix your control first.

**Why should width affect a rate?** Imagine four incoming features all equal to 1. Raising every connection by 0.01 raises the output by 0.04. With sixteen such features the same per-connection step raises it by 0.16. To keep the total at 0.04 you would use 0.0025. If the contributions cancelled randomly, you would get a different scaling rule. The transfer experiment asks whether coordinated changes of scale let a useful small-model setting remain useful when the network widens.

Let `r = width / 16`. The program implements a restricted **maximal update parametrisation (µP)** experiment for this particular one-head architecture. Input embeddings already have width-independent initial scale. The hidden linear maps already scale initial weights by inverse square root of input width. Three further changes act together.

1. Divide the hidden-matrix Adam learning rate by r. An aligned change from r times as many inputs could otherwise add up to r times the change in one feature.
2. Divide the normalised features going into the readout by r. The readout has a fixed vocabulary dimension. Leave its optimiser rate and those of embeddings, normalisation parameters and biases at the base rate.
3. Divide attention dot products by `width / √16` instead of `√width`. Both divisors start at four. At width 64 they become 16 and eight respectively. The first grows linearly with width to account for learned alignment between query and key coordinates.

At base rate 0.03, what rate reaches the hidden matrices at width 64? It is 0.0075. In the standard control all groups stay at 0.03. Keep the number of heads, depth, sequence length, optimiser, batches and step count fixed. Compute cost now varies deliberately. For other architectures use the reference implementation below. In this demo the readout hook and attention divisor are configuration. A weights-only save will lose that behaviour unless you recreate it.

| Width | Standard loss at .03 | µP loss at .03 | Standard mean absolute logit at step 16 | µP mean absolute logit at step 16 |
| --- | --- | --- | --- | --- |
| 16 | 0.825 | 0.825 | 4.144 | 4.144 |
| 32 | 0.779 | 0.820 | 6.461 | 4.060 |
| 64 | 0.783 | 0.830 | 11.771 | 4.202 |

The last two columns measure the same first batch after 16 updates, averaged over seeds. The µP branch keeps the output scale much steadier. The standard model has lower mean loss at both larger widths. These observations can coexist. On the tested grid, 0.03 wins at all widths in **both** branches. Neither method proves superior rate transfer from a grid whose best rate is always the largest available.

**Design the next check.** Extend the upper end cautiously with a divergence stop, freeze the width-16 choice and measure the loss at that transferred rate minus the best separately tuned loss at width 64. This difference is the cost of transferring the rate. Report it alongside the computation saved by avoiding the large search. Remove just the readout scaling in a separate trial. If logits grow while loss stays similar, investigate the layer scales before declaring the parameterisation broken.

**Next in Chicago.** Take the same archive to [the two-writer workshop](/ai/llms/synthetic-data/#workshop-let-two-models-write-the-tags). The experiment below comes after [Lab 6](/ai/llms/model-pre-training/#lab-6-can-a-transformer-beat-a-table) and [planting a copying task](/ai/llms/synthetic-data/#workshop-plant-a-copying-task-in-prose).

## Workshop: When does copying emerge?

You reduce the learning rate during training and a skill fails to appear. Did training become unstable, did the new examples arrive too late, or did your metric hide most of the improvement? Use [Lab 6's decoder and files](/ai/llms/model-pre-training/#lab-6-can-a-transformer-beat-a-table) to separate some of these explanations.

The [copying task](/ai/llms/synthetic-data/#workshop-plant-a-copying-task-in-prose) puts a digit after `@` and asks the model to repeat it after `#`. A quartet is four versions of one passage, one per digit. All four must be correct for a pass. We'll also record the average negative log probability of the correct answer across all 128 attempts. The two measures respond at different times.

### Change the importance of four gradients

Every update predicts 512 bytes. Four are the answers we care about. With equal weights they receive just 0.78% of the coefficients in the mean loss. In `target_weights`, inspect the **inputs** for `#`. Its logit predicts the following digit. Looking for digits among the targets would also reward predicting the random clue itself, before the model can know it.

Multiply just the four answer losses by 32. If A is their mean loss and B the mean of the other 508, the new objective is

```text
(128 × A + 508 × B) / 636
```

The answers now get 20.1% of the weight. This is not a prediction about the gradient norm. Two large gradients can point in opposite directions. AdamW also remembers previous gradients and rescales coordinates separately. A global increase in learning rate couldn't selectively amplify the answers.

**Catch an accumulation bug.** Split the batch after the four edited rows. The first half has weight `252 + 128 = 380`, the other half 256. Averaging their two normalised losses gives the edited half 50% instead of 59.7%. For half-batch means of 2 and 1, the wrong result is 1.5 and the intended result is `1016 / 636 ≈ 1.597`. Backpropagate each weighted **sum** divided by 636, clip once after accumulating and then take one step. Across workers that average gradients, multiply each local sum by the worker count before dividing by the global weight.

### Fork the same run twice

```bash
python prose_lab.py pg11.txt --policy varied --schedule flat --trace
python prose_lab.py pg11.txt --policy varied --schedule cool --trace
```

Both commands rebuild the same seed-0 starting point. Within a sweep, the code copies the model and optimiser **together** at update 160. This preserves AdamW's moments, step counters and references to the correct parameters. Copying just the weights into a fresh optimiser would change two things when you switch schedules. Window selection depends on absolute update number, so every branch sees the same raw passages.

The varied policy cycles through three distances. Flat keeps the rate at 0.006. Cool starts reducing it immediately after the fork. At branch step `t` it is `0.006 × (1 − 0.9 × t / 160)`. Read the two traces side by side. These are validation measurements on the shortest distance from one CPU run.

| Steps since fork | Flat nats | Flat quartets / 32 | Cool nats | Cool quartets / 32 |
| --- | --- | --- | --- | --- |
| 20 | 1.409 | 0 | 1.420 | 0 |
| 60 | 0.441 | 0 | 0.662 | 0 |
| 100 | 0.352 | 0 | 0.360 | 0 |
| 140 | 0.349 | 0 | 0.357 | 0 |
| 160 | 0.210 | 29 | 0.355 | 2 |

At 20 the cost is close to an even bet among four digits, `ln(4) ≈ 1.386`. At 140 the flat model assigns the correct digit a geometric mean probability of about 71% and still passes **zero** groups. How? Imagine it identifies two digits almost perfectly but splits its probability equally between the remaining two every time. Its average cost would be `(0 + 0 + ln(2) + ln(2)) / 4 ≈ 0.347`. A deterministic tie break would always miss one. Now test that explanation. Each `near confusion` line immediately precedes the step it describes. Read across a row to see where the model sent the 32 examples of one true digit. For a shorter custom corpus each row sums to the number of distinct probe windows printed at the start.

| Correct digit at flat step 140 | Predicted 0 | Predicted 1 | Predicted 2 | Predicted 3 | Other byte |
| --- | --- | --- | --- | --- | --- |
| 0 | 14 | 0 | 18 | 0 | 0 |
| 1 | 0 | 32 | 0 | 0 | 0 |
| 2 | 14 | 0 | 18 | 0 | 0 |
| 3 | 0 | 0 | 0 | 32 | 0 |

Add the diagonal. The model got 96 of 128 individual answers right. Both 0 and 2 have the same prediction counts. The table alone loses the pairing, but the quartet score tells us that every group contains a mistake. With 32 errors across 32 failed groups, each has exactly one. At step 160 only three errors remain, all 2s predicted as 0s. A jump in the strict score can come from resolving one stubborn distinction. The counts cannot establish that the underlying probabilities were exactly tied.

### Challenge the diagnosis

The reported `pre_clip` is the gradient norm for that training step before clipping at 1.0. All eight printed flat values were below the threshold. That leaves 152 unobserved steps. Count every exceedance before blaming clipping. The last two samples also cannot locate the precise update where predictions changed.

Rerun without `--trace` or `--schedule` for seeds 1 and 2. The final flat versus cool counts for varied were 32 versus 0 and 0 versus 0. Now change just `--policy` to `weighted`, which always uses the shortest distance. Both schedules pass all 32 near groups for all three seeds. The apparent cost of cooling depends on the data. On seed 0 the difference in schedule effects is `(29 − 2) − (32 − 32) = 27` groups. Reporting just one winning schedule loses that interaction.

**Next experiment.** Cool only during the last 40 updates. Also try a constant rate matching the original cooldown's average of 0.003283125. The first trial gives the model longer at peak, the second controls the sum of learning rates. Neither equalises actual AdamW parameter travel. Measure the norm of each parameter change, the unedited prose score and all [transfer tests](/ai/llms/advanced-pre-training/#workshop-can-the-model-find-the-right-clue). Choose your comparison before inspecting the final chapter.

**Next in prose.** [Test the context window](/ai/llms/advanced-pre-training/#workshop-can-the-model-find-the-right-clue) before calling the ability to copy a new skill. The model may simply have learned where the answer usually sits.

## Where it shows up

### Check a different architecture before transferring a rate

A hidden unit sums many weighted inputs. If inputs are independent with variance one, doubling the input count doubles the variance of that sum at unchanged weight scale. Scaling the starting standard deviation by the inverse square root of input count holds variance steady. After learning, changes across weights can line up with the same input. The independent-sum argument can fail.

**Maximal update parametrisation (µP)** gives different scaling rules to input, hidden and output weights so that feature changes remain useful across widths. Use the [reference implementation](https://github.com/microsoft/mup) to declare a base shape and a second width, replace the readout and use its matching initialisation and optimiser. Check tied weights explicitly. A common mistake is scaling the whole network's learning rate like one hidden matrix.

Run a **coordinate check** at widths 64, 128 and 256. Feed identical batches, record mean absolute activations by layer before training and after 1, 4 and 16 steps, then plot each against width. A readout initialised to zero needs a separate check after its first update. Look for systematic growth or disappearance, inspect scaling rules, then compare the ranking of three candidate rates at two widths. A flat plot alone cannot establish transfer. Changing depth, context length, optimiser or data mix calls for new evidence.

For a [Muon comparison](/ai/llms/advanced-pre-training/#what-changes-with-muon), list which matrices receive its orthogonalised momentum and which remain with AdamW. Give both contenders a rate search. Compare update ratios by shape, quality at equal tokens and time to quality. A method that saves updates may cost more per update.

## The papers

Read the first algorithm with a pencil and trace both memories. In the second paper look for what stays fixed between the pilot and the target model.

{% include paper.html id="kingma-2014" %}

{% include paper.html id="yang-2022" %}

## Limits

Each pilot used three initialisations and a fixed reading order. The ranking can change on a longer run. Probe positions and layers were deliberately fixed, and the schedule uses a known horizon. Before transferring the result, extend the best two stable settings, try fresh orders, plot losses by domain and keep a separate evaluation set sealed until the choice is final.

## Check yourself

<details class="check">
<summary>Adafactor saves 96,256 bytes of persistent state here. Does peak memory fall by that amount?</summary>
<p>A reconstructed matrix and other temporary allocations may determine the peak. Measure the complete update on the target device.</p>
</details>

<details class="check">
<summary>The output scale stays steady with width. Does that establish learning-rate transfer?</summary>
<p>Check the loss penalty of carrying the base choice over against a separately tuned wider model. A good coordinate check alone cannot answer that question.</p>
</details>

<details class="check">
<summary>At a batch of four packs, should you clip four times?</summary>
<p>Accumulate gradients with a common target denominator and clip the combined gradient once. Independent clipping can change the relative contributions of the four packs.</p>
</details>

<details class="check">
<summary>Why can the movement shrink while the learning rate stays flat?</summary>
<p>The average direction can cancel, the second moment can grow or the weight norm in the denominator can increase. Log those quantities separately.</p>
</details>

<details class="check">
<summary>The noise estimate gives negative squared signal. Have the gradients vanished?</summary>
<p>Sampling error can make the correction exceed the measured squared mean. Collect more independent groups at the same checkpoint before drawing a conclusion.</p>
</details>

<details class="check">
<summary>What evidence would make you stop a run with decreasing loss?</summary>
<p>For example, compare its unusual layer movements, rapidly growing residuals and simultaneous loss of attention diversity with a stable control. Pause and replay the suspect interval. Check held-out behaviour before spending the rest of the budget.</p>
</details>
