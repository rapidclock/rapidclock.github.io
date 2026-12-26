---
title: "Teaching a Student to Recover from Its Own Mistakes"
description: "Work out why a student that looks excellent on recorded replies can fail when it writes its own. Train on the prefixes it actually visits, and compare two directions of KL."
level: Advanced
time: 32 min
requires:
  python: [numpy]
prereqs:
  - /ai/distillation/training-a-student/
  - /ai/transformers/sampling/
next:
  - /ai/distillation/sampling-the-student/
  - /ai/distillation/checking-the-working/
papers:
  - agarwal-2023
  - hubotter-2026
---

## The problem

The router now writes a two-token reply. It starts with either “Checked” or “Found”, then gives a desk. Both openings are allowed. Every saved demonstration starts with “Checked”.

On those demonstrations the student names the right desk about 95% of the time. In the service it manages only 76%. The teacher is good at both openings. Why did that knowledge never reach the student?

## Building the idea

### Step 1: Draw the paths the model can take

Take one billing request. The **prefix** is everything written so far. At each prefix there is a fresh contest between two tokens. Here are the teacher's probabilities for all three contests.

| Prefix | First choice | Second choice |
| --- | --- | --- |
| Empty | Checked 0.80 | Found 0.20 |
| Checked | Billing 0.95 | Access 0.05 |
| Found | Billing 0.90 | Access 0.10 |

A student that perfectly matches the table and samples from its probabilities succeeds with probability 0.80 × 0.95 + 0.20 × 0.90 = 0.94. The two routes are disjoint, so add the chances of a correct answer along them.

Now keep the first two rows and replace 0.90 by 0.018. Success becomes 0.7636. There is no contradiction with 95% on the recorded opening. The service visits another branch one time in five.

### Step 2: Find the missing gradient

In [teacher forcing](/ai/neural-networks/sequence-to-sequence/), the next prediction starts from the recorded earlier tokens. Every record visits the empty prefix and then Checked. Even though the teacher gives Found 20% in the first row, the teacher's advice **after** Found is never requested.

On the last row let the student's starting scores be (−2, 2). Softmax gives billing about 0.018. If we asked the teacher, the [slope](/ai/distillation/soft-targets/) at temperature one would be 0.018 − 0.90 = −0.882. On the recorded dataset the expected update is zero because that row is never visited. This mismatch between training prefixes and the student's own prefixes is one form of **exposure bias**.

{% include drill.html id="prefix-credit" %}

### Step 3: Change who writes the beginning

Let the student write the first token. Keep that exact prefix and ask the teacher for its next-token distribution there. Train the student to match it. This is **on-policy distillation**. A policy is the rule that turns the current prefix into probabilities for the next token. On-policy means the current student supplied the visited prefix.

The practice case is small enough to avoid luck. At the start the student uses each opening half the time. Instead of sampling a thousand times, give the second and third rows weights 0.5 and 0.5. The empty row gets weight 1 because every reply starts there. The first update to the billing score after Found is therefore +0.441. A little later the student may visit Found only a fifth of the time, so recompute the weights each step.

### Step 4: Mix old and new examples

Let m be the fraction of training replies written by the student. With m = 0.5 and the initial 50–50 opening, Checked gets 0.5 × 1 + 0.5 × 0.5 = 0.75. Found gets 0.25. The two visits always add to one.

| Quantity | Calculation |
| --- | --- |
| Student shares p | Softmax separately on each row |
| Chance of visiting a second row | `(1 - m) * recorded + m * p[0]` |
| Slope on that row if visited | `p[row] - q[row]` |
| Expected slope | Chance of visiting × slope if visited |

We take the visit weights as fixed during each update. This is the expectation of collecting prefixes, holding them fixed, and fitting the student on them. Differentiating through the visit probabilities would add another incentive, steering the student towards prefixes where it is already easy to imitate the teacher. That is a different objective.

### Step 5: Separate where you train from what you minimise

Changing who generates prefixes does not force a particular loss. At a fixed prefix, forward KL weights log ratios by the teacher. Reverse KL weights them by the student. Suppose the teacher says (0.9, 0.1) and the student says (0.5, 0.5).

```text
teacher to student    0.9 ln(0.9/0.5) + 0.1 ln(0.1/0.5) = 0.368
student to teacher    0.5 ln(0.5/0.9) + 0.5 ln(0.5/0.1) = 0.511
```

The second loss charges the student heavily for putting half its mass on a choice the teacher considers unlikely. If the student can represent the teacher exactly, both losses reach their minimum there. With restricted capacity they can favour different compromises. The slope p − q in the code is for **forward KL** only. You will check the reverse slope in the exercises.

## What people get wrong

- **“Sampling the teacher is on-policy for the student.”** A teacher with different preferences visits different prefixes.
- **“Generate a reply once and reuse it forever.”** The student's distribution changes during training. Refresh samples and measure how much the new model differs from the one that generated the batch.
- **“The teacher must finish the entire reply.”** With access to logits it can score many positions of a completed student sequence in one causal pass.
- **“A good answer after Checked proves the service works.”** Evaluate complete replies using the same decoding rule the service uses.

## Try it yourself

{% include viz.html type="prefix-visits" %}

1. Set **Student share** to 0 and **Steps** to 40. Compare success on Checked with success after Found.
2. Move **Student share** to 1. Why does recovery improve while success after Checked falls a little?
3. Change **Teacher opening** to **Rare Found**. Read the overall score first. Then inspect the rarely visited branch. Would you trust the average if that branch handled an expensive escalation?

**Hint.** Compare the two conditional probabilities first. Only then weight them by how often the student visits each opening.

<details class="check" markdown="1">
<summary>Check which route earns the improvement</summary>

With 40 steps and no student openings, the conditional successes are 0.949 after Checked and 0.018 after Found. The displayed opening probability and the next practice share are different quantities. The service can produce Found while the training set never includes it.

At full student share the two numbers become 0.948 and 0.854. Some of the 40 steps’ practice has moved away from Checked. The loss of about 0.001 there is small compared with the recovery on Found. Multiplying each conditional chance by its opening probability gives approximately 0.929 overall.

With Rare Found the trained student opens with Checked about 0.982 of the time. The overall result reaches 0.939 while billing after Found falls to 0.403. If that branch carries a high cost, require a separate minimum on deliberately collected Found cases. For example a minimum of 0.80 rejects this version even though its average rose.

</details>

## Build it by hand

Save this as `prefix.py`. Three rows stand in for three calls to a language model. Each has its own independent logits so you can see which updates happened. A real network shares parameters between contexts.

### Build 1: Keep the contests separate

```python
import numpy as np


def probs(z: np.ndarray) -> np.ndarray:
    e = np.exp(z - z.max(axis=1, keepdims=True))
    return e / e.sum(axis=1, keepdims=True)
```

The largest logit is subtracted within each row. Test that every row adds to one, even if you add 100 to the scores of just one row.

Use `z = np.array([[0., 0.], [-2., 2.]])` and `p = probs(z)`. After `z[1] += 100` require both `np.allclose(probs(z), p)` and `np.allclose(p.sum(axis=1), 1)`. A single total across both rows fails this test.

### Build 2: Weight the rows

Implement a loop taking a teacher table, the student share and the number of updates. At zero steps it should return billing probability 0.018 on the last row. At zero student share that number must never change.

<details class="check" markdown="1">
<summary>Check the visit weights</summary>

```python
def train(q: np.ndarray, mix: float, steps: int) -> np.ndarray:
    z = np.array([[0., 0.], [0., 0.], [-2., 2.]])
    for _ in range(steps):
        p = probs(z)
        visits = (1 - mix) * np.array([1., 0.]) + mix * p[0]
        weights = np.r_[1., visits]
        z -= weights[:, None] * (p - q)
    return probs(z)
```

`np.r_` puts 1 before the two visits. The extra axis in `weights[:, None]` makes one multiplier apply to both scores in its row. We sum the two token losses per reply. Averaging instead would halve the step at the same learning rate.

</details>

### Build 3: Reassemble whole replies

```python
q = np.array([[0.8, 0.2], [0.95, 0.05], [0.9, 0.1]])
for mix in [0., 0.5, 1.]:
    p = train(q, mix, 40)
    success = p[0] @ p[1:, 0]
    print(mix, p[:, 0].round(3), round(float(success), 3))
```

The dot product multiplies the two opening probabilities by the two conditional chances of billing. The three numbers in brackets are the chance of Checked, then billing after Checked, then billing after Found.

### Check it

Run `python prefix.py`.

```text
0.0 [0.8   0.949 0.018] 0.763
0.5 [0.8   0.949 0.706] 0.9
1.0 [0.8   0.948 0.854] 0.929
```

**Break it on purpose.** Replace the first teacher row with `[0.99, 0.01]`. At full student share the aggregate rises to 0.939 but the last row reaches only 0.403. It lost most of its practice. Keep a bank of rare cases and report conditional success separately.

### Take it further

1. What happens under greedy decoding, always picking the most likely token, on the original example? Reconcile this with the 0.763 result.
2. Derive the slope of reverse KL for a two-token student at logits (0, 0) against (0.9, 0.1). Check the first coordinate by nudging.

<details class="check" markdown="1">
<summary>Hints</summary>

Follow only the winning edge at each fork. For the second problem, a small increase in the first logit raises the first probability at rate p₀(1 − p₀) and lowers the other at the same rate.

</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

All three trained students choose Checked then billing greedily. That single path never tests recovery. For reverse KL, the slope with respect to each probability is log(p/q) + 1. When taking the difference the ones cancel. Multiply by p₀(1 − p₀). Replace Build 3 with this check.

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    q = np.array([0.9, 0.1])
    def reverse(z: float) -> float:
        p = probs(np.array([[z, 0.]]))[0]
        return float(p @ np.log(p / q))
    numeric = (reverse(1e-5) - reverse(-1e-5)) / 2e-5
    expected = 0.25 * (np.log(0.5 / 0.9) - np.log(0.5 / 0.1))
    assert np.isclose(numeric, expected)
    print(round(numeric, 3))  # -0.549
```

Compare with the forward slope of −0.4. Reversing the arguments and leaving the old backward pass in place would fail this check.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
start from three rows of student scores
each step, estimate prefix visits from the current student and recorded data
weight each local prediction error by how often it occurs
update the scores and recompute the probabilities
add the two disjoint ways to reach the correct answer
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import numpy as np


def probs(z: np.ndarray) -> np.ndarray:
    e = np.exp(z - z.max(axis=1, keepdims=True))
    return e / e.sum(axis=1, keepdims=True)


def train(q: np.ndarray, mix: float, steps: int) -> np.ndarray:
    z = np.array([[0., 0.], [0., 0.], [-2., 2.]])
    for _ in range(steps):
        p = probs(z)
        visits = (1 - mix) * np.array([1., 0.]) + mix * p[0]
        weights = np.r_[1., visits]
        z -= weights[:, None] * (p - q)
    return probs(z)


if __name__ == "__main__":
    q = np.array([[0.8, 0.2], [0.95, 0.05], [0.9, 0.1]])
    for mix in [0., 0.5, 1.]:
        p = train(q, mix, 40)
        success = p[0] @ p[1:, 0]
        print(mix, p[:, 0].round(3), round(float(success), 3))
```

</div>
</div>

## Training it in practice

### “The offline score is good but live users see loops”

Log short, permitted samples from the current student. Compare the first point where generation leaves the recorded answer. Replay that prefix through the teacher and inspect whether the next token can recover. If the mistake is already irreversible, move the lesson to an earlier position. Keep a held-out set of complete prompts and score the generated answers with a task judge.

### “The teacher is too expensive to keep in the loop”

Begin with cached examples. Refresh a fraction with new student replies at intervals. Record the generating checkpoint, sampling settings and teacher version. Compare quality at equal teacher-token budgets. Generating longer replies can spend that budget much faster than the same number of two-token replies. Avoid caching private user text without authorisation.

## Where it shows up

A teacher can be another model, or the same model given extra evidence during training. Imagine a compiler returning the location of a missing bracket. An informed pass sees that message and assigns probability to better next tokens. A student pass sees only the original prompt and prefix. Teaching from the informed pass is a form of **self-distillation**. The program above used a fixed table. The second paper studies how to obtain a changing target from feedback.

{% include paper.html id="agarwal-2023" %}

{% include paper.html id="hubotter-2026" %}

## Limits

If the feedback contains the answer, evaluate again with that information withheld. Keep prompts and target tokens aligned when the teacher receives additional context. To test finite batches and different losses, [sample the student during training](/ai/distillation/sampling-the-student/). If you have only completed text and an answer checker, the [worked-answer workshop](/ai/distillation/checking-the-working/) builds a training set without requiring token probabilities.

## Check yourself

<details class="check">
<summary>Why does the first row learn equally quickly in all three runs?</summary>
<p>Every reply visits it, the starting logits match and these rows share no weights. That last condition rarely holds in a transformer.</p>
</details>

<details class="check">
<summary>Could you fix this small example without generating any replies?</summary>
<p>Yes. Enumerate both openings and deliberately train both rows. For a real vocabulary the number of possible prefixes grows exponentially with length.</p>
</details>

<details class="check">
<summary>A student never visits Found. Will the on-policy term teach recovery there?</summary>
<p>No direct gradient comes from an unvisited prefix. Include it deliberately in a separate recovery set if the service must handle it.</p>
</details>
