---
title: "Efficient Inference"
description: "Training happens once and running happens billions of times. Three ideas cut the running cost: store weights in fewer bits, train a small model to imitate a large one, and let a fast model draft for a slow one. Build a quantiser, repair its rounding, and check that draft-then-verify changes nothing."
level: Advanced
time: 28 min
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

A 70 billion parameter model stored as 32-bit numbers occupies 280 GB. To produce one token, the machine reads all of it. (Only a [mixture of experts](/ai/frontier/mixture-of-experts/) gets by with a part. It must still hold everything.)

That one fact sets two limits. The first is whether the model runs at all: a good graphics card holds 24 GB, and a phone much less. The second is speed. Suppose your machine's memory can hand over 100 GB every second. Then a 140 GB model cannot produce more than 0.7 tokens per second on it, however fast the processor is, because each token needs every weight to pass by once. Shrink the same model to 35 GB and the ceiling rises to almost 3.

A model is trained once and then run billions of times, so this is where the money goes. There are three separate things you can shrink, and this page takes them in turn:

| What you shrink | The idea |
| --- | --- |
| Bytes per weight | Quantisation |
| The number of weights | Distillation |
| The number of times the big model has to run | Speculative decoding |

## Building the idea

### Step 1: Store a code, not a number

A weight is trained as a 16- or 32-bit floating point number, which can take billions of different values. **Quantisation** allows it only a few. Choose a small set of evenly spaced levels, and store, for each weight, which level it is nearest to.

Take one row of five weights and give each just 2 bits, which means 4 levels. The row runs from -0.31 to 0.27, so the levels are -0.31, -0.12, 0.08 and 0.27.

| Weight | 0.12 | -0.31 | 0.05 | 0.27 | -0.08 |
| --- | --- | --- | --- | --- | --- |
| Nearest level | 0.08 | -0.31 | 0.08 | 0.27 | -0.12 |
| Stored code (2 bits) | 2 | 0 | 2 | 3 | 1 |

What goes on disk is the bottom line, five tiny integers, plus two numbers for the whole row: where the levels start and how far apart they are. Sixteen times less than 32-bit storage. The cost is in the middle line. 0.12 and 0.05 were different weights and are now the same one.

Two details that people miss. The model is never "decompressed": it computes with the rounded values from then on. And the levels are chosen per row or per small group of weights, because a single range for a whole matrix would be stretched by its most extreme row and waste levels everywhere else.

### Step 2: Measure the damage where it matters

How bad is that rounding? The error in a weight is not the thing to measure. What matters is how far the layer's *output* moves, because that is what the next layer sees. The program pushes a thousand inputs through a 256 by 256 layer before and after rounding and compares.

| Bits per weight | Size against 32-bit | Output error |
| --- | --- | --- |
| 8 | 25% | 0.65% |
| 4 | 12.5% | 11% |
| 3 | 9.4% | 24% |
| 2 | 6.2% | 55% |

Each bit you remove doubles the gap between levels, so it roughly doubles the error. Eight bits is nearly free. At 4 bits the output of *one layer* is off by 11%, and a model has a hundred layers, each feeding its error to the next.

That is the obvious method, and at the sizes people want it does not survive. In the paper that introduced the repair below, a 175 billion parameter model rounded this way to 3 bits scored a perplexity in the thousands, against 8.34 before. It had stopped working.

### Step 3: Round so that the errors cancel

The repair starts from a question. Is the nearest level always the best level?

Picture two weights whose inputs usually move together, so that when the first input is large the second is too. Then the layer's output depends mostly on the *sum* of the two weights. Suppose rounding pushes the first weight up by 0.03. Nothing forces you to round the second to its nearest level. Lower it by 0.03 first, then round, and the sum is nearly what it was. The output barely notices that either weight changed.

That is the whole idea, done systematically: round one weight, work out which weights not yet rounded could absorb the error given how the inputs move together, shift them, and continue. To know how the inputs move together you need examples of real inputs. A few hundred are enough, and they are called a **calibration set**.

The program implements this in a dozen lines and runs it on inputs that move together, the way real activations do:

| Bits | Plain rounding | Rounding with compensation |
| --- | --- | --- |
| 4 | 11.2% | 3.0% |
| 3 | 24.3% | 6.4% |

The same levels and the same number of bits, with a quarter of the error. Run on the fully random inputs of Step 2, compensation gains almost nothing, and on new random inputs it even loses a little (11.8% against 11.0%). That is the lesson: **the method works by exploiting structure in the data**. Calibrate a coding model on poetry and you have told it to protect the wrong things.

With methods of this family, 4-bit models lose little measurable quality, and 4 bits is the usual choice for running open models locally. The same treatment applies to the model's activations and its KV cache ([The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/)).

### Step 4: Or train the model for few bits

Rounding after training has a floor. To go below it, let the model know during training that it will be rounded, so that it settles into weights that survive (**quantisation-aware training**). The extreme case restricts every weight to -1, 0 or +1 from the start, about 1.58 bits each. These reach lower precision than any rounding done afterwards. The price is a full training run instead of an afternoon.

### Step 5: Distillation, a small model taught by a large one

Quantisation keeps every weight and makes each smaller. **Distillation** can produce a model with fewer weights. Train a small **student** to reproduce the outputs of a large **teacher**.

The obvious way to train a small model is on the original data. Distillation can beat that baseline because of what the teacher supplies. A label says "this picture is a BMW". The teacher says "BMW 0.97, garbage truck 0.0003, carrot 0.0000002". Both of the last two are tiny, and the first is a thousand times the second. That ratio is knowledge: a BMW is far more like a truck than like a carrot. **A label teaches one fact per example. A distribution teaches how every answer relates to every other.**

The paper that named the method measured it on handwritten digits. A large network made 67 errors on the test set. A smaller one trained on the labels made 146. The same smaller one trained on the large network's outputs made 74. Then the striking part: they removed every picture of a 3 from the student's training data. It missed 133 of 1,010 test 3s. After adjusting one bias using the test results it missed just 14, or 98.6% correct. The student learned something about 3s from the teacher’s scores on other digits. For an honest estimate on new data, tune the bias on a separate validation set.

For language models the teacher's output at every position is a distribution over the whole vocabulary, so every token of text carries that richer signal. If only the finished text is available, a student can also train on whole replies. See [Model Distillation](/ai/distillation/).

One practical trick comes with it. The teacher's small probabilities are so small that they barely move the student. So both models' outputs are flattened with a **temperature** above 1 during this training, which raises the small probabilities to where they count. It is the same temperature as on [Sampling](/ai/transformers/sampling/). Both borrow it from physics, where heat evens out how likely the states of a system are.

### Step 6: Speculative decoding, where checking is cheaper than writing

The third idea changes neither model. It changes how often the large one runs.

A transformer produces text one token per pass: 20 tokens, 20 passes, one after another. But *given* 20 tokens, it can score all 20 positions in a single pass, because every position is processed in parallel ([The Transformer](/ai/transformers/transformer-architecture/)). **Checking a guess costs one pass no matter how long the guess is.**

So let a small, fast **draft model** write the next few tokens, and have the large model check them all at once and keep the longest run it agrees with. Most tokens in real text are easy: the "of" after "capital", the closing bracket, the rest of a long word. A small model gets those right, and the large model's passes are saved for the places where it matters.

What does "agrees with" mean, when both models are sampling at random? The rule is short. Say the draft model gave the proposed token probability `q` and the large model gives it `p`.

- If `p` is at least `q`, accept it.
- Otherwise accept it with probability `p / q`.
- On a rejection, the large model picks the token itself, from the places where it wanted more probability than the draft gave. The rest of the draft is thrown away.
- If the whole draft is accepted, the large model adds one token of its own. The same pass has already scored the position after the draft, so this one is free.

Take one position with five possible tokens:

| Token | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| Large model `p` | 0.50 | 0.25 | 0.15 | 0.07 | 0.03 |
| Draft model `q` | 0.35 | 0.40 | 0.05 | 0.10 | 0.10 |

Follow token B. The draft proposes it 40% of the time, which is too often: the large model wants 25%. The rule accepts it with probability 0.25 / 0.40, and 0.40 × 0.625 is exactly 0.25. Now token A. The draft proposes it 35% of the time and it is always accepted, which leaves A short by 0.15. That shortfall is made up on rejections, when the large model picks from where the draft fell short.

The result is not approximately the large model's output. It is **exactly** its distribution, token for token. The program draws 100,000 tokens this way and gets 0.497, 0.251, 0.151, 0.071, 0.030. Drafts were accepted 74.8% of the time, and you can read that number off the table: add up the smaller of `p` and `q` in each column and you get 0.75.

How much faster? If drafts are accepted 80% of the time and the draft model proposes 4 tokens at a time, each pass of the large model yields 3.4 tokens on average instead of 1: on average 2.4 accepted ones, and always one of its own.

### Step 7: The serving layer, and your own machine

The three ideas stack, and providers add more on top: running many users' requests through the model in one batch, caching the shared start of prompts ([The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/)), and sending easy requests to small models. Together with better hardware these have cut the price of a given level of capability by roughly ten times a year.

The same ideas are what put models on your own hardware. Models of 1 to 30 billion parameters, quantised to 4 bits, run on laptops and phones: private, offline, with no fee per token. They trail the largest models by a year or two, which is enough for a great many tasks.

## What people get wrong

- **"Quantisation is like a zip file."** A zip file is unpacked before use and gives back the original. A quantised model computes with the rounded weights directly. The original values are gone.
- **"4 bits is an eighth of the precision, so an eighth as good."** The error that matters is in each layer's output, and good rounding keeps it to a few percent. Measured on tasks, a well-quantised 4-bit model is close to the original.
- **"For a fixed memory budget, pick the model that fits at full precision."** A larger model at 4 bits has generally been found to beat a smaller one at 16 bits in the same memory. Bits are the cheapest thing to give up, down to about 4.
- **"A distilled model is the big model compressed."** It is a different, smaller network, trained from scratch or from a small starting point. Output distillation needs the teacher’s predictions. Some recipes also initialise the student from a subset of the teacher’s layers.
- **"Speculative decoding trades quality for speed."** The output distribution is the large model's exactly. What you risk is speed: every rejected draft is wasted work, and with a poor draft model the whole thing can be slower than not bothering.
- **"Cheaper tokens mean smaller bills."** Cheaper tokens get spent: on longer contexts, more reasoning and more agents.

## Try it yourself

{% include viz.html type="quantization" %}

The top is a histogram of all 4,096 weights of a random 64 by 64 layer. The amber lines are the values a weight may take at the chosen number of bits, and the dots are some of one row's weights, which snap to the nearest line. The error is measured as in the program: run 160 sample inputs through the layer before and after rounding and compare the outputs. "Draft and verify" shows speculative decoding.

1. With one range per row, step the bits from 8 down to 3 and watch the error roughly double each time. That is the table in Step 2. The last two steps cost more than that. With 1 bit only the smallest and the largest weight of the row are left as values, and the error passes 100%.
2. Switch to one range for the whole matrix: the few large weights stretch the range and waste levels. Then try **Per row, calibrated** at 2 or 3 bits: clipping a handful of extreme weights buys finer steps for the rest.
3. In Draft and verify, raise the draft model's accuracy and count tokens per large-model pass. Find the accuracy below which the large model is doing nearly one pass per token anyway.

## Getting the data ready

- **Quantisation needs a little data too.** The better methods choose each layer's ranges and rounding by watching what the layer does on real inputs. A few hundred representative prompts used for this are called a **calibration set**.
- **Representative means "like production".** Calibrate a coding assistant on code. Calibrating on unrelated text leaves the important weights badly rounded.
- **Measure on the task.** Compare the quantised model with the original on your own evaluation set ([Evaluating LLMs](/ai/llms/evaluating-llms/)), not only on the output error this page's program prints.

## Build it by hand

You will build all the measurable parts of this page in about 75 lines of NumPy: a quantiser in six lines, the experiment that measures what each bit costs, the compensated rounding of Step 3, and the accept-or-reject rule of Step 6 with a check that it reproduces the large model's distribution.

You need [NumPy for this track](/ai/math/numpy/), builds 3, 4 and 6, and [Probability](/ai/math/probability/) for the last part.

### Build 1: Round weights to a few levels

```python
import numpy as np


def quantize(w: np.ndarray, bits: int) -> np.ndarray:
    """Round each row to 2**bits evenly spaced levels, then map back to floats."""
    levels = 2 ** bits - 1
    lo, hi = w.min(axis=1, keepdims=True), w.max(axis=1, keepdims=True)
    scale = np.where(hi > lo, (hi - lo) / levels, 1.0)       # a row of equal weights has no range
    codes = np.round((w - lo) / scale)                       # small integers: this is what gets stored
    return codes * scale + lo
```

With `bits` bits there are `2**bits` levels, so `2**bits - 1` gaps between them. For each row of the matrix, find its smallest and largest value, divide that range into equal gaps, and round every weight to a whole number of gaps. `codes` holds the small integers that would be saved to disk. The last line converts them back to the values the model computes with, so that the rest of the program can measure the damage.

### Build 2: Compensated rounding

```python
def quantize_compensated(w: np.ndarray, bits: int, x: np.ndarray) -> np.ndarray:
    """Round one column of weights at a time, shifting the columns not yet rounded to cancel the error on inputs like x."""
    levels = 2 ** bits - 1
    lo, hi = w.min(axis=1, keepdims=True), w.max(axis=1, keepdims=True)
    scale = np.where(hi > lo, (hi - lo) / levels, 1.0)
    w = w.astype(np.float64)
    overlap = x.T @ x                                        # how much each pair of inputs moves together
    overlap += 0.01 * np.mean(np.diag(overlap)) * np.eye(len(overlap))
    inv = np.linalg.inv(overlap)
    for j in range(w.shape[1]):
        rounded = np.round((np.clip(w[:, [j]], lo, hi) - lo) / scale) * scale + lo
        error = (w[:, [j]] - rounded) / inv[j, j]
        w[:, [j]] = rounded
        w[:, j + 1:] -= error * inv[j, j + 1:]               # later weights absorb the error
        inv -= np.outer(inv[:, j], inv[j, :]) / inv[j, j]    # column j is settled: take it out
    return w
```

The first three lines choose the same levels as before. The difference is in the loop, which rounds one column of weights at a time and repairs as it goes. `np.linalg.inv` computes a matrix inverse, the matrix that undoes another. Here it turns "how the inputs move together" into "how much to adjust each other weight to cancel an error in this one".

`overlap` is the calibration data's contribution. Entry `[j, k]` is large when inputs `j` and `k` tend to be large together, which is the "move together" of Step 3. The small amount added to its diagonal keeps the next line numerically safe. `inv` is its inverse, and you can read `inv[j, k]` as "how well can weight `k` stand in for weight `j` on inputs like these".

Inside the loop: round column `j` (the `clip` keeps a weight that was shifted earlier inside the range of levels). `error` is how far rounding moved it, scaled. The next line is the compensation: every later column is shifted by its share of that error. The last line removes column `j` from `inv`, since a weight that has been rounded can no longer absorb anything.

This is the core of the GPTQ method, without the engineering that lets it run on billions of weights.

### Build 3: Measuring, and drawing one token by draft-then-verify

```python
def output_error(w: np.ndarray, w_approx: np.ndarray, x: np.ndarray) -> float:
    """How far the layer's output moved, relative to its size."""
    return float(np.linalg.norm(x @ w_approx.T - x @ w.T) / np.linalg.norm(x @ w.T))


def speculative_sample(p: np.ndarray, q: np.ndarray, rng: np.random.Generator) -> tuple[int, bool]:
    """One token by draft-then-verify. p is the large model's distribution, q the draft's."""
    guess = int(rng.choice(len(q), p=q))                     # the small model proposes
    if rng.random() < min(1.0, p[guess] / q[guess]):         # the large model accepts...
        return guess, True
    leftover = np.maximum(p - q, 0)                          # ...or rejects, and picks where the draft fell short
    return int(rng.choice(len(p), p=leftover / leftover.sum())), False
```

`output_error` is the yardstick from Step 2: the size of the change in the layer's output, divided by the size of the output.

`speculative_sample` is the rule from Step 6 for a single token. The draft model's choice is drawn from `q`. `min(1.0, p / q)` is the chance of accepting it: certain when the large model likes the token at least as much as the draft did, and `p / q` otherwise. On a rejection, `leftover` is positive exactly where the large model wanted more than the draft gave, and the token is drawn from there.

### Build 4: One row, then every bit width

```python
row = np.array([[0.12, -0.31, 0.05, 0.27, -0.08]])
print("one row at 2 bits:", np.round(quantize(row, 2), 2).tolist())

rng = np.random.default_rng(0)
W = rng.normal(0, 0.05, (256, 256)).astype(np.float32)
x = rng.normal(0, 1, (1000, 256)).astype(np.float32)
print("bits  size vs float32  output error")
for bits in (8, 4, 3, 2):
    print(f"{bits:4d}  {bits / 32:14.1%}  {output_error(W, quantize(W, bits), x):11.2%}")
```

The first two lines are the worked row from Step 1. Then a random 256 by 256 layer and a thousand random inputs, and the table from Step 2.

### Build 5: Realistic inputs, memory, and the check on draft-then-verify

```python
shared = rng.normal(0, 1, (32, 256))                     # realistic inputs: 256 numbers driven by 32 causes
sample = rng.normal(0, 1, (1000, 32)) @ shared + 0.3 * rng.normal(0, 1, (1000, 256))
fresh = rng.normal(0, 1, (1000, 32)) @ shared + 0.3 * rng.normal(0, 1, (1000, 256))
for bits in (4, 3):
    plain = output_error(W, quantize(W, bits), fresh)
    repaired = output_error(W, quantize_compensated(W, bits, sample), fresh)
    print(f"{bits} bits on realistic inputs: plain rounding {plain:.2%}, compensated {repaired:.2%}")

for name, params_b in (("7B model", 7), ("70B model", 70)):
    print(f"{name}: {params_b * 4:.0f} GB at 32-bit, {params_b * 2:.0f} GB at 16-bit, {params_b * 0.5:.1f} GB at 4-bit")

p = np.array([0.50, 0.25, 0.15, 0.07, 0.03])             # the large model's next-token probabilities
q = np.array([0.35, 0.40, 0.05, 0.10, 0.10])             # the draft model's
draws = [speculative_sample(p, q, rng) for _ in range(100_000)]
share = np.bincount([token for token, _ in draws], minlength=5) / len(draws)
print("draft-then-verify output:", np.round(share, 3).tolist(), f"drafts accepted: {np.mean([ok for _, ok in draws]):.1%}")
```

Real activations are not independent random numbers. Here each input is 256 numbers produced from 32 underlying causes plus a little noise, so many of them rise and fall together. `sample` is the calibration set. `fresh` is a second batch from the same source, which the quantiser never sees, so the comparison is fair.

The last block draws 100,000 tokens with `speculative_sample` and counts how often each token came out.

### Check it

Run the complete program (it is under "In code"). It prints:

```text
one row at 2 bits: [[0.08, -0.31, 0.08, 0.27, -0.12]]
bits  size vs float32  output error
   8           25.0%        0.65%
   4           12.5%       10.96%
   3            9.4%       23.50%
   2            6.2%       55.08%
4 bits on realistic inputs: plain rounding 11.18%, compensated 2.96%
3 bits on realistic inputs: plain rounding 24.30%, compensated 6.40%
7B model: 28 GB at 32-bit, 14 GB at 16-bit, 3.5 GB at 4-bit
70B model: 280 GB at 32-bit, 140 GB at 16-bit, 35.0 GB at 4-bit
draft-then-verify output: [0.497, 0.251, 0.151, 0.071, 0.03] drafts accepted: 74.8%
```

- The first line matches the table in Step 1.
- The four bit widths match Step 2: the error roughly doubles for each bit removed.
- Compensation cuts the 4-bit error from 11.18% to 2.96% on inputs it has never seen.
- The last line is the large model's distribution, 0.50, 0.25, 0.15, 0.07, 0.03, to within sampling noise, with three quarters of drafts accepted.

**Break it on purpose.** In `quantize`, change `lo, hi = w.min(axis=1, keepdims=True), w.max(axis=1, keepdims=True)` to `lo, hi = w.min(), w.max()`: one range for the whole matrix. The table becomes:

```text
   8           25.0%        1.05%
   4           12.5%       17.80%
   3            9.4%       38.09%
   2            6.2%       95.10%
```

A typical row covers only 61% of the whole range, so it now wastes four levels in ten on values it never takes, and the error rises at every width. In a real layer with a few very large weights it is worse, as the visual shows. Choosing the range well is half of what separates a good quantiser from a bad one. Compensation is the other half.

**Break it a second way.** In `speculative_sample`, replace the acceptance test with `if True:`, so that every draft is accepted. The last line becomes:

```text
draft-then-verify output: [0.349, 0.399, 0.05, 0.101, 0.101] drafts accepted: 100.0%
```

That is the *draft* model's distribution. You are now serving the small model and paying for the large one. The acceptance rule is the only thing that makes the output the large model's.

### Take it further

1. In Build 5, calibrate on the wrong data: pass the random `x` to `quantize_compensated` in place of `sample`, and measure on `fresh`. How much of the gain survives? (None. 11.8% at 4 bits and 25.5% at 3, slightly worse than plain rounding. The repair pushed errors to where it saw no harm, and the real inputs do look there.)
2. Distil. Train a small network on a three-class problem twice, once on the labels and once on a larger network's output probabilities, with few training examples. Then repeat with a temperature of 4 applied to both networks' outputs during training. (Three spiral arms in the plane work well: 30 examples, a student of 8 hidden units, a teacher of 32 trained on 3,000. Over 20 seeds the student reached 84% from labels, 89% from the teacher's outputs and 92% at temperature 4. The teacher had 94%.)
3. Extend `speculative_sample` to drafts of several tokens: accept tokens one by one until the first rejection. With an acceptance rate of 0.8 and drafts of 4, check that the average number of tokens per large-model pass comes out near 3.4. (3.36. If you get 2.95, you forgot the extra token after a draft that was accepted whole.)
4. Plot a histogram of the weights with the 16 levels of 4-bit quantisation marked. Most weights sit near zero, where the levels are no denser than anywhere else. Try levels spaced more closely near zero. (Do not overdo it. Levels at equal shares of the weights give 15.5% at 4 bits, worse than the 11% of even ones, because the few large weights are then hit hard. Levels chosen by [k-means](/ai/ml/clustering-and-pca/) for each row give 10.7% at 4 bits, 18% at 3 and 34% at 2. The gain grows as the bits get fewer.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
quantize(row, bits):
    levels = 2^bits evenly spaced values from min(row) to max(row)
    store, for each weight, the index of the nearest level

quantize with compensation(layer, bits, sample inputs):
    for each weight in turn:
        round it to the nearest level
        shift the weights not yet rounded so that the layer's
            output on the sample inputs changes as little as possible

speculative decoding:
    draft = small model writes the next few tokens
    scores = large model scores all of them in one pass
    for each drafted token, in order:
        accept it with probability min(1, p_large / p_small)
        on the first rejection:
            large model picks a token from max(0, p_large - p_small)
            stop
    if every drafted token was accepted:
        large model adds one more token from its scores after the draft
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Three ways to run a model for less: fewer bits per weight, smarter rounding, and draft-then-verify."""
import numpy as np


def quantize(w: np.ndarray, bits: int) -> np.ndarray:
    """Round each row to 2**bits evenly spaced levels, then map back to floats."""
    levels = 2 ** bits - 1
    lo, hi = w.min(axis=1, keepdims=True), w.max(axis=1, keepdims=True)
    scale = np.where(hi > lo, (hi - lo) / levels, 1.0)       # a row of equal weights has no range
    codes = np.round((w - lo) / scale)                       # small integers: this is what gets stored
    return codes * scale + lo


def quantize_compensated(w: np.ndarray, bits: int, x: np.ndarray) -> np.ndarray:
    """Round one column of weights at a time, shifting the columns not yet rounded to cancel the error on inputs like x."""
    levels = 2 ** bits - 1
    lo, hi = w.min(axis=1, keepdims=True), w.max(axis=1, keepdims=True)
    scale = np.where(hi > lo, (hi - lo) / levels, 1.0)
    w = w.astype(np.float64)
    overlap = x.T @ x                                        # how much each pair of inputs moves together
    overlap += 0.01 * np.mean(np.diag(overlap)) * np.eye(len(overlap))
    inv = np.linalg.inv(overlap)
    for j in range(w.shape[1]):
        rounded = np.round((np.clip(w[:, [j]], lo, hi) - lo) / scale) * scale + lo
        error = (w[:, [j]] - rounded) / inv[j, j]
        w[:, [j]] = rounded
        w[:, j + 1:] -= error * inv[j, j + 1:]               # later weights absorb the error
        inv -= np.outer(inv[:, j], inv[j, :]) / inv[j, j]    # column j is settled: take it out
    return w


def output_error(w: np.ndarray, w_approx: np.ndarray, x: np.ndarray) -> float:
    """How far the layer's output moved, relative to its size."""
    return float(np.linalg.norm(x @ w_approx.T - x @ w.T) / np.linalg.norm(x @ w.T))


def speculative_sample(p: np.ndarray, q: np.ndarray, rng: np.random.Generator) -> tuple[int, bool]:
    """One token by draft-then-verify. p is the large model's distribution, q the draft's."""
    guess = int(rng.choice(len(q), p=q))                     # the small model proposes
    if rng.random() < min(1.0, p[guess] / q[guess]):         # the large model accepts...
        return guess, True
    leftover = np.maximum(p - q, 0)                          # ...or rejects, and picks where the draft fell short
    return int(rng.choice(len(p), p=leftover / leftover.sum())), False


def main() -> None:
    row = np.array([[0.12, -0.31, 0.05, 0.27, -0.08]])
    print("one row at 2 bits:", np.round(quantize(row, 2), 2).tolist())

    rng = np.random.default_rng(0)
    W = rng.normal(0, 0.05, (256, 256)).astype(np.float32)
    x = rng.normal(0, 1, (1000, 256)).astype(np.float32)
    print("bits  size vs float32  output error")
    for bits in (8, 4, 3, 2):
        print(f"{bits:4d}  {bits / 32:14.1%}  {output_error(W, quantize(W, bits), x):11.2%}")

    shared = rng.normal(0, 1, (32, 256))                     # realistic inputs: 256 numbers driven by 32 causes
    sample = rng.normal(0, 1, (1000, 32)) @ shared + 0.3 * rng.normal(0, 1, (1000, 256))
    fresh = rng.normal(0, 1, (1000, 32)) @ shared + 0.3 * rng.normal(0, 1, (1000, 256))
    for bits in (4, 3):
        plain = output_error(W, quantize(W, bits), fresh)
        repaired = output_error(W, quantize_compensated(W, bits, sample), fresh)
        print(f"{bits} bits on realistic inputs: plain rounding {plain:.2%}, compensated {repaired:.2%}")

    for name, params_b in (("7B model", 7), ("70B model", 70)):
        print(f"{name}: {params_b * 4:.0f} GB at 32-bit, {params_b * 2:.0f} GB at 16-bit, {params_b * 0.5:.1f} GB at 4-bit")

    p = np.array([0.50, 0.25, 0.15, 0.07, 0.03])             # the large model's next-token probabilities
    q = np.array([0.35, 0.40, 0.05, 0.10, 0.10])             # the draft model's
    draws = [speculative_sample(p, q, rng) for _ in range(100_000)]
    share = np.bincount([token for token, _ in draws], minlength=5) / len(draws)
    print("draft-then-verify output:", np.round(share, 3).tolist(), f"drafts accepted: {np.mean([ok for _, ok in draws]):.1%}")


if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
one row at 2 bits: [[0.08, -0.31, 0.08, 0.27, -0.12]]
bits  size vs float32  output error
   8           25.0%        0.65%
   4           12.5%       10.96%
   3            9.4%       23.50%
   2            6.2%       55.08%
4 bits on realistic inputs: plain rounding 11.18%, compensated 2.96%
3 bits on realistic inputs: plain rounding 24.30%, compensated 6.40%
7B model: 28 GB at 32-bit, 14 GB at 16-bit, 3.5 GB at 4-bit
70B model: 280 GB at 32-bit, 140 GB at 16-bit, 35.0 GB at 4-bit
draft-then-verify output: [0.497, 0.251, 0.151, 0.071, 0.03] drafts accepted: 74.8%
```

## Where it shows up

- **Local inference:** llama.cpp and its GGUF files, Ollama, MLX, with 4-bit as the usual default.
- **Data centres:** 8-bit and 4-bit floating-point formats supported in hardware; quantized KV caches.
- **Translation systems** can train a smaller student on a teacher’s translations ([sequence-level distillation](/ai/distillation/training-a-student/)).
- **Provider serving stacks** use speculative decoding, batching and prefix caches.

<div class="callout callout-dated" markdown="1">
**As of December 2026.** 4-bit weights are the routine deployment choice for open models; research pushes to 2 to 3 bits with learned codebooks. Ternary (1.58-bit) models have reached 27 billion parameters (Ternary Bonsai, 2026, converted from a trained Qwen model, about 7 GB). Flagship API prices range from about 3 to 10 dollars per million input tokens, with fast small tiers well under 1 dollar.
</div>

## The papers

One paper for each of the three ideas, and a survey for everything this page names only in passing.

{% include paper.html id="hinton-2015" %}

{% include paper.html id="frantar-2022" %}

{% include paper.html id="leviathan-2022" %}

{% include paper.html id="gao-2026" %}

## Limits

- **Below about 4 bits**, the loss shows first on hard reasoning and rare knowledge, which average benchmark scores under-report. Measure on your own task ([Evaluating LLMs](/ai/llms/evaluating-llms/)).
- **A distilled student can inherit mistakes.** Measure both models against independent labels and include a student trained on labels alone.
- **Speculative decoding helps only when the draft model is often right.** On hard, surprising text the large model ends up doing nearly every token itself, plus the cost of the drafts.
- **Calibration data can mislead.** A model quantised on one kind of text is protected for that kind.
- **Efficiency gains get spent.** Cheaper tokens lead to longer contexts, more reasoning and more agents.

## Check yourself

<details class="check">
<summary>A 4-bit model is an eighth the size of the 32-bit one. Why does it also generate faster on the same machine?</summary>
<p>When one request is served at a time, speed is limited by how fast the weights can be read from memory, since every token needs all of them. An eighth of the bytes pass by in an eighth of the time.</p>
</details>

<details class="check">
<summary>In the program, compensation cuts the 4-bit error from 11% to 3% on the realistic inputs and does almost nothing on the fully random ones. Why?</summary>
<p>Compensation moves one weight's error onto other weights whose inputs move together with its own, so that the errors cancel in the output. Fully random inputs do not move together, so there is nothing to cancel against. Real activations are strongly correlated, which is why the method works in practice and why it needs calibration data that looks like real use.</p>
</details>

<details class="check">
<summary>A student is trained on a teacher's outputs and never sees a single example of the class "3". It still recognises 3s. Where did it learn them?</summary>
<p>From the small probabilities the teacher gave to "3" on other digits: this 8 is slightly like a 3, that 5 a little more so. Those ratios describe what a 3 looks like relative to everything else. Hard labels would have carried none of that.</p>
</details>

<details class="check">
<summary>At one position the large model gives a token probability 0.10 and the draft model gave it 0.50. The draft proposes it. What happens, and how often does this token end up in the output?</summary>
<p>It is accepted with probability 0.10 / 0.50 = 0.2. It is proposed half the time and kept a fifth of those times, so it appears with probability 0.5 × 0.2 = 0.10, which is exactly what the large model wanted. Because 0.10 is below 0.50, it is never picked on a rejection.</p>
</details>

<details class="check">
<summary>You have 24 GB of memory. One option is a 12 billion parameter model at 16 bits, another is a 40 billion parameter model at 4 bits. Both fit. Which would you try first, and what would you check?</summary>
<p>The larger model at 4 bits: with good rounding it keeps most of its quality, and it started far more capable. Check it on your own task, with attention to the hardest cases, since low-bit damage shows there first. Also check speed: both read about the same number of bytes per token, so they should be similar.</p>
</details>
