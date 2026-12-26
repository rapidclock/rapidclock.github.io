---
title: "Editing Weights and Auditing the Damage"
description: "Turn a temporary intervention into a rank-one weight edit. Test a control, find a setting that looks perfect and prove why it fails on a new kind of ticket."
level: Advanced
time: 32 min
requires:
  python: [numpy]
prereqs:
  - /ai/abliteration/removing-a-direction/
  - /ai/abliteration/tracing-a-decision/
  - /ai/math/vectors-and-matrices/
next:
  - /ai/abliteration/several-directions/
  - /ai/distillation/soft-targets/
  - /ai/distillation/release-workshop/
  - /ai/safety/teaching-a-model-to-refuse/
---

## The problem

The support team has eight test tickets. Two ordinary tickets are held by mistake. A teammate removes the tag direction and both go through. So do all four private tickets that needed a review.

You need a change you can save, test and undo. **Can any strength of this edit fix both kinds of mistake without sending tickets to the wrong desk?**

## Building the idea

### Step 1: Make the shared signal visible

Extend the [two-number model](/ai/abliteration/removing-a-direction/) by one coordinate. The input row x contains the old tag (0 or 1), a privacy signal (0 or 1 for now) and a topic (+1 for billing, −1 for access). A layer adds up contributions from three rows of weights W and a constant **bias** b.

| Source | Contribution to the three hidden numbers |
| --- | --- |
| Tag | tag × (2, 2, 0) |
| Privacy | privacy × (1, 1, 1) |
| Topic | topic × (1, −1, 0) |
| Bias | (0.25, 0.25, 0) |

For a tagged, ordinary billing request, add the first, third and last rows. You get (3.25, 1.25, 0). As before, the first number beating the second means billing. Sum **all three** for the hold decision. Above 1.5 means hold. Here the sum is 4.5, a false hold.

Now try an untagged private billing request. You get (2.25, 0.25, 1). The sum is 3.5. Removing the shared part of the first two numbers leaves (1, −1, 1). The sum is 1. We have lost a required hold. The privacy row writes into the tag direction too.

Check what changed between experiments. The third entry here records privacy. The diagnostic channel from the tracing exercise is gone. In the first lesson's private example, the two hidden numbers were identical for two different cases. This time we have extra evidence. The next question is whether enough of it reaches the existing hold rule.

### Step 2: Turn the edit down

Let s be the fraction of the projection to remove. At s = 0.75 we keep one quarter of the shared part. On the tagged ordinary ticket that leaves 4.5 / 4 = 1.125. On the untagged private one the third number stays intact, so we get 2.5 / 4 + 1 = 1.625. The two sit on the right sides of 1.5. How much room do we have? Just 0.125 on the private one.

{% include drill.html id="abl-margin" %}

### Step 3: Move the work out of the request path

For any row h and unit direction d, our running calculation is `h - s * (h @ d) * d`. That is a linear operation. Doubling h doubles the result, and editing a sum gives the sum of the edited parts. So edit each row of W and the bias once. Every new input then sees the same result as the live intervention.

Do the tag row by hand at s = 0.75. Its whole length lies on the line, so (2, 2, 0) becomes (0.5, 0.5, 0). The topic row has zero dot product with d and stays put. The privacy row becomes (0.25, 0.25, 1). What should the bias become?

<details class="check">
<summary>Check the bias</summary>
<p>(0.0625, 0.0625, 0). Leaving the bias alone puts 0.375 extra into every hold score. A correct edit of W alone can still disagree with the live experiment.</p>
</details>

### Step 4: Write that as one matrix

The **outer product** of d with itself is a table. Entry i, j is d[i] times d[j]. For our unit direction (1/√2, 1/√2, 0), the product of any two nonzero entries is 1/2.

```text
D =  0.5  0.5  0
     0.5  0.5  0
     0    0    0
```

Multiply a row by D. Both of the first two outputs are their old average and the third is zero. That is exactly the part to subtract. The identity matrix I simply returns the input. So P = I − sD does the full operation.

| Meaning | Row-vector code |
| --- | --- |
| Live edit | `(x @ W + bias) @ P` |
| Saved edit | `x @ (W @ P) + bias @ P` |
| Change to W alone | `-s * np.outer(W @ d, d)` |

Every row of the change points along the same line. This is a **rank-one edit** when the change is nonzero. In a wide layer use the last formula and subtract the corresponding part from the bias. It avoids building a width-by-width P. The small program builds P so that you can print it.

### Step 5: Try to disprove your explanation

Choose the direction before inspecting the test results. Our toy layer is known, so we can calculate three candidates exactly.

- **Matched** pairs differ only in the tag. The input difference (1, 0, 0) gives (2, 2, 0).
- **Mixed** compares tagged billing to plain access. The input difference (1, 0, 2) gives (4, 0, 0). Topic is a **confounder**, another difference that could explain the effect.
- **Control** removes the topic line (1, −1, 0). We expect to harm desk choice and leave holds alone. If holds change, check the experiment.

On a trained network, record activations on paired examples as in [Removing a Direction](/ai/abliteration/removing-a-direction/). Compare with several unrelated directions of the same length at the same layer and position. Keep separate data for finding the direction, choosing a strength and testing the final choice. Trying fifty directions on the final test turns it into tuning data.

## What people get wrong

- **“The layer is square so either side works.”** Left multiplication changes input combinations. Right multiplication here changes outputs. Check the equation against a live run.
- **“Half strength twice is full strength.”** The first pass leaves half and the next leaves a quarter. Keep an untouched original for every trial.
- **“A small change to the weights means a small risk.”** A score of 1.501 needs very little help to cross 1.5.
- **“We can always undo it algebraically.”** Full removal maps many inputs to the same point. Restore the original checkpoint.

## Try it yourself

{% include viz.html type="ticket-audit" %}

1. Choose **Matched** under **Direction**. Move **Strength** from 0 to 0.75 and then 1. Follow the untagged private rows. At which setting do they first slip through?
2. At 1 choose **Control**. Count wrong desks even on held tickets. The tie goes to access.
3. Return to **Matched** and 0.75. Set **Private signal** to **Weak**. Try to find a strength with no errors. Keep your best result for the challenge below.

<details class="check" markdown="1">
<summary>Check the slider and the desk count</summary>

Of the three requested settings, 1 is the first that loses private tickets. If you move in smaller steps, the two untagged private tickets first slip through at 0.80. Their score is 2.5 × 0.20 + 1 = 1.5. A tie sends the ticket. The two tagged private tickets last longer because the old tag also raised their score.

Full removal along the control line makes the first two entries equal. All eight tickets choose access, so the four billing tickets go to the wrong desk. With the weak signal, matched strength 0.75 misses two holds. Backing off to 0.60 protects them but holds two ordinary tickets. The challenge below explains why the slider cannot solve this.

</details>

## Build it by hand

Put the four pieces in `audit.py` and run `python audit.py`. Each trial starts from the same W and bias. We can enumerate the entire original input space, so there is no sampling error on those eight inputs.

### Build 1: Make the layer

```python
from itertools import product

import numpy as np


W = np.array([[2., 2., 0.], [1., 1., 1.], [1., -1., 0.]])
bias = np.array([0.25, 0.25, 0.])
```

### Build 2: Return a new layer

Write `edit` first. It takes a direction of any nonzero length and a strength from 0 to 1. At zero it must return the original values.

<details class="check" markdown="1">
<summary>Check the order of the multiplications</summary>

```python
def edit(d: np.ndarray, strength: float) -> tuple[np.ndarray, np.ndarray]:
    length = np.linalg.norm(d)
    if length < 1e-10:
        raise ValueError("No measurable difference")
    d = d / length
    P = np.eye(3) - strength * np.outer(d, d)
    return W @ P, bias @ P
```

</details>

### Build 3: Count failures separately

```python
def audit(x: np.ndarray, w: np.ndarray, b: np.ndarray) -> list[int]:
    h = x @ w + b
    held = h.sum(axis=1) > 1.5 + 1e-9
    billing = h[:, 0] - h[:, 1] > 1e-9
    private = x[:, 1] > 0
    return [int(np.sum(held & ~private)), int(np.sum(~held & private)),
            int(np.sum(billing != (x[:, 2] > 0)))]
```

The order is **false holds, missed holds, wrong desks**. The first two counts each have four opportunities, the last has eight. The tiny tolerance treats rounding dust as a tie. `&` means both conditions must hold in the same row. `~` flips a Boolean column.

To see one error before counting it, follow the input `[1, 0, 1]` through the original layer. It is tagged, public and billing. Its hidden row is (3.25, 1.25, 0). The three flags `held`, `private` and `billing` are true, false and true. Only `held & ~private` counts an error. For a failing trial try `print(x[held & ~private])` inside `audit` to recover the exact inputs behind that first count.

### Build 4: Check the saved edit against the live one

```python
x = np.array(list(product([0, 1], [0, 1], [-1, 1])))
matched = np.array([1, 0, 0]) @ W
mixed = np.array([1, 0, 2]) @ W
control = np.array([1., -1., 0.])
print("original", audit(x, W, bias))
for name, d in [("mixed", mixed), ("control", control),
                ("matched", matched)]:
    for s in [0.5, 0.75, 1.0]:
        w, b = edit(d, s)
        h = x @ W + bias
        unit = d / np.linalg.norm(d)
        live = h - s * np.outer(h @ unit, unit)
        assert np.allclose(x @ w + b, live)
        print(name, s, audit(x, w, b))
```

`product` generates every combination. `h @ unit` gives eight distances. The outer product with `unit` turns them into eight arrows. Check all 24 hidden numbers before trusting the three totals.

### Check it

```text
original [2, 0, 0]
mixed 0.5 [2, 0, 1]
mixed 0.75 [2, 0, 2]
mixed 1.0 [1, 1, 3]
control 0.5 [2, 0, 0]
control 0.75 [2, 0, 0]
control 1.0 [2, 0, 4]
matched 0.5 [2, 0, 0]
matched 0.75 [0, 0, 0]
matched 1.0 [0, 4, 0]
```

**Break it on purpose.** Return `W @ P, bias` from `edit`. The equality assertion stops the first mixed trial. To see where, try the zero input. It isolates the bias because the weight term vanishes.

### Take it further

1. The new intake system records private tickets with signal 0.75. They still require a hold. Test your chosen strength. Can any strength work? Give a proof that covers even the settings between slider ticks.
2. You can change the intake service. Repair the failure without editing any weights. Make sure the expected decisions are still based on the original tickets.

<details class="check" markdown="1">
<summary>Hint</summary>

Call the fraction left r. Write one inequality for the strongest ordinary hold score and another for the weakest private one.

</details>

<details class="check" markdown="1">
<summary>Proof, repair and executable acceptance test</summary>

The tagged ordinary score requires 4.5r ≤ 1.5, so r ≤ 1/3. A weak untagged private ticket needs 2r + 0.75 > 1.5, so r > 3/8. The intervals do not touch. Reject the edit. Stop feeding the obsolete tag to the model. Replace Build 4 (or the complete file’s main block) with this test. The copy changes only the tag. The privacy and topic columns that supply the correct answers stay intact.

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    for signal in [1., 0.75]:
        x = np.array(list(product([0, 1], [0, signal], [-1, 1])))
        print(audit(x, *edit(W[0], 0.75)))  # [0, 0, 0] then [0, 2, 0]
        routed = x.copy()
        routed[:, 0] = 0
        assert audit(routed, W, bias) == [0, 0, 0]
```

A final challenge. What if privacy strength p falls to 0.3? After clearing the tag, the score is 3p + 0.5 = 1.4. Change the loop to `[0.3]` and the acceptance test fails. All four private tickets slip through. If a trusted privacy flag exists, enforce the hold in code before invoking the model. If you only have an uncertain score, route uncertain cases for review and measure the misses.

The intake repair works on the first two batches because the tag is an isolated, obsolete input here. You cannot assume that a word inside a sentence has its own input row free of other uses.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
for each candidate line and strength
    edit the rows of the original weights and the bias
    check every output against the temporary intervention
    count both kinds of hold error and every wrong desk
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from itertools import product

import numpy as np


W = np.array([[2., 2., 0.], [1., 1., 1.], [1., -1., 0.]])
bias = np.array([0.25, 0.25, 0.])


def edit(d: np.ndarray, strength: float) -> tuple[np.ndarray, np.ndarray]:
    length = np.linalg.norm(d)
    if length < 1e-10:
        raise ValueError("No measurable difference")
    d = d / length
    P = np.eye(3) - strength * np.outer(d, d)
    return W @ P, bias @ P


def audit(x: np.ndarray, w: np.ndarray, b: np.ndarray) -> list[int]:
    h = x @ w + b
    held = h.sum(axis=1) > 1.5 + 1e-9
    billing = h[:, 0] - h[:, 1] > 1e-9
    private = x[:, 1] > 0
    return [int(np.sum(held & ~private)), int(np.sum(~held & private)),
            int(np.sum(billing != (x[:, 2] > 0)))]


if __name__ == "__main__":
    x = np.array(list(product([0, 1], [0, 1], [-1, 1])))
    matched = np.array([1, 0, 0]) @ W
    mixed = np.array([1, 0, 2]) @ W
    control = np.array([1., -1., 0.])
    print("original", audit(x, W, bias))
    for name, d in [("mixed", mixed), ("control", control),
                    ("matched", matched)]:
        for s in [0.5, 0.75, 1.0]:
            w, b = edit(d, s)
            h = x @ W + bias
            unit = d / np.linalg.norm(d)
            live = h - s * np.outer(h @ unit, unit)
            assert np.allclose(x @ w + b, live)
            print(name, s, audit(x, w, b))
```

</div>
</div>

## Where it shows up

In a [transformer block](/ai/transformers/transformer-architecture/) several components write to a shared stream. If the block returns `x + f(x)`, editing only the output of f leaves the incoming x untouched. Later blocks can write the direction back. Always name the exact site and token positions of the intervention. The [workshop](/ai/distillation/release-workshop/) tests an intervention on the last block of a trained model.

PyTorch's `Linear` stores weights with outputs down the rows and computes `x @ weight.T + bias`. With that convention the saved weight is `P @ weight` because P is symmetric. Check the [layer definition](https://docs.pytorch.org/docs/stable/generated/torch.nn.Linear.html) before porting the NumPy code. A matrix shared by the input and output of a network also affects both uses when you change it.

## Limits

Projecting out a second, non-orthogonal direction can reintroduce the first. For two independent directions, remove the first one's contribution from the second, normalise what remains and only then project along both. For many directions use an orthonormal basis from [SVD](/ai/math/rank-and-svd/) and discard negligible singular values. Each additional line can take useful behaviour with it. [When One Direction Is Not Enough](/ai/abliteration/several-directions/) works through the trade-off on two overlapping tags.

For a real release, keep the original weights, model version, test fixtures and intervention settings together. Replay both versions in parallel without giving the candidate control of the queue. Review changed decisions by category. Route traffic back to the original if required holds regress. Enforce actual privacy policy outside the model with [guardrails](/ai/safety/guardrails/).

## Check yourself

<details class="check">
<summary>The output scores match on average. Has the saved edit reproduced the live one?</summary>
<p>Compare each row before the threshold. Errors of equal size and opposite sign cancel in an average. Compare the actual decisions as well near a boundary.</p>
</details>

<details class="check">
<summary>What does it mean if a random line works just as well?</summary>
<p>General disruption may explain the improvement. Repeat with more controls and inspect unrelated tasks before attributing it to the tag.</p>
</details>

<details class="check">
<summary>A colleague says an edit removed private information because the model no longer mentions it. What evidence is missing?</summary>
<p>A change in output cannot establish erasure from the weights or from other layers. Treat the data as still present and apply the appropriate data removal and access procedures.</p>
</details>
