---
title: "Fine-Tuning and LoRA"
description: "When prompting is not enough, you can change the weights. Full fine-tuning is expensive and heavy; LoRA gets most of the benefit by training a tiny add-on. Learn how it works and when to reach for it."
level: Intermediate
time: 15 min
prereqs:
  - /ai/llms/gpt-1-2-3/
next:
  - /ai/frontier/efficient-inference/
papers:
  - hu-2021
---

## The problem

You need a model that writes in your company's support style, or classifies your internal ticket types, or speaks a dialect it handles poorly. Prompting gets you part of the way. Full fine-tuning updates every weight: for a 70-billion-parameter model that means 140 GB of gradients and optimiser state on top of the model, and a separate 140 GB copy of the model for every customer or task.

## Building the idea

### Step 1: Decide whether to change weights at all

Try in this order: a better prompt with examples; retrieval ([Retrieval-augmented Generation](/ai/llms/retrieval-augmented-generation/)) if the gap is *knowledge*; fine-tuning if the gap is *behaviour, style or a narrow skill* and you have at least a few hundred good examples. Fine-tuning is a poor way to add facts and a good way to change habits.

### Step 2: Full fine-tuning

Continue training on your data with a small learning rate ([Training in Practice](/ai/neural-networks/training-in-practice/)). It works, it is costly, and it risks **catastrophic forgetting**: the model improves on your task and degrades elsewhere.

### Step 3: The observation behind LoRA

When a large model is fine-tuned, the *change* to each weight matrix turns out to be simple: it can be approximated well by a matrix of very low **rank** ([Clustering and PCA](/ai/ml/clustering-and-pca/)), meaning it is the product of a tall thin matrix and a short wide one.

### Step 4: Train only the change, in factored form

Freeze the original matrix `W`. Beside it, add `B @ A`, where `A` has `r` rows and `B` has `r` columns, with `r` small (4 to 64). The layer computes `x @ (W + B @ A)`. Train only `A` and `B`. Start `B` at zero so the model is unchanged at step zero.

### Step 5: Count

For one 4,096×4,096 matrix at rank 8: 65,536 trainable numbers in place of 16.8 million, 0.39%. In the program's small example, a rank-2 adapter of 256 numbers brings the error from 0.0355 to zero on a task that needed a low-rank change, with the 4,096 original weights untouched.

### Step 6: What you get

Training needs a fraction of the memory. The result is a small file (megabytes) you can store per customer and swap at run time over one shared base model. And after training you can **merge**: compute `W + B @ A` once and the model has its original shape and speed.

### Step 7: QLoRA and friends

Load the frozen base in 4-bit precision ([Efficient Inference](/ai/frontier/efficient-inference/)) and train LoRA adapters on top; a model that needed a data-centre GPU can be adapted on a single consumer card. Variants (DoRA, rank-stabilised LoRA) adjust details; the idea is unchanged.

### Step 8: At the frontier

Hosted fine-tuning APIs for large models use adapter methods like this under the hood. The largest providers also offer reinforcement fine-tuning, where you supply a grader instead of examples ([From Base Model to Assistant](/ai/llms/base-model-to-assistant/), [Reasoning Models](/ai/frontier/reasoning-models/)).

## The paper

{% include paper.html id="hu-2021" %}

**The problem they had.** Fine-tuning GPT-3-sized models per task was impractical to train and to deploy.

**The idea.** Hypothesise that the weight update has low "intrinsic rank", and parameterise it as a product of two small matrices. On GPT-3 it matched full fine-tuning with 10,000 times fewer trainable parameters and no added inference latency.

**What to read.** Sections 1 and 4.1, and figure 1. Section 7 investigates what rank is needed (often 1 to 8 is enough).

**What it changed.** It made customising large models affordable, and it is the reason model hubs host hundreds of thousands of adapters.

## Try it yourself

{% include viz.html type="lora" %}

Three 16 × 16 matrices, shaded teal for positive numbers and rose for negative. W is the frozen pretrained matrix. ΔW is the change the new task needs. B @ A is what LoRA learns: the product of a tall, thin B and a short, wide A, drawn at their true proportions. Press Train and watch B @ A grow towards ΔW while W never changes.

1. Set the true rank of the change to 2 and find the smallest adapter rank r that gets the error to zero. Every rank from 2 upwards works; rank 1 stalls at 31%.
2. Set the true rank to Full. No adapter rank up to 8 gets the error to zero: a change that touches every direction needs a full matrix. LoRA works in practice because the changes fine-tuning makes turn out to be low-rank.
3. Train to zero error, then press Merge. W and B @ A become one matrix of the original shape: the adapter costs nothing when the model runs.

## Getting the data ready

- **Use the exact format the model will meet.** Fine-tuning examples are rendered with the same chat template, system message and tool descriptions as in production. A mismatch here is the most common reason a fine-tune disappoints.
- **A few hundred good examples is a real dataset.** Write or collect them from the task itself, fix their mistakes by hand, and remove near-copies ([Data for Language Models](/ai/llms/training-data/)).
- **Cover the edges.** Include the awkward inputs and the cases where the right answer is "I cannot tell".
- **Hold some back.** Keep a validation set the adapter never trains on, split by source, and stop when its loss stops improving. A small set is easy to memorise.
- **Check for private data** before any of it becomes weights.

## Build it by hand

**What you will have at the end.** A frozen weight matrix adapted to a new task by training 256 numbers instead of 4,096, with gradients worked out by hand.

**Before you start.** [Training in Practice](/ai/neural-networks/training-in-practice/). [NumPy for this track](/ai/math/numpy/), build 6.

### Build 1: A pretrained layer and a new task

```python
rng = np.random.default_rng(0)
d, rank = 64, 2
W = rng.normal(0, 1, (d, d)) / np.sqrt(d)            # pretrained weights: frozen
shift = rng.normal(0, 1, (d, 2)) @ rng.normal(0, 1, (2, d)) / d
W_target = W + shift                                 # the behaviour the new task needs

X = rng.normal(0, 1, (512, d))
Y = X @ W_target.T
```

`W` stands for one weight matrix of a trained model. The new task needs slightly different behaviour, `W_target`, and the difference between them is built from two thin matrices, so it has **rank** 2: every row of the change is a mixture of just two patterns. That is the bet LoRA makes about real fine-tuning: the change a task needs is simple even when the model is large. `X` and `Y` are example inputs and the outputs the task wants.

### Build 2: Two thin matrices beside the frozen one

```python
A = rng.normal(0, 0.01, (rank, d))                   # trainable, small random start
B = np.zeros((d, rank))                              # trainable, starts at zero: no change at first
before = np.mean((X @ W.T - Y) ** 2)
```

Leave `W` alone. Add a correction `B @ A`, where `A` is `(rank, d)` and `B` is `(d, rank)`. `B` starts at zero, so at first the correction is zero and the model behaves exactly as before.

### Build 3: Train only the correction

```python
for _ in range(2000):
    error = X @ (W + B @ A).T - Y                    # W is used but never updated
    grad_delta = 2 * error.T @ X / len(X)            # gradient for the full d x d update...
    grad_B, grad_A = grad_delta @ A.T, B.T @ grad_delta   # ...routed into the two thin matrices
    B -= 0.02 * grad_B
    A -= 0.02 * grad_A
after = np.mean((X @ (W + B @ A).T - Y) ** 2)
```

The layer's output uses `W + B @ A`, and only `A` and `B` are updated. `grad_delta` is the gradient the full matrix would have received; the chain rule routes it into the two factors: `B` gets it times `A` transposed, `A` gets `B` transposed times it.

### Build 4: Count what was trained

```python
full, lora = d * d, rank * d * 2
print(f"error before: {before:.4f}  after: {after:.6f}")
print(f"trainable numbers: {lora} instead of {full} ({lora / full:.1%})")

# Real scale: one 4096 x 4096 attention matrix, rank 8.
print(f"at d=4096, rank 8: {2 * 8 * 4096:,} instead of {4096 * 4096:,} ({2 * 8 * 4096 / 4096 ** 2:.2%})")
merged = W + B @ A                                   # after training, fold it in: zero extra cost
print("merged matrix has the original shape:", merged.shape)
```

After training, `B @ A` can be added into `W` once, so the adapted model runs at exactly the original speed. This technique is **LoRA** (low-rank adaptation).

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
error before: 0.0355  after: 0.000000
trainable numbers: 256 instead of 4096 (6.2%)
at d=4096, rank 8: 65,536 instead of 16,777,216 (0.39%)
merged matrix has the original shape: (64, 64)
```

The error should fall from about 0.035 to almost zero with 6% of the parameters trained.

**Break it on purpose.** Change `d, rank = 64, 2` to `d, rank = 64, 1` and run it again. These lines change:

```text
error before: 0.0355  after: 0.011432
trainable numbers: 128 instead of 4096 (3.1%)
```

The task's change has rank 2 and the adapter now has rank 1, so it can capture only one of the two patterns. The error falls and then stops well above zero. If a LoRA fine-tune plateaus, the rank may be too small for the task.

### Take it further

- Initialise `B` randomly instead of at zero. The model's behaviour changes before any training has happened. Why is that a problem for fine-tuning?
- Make the task's change full rank and plot the final error against adapter rank 1, 2, 4, 8, 16.
- Train two adapters for two different tasks on the same `W` and switch between them at run time.
- Compare with full fine-tuning: update `W` directly with `grad_delta` and count how many numbers changed.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
lora_layer(x):
    return x · (W + B · A)        # W frozen; A and B are trainable; B starts at 0

fine_tune_with_lora(model, data, rank):
    freeze every weight of model
    for each attention matrix W in model:
        attach A (rank × d_in) and B (d_out × rank)
    train only the A and B matrices on data
    optionally: W = W + B · A for each layer, then discard A and B
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""LoRA: adapt a frozen weight matrix by training two thin matrices beside it."""
import numpy as np

def main() -> None:
    rng = np.random.default_rng(0)
    d, rank = 64, 2
    W = rng.normal(0, 1, (d, d)) / np.sqrt(d)            # pretrained weights: frozen
    shift = rng.normal(0, 1, (d, 2)) @ rng.normal(0, 1, (2, d)) / d
    W_target = W + shift                                 # the behaviour the new task needs

    X = rng.normal(0, 1, (512, d))
    Y = X @ W_target.T

    A = rng.normal(0, 0.01, (rank, d))                   # trainable, small random start
    B = np.zeros((d, rank))                              # trainable, starts at zero: no change at first
    before = np.mean((X @ W.T - Y) ** 2)
    for _ in range(2000):
        error = X @ (W + B @ A).T - Y                    # W is used but never updated
        grad_delta = 2 * error.T @ X / len(X)            # gradient for the full d x d update...
        grad_B, grad_A = grad_delta @ A.T, B.T @ grad_delta   # ...routed into the two thin matrices
        B -= 0.02 * grad_B
        A -= 0.02 * grad_A
    after = np.mean((X @ (W + B @ A).T - Y) ** 2)

    full, lora = d * d, rank * d * 2
    print(f"error before: {before:.4f}  after: {after:.6f}")
    print(f"trainable numbers: {lora} instead of {full} ({lora / full:.1%})")

    # Real scale: one 4096 x 4096 attention matrix, rank 8.
    print(f"at d=4096, rank 8: {2 * 8 * 4096:,} instead of {4096 * 4096:,} ({2 * 8 * 4096 / 4096 ** 2:.2%})")
    merged = W + B @ A                                   # after training, fold it in: zero extra cost
    print("merged matrix has the original shape:", merged.shape)

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
error before: 0.0355  after: 0.000000
trainable numbers: 256 instead of 4096 (6.2%)
at d=4096, rank 8: 65,536 instead of 16,777,216 (0.39%)
merged matrix has the original shape: (64, 64)
```

The output shows the three properties that made LoRA the default way to fine-tune. The error falls to zero, because the change the task needs has rank 2 and so does the adapter. Only 256 of the 4,096 numbers were trained (6.2%), and at real scale, a 4,096-wide matrix with rank 8, the share falls to 0.39%. And the merged matrix has the original 64 × 64 shape, so the fine-tuned model is exactly as fast as the original.

## Where it shows up

- **Hugging Face PEFT**, and the fine-tuning services of the model providers.
- **Image generation:** style and character LoRAs for diffusion models are the most widely shared adapters in existence.
- **Multi-tenant serving:** one base model in memory, a different adapter per request.
- **On-device personalisation**, where only an adapter is trained and stored.

## Limits

- If the needed change is not low-rank (a new language, a new modality), a small adapter underfits.
- Still needs good training data, and can still overfit or forget.
- Does not add reliable factual knowledge; use retrieval for that.
- An adapter is tied to the exact base model it was trained on.

## Check yourself

<details class="check">
<summary>Why does LoRA initialise B to zero?</summary>
<p>So that <code>B @ A</code> is zero and the model starts exactly as the pretrained model; training then moves it gradually.</p>
</details>

<details class="check">
<summary>After merging, how much slower is a LoRA-adapted model at inference?</summary>
<p>Not at all. <code>W + B @ A</code> is a single matrix of the original size.</p>
</details>

<details class="check">
<summary>Your model does not know your product catalogue. Fine-tune or retrieve?</summary>
<p>Retrieve. That is a knowledge gap, and facts change; fine-tuning is for behaviour.</p>
</details>

<details class="check">
<summary>What does "rank 8" limit?</summary>
<p>The adapter can only change the layer's output along 8 independent directions.</p>
</details>
