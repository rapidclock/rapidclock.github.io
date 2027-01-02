---
title: "Distillation: What a Second Choice Teaches"
description: "Teach three scores to imitate another model. Calculate the first update by hand, check the gradient by nudging and discover why both temperatures and the scale of the loss matter."
level: Intermediate
time: 28 min
requires:
  python: [numpy]
prereqs:
  - /ai/math/softmax-and-likelihood/
  - /ai/math/gradient-descent/
next:
  - /ai/distillation/training-a-student/
papers:
  - hinton-2015
---

## The problem

A support service routes a ticket to billing, manual review or account access. Its best model is too expensive to run on every request. You have permission to run it overnight and save its predictions to train a cheaper replacement.

“I paid twice” and “I paid twice and now I can't sign in” both come back **billing**. You save that one word for each. In the morning a teammate asks which ticket was closer to needing a human. Your file cannot tell them.

**What should we save, and how do we make a smaller program learn from it?**

## Building the idea

### Step 1: Keep the runners-up

The expensive model, the **teacher**, gives three raw scores, or **logits**, for one ticket. In billing, review, access order they are (4, 2, 0). Convert them to shares with [softmax](/ai/math/softmax-and-likelihood/). Exponentiate them, then divide by the total.

```text
scores                 4          2         0
exponentials          54.598      7.389     1.000
divide by 62.987       0.867      0.117     0.016
keep only the winner   1          0         0
```

The last row is a **hard target**. The row above is a **soft target**. Both say billing. Only one says the teacher gives review about seven times the probability of access. A score of (4, 0, 2) would swap the alternatives and leave the winner alone.

Now give the second ticket scores (4, 3.8, 0). The shares are about (0.544, 0.446, 0.010). The teacher still chooses billing but gives review 44.6% instead of 11.7%. That answers the question about the teacher. To find out which ticket actually needed a human we would need a separate record of the right outcome.

Learning from another model's predictions is **knowledge distillation**. The model being taught is the **student**. A common reason to do it is to let a small model benefit from a larger one's training data and computation without paying for the larger model on every request.

### Step 2: Try one update with the winner alone

Start the student at (0, 0, 0). All three shares are 1/3. The [slope of cross-entropy](/ai/math/softmax-and-likelihood/) for each score is its share minus the target. Subtract the slope from the score, using a learning rate of one.

| Target | Slopes for billing, review, access | New scores |
| --- | --- | --- |
| Winner only | −0.667, +0.333, +0.333 | +0.667, −0.333, −0.333 |
| All shares | −0.533, +0.216, +0.317 | +0.533, −0.216, −0.317 |

Look at review and access in each row. With only the winner, the wrong choices move down together. Start equal and they will stay equal on this example forever. With all the shares, access falls faster than review. **The student has learned a distinction that the first file threw away.**

Return to the second ticket. Start again from zero. Is the student's review share too large or too small? At 0.333 it falls short of 0.446. The slope is about −0.112, so subtracting it **raises** the review score. Two tickets with the same winner ask for opposite updates to the very same score. A score can be negative after an update. Softmax converts those scores back to positive shares.

{% include drill.html id="dist-slope" %}

### Step 3: Give small probabilities a voice

Suppose the teacher is very confident. At scores (40, 20, 0) even review gets only about two billionths of the probability. The second row of slopes now looks almost like the first. We can ask both models a less sharp question.

Divide the logits by a positive number T, the **temperature**, before taking softmax. For (4, 2, 0) at T = 2, the scores going into softmax are (2, 1, 0). Review gets 0.245 and access 0.090. The ratio fell, but the gap in probability grew from 0.101 to 0.155. It is the gap that moves the two scores apart.

Try an enormous T. Everything approaches 1/3. There is no universally best setting. Check a few on separate validation data.

### Step 4: Give both sides the same ruler

Suppose the student recovers the scores (4, 2, 0) exactly. If we soften only the teacher, we compare 0.665 to 0.867 for billing. Training pushes the student *away* from the correct scores. So compare both models at the same T. When serving a ticket, return to 1.

Even a perfect student might have scores (5, 3, 1). Adding a constant multiplies all the exponentials by the same amount, which cancels on division. Compare the probabilities or the score differences.

### Step 5: Decide what to minimise

Call the teacher shares q and the student shares p. Keep q fixed. For each possible destination multiply its surprise, −ln p, by how often the teacher expects it, q. Add the three results. That is the [cross-entropy](/ai/math/entropy-and-cross-entropy/) between the distributions.

Check whether our first step helped. On the first ticket at T = 1 the initial student pays −ln(1/3) ≈ 1.099 because every choice has the same probability. After one soft update its shares are about (0.526, 0.249, 0.225). The cost becomes −(0.867 × ln 0.526 + 0.117 × ln 0.249 + 0.016 × ln 0.225) ≈ 0.743. Lower means a closer fit to this teacher on this ticket. The winning class alone could never tell us how far we moved.

Even a perfect match costs something. At T = 2 a student copying the teacher pays about 0.832 before scaling. Subtract the teacher's own surprise to make a perfect match cost zero. The result is **KL divergence** in the direction teacher to student, or **forward KL** for short.

```text
cross-entropy     −sum(q * log(p))
teacher entropy   −sum(q * log(q))
KL(q || p)         sum(q * (log(q) − log(p)))
```

The subtracted quantity never sees a student score, so either loss gives the same student update. Swapping q and p changes which distribution weights every mistake. In particular, a teacher choice carrying a lot of mass is expensive to ignore in this direction.

### Step 6: Follow the slope back through temperature

Let z be the student's raw scores. Work backwards one operation at a time. The middle step uses a useful fact. A soft target is a weighted average of hard targets. For billing, average the hard slopes p₀ − 1, p₀ and p₀ with weights q₀, q₁ and q₂. The answer is p₀ − q₀ because the weights add up to one.

| Forward operation | What carries back to its input |
| --- | --- |
| Multiply the loss by T² | Multiply the incoming slope by T² |
| Softmax and cross-entropy on the divided scores | T² × (p − q) |
| Divide z by T | T × (p − q) |

Why put that T² in at all? Without it we get (p − q) / T. One division came from the chain rule. The gap p − q also shrinks roughly as 1/T at high temperatures for fixed scores. Scaling the loss by T² roughly compensates for both. This matters when mixing this lesson with real labels, whose slopes stay the same. It changes how quickly we learn, even when the best answer stays the same.

## What people get wrong

- **“Teacher confidence is ground truth.”** A teacher can be confidently wrong. Score the student against independently checked outcomes.
- **“A higher temperature changes the winner.”** Dividing all scores by the same positive number preserves their order.
- **“The loss must hit zero.”** Check whether you plotted KL or cross-entropy. The latter includes the teacher's entropy.
- **“The student needs the teacher in production.”** Once trained it can serve on its own. Save its weights and the input processing it expects.

## Try it yourself

{% include viz.html type="distillation-step" %}

1. Select **Winner only** under **Target**. Move **Updates** from 0 to 1. Check the two losing scores. Now choose **All shares**.
2. Set **Temperature** to 2 and **Updates** to 20. Read the teacher at training temperature and the student at serving temperature. Why should those rows differ?
3. Try **Temperature** 4. Switch **Scale loss** from **T squared** to **None**. How close does billing get to 0.867 after the same number of updates?

**Hint.** Start with temperature 1 and squared scaling. Compare the raw score row for the first task. For the other two, distinguish the temperature used in training from the one used to serve.

<details class="check" markdown="1">
<summary>Read the training rows and the serving row</summary>

1. At temperature 1, after one update the winner-only losing scores both read −0.333. All shares gives review −0.216 and access −0.317. Access falls further because its target was smaller.
2. With all shares, squared scaling and 20 updates at temperature 2, the target row is (0.665, 0.245, 0.090). Serving gives about (0.867, 0.115, 0.018). The top two rows compare like with like. The bottom row uses the same student scores without dividing them by two, making the result sharper.
3. At temperature 4 the serving probability for billing reaches about 0.867 with scaling and 0.585 without it, a shortfall of 0.282. At any given score vector, removing the multiplier makes the step sixteen times smaller. The runs then visit different scores. Do not expect their probabilities to differ by a factor of sixteen.

After writing Build 3 below, test a cache saved at temperature 1. Add `cached = probabilities(teacher, 1)` after the teacher assignment in Build 3. Set `roots = np.sqrt(cached)`. Check `np.allclose(roots / roots.sum(), probabilities(teacher, 2))`. Both give the softened row above. Normalising the roots matters because they no longer sum to one.

</details>

## Build it by hand

Put the pieces in `shares.py` and run `python shares.py` with [NumPy](/ai/math/numpy/). If this is your first lab, [set up Python](/ai/abliteration/#set-up-python) first. Here the three scores themselves are adjustable. They can remember one ticket. On the next page we replace them with weights shared across many tickets.

### Build 1: Convert scores to shares

```python
import numpy as np


def probabilities(z: np.ndarray, t: float) -> np.ndarray:
    weights = np.exp((z - z.max()) / t)
    return weights / weights.sum()
```

Subtracting the largest score before exponentiating keeps the biggest exponential at one. It works for the same reason (5, 3, 1) gives the same shares as (4, 2, 0).

### Build 2: Write the loss

Try writing this from the table. It takes student scores, teacher probabilities already at T, and T. At three zero scores and T = 2 it should give 4 ln 3, about 4.394.

<details class="check" markdown="1">
<summary>Compare your formula with the dot product</summary>

```python
def loss(z: np.ndarray, q: np.ndarray, t: float) -> float:
    p = probabilities(z, t)
    return float(-t**2 * (q @ np.log(p)))
```

`q @ np.log(p)` multiplies corresponding entries and sums. These scores are small. For very large gaps a probability can round to zero. Use a library log-softmax directly on scores in that case, as in the [workshop](/ai/distillation/release-workshop/).

</details>

### Build 3: Check each slope before training

Make a copy of each score a little higher and a little lower, keeping the other two fixed. Divide the loss difference by the distance between the two points. The three rows of `np.eye(3)` tell us which score to nudge. An assertion checks the formula against this independent measurement.

Then use [gradient descent](/ai/math/gradient-descent/) for 20 steps. Write the update yourself before comparing it with the last two lines in the loop.

```python
teacher = np.array([4., 2., 0.])
for t in [1., 2., 4.]:
    q = probabilities(teacher, t)
    z = np.zeros(3)
    slope = t * (probabilities(z, t) - q)
    step = np.eye(3) * 1e-5
    for i, delta in enumerate(step):
        change = loss(z + delta, q, t) - loss(z - delta, q, t)
        assert np.isclose(change / 2e-5, slope[i])
    print(t, q.round(3).tolist(), slope.round(3).tolist())
    for _ in range(20):
        z -= t * (probabilities(z, t) - q)
    print("serve", probabilities(z, 1).round(3).tolist())
```

### Check it

```text
1.0 [0.867, 0.117, 0.016] [-0.533, 0.216, 0.317]
serve [0.859, 0.105, 0.036]
2.0 [0.665, 0.245, 0.09] [-0.664, 0.177, 0.487]
serve [0.867, 0.115, 0.018]
4.0 [0.506, 0.307, 0.186] [-0.693, 0.105, 0.588]
serve [0.867, 0.117, 0.016]
```

**Break it on purpose.** Replace only the training update with `z -= (probabilities(z, t) - q) / t`. At T = 4 billing now gets 0.585 after 20 steps. The gradient check still passes because you changed the optimiser, leaving the checked formula alone. Restore the update and change only the slope being checked to that same unscaled expression. Now the assertion fails at T = 2.

### Process both tickets together

Restore the original functions. In a copy of `shares.py` replace the loop and the `teacher` assignment from Build 3 with the experiment below. Each row represents a separate decision. How many probabilities should add up to one, three or six?

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    scores = np.array([[4., 2., 0.], [4., 3.8, 0.]])
    wrong = probabilities(scores, 1.)
    print("one total", wrong.sum(axis=1).round(3))
    targets = np.stack([probabilities(row, 1.) for row in scores])
    assert np.allclose(targets.sum(axis=1), 1.)
    for q in targets:
        z = np.zeros(3)
        before = loss(z, q, 1.)
        z -= probabilities(z, 1.) - q
        print("review score", round(float(z[1]), 3),
              "loss", round(before, 3), round(loss(z, q, 1.), 3))
        assert loss(z, q, 1.) < before
```

<details class="check" markdown="1">
<summary>The program ran without an error. Which result is wrong?</summary>

The first line prints row totals near 0.386 and 0.614. Our function divides by the sum of **all six** weights. The rows compete for a single unit of probability. Changing one customer's request would change another customer's answer.

`np.stack` assembles two independently calculated rows. Each now sums to one. The review scores move to −0.216 and +0.112. Both losses fall from 1.099, to 0.743 and 0.962 respectively. Each student started fresh at zero, so neither has learned a rule for a third ticket.

In [Training a Student](/ai/distillation/training-a-student/) look for `axis=1, keepdims=True`. That version finds a maximum and a total for each row separately. Keeping the total as a column lets NumPy divide all three entries of a row by its own total. Use the two independent rows here as a check on that faster version.

</details>

### Take it further

1. Reproduce both rows of the update table in code. Can you make the winner-only version learn which loser came second by running it longer?
2. At T = 2 compute the teacher's entropy and KL to a uniform student. Then shift the student's scores by 1000. What should happen?

<details class="check" markdown="1">
<summary>Hint</summary>

Use a target array with a single one for the first experiment. Divide the scaled loss by T² before subtracting entropy in the second.

</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

Replace Build 3 or the main block in the complete program. Equal entries receive equal updates for as long as the two targets agree.

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    z = np.zeros(3)
    teacher = np.array([4., 2., 0.])
    for target in [np.array([1., 0., 0.]), probabilities(teacher, 1)]:
        print((target - probabilities(z, 1)).round(3))
    q = probabilities(teacher, 2)
    entropy = -q @ np.log(q)
    kl = loss(z, q, 2) / 4 - entropy
    print(round(entropy, 3), round(kl, 3))  # 0.832 0.266
    assert np.isclose(loss(z, q, 2), loss(z + 1000, q, 2))
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
for each temperature, start with three equal scores
    soften the teacher once
    check every slope by nudging one score at a time
    repeat twenty times
        subtract temperature times the difference in soft shares
    report probabilities at temperature one
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import numpy as np


def probabilities(z: np.ndarray, t: float) -> np.ndarray:
    weights = np.exp((z - z.max()) / t)
    return weights / weights.sum()


def loss(z: np.ndarray, q: np.ndarray, t: float) -> float:
    p = probabilities(z, t)
    return float(-t**2 * (q @ np.log(p)))


if __name__ == "__main__":
    teacher = np.array([4., 2., 0.])
    for t in [1., 2., 4.]:
        q = probabilities(teacher, t)
        z = np.zeros(3)
        slope = t * (probabilities(z, t) - q)
        step = np.eye(3) * 1e-5
        for i, delta in enumerate(step):
            change = loss(z + delta, q, t) - loss(z - delta, q, t)
            assert np.isclose(change / 2e-5, slope[i])
        print(t, q.round(3).tolist(), slope.round(3).tolist())
        for _ in range(20):
            z -= t * (probabilities(z, t) - q)
        print("serve", probabilities(z, 1).round(3).tolist())
```

</div>
</div>

## Where it shows up

An ensemble averages the predictions of several models. You can run the ensemble once over a training set, save its answers and teach one student to approximate that average. The student can even have a different architecture. You still need to agree on what each output means.

{% include paper.html id="hinton-2015" %}

## Limits

One update cannot tell us whether a student will handle a new customer. And a teacher service that only returns text never gave us all these scores. The [next lab](/ai/distillation/training-a-student/) separates agreement from accuracy, then considers what to do when only the finished answer is available.

## Check yourself

<details class="check">
<summary>The student gives review 0.20. The target is 0.30. Which way should its score move?</summary>
<p>Up. The slope is negative for any positive temperature when those are the two training shares. Subtracting it raises the score.</p>
</details>

<details class="check">
<summary>The teacher's second column is access. The student's is review. Training loss is falling. Is the training sound?</summary>
<p>No. The loss rewards matching positions. Reorder columns using the class names and check a known example before training again.</p>
</details>

<details class="check">
<summary>You cached probabilities at 1. Can you teach at 2 without the logits?</summary>
<p>Yes, for a complete, positive distribution. Take square roots and divide by their sum. This halves the scores inside the exponential. Missing or rounded-away probabilities cannot be recovered this way.</p>
</details>
