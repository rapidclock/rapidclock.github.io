---
title: "Workshop: Do Two Directions Work Together?"
description: "Test a concept cone at its edges and inside it. Measure whether two perpendicular signals still influence each other in a later layer."
kind: list
level: Advanced
time: 40 min
lab: llm
requires:
  python: [numpy]
prereqs:
  - /ai/abliteration/several-directions/
next:
  - /ai/abliteration/preserving-the-background/
---

Two old intake systems mark a ticket for manual formatting. You suspect that one adds a positive amount along the first axis and the other along the second. Negative values carry useful layout instructions. The [two-direction experiment](/ai/abliteration/several-directions/) found a plane that contains every tag. Removing that plane deletes the layout too.

You have three different hypotheses to test. Which changes could have come from tags? Do those changes all drive the same decision? Does removing one leave the other representation intact further through the network?

Use [mixtures.py](/assets/labs/llm/mixtures.py) with Python and NumPy. Write your predictions for the three questions separately.

## Keep the sign of a change

Use two arrows A = (1, 0) and B = (0, 1). A mixture with two nonnegative coefficients lies in the first quadrant, including its boundaries. These mixtures form a **convex cone**. You can add two members or multiply one by a nonnegative number and stay inside. Their span allows negative amounts too.

Imagine that a row (−2, 1) arrives. Draw the closest point in the first quadrant. Which amount of A would you need to hit the original row exactly? Subtract the closest point. Repeat for (2, 1), (1, −2) and (−1, −2).

<details class="check" markdown="1">
<summary>Implement the nearest-point rule</summary>

The first coordinate cannot be negative. Zero is as close to −2 as we can get. Keep the second coordinate unchanged at 1. Subtract (0, 1) to leave (−2, 0). Subtracting the projection onto the span would leave (0, 0) in all four cases.

For these perpendicular unit arrows use `cone = np.maximum(h, 0)` followed by `residual = h - cone`. In file order you should recover the following rows.

```text
 0   0
-2   0
 0  -2
-1  -2
```

The removed and retained parts have zero dot product row by row. The rule depends on the input. On (1, 0) it returns zero and on (−1, 0) it returns (−1, 0). Adding those results differs from applying the rule to the sum. A single linear change at this site cannot implement that rule for every input.

</details>

This is a proposed repair. If a useful negative contribution of −2 and a tag of +1 arrive on the same axis we see only −1. The rule leaves −1, never recovering −2. Collect matched untagged examples to test this assumption before taking the coordinate signs literally.

**Break it on purpose.** Change B to (1, 1). For target (0, 1) clipping the two Cartesian coordinates leaves the target unchanged. Can that point be in the new cone?

<details class="check" markdown="1">
<summary>Find a better point on the sloping boundary</summary>

Every member has first coordinate at least as large as the second. The closest point is (0.5, 0.5), halfway along B. For a given nonnegative second coordinate t the best possible first coordinate is t. The squared error is then t² + (1 − t)², smallest at 0.5. For any other set of arrows, search for the nonnegative amounts that give the smallest squared error. Clipping coordinates in the original coordinate system solved only our special case.

</details>

## Test the interior before naming a concept

Suppose the next component computes a formatting score `x + y - 4*x*y`. Positive means request manual formatting. Try A and B alone. Next take equal amounts of each. Would you call every direction in this quadrant a formatting direction?

Vary the amount of A from 0 to 1 in steps of 0.1, supplying the rest from B. Divide each mixture by its own length before measuring. Without that step the middle has length about 0.707 and the endpoints length one. A decision might change simply because you made the intervention weaker.

<details class="check" markdown="1">
<summary>Locate a counterexample with the same length</summary>

Both endpoints score 1. In the middle both entries are about 0.707. The score is about 1.414 − 2 = −0.586. The geometry allows the mixture. The behaviour fails inside it. Delete the product term and predict the minimum score before running again. The old assertion expects a negative midpoint. Replace that assertion with `assert np.isclose(scores.min(), 1.)` and inspect where the maximum moved.

With `scores = x + y` the endpoints both give 1 and the maximum is about 1.414 at index 5, the equal mixture. Previously that same point was the minimum. Restore the product and the original assertion before the next test.

A finite sweep can disprove the proposed rule with one counterexample. Passing eleven samples would still leave angles, magnitudes and starting activations untested.

</details>

## Follow one arrow after changing the other

Start again with the original four rows. This time the next layer returns a pair. It copies y and updates x to `x + coupling*x*y`. Define independence for this test as preserving the **other** coordinate at the next layer on each row. For (2, 1) at coupling 0.5, remove x alone, then y alone, each time from the original row. Calculate what the next layer returns.

```python
def downstream(h, coupling):
    x, y = h.T
    return np.column_stack((x + coupling * x * y, y))


def audit(h, coupling):
    old = downstream(h, coupling)
    after_x = downstream(h * [0, 1], coupling)
    after_y = downstream(h * [1, 0], coupling)
    return np.abs(old[:, 1] - after_x[:, 1]), np.abs(old[:, 0] - after_y[:, 0])
```

Why does `audit` take absolute values before reporting any average? Run `python mixtures.py`.

<details class="check" markdown="1">
<summary>Compare both directions of influence</summary>

Originally the next layer returns (3, 1). Removing x leaves y at 1. Removing y leaves x at 2 instead of 3. At coupling zero both arrays contain zeros. At 0.5 the first array still contains zeros while the second contains four ones. Without absolute values the opposite signs would cancel on this batch.

This tests influence in one specified computation. Statistical independence asks a different question about the distribution of two observed quantities. Even if x and y were sampled independently, the product in the next layer would still mix them.

</details>

## Move the test to a network

Read the [concept cones study](https://arxiv.org/abs/2502.17420) with the three questions from the opening. Our experiment uses known axes and a deliberately chosen response function. In a network you would have to estimate the arrows and decide how to read them later.

Design an audit for two harmless formatting tags. Estimate directions on clients A and B. On client C compare each intervention alone, equal-strength mixtures, sign reversals and unrelated arrows of matched length. At two later layers record both the signed and absolute changes along the other tag's fixed readout. Also score the actual routing decision. Keep the readouts fixed during evaluation.

**Hand in** one row where the geometric test and decision disagree, or the full range you searched without finding one. Say which claim the result rules out. Carry the cost of moving an ordinary ticket into [the next comparison](/ai/abliteration/preserving-the-background/).

<details class="check" markdown="1">
<summary>Compare a worked handover and adapt it to another model</summary>

Use the example program as your first client C. For the formatting test start at (0, 0), add each unit change and record the actual decision. At `alpha = 0.5` the measured change is (0.707, 0.707) to rounding. Both coefficients are positive. Either endpoint triggers formatting, but the mixture scores −0.586 and skips it. This row rules out “every permitted unit mixture triggers formatting” for **this** decision rule.

Test the other hypothesis separately. For (2, 1), removing y leaves the first coordinate at 2 immediately after the edit. After the coupled layer the original reads 3 and the edited row reads 2. Record signed movement −1 and absolute movement 1. Removing x instead leaves the other coordinate at 1 in both places. The two directions of influence differ.

For a network, fit the arrows from matched pairs on A and B. Freeze the arrows, positions and later measurements. Use each untouched C ticket as its own starting point. Save its baseline, replay each proposed change on a fresh copy and repeat with the sign reversed and an unrelated unit arrow. At each later site subtract that ticket's baseline reading before averaging. Count ordinary tickets newly sent for formatting. If unrelated changes trigger just as many, the evidence for a tag-specific explanation is weak. Report those counts from your model separately from the example above.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
split rows into a nonnegative part and a residual
compare downstream coordinates before and after each removal
hold length fixed while sweeping angles between the axes
try to falsify the proposed behaviour inside the cone
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import numpy as np


def downstream(h, coupling):
    x, y = h.T
    return np.column_stack((x + coupling * x * y, y))


def audit(h, coupling):
    old = downstream(h, coupling)
    after_x = downstream(h * [0, 1], coupling)
    after_y = downstream(h * [1, 0], coupling)
    return np.abs(old[:, 1] - after_x[:, 1]), np.abs(old[:, 0] - after_y[:, 0])


if __name__ == "__main__":
    h = np.array([[2., 1.], [-2., 1.], [1., -2.], [-1., -2.]])
    cone = np.maximum(h, 0)
    residual = h - cone
    assert np.allclose((cone * residual).sum(1), 0)
    assert np.allclose(residual[[1, 3], 0], [-2, -1])
    print(residual)
    for gain in (0., 0.5):
        left, right = audit(h, gain)
        print(gain, left, right)
    alpha = np.linspace(0., 1., 11)
    rays = np.column_stack([alpha, 1 - alpha])
    rays /= np.linalg.norm(rays, axis=1, keepdims=True)
    x, y = rays.T
    scores = x + y - 4 * x * y
    assert scores[0] > 0 and scores[-1] > 0 and scores[5] < 0
    print(np.round(scores, 3))
```

</div>
</div>
