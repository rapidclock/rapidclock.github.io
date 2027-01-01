---
title: "Fine-Tuning and LoRA"
description: "When prompting is not enough, you can change the weights. See why full fine-tuning is heavy, what it means for a change to be low-rank, and how LoRA trains 0.4% of the numbers for the same result. Build it, and find where it stops working."
level: Intermediate
time: 25 min
prereqs:
  - /ai/llms/gpt-1-2-3/
  - /ai/math/rank-and-svd/
next:
  - /ai/frontier/efficient-inference/
papers:
  - biderman-2024
  - hu-2021
---

## The problem

You need a model that writes in your company's support style, or sorts tickets into your internal categories, or handles a dialect it is poor at. A better prompt gets you part of the way and then stops.

The direct fix is **fine-tuning**: keep training the model on your examples. For a 70-billion-parameter model, count what that takes.

- **Memory.** The weights alone are 140 GB. Training needs a gradient for every weight, and the optimiser keeps more numbers per weight on top. Several times 140 GB.
- **Storage.** The result is a new 140 GB model. One per customer, or per task.
- **Risk.** Every weight moved, so anything the model could do may have been disturbed.

All that, to teach a model a tone of voice. The change you want is small. The machinery for making it is not.

## Building the idea

### Step 1: Decide whether to change weights at all

Try things in this order, and stop at the first that works.

1. **A better prompt**, with instructions and a few examples.
2. **Retrieval** ([Retrieval-augmented Generation](/ai/llms/retrieval-augmented-generation/)), if what is missing is *knowledge*: your product catalogue, last week's policy.
3. **Fine-tuning**, if what is missing is *behaviour*: a style, a format, a narrow skill, and you have at least a few hundred good examples.

The rule of thumb: fine-tuning is a poor way to add facts and a good way to change habits. Facts change, and you cannot easily remove one from weights. Habits are exactly what training shapes.

### Step 2: Full fine-tuning, and what it costs

Full fine-tuning continues training on your data with a small learning rate ([Training in Practice](/ai/neural-networks/training-in-practice/)). It works. It costs the memory and storage counted above, and it risks **catastrophic forgetting**: the model improves on your task and gets worse at things your examples never mentioned, because nothing held those weights in place.

### Step 3: What does the change look like?

Here is the question that leads to a better method. After full fine-tuning, subtract the old weights from the new. What is left is the *change*. Does it have any structure?

First, a way to describe structure, built up in full in [Rank and the SVD](/ai/math/rank-and-svd/). The simplest possible change to a layer is a single rule: "when the input looks like *this*, push the output *that way*". One input pattern, one output direction. Written as a matrix, that is a column times a row, and it is said to have **rank** 1. A change made of two such rules has rank 2, and so on. A full 4,096×4,096 matrix can hold 4,096 independent rules.

The program fine-tunes a small layer on a new task and then measures how strongly its change acts along each independent direction:

```text
full fine-tuning: error 0.0000; strength of its change along the top 4 directions: [1.22 0.86 0.   0.  ]
```

Two directions, then nothing. All 4,096 weights were free to move, and what they did amounts to two rules.

The program's task was built to need exactly two. Real full fine-tuning is less tidy. It moves hundreds of directions, most of them a little. The surprise in the LoRA paper is that most of them are not needed. Hold the change to a rank below 10 and the model often learns the new task just as well. It makes sense once said. The pretrained model already has the features. A new style or task mostly needs a few of them re-routed, not everything relearned.

### Step 4: Train only the change, in factored form

If the change is going to be a few rules, store and train it as a few rules.

Freeze the original matrix `W`. Beside it, add two thin matrices: `A` with `r` rows, the input patterns to look for, and `B` with `r` columns, the output directions to push. Their product `B @ A` is a full-size matrix of rank at most `r`. The layer now computes with `W + B @ A`, and only `A` and `B` are trained.

Start `B` at zero. Then `B @ A` is zero and the model begins exactly as the pretrained one. `A` starts small and random. (Start both at zero and nothing ever moves. The build shows why.)

This is **LoRA**, low-rank adaptation. On the same task as before:

```text
LoRA, rank 2:     error 0.0000
```

The same result as full fine-tuning, with `W` untouched.

### Step 5: Count

```text
trained numbers: full 4096, LoRA 256 (6.2%)
one 4096 x 4096 matrix at rank 8: 65,536 instead of 16,777,216 (0.39%)
```

The saving grows with the size of the matrix, because a thin matrix grows with the width and a full one with its square. At real scale it is a factor of hundreds per matrix, and adapters are usually put on only some matrices. The LoRA paper adapted GPT-3 with 10,000 times fewer trained parameters.

### Step 6: What you get

- **Cheap training.** Gradients and optimiser state are needed only for `A` and `B`.
- **A small file.** The adapter is megabytes, not 140 GB. Store one per customer and keep a single copy of the base model in memory, swapping adapters per request.
- **No cost at run time.** After training, compute `W + B @ A` once and store it in place of `W`. This is **merging**. The model has its original shape and speed.
- **Less forgetting.** The base weights never moved, and the change is confined to a few directions.

### Step 7: Where it stops working

The rank is a hard limit on what the adapter can express. Give the same task a rank-1 adapter:

```text
LoRA, rank 1:     error 0.0117
```

It learns one of the two rules and stalls. And if the task needs a change that is not low-rank at all, a small adapter barely helps: with a full-rank change in the program, rank 2 moves the error from 0.0159 only to 0.0140.

In practice that is the difference between teaching a habit and teaching a subject. A tone, a format or a classification scheme is a few rules. A new language or a new field of knowledge is not.

### Step 8: In practice

**QLoRA** loads the frozen base in 4-bit precision ([Efficient Inference](/ai/frontier/efficient-inference/)) and trains LoRA adapters on top, so a model that needed a data-centre GPU can be adapted on one consumer card. Variants such as DoRA adjust details. The idea is unchanged.

Hosted fine-tuning services for large models use adapter methods like this underneath. Some also offer reinforcement fine-tuning, where you supply a grader in place of examples ([From Base Model to Assistant](/ai/llms/base-model-to-assistant/)). Such a service can end. OpenAI closed its self-serve fine-tuning in December 2026, and a model tuned there lives only as long as its base model. Keep your examples and your tests, so that you can move.

## What people get wrong

- **"Fine-tune the model on our documents so it knows them."** That is a knowledge gap. Use retrieval. Fine-tuning on documents gives a model that sounds like your documents and still gets their facts wrong.
- **"LoRA is an approximation, so it is a worse fine-tune."** When the needed change is low-rank it is the *same* fine-tune, as the program shows. It is worse only when the rank is too small for the task.
- **"A higher rank is always better."** A higher rank can express more, costs more, and overfits a small dataset more easily. Start low and raise it only if training plateaus.
- **"An adapter slows the model down."** Merged, it adds nothing. Unmerged, it adds a small extra multiplication, which is the price of swapping adapters per request.
- **"An adapter can be moved to a newer base model."** It is a correction to one specific set of weights. On a newly trained model it is noise. On a close relative, such as another fine-tune of the same base model, it may still work. Test it there like a new model.
- **"Fine-tuning is the first thing to try."** It is the third. A prompt costs nothing and can be changed in a minute.

## Try it yourself

{% include viz.html type="lora" %}

Three 16 × 16 matrices, shaded teal for positive numbers and rose for negative. W is the frozen pretrained matrix. ΔW is the change the new task needs. B @ A is what LoRA learns: the product of a tall, thin B and a short, wide A, drawn at their true proportions. Press Train and watch B @ A grow towards ΔW while W never changes.

1. Set the true rank of the change to 2 and find the smallest adapter rank r that gets the error to zero. Every rank from 2 upwards works; rank 1 stalls at 31%.
2. Set the true rank to Full. No adapter rank up to 8 gets the error to zero: a change that touches every direction needs a full matrix. LoRA works in practice because a low-rank change is often enough for a new habit, even where full fine-tuning would move many more directions.
3. Train to zero error, then press Merge. W and B @ A become one matrix of the original shape: the adapter costs nothing when the model runs.

## Getting the data ready

- **Use the exact format the model will meet.** Fine-tuning examples are rendered with the same chat template, system message and tool descriptions as in production. A mismatch here is the most common reason a fine-tune disappoints.
- **A few hundred good examples is a real dataset.** Write or collect them from the task itself, fix their mistakes by hand, and remove near-copies ([Data for Language Models](/ai/llms/training-data/)).
- **Cover the edges.** Include the awkward inputs and the cases where the right answer is "I cannot tell".
- **Hold some back.** Keep a validation set the adapter never trains on, split by source, and stop when its loss stops improving. A small set is easy to memorise.
- **Check for private data** before any of it becomes weights.

## Build it by hand

You will fine-tune a layer the full way and look at the change it made, then get the same result by training two thin matrices beside the frozen layer, count what was trained, and merge. About 50 lines of NumPy.

You need [Linear Regression](/ai/ml/linear-regression/) for the gradient of a squared error, and [NumPy for this track](/ai/math/numpy/), builds 5 and 6.

### Build 1: Measure how far a layer is from the task

```python
D = 64                                                   # the layer maps 64 numbers to 64 numbers

def test_error(W, W_target, rng):
    """How far is this layer from the behaviour the task needs, on inputs it has not seen?"""
    X = rng.normal(0, 1, (2000, D))
```

The layer is a 64×64 matrix `W`. The task is another matrix `W_target`. The error is how differently they treat fresh random inputs.

### Build 2: Full fine-tuning

```python
def full_finetune(W, X, Y, steps=3000, lr=0.02):
    """Ordinary fine-tuning: every one of the D x D weights is trained."""
    W = W.copy()
    for _ in range(steps):
        error = X @ W.T - Y
        W -= lr * 2 * error.T @ X / len(X)
    return W
```

Gradient descent on every entry of `W`. `error.T @ X` is the gradient of the squared error with respect to the whole matrix, 4,096 numbers.

### Build 3: LoRA

```python
def lora_finetune(W, X, Y, rank, rng, steps=3000, lr=0.02):
    """LoRA: W stays frozen. Only the thin matrices A and B are trained."""
    A = rng.normal(0, 0.01, (rank, D))                   # small random start
    B = np.zeros((D, rank))                              # zero: the model is unchanged at step 0
    for _ in range(steps):
        error = X @ (W + B @ A).T - Y                    # W is used and never updated
        grad_delta = 2 * error.T @ X / len(X)            # gradient for a full D x D change...
        grad_B, grad_A = grad_delta @ A.T, B.T @ grad_delta   # ...routed into the two thin matrices
        B -= lr * grad_B
        A -= lr * grad_A
    return A, B
```

Compare the loop with Build 2. The forward pass uses `W + B @ A` where Build 2 used `W`. `grad_delta` is the *same* gradient as before, the one a full update would use. The next line routes it into the thin matrices by the chain rule: `B`'s gradient is `grad_delta @ A.T` and `A`'s is `B.T @ grad_delta`.

That line also shows why both cannot start at zero. `B`'s gradient is multiplied by `A`, and `A`'s by `B`. If both are zero, both gradients are zero for ever.

### Build 4: Run the experiment

```python
rng = np.random.default_rng(0)
W = rng.normal(0, 1, (D, D)) / np.sqrt(D)            # the pretrained layer
change = rng.normal(0, 1, (D, 2)) @ rng.normal(0, 1, (2, D)) / D
W_target = W + change                                # what the new task needs: a rank-2 change
print(f"before any training, error on the new task: {test_error(W, W_target, rng):.4f}")

X = rng.normal(0, 1, (512, D))                       # 512 examples of the new task
Y = X @ W_target.T

full = full_finetune(W, X, Y)
sizes = np.linalg.svd(full - W, compute_uv=False)    # how many directions did the change use?
print(f"full fine-tuning: error {test_error(full, W_target, rng):.4f}; "
      f"strength of its change along the top 4 directions: {np.round(sizes[:4], 2)}")

rank = 2
A, B = lora_finetune(W, X, Y, rank, rng)
print(f"LoRA, rank {rank}:     error {test_error(W + B @ A, W_target, rng):.4f}")
print(f"trained numbers: full {D * D}, LoRA {2 * rank * D} ({2 * rank * D / D ** 2:.1%})")
print(f"one 4096 x 4096 matrix at rank 8: {2 * 8 * 4096:,} instead of {4096 * 4096:,} ({2 * 8 * 4096 / 4096 ** 2:.2%})")
merged = W + B @ A                                   # fold the adapter in: no extra cost at run time
print("merged matrix has the original shape:", merged.shape)
```

`change` is built as a 64×2 matrix times a 2×64 matrix, so it has rank 2 by construction. `np.linalg.svd(..., compute_uv=False)` returns the strength of a matrix along each of its independent directions, largest first. The last lines count the trained numbers and merge.

### Check it

Run the complete program (it is under "In code"). It prints:

```text
before any training, error on the new task: 0.0348
full fine-tuning: error 0.0000; strength of its change along the top 4 directions: [1.22 0.86 0.   0.  ]
LoRA, rank 2:     error 0.0000
trained numbers: full 4096, LoRA 256 (6.2%)
one 4096 x 4096 matrix at rank 8: 65,536 instead of 16,777,216 (0.39%)
merged matrix has the original shape: (64, 64)
```

- Full fine-tuning reaches zero error, and its change has two non-zero strengths.
- LoRA at rank 2 reaches zero error with 256 trained numbers.
- The merged matrix is 64×64, the shape of the original.

**Break it on purpose, twice.**

Give it too little rank. Change `rank = 2` to `rank = 1`:

```text
LoRA, rank 1:     error 0.0117
trained numbers: full 4096, LoRA 128 (3.1%)
```

The error falls from 0.0348 and stops. The adapter has room for one rule and the task needs two. A LoRA fine-tune that plateaus early may simply have too small a rank.

Then start both matrices at zero. Restore the rank, and in `lora_finetune` change `A = rng.normal(0, 0.01, (rank, D))` to `A = np.zeros((rank, D))`:

```text
LoRA, rank 2:     error 0.0358
```

Nothing was learned. The error is where it started, give or take the random test inputs. Each matrix's gradient is multiplied by the other, so two zeros stay zero.

### Take it further

1. Make the task's change full-rank: replace the `change` line with `change = rng.normal(0, 1, (D, D)) / D`. What do the four strengths look like now, and how far does a rank-2 adapter get? Rank 16?
2. Train two adapters for two different tasks on the same `W`. Check that you can switch between tasks by swapping 256 numbers.
3. Swap the initialisation: `A` zero and `B` small random. Does it still train? Why is the model still unchanged at step 0?
4. After training, compare `B @ A` with `change` entry by entry. Then compare `A` and `B` with the two factors `change` was built from. Why do the products match when the factors do not?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
lora_layer(x):
    return x × (W + B × A)        # W frozen; A is r × d, B is d × r

setup:
    A = small random numbers
    B = zeros                     # so B × A = 0 and the model starts unchanged

train:
    for each batch:
        compute the loss using W + B × A
        update A and B only

merge (after training):
    W = W + B × A                 # original shape, original speed
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""LoRA: adapt a frozen weight matrix by training two thin matrices beside it."""
import numpy as np

D = 64                                                   # the layer maps 64 numbers to 64 numbers

def test_error(W, W_target, rng):
    """How far is this layer from the behaviour the task needs, on inputs it has not seen?"""
    X = rng.normal(0, 1, (2000, D))
    return float(np.mean((X @ W.T - X @ W_target.T) ** 2))

def full_finetune(W, X, Y, steps=3000, lr=0.02):
    """Ordinary fine-tuning: every one of the D x D weights is trained."""
    W = W.copy()
    for _ in range(steps):
        error = X @ W.T - Y
        W -= lr * 2 * error.T @ X / len(X)
    return W

def lora_finetune(W, X, Y, rank, rng, steps=3000, lr=0.02):
    """LoRA: W stays frozen. Only the thin matrices A and B are trained."""
    A = rng.normal(0, 0.01, (rank, D))                   # small random start
    B = np.zeros((D, rank))                              # zero: the model is unchanged at step 0
    for _ in range(steps):
        error = X @ (W + B @ A).T - Y                    # W is used and never updated
        grad_delta = 2 * error.T @ X / len(X)            # gradient for a full D x D change...
        grad_B, grad_A = grad_delta @ A.T, B.T @ grad_delta   # ...routed into the two thin matrices
        B -= lr * grad_B
        A -= lr * grad_A
    return A, B

def main() -> None:
    rng = np.random.default_rng(0)
    W = rng.normal(0, 1, (D, D)) / np.sqrt(D)            # the pretrained layer
    change = rng.normal(0, 1, (D, 2)) @ rng.normal(0, 1, (2, D)) / D
    W_target = W + change                                # what the new task needs: a rank-2 change
    print(f"before any training, error on the new task: {test_error(W, W_target, rng):.4f}")

    X = rng.normal(0, 1, (512, D))                       # 512 examples of the new task
    Y = X @ W_target.T

    full = full_finetune(W, X, Y)
    sizes = np.linalg.svd(full - W, compute_uv=False)    # how many directions did the change use?
    print(f"full fine-tuning: error {test_error(full, W_target, rng):.4f}; "
          f"strength of its change along the top 4 directions: {np.round(sizes[:4], 2)}")

    rank = 2
    A, B = lora_finetune(W, X, Y, rank, rng)
    print(f"LoRA, rank {rank}:     error {test_error(W + B @ A, W_target, rng):.4f}")
    print(f"trained numbers: full {D * D}, LoRA {2 * rank * D} ({2 * rank * D / D ** 2:.1%})")
    print(f"one 4096 x 4096 matrix at rank 8: {2 * 8 * 4096:,} instead of {4096 * 4096:,} ({2 * 8 * 4096 / 4096 ** 2:.2%})")
    merged = W + B @ A                                   # fold the adapter in: no extra cost at run time
    print("merged matrix has the original shape:", merged.shape)

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
before any training, error on the new task: 0.0348
full fine-tuning: error 0.0000; strength of its change along the top 4 directions: [1.22 0.86 0.   0.  ]
LoRA, rank 2:     error 0.0000
trained numbers: full 4096, LoRA 256 (6.2%)
one 4096 x 4096 matrix at rank 8: 65,536 instead of 16,777,216 (0.39%)
merged matrix has the original shape: (64, 64)
```

## Training it in practice

Real fine-tuning sets are small and contain mistakes. So the question is not only "did it learn the habit?" but "what else did it change?". The program gives a layer a new habit made of four rules. It has 100 examples to learn from, all slightly wrong:

```text
LoRA, rank 1       habit learned  44%   unwanted change  1.43
LoRA, rank 2       habit learned  70%   unwanted change  1.47
LoRA, rank 4       habit learned 103%   unwanted change  1.00
LoRA, rank 8       habit learned 104%   unwanted change  2.90
LoRA, rank 16      habit learned 104%   unwanted change  5.43
LoRA, rank 64      habit learned 104%   unwanted change 10.48
full fine-tuning   habit learned 104%   unwanted change 10.48
learning rate, rank 4
  0.0005           habit learned  22%   unwanted change  0.68
  0.005            habit learned  93%   unwanted change  0.83
  0.05             habit learned 103%   unwanted change  1.00
  0.5              habit learned nan%   unwanted change   nan
```

### Which rank?

Below 4 there is no room for the habit. The adapter learns the strongest rules in full and leaves out the others. The last column counts this lopsided habit as unwanted too, and that is most of the 1.43 and 1.47. From 4 up the habit is learned completely, and everything after that is damage: the extra directions have nothing to learn but the mistakes in the examples. At rank 64, LoRA does exactly what full fine-tuning does. The limit you put up with to save memory turns out to protect the model.

You do not know the right rank in advance. Start at 8 or 16. Raise it if the *training* loss stays high. If the training loss is low and new examples are poor, a lower rank, fewer passes or better data will help. {% include paper.html id="biderman-2024" compact=true %} measured the same trade on real models: LoRA learned less than full fine-tuning on code and maths, and forgot less of everything else.

### The other settings

- **Learning rate.** Too low looks like "LoRA does not work", as the last lines show. LoRA wants a *higher* rate than full fine-tuning, around ten times higher in the careful tests of [LoRA Without Regret](https://thinkingmachines.ai/blog/lora/) (2025). Around 0.0002 with Adam is a normal first try.
- **Which layers.** Early recipes adapted only the attention matrices. The same study found that this falls clearly behind, and that the MLPs matter most. Adapt all of them.
- **Alpha.** Libraries multiply the adapter by `alpha / rank`. It is a second learning rate under another name. Set it to the rank or twice the rank, leave it alone, and tune the rate.
- **Passes over the data.** One to three. Beyond that, the model starts to recite your examples.

### What usually goes wrong

**The model got worse at everything else.** Keep a small fixed test of ordinary questions and run it before and after. Mixing in some general instruction data, a tenth or more, holds the old skills in place.

**It learned the format wrong.** The chat template in training must match the one in use, down to the last space and line break. Print one training example as raw text and compare it with one real request.

**It never stops talking.** The end-of-reply token was missing from the examples, or the loss skipped it.

**It learned to write the user's messages.** Count the loss only on the assistant's words.

**The gains disappear in use.** Two hundred examples checked by hand beat ten thousand scraped ones. Read fifty at random before each run. The model will copy whatever they have in common, including what you did not notice.

<details class="check" markdown="1">
<summary>The program behind these numbers</summary>

```python
"""Full fine-tuning against LoRA when examples are few and noisy, as they usually are."""
import numpy as np

D = 64                                                             # the layer maps 64 numbers to 64

def tune(W: np.ndarray, X: np.ndarray, Y: np.ndarray, rank: int, rng: np.random.Generator,
         rate: float, steps: int = 1500) -> np.ndarray:
    """Return the change to W. rank 0 means full fine-tuning."""
    full, A, B = np.zeros((D, D)), rng.normal(0, 0.1, (max(rank, 1), D)), np.zeros((D, max(rank, 1)))
    for _ in range(steps):
        change = B @ A if rank else full
        grad = 2 * ((W + change) @ X.T - Y.T) @ X / len(X)
        if not np.isfinite(grad).all():
            return np.full((D, D), np.nan)
        if rank:
            A, B = A - rate * B.T @ grad, B - rate * grad @ A.T
        else:
            full = full - rate * grad
    return B @ A if rank else full

def main() -> None:
    np.seterr(all="ignore")
    rng = np.random.default_rng(0)
    W = rng.normal(0, 1, (D, D)) / np.sqrt(D)                      # the pretrained layer
    needed = rng.normal(0, 1, (D, 4)) @ rng.normal(0, 1, (4, D)) / D   # the new habit: four rules
    X = rng.normal(0, 1, (100, D))                                 # only 100 examples...
    Y = X @ (W + needed).T + rng.normal(0, 0.3, (100, D))          # ...with mistakes in them

    def report(name: str, change: np.ndarray) -> None:
        learned = np.sum(change * needed) / np.sum(needed ** 2)    # how much of the habit is there
        damage = np.sum((change - learned * needed) ** 2)          # everything else that moved
        print(f"{name:18s} habit learned {learned:4.0%}   unwanted change {damage:5.2f}")

    for rank in (1, 2, 4, 8, 16, 64, 0):
        report(f"LoRA, rank {rank}" if rank else "full fine-tuning", tune(W, X, Y, rank, rng, rate=0.05))
    print("learning rate, rank 4")
    for rate in (0.0005, 0.005, 0.05, 0.5):
        report(f"  {rate}", tune(W, X, Y, 4, rng, rate))

if __name__ == "__main__":
    main()
```

</details>

## Where it shows up

- **Hugging Face PEFT**, and the fine-tuning services of the model providers.
- **Image generation:** style and character LoRAs for diffusion models are the most widely shared adapters in existence.
- **Multi-tenant serving:** one base model in memory, a different adapter per request.
- **On-device personalisation**, where only an adapter is trained and stored.

## The paper

{% include paper.html id="hu-2021" %}

## Limits

- **Rank is a ceiling.** If the needed change is not low-rank, as with a new language or a new kind of input, a small adapter underfits.
- **Data still matters.** An adapter can overfit a few hundred examples, and it learns their mistakes.
- **Not for facts.** It does not add reliable knowledge. Use retrieval.
- **Tied to its base.** An adapter fits the model it was trained on, and perhaps a close fine-tune of it. A new base model needs a new adapter.

## Check yourself

<details class="check">
<summary>What does it mean to say a change to a weight matrix has rank 2?</summary>
<p>The change can be written as two "when the input has this pattern, push the output that way" rules added together: a two-column matrix times a two-row matrix. It affects the layer's output along only two independent directions.</p>
</details>

<details class="check">
<summary>Why does LoRA start B at zero, and why not start A at zero as well?</summary>
<p>With B at zero, B @ A is zero, so the model begins exactly as the pretrained model. If A were zero too, both gradients would be zero, since each is multiplied by the other matrix, and training could never start.</p>
</details>

<details class="check">
<summary>After merging, how much slower is a LoRA-adapted model at inference?</summary>
<p>Not at all. <code>W + B @ A</code> is computed once and stored as a single matrix of the original size.</p>
</details>

<details class="check">
<summary>Your model does not know your product catalogue, which changes weekly. Fine-tune or retrieve?</summary>
<p>Retrieve. It is a knowledge gap and the facts change. Fine-tuning is for behaviour, and facts baked into weights go stale and cannot easily be removed.</p>
</details>

<details class="check">
<summary>A rank-4 LoRA fine-tune improves quickly and then plateaus well short of what full fine-tuning achieves. Name the likely cause and one thing to try.</summary>
<p>The task needs a change with more independent directions than four. Raise the rank, or put adapters on more of the model's matrices, and see whether the plateau moves.</p>
</details>
