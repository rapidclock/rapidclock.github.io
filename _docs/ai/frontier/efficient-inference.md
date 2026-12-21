---
title: "Efficient Inference"
description: "Training a model happens once; running it happens billions of times. Three ideas cut the cost: store weights in fewer bits, train a small model to imitate a large one, and let a fast model draft for a slow one."
level: Advanced
time: 15 min
prereqs:
  - /ai/llms/fine-tuning-and-lora/
  - /ai/frontier/modern-transformer-stack/
next:
  - /ai/frontier/state-of-the-field/
papers:
  - frantar-2022
  - gao-2026
  - hinton-2015
  - leviathan-2022
---

## The problem

A 70-billion-parameter model stored as 32-bit numbers occupies 280 GB. Generating each token reads all of it. Serving cost is dominated by how much memory must be held and moved, and the same arithmetic decides whether a model fits on a laptop or phone at all.

## Building the idea

### Step 1: Where the time goes

Producing one token means multiplying a vector through every weight matrix. On modern hardware the limit is usually not the multiplications; it is reading the weights from memory. Smaller weights are faster as well as cheaper.

### Step 2: Quantization

Weights are trained as 16- or 32-bit floating point numbers. Store each in fewer bits: pick a small set of allowed values (256 for 8-bit, 16 for 4-bit), and replace each weight with the nearest one. The program rounds a weight matrix naively: at 8 bits the layer's output changes by 0.65%, at 4 bits by 11%, at 2 bits by 55%. Sizes: a 70B model goes from 280 GB to 140 GB at 16-bit and 35 GB at 4-bit.

### Step 3: Smarter rounding

Naive rounding treats all weights alike. Real methods pass a little sample data through the model and choose the rounding that least changes each layer's *output*, compensating one weight's error by adjusting others (GPTQ), or protecting the weights that matter most for typical activations (AWQ). With these, 4-bit models lose little measurable quality, and 4-bit is the common choice for running open models locally. Activations and the KV cache ([The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/)) can be quantized too.

### Step 4: Train for few bits

Go further and train the model knowing it will be quantized (quantization-aware training), or train with weights restricted to −1, 0 and +1 from the start, about 1.58 bits each (BitNet). These reach lower precision than rounding after the fact, at the cost of a training run.

### Step 5: Distillation

Train a small **student** model to reproduce a large **teacher**'s outputs: not only its final answers but its full probability distributions, which carry more information than the labels ("a 7 that looks a bit like a 1"). The student ends far better than if trained on the raw data alone. The small, fast tier of every model family is made this way, at least in part.

### Step 6: Speculative decoding

Checking a guess is cheaper than producing one, because a transformer can score many positions in a single pass ([The Transformer](/ai/transformers/transformer-architecture/)). So let a small draft model propose the next several tokens, and have the large model verify them all at once, keeping the longest prefix it agrees with. The output distribution is exactly the large model's; easy stretches of text go several times faster.

### Step 7: The serving layer

Batching many users' requests through the model together, caching shared prefixes ([The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/)), and routing easy requests to small models and hard ones to large models. Together with better hardware these have cut the price of a given level of capability by roughly an order of magnitude per year.

### Step 8: On-device models

Models of 1 to 30 billion parameters, quantized, now run on phones and laptops: private, offline, no per-token fee. They trail the frontier by a year or two in capability, which is enough for a great many tasks.

## The papers

{% include paper.html id="hinton-2015" %}

**The idea.** A small model learns more from a large model's softened output probabilities than from hard labels. Introduced "temperature" in the sense used on [Sampling: Choosing the Next Token](/ai/transformers/sampling/).

**What to read.** Sections 1 and 2.

{% include paper.html id="frantar-2022" %}

**The idea.** Quantize one weight at a time and update the remaining weights to cancel the error introduced, layer by layer, using a small calibration set. Made 3- and 4-bit LLMs usable.

**What to read.** Sections 1 and 3.

{% include paper.html id="leviathan-2022" %}

**The idea.** Draft with a small model, verify in parallel with the large one, with an acceptance rule that provably preserves the large model's output distribution.

**What to read.** Section 2 and algorithm 1. For the many methods this page names only in passing, the survey {% include paper.html id="gao-2026" compact=true %} is the map.

## Try it yourself

{% include viz.html type="quantization" %}

The top is a histogram of all 4,096 weights of a random 64×64 layer. The amber lines are the values a weight may take at the chosen number of bits, and the dots are some of one row's weights, which snap to the nearest line. The error is measured as in the program: run 160 sample inputs through the layer before and after rounding and compare the outputs. "Draft and verify" shows speculative decoding.

1. With one range per row, step the bits from 8 down to 1 and watch the error. The program's figures (0.65% at 8 bits, 11% at 4) come from the same method.
2. Switch to one range for the whole matrix: the few large weights stretch the range and waste levels. Then try "Per row, calibrated" at 2 or 3 bits: clipping a handful of extreme weights buys finer steps for the rest.
3. In Draft and verify, raise the draft model's accuracy and count tokens per large-model pass.

## Getting the data ready

- **Quantisation needs a little data too.** The better methods choose each layer's ranges and rounding by watching what the layer does on real inputs. A few hundred representative prompts used for this are called a **calibration set**.
- **Representative means "like production".** Calibrate a coding assistant on code. Calibrating on unrelated text leaves the important weights badly rounded.
- **Measure on the task.** Compare the quantised model with the original on your own evaluation set ([Evaluating LLMs](/ai/llms/evaluating-llms/)), not only on the output error this page's program prints.

## Build it by hand

**What you will have at the end.** A quantiser in six lines, and a table of what storing weights in 8, 4, 3 and 2 bits costs in accuracy.

**Before you start.** [NumPy for this track](/ai/math/numpy/), builds 3 and 4.

### Build 1: Round weights to a few levels

A weight is normally stored as a 16- or 32-bit decimal number. **Quantisation** stores it as a small integer that selects one of a few evenly spaced levels.

```python
def quantize(w: np.ndarray, bits: int) -> np.ndarray:
    """Round each row to 2**bits evenly spaced levels, then map back to floats."""
    levels = 2 ** bits - 1
    lo, hi = w.min(axis=1, keepdims=True), w.max(axis=1, keepdims=True)
    scale = (hi - lo) / levels
    codes = np.round((w - lo) / scale)                       # small integers: this is what gets stored
    return codes * scale + lo
```

With `bits` bits there are `2**bits` levels. For each row of the matrix, find its smallest and largest value, divide that range into equal steps, and round every weight to the nearest step. `codes` holds the small integers that would be saved to disk; the last line converts them back to the values the model computes with. Per-row ranges matter: a single range for the whole matrix would be stretched by its most extreme row.

### Build 2: Measure the damage on the layer's output

```python
rng = np.random.default_rng(0)
W = rng.normal(0, 0.05, (256, 256)).astype(np.float32)
x = rng.normal(0, 1, (1000, 256)).astype(np.float32)
exact = x @ W.T
```

What matters is not how much the weights moved but how much the layer's output did. So push a thousand inputs through the exact matrix and keep the result for comparison.

```python
print("bits  size vs float32  output error")
for bits in (8, 4, 3, 2):
    approx = x @ quantize(W, bits).T
    error = np.linalg.norm(approx - exact) / np.linalg.norm(exact)
    print(f"{bits:4d}  {bits / 32:14.1%}  {error:11.2%}")
```

### Build 3: What it buys

```python
for name, params_b in (("7B model", 7), ("70B model", 70)):
    print(f"{name}: {params_b * 4:.0f} GB at 32-bit, {params_b * 2:.0f} GB at 16-bit, {params_b * 0.5:.1f} GB at 4-bit")
```

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
bits  size vs float32  output error
   8           25.0%        0.65%
   4           12.5%       10.96%
   3            9.4%       23.50%
   2            6.2%       55.08%
7B model: 28 GB at 32-bit, 14 GB at 16-bit, 3.5 GB at 4-bit
70B model: 280 GB at 32-bit, 140 GB at 16-bit, 35.0 GB at 4-bit
```

Under 1% output error at 8 bits, around 10% at 4, and over half at 2. Four bits is an eighth of the size of 32-bit storage. The steep rise below 4 bits is why 4-bit is the common choice and why going lower needs cleverer methods than rounding.

**Break it on purpose.** Change `lo, hi = w.min(axis=1, keepdims=True), w.max(axis=1, keepdims=True)` to `lo, hi = w.min(), w.max()` and run it again. These lines change:

```text
   8           25.0%        1.05%
   4           12.5%       17.80%
   3            9.4%       38.09%
   2            6.2%       95.10%
```

One range for the whole matrix means rows with a narrow spread waste most of their levels on values they never take. The error rises at every bit width. Choosing the range well, per row or per small group of weights, is most of what separates a good quantiser from a bad one.

### Take it further

- Plot a histogram of the weights with the 16 levels of 4-bit quantisation marked. Most weights sit near zero where levels are no denser than elsewhere. Try levels spaced more closely near zero.
- Quantise using a **calibration set**: choose each row's range to minimise the output error on real inputs instead of covering the minimum and maximum.
- Round each weight, then adjust the weights not yet rounded in the same row to cancel the error just made. That is the idea of GPTQ.
- Quantise the KV cache from [The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/) to 8 bits and compute the memory saved for a long context.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
quantize(weights, bits):
    levels = 2 ^ bits evenly spaced values across the weights' range
    return each weight replaced by its nearest level     # store only the level index

distill(teacher, student, data):
    for each batch:
        target = teacher's output distribution on batch
        train student to minimise cross-entropy against target

speculative_step(big, small, context, k):
    draft = small generates k tokens after context
    checked = big scores all k positions in one pass
    accept the longest prefix of draft that big agrees with (by a sampling test)
    append it, plus one token from big at the first disagreement
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Quantization: store each weight in fewer bits and measure what it costs."""
import numpy as np

def quantize(w: np.ndarray, bits: int) -> np.ndarray:
    """Round each row to 2**bits evenly spaced levels, then map back to floats."""
    levels = 2 ** bits - 1
    lo, hi = w.min(axis=1, keepdims=True), w.max(axis=1, keepdims=True)
    scale = (hi - lo) / levels
    codes = np.round((w - lo) / scale)                       # small integers: this is what gets stored
    return codes * scale + lo

def main() -> None:
    rng = np.random.default_rng(0)
    W = rng.normal(0, 0.05, (256, 256)).astype(np.float32)
    x = rng.normal(0, 1, (1000, 256)).astype(np.float32)
    exact = x @ W.T

    print("bits  size vs float32  output error")
    for bits in (8, 4, 3, 2):
        approx = x @ quantize(W, bits).T
        error = np.linalg.norm(approx - exact) / np.linalg.norm(exact)
        print(f"{bits:4d}  {bits / 32:14.1%}  {error:11.2%}")

    for name, params_b in (("7B model", 7), ("70B model", 70)):
        print(f"{name}: {params_b * 4:.0f} GB at 32-bit, {params_b * 2:.0f} GB at 16-bit, {params_b * 0.5:.1f} GB at 4-bit")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
bits  size vs float32  output error
   8           25.0%        0.65%
   4           12.5%       10.96%
   3            9.4%       23.50%
   2            6.2%       55.08%
7B model: 28 GB at 32-bit, 14 GB at 16-bit, 3.5 GB at 4-bit
70B model: 280 GB at 32-bit, 140 GB at 16-bit, 35.0 GB at 4-bit
```

`quantize` works row by row. For each row it finds the smallest and largest weight, divides that range into `2 ** bits - 1` equal steps, and rounds every weight to a whole number of steps: `codes` is what would be stored, small integers of `bits` bits each. The last line maps the codes back to real numbers, so the rest of the program can measure the damage.

`main` measures the damage where it matters, on the layer's output rather than on the weights: the same 1,000 inputs go through the exact and the rounded matrix, and the error is the size of the difference relative to the size of the output. Each bit removed roughly doubles the error; below 4 bits it climbs fast. The last two lines are the memory arithmetic: bytes per weight times the number of weights.

## Where it shows up

- **Local inference:** llama.cpp and its GGUF files, Ollama, MLX, with 4-bit as the usual default.
- **Data centres:** 8-bit and 4-bit floating-point formats supported in hardware; quantized KV caches.
- **Every vendor's small tier** is a distilled model.
- **Provider serving stacks** use speculative decoding, batching and prefix caches.

<div class="callout callout-dated" markdown="1">
**As of December 2026.** 4-bit weights are the routine deployment choice for open models; research pushes to 2 to 3 bits with learned codebooks. Ternary (1.58-bit) models exist at a few billion parameters. Flagship API prices range from about 3 to 10 dollars per million input tokens, with fast small tiers well under 1 dollar.
</div>

## Limits

- Below about 4 bits, quality loss shows first on hard reasoning and rare knowledge, which average benchmark scores under-report.
- A distilled student inherits the teacher's mistakes and has less headroom.
- Speculative decoding helps only when the draft model is often right.
- Efficiency gains are spent: cheaper tokens lead to longer contexts, more reasoning and more agents, not smaller bills.

## Check yourself

<details class="check">
<summary>Why does a 4-bit model run faster and not only smaller?</summary>
<p>Generation speed is limited by reading weights from memory, and there is an eighth as much to read.</p>
</details>

<details class="check">
<summary>What does a student model learn from in distillation?</summary>
<p>The teacher's full output distributions, which encode how similar the alternatives are, not only the correct label.</p>
</details>

<details class="check">
<summary>Why is speculative decoding lossless?</summary>
<p>The large model verifies every drafted token with a rule that keeps the final distribution identical to its own.</p>
</details>

<details class="check">
<summary>Naive 4-bit rounding gives 11% output error in the program. Why do real 4-bit models work well?</summary>
<p>They choose roundings that minimise the change in each layer's output on sample data, compensating errors across weights.</p>
</details>
