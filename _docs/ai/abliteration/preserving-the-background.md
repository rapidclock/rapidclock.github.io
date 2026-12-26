---
title: "Which Edit Preserves the Most?"
description: "Make two edits that remove exactly the same measured signal. Learn the usual background from related activations and test whether it travels to another client."
level: Advanced
time: 32 min
lab: llm
requires:
  python: [numpy]
prereqs:
  - /ai/abliteration/several-directions/
next:
  - /ai/abliteration/editing-associations/
papers:
  - belrose-2023
---

## The problem

Our support router can read two internal numbers. A legacy flag changes only the first. You remove the entire first coordinate. The two versions of every ticket now look identical, yet half the tickets go to the wrong desk. Another engineer removes exactly the same difference and routes all eight correctly.

How can both edits remove the same direction?

## Building the idea

### Step 1: Inspect a pair

Let y be the topic reading. Positive means billing and negative means access. The desk classifier reads **only x** and chooses billing when x is positive. The internal representation has copied the topic into both numbers. The old channel code adds −1 for plain or +1 for tagged to the first copy.

| Topic y | Plain x | Tagged x | Desired x without channel |
| ---: | ---: | ---: | ---: |
| −2 | −3 | −1 | −2 |
| −1 | −2 | 0 | −1 |
| 1 | 0 | 2 | 1 |
| 2 | 1 | 3 | 2 |

For the last pair we observe (1, 2) and (3, 2). Their difference is (2, 0). [Removing the projection](/ai/abliteration/removing-a-direction/) sends both to (0, 2). That keeps the second coordinate exactly, but no downstream instruction tells the desk classifier to read it.

### Step 2: Decide where each pair should meet

Try setting x to y instead. The last pair meets at (2, 2). The desk classifier can still read x. Both repairs move horizontally and make the pair coincide. The first sends every row onto the vertical axis. The second sends every row onto the diagonal.

The second is an **oblique projection**. The direction of travel is at an angle other than a right angle to the line on which we land. Applying it twice still leaves the result unchanged. You can test this by feeding (2, 2) through again.

### Step 3: Price the damage

For the pair with y = 2, moving 1 and 3 to zero costs (1² + 3²) / 2 = 5 in mean squared movement. Moving both to 2 costs just 1. The least expensive meeting point for a pair is its midpoint. At serving time we usually see only one member. We need a rule for predicting that midpoint.

Suppose the middle usually lies at `slope * y`. If another client copies just a fifth of the topic into x, the midpoint at y = 2 becomes 0.4. Reusing the old slope of one can now do more damage than zeroing the coordinate.

### Step 4: Learn a background from development rows

Each row offers a suggestion for the slope. At (1, 2) it suggests 0.5 and at (3, 2) it suggests 1.5. Farther from y = 0, a wrong slope moves the output farther. Least squares gives such rows more weight. Across our centred table the products x times y add to 20. The squared y readings also add to 20. Their ratio gives one.

This use of how two readings vary together is **covariance-aware erasure**. We constrain y to stay fixed and choose a replacement for x that minimises squared movement. We know the tag never shifts y in these paired examples. If it did, copying y might put the tag straight back into x.

## What people get wrong

- **“Removing the dependence on x means the output x must be zero.”** The new value can depend on another coordinate.
- **“The cheapest edit is the safest.”** A tiny change near a decision threshold can still flip the answer.
- **“I can learn the slope on the final evaluation batch.”** That tests a different, adaptive procedure and contaminates a fixed-model evaluation.
- **“Equal group means guarantee secrecy.”** Two groups could have the same mean and completely different spreads.

## Try it yourself

{% include viz.html type="erase-cost" %}

1. Keep **Topic strength** at 1. Move **Repair slope** from 0 to 1. Which pair contributes most to the reduction in squared movement?
2. Keep **Repair slope** at 1 and change **Topic strength** to 0.2. Can you keep every route correct while reducing the cost below 2.6?
3. Move **Repair slope** to −0.5. Both versions of every ticket still coincide. How many routes have you broken?

<details class="check" markdown="1">
<summary>Check which pairs paid for the repair</summary>

The two outer pairs tie. At y = 2 the cost falls from 5 to 1. At y = −2 the signs reverse but the squared changes are identical. At y = ±1 each cost falls only from 2 to 1.

For the weaker client set the repair slope to 0.2. At y = 2 the two values −0.6 and 1.4 meet at 0.4, a move of one each. That same repair costs 1 on average and gets all eight routes right. A slope of −0.5 puts every positive topic on the negative side and vice versa. All eight routes fail even though the gap is still zero.

</details>

## Build it by hand

Write [background.py](/assets/labs/llm/background.py) with NumPy. Use the known generator to make a controlled client change. In the fitting function assume you see only the two columns.

### Build 1: Generate adjacent pairs

```python
import numpy as np


def observations(scale: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    topic = np.repeat([-2., -1., 1., 2.], 2)
    tag = np.tile([-1., 1.], 4)
    rows = np.column_stack([scale * topic + tag, topic])
    return rows, tag, topic
```

`np.repeat` repeats each individual topic twice. `np.tile` repeats the whole pair of tag values four times. Print `observations(1.)[0][:2]` to take the first returned table and then its first two rows. Expect (−3, −2) and (−1, −2). The tag alternates within a fixed topic. This balance makes the average channel contribution zero.

### Build 2: Fit the rule

Estimate a single slope from the two columns. Subtract the column means before comparing how they vary. Reject a batch in which y never varies. What could it tell you about a slope?

<details class="check" markdown="1">
<summary>Check the denominator</summary>

```python
def fit(rows: np.ndarray) -> float:
    x, y = rows.T
    y = y - y.mean()
    if y @ y < 1e-8:
        raise ValueError("No variation in the second slot")
    return float((y @ (x - x.mean())) / (y @ y))
```

The generated data have zero means. For data with offsets save the training means and predict `mean_x + slope * (y - mean_y)`. Otherwise the fitted line can be parallel to the right line but miss every midpoint.

</details>

### Build 3: Measure three separate outcomes

Write a function returning the average tagged minus plain reading after the edit, the average squared movement and the number of wrong desks. Count a tie at zero as access, just as the router does.

```python
def audit(rows: np.ndarray, tag: np.ndarray, topic: np.ndarray, slope: float):
    x, y = rows.T
    edited = slope * y
    gap = edited[tag > 0].mean() - edited[tag < 0].mean()
    cost = ((x - edited) ** 2).mean()
    errors = int(((edited > 0) != (topic > 0)).sum())
    return np.round([gap, cost, errors], 3)
```

The code knows the desired desk from the sign of the independent topic. In a real audit you would need reference labels from outside the edited model.

### Check it

Append the main block from “In code”. Run `python background.py`. Each client gets three runs. The final row for each uses a refit on that very table as a diagnostic best case. For a deployment estimate you would need a separate calibration set and fresh evaluation rows.

| Topic strength | Repair slope | Tag gap | Cost | Errors |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 0 | 3.5 | 4 |
| 1 | 1 | 0 | 1 | 0 |
| 0.2 | 0 | 0 | 1.1 | 4 |
| 0.2 | 1 | 0 | 2.6 | 0 |
| 0.2 | 0.2 | 0 | 1 | 0 |

You should see six lines in the terminal. For the first client the fitted slope is already 1, so the table shows those two identical results once.

**Break it on purpose.** Replace the second column of the development table with a constant. The explicit exception prevents a division by zero. Replacing the denominator with a tiny constant would still leave you without evidence for a slope.

### Take it further

1. Give the supposedly stable second slot half a unit of channel signal in either direction. Apply the old slope one. [The tag gap returns at 1.]
2. For the shifted client use slope −0.5. Can every route fail while the gap is zero? [Eight failures.]

<details class="check">
<summary>Hints</summary>
<p>Keep the original topic labels fixed. Change only the second measured column for the first exercise. The second exercise uses the original generator.</p>
</details>

<details class="check" markdown="1">
<summary>One: test a contaminated reference</summary>

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    h, tag, topic = observations(1.)
    h[:, 1] += 0.5 * tag
    print(audit(h, tag, topic, 1.)[0])
```

One group moved up half a unit, the other down half a unit. Their means differ by one.

</details>

<details class="check" markdown="1">
<summary>Two: reverse every decision</summary>

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    print(audit(*observations(0.2), -0.5))
```

The output is `[0. 2.225 8.]`. Both channel versions still meet, on the wrong side of the decision boundary.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
build paired observations for a development client
estimate the usual background from the unaffected coordinate
change the client's topic strength
compare zeroing, reusing the old slope and recalibrating
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import numpy as np


def observations(scale: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    topic = np.repeat([-2., -1., 1., 2.], 2)
    tag = np.tile([-1., 1.], 4)
    rows = np.column_stack([scale * topic + tag, topic])
    return rows, tag, topic


def fit(rows: np.ndarray) -> float:
    x, y = rows.T
    y = y - y.mean()
    if y @ y < 1e-8:
        raise ValueError("No variation in the second slot")
    return float((y @ (x - x.mean())) / (y @ y))


def audit(rows: np.ndarray, tag: np.ndarray, topic: np.ndarray, slope: float):
    x, y = rows.T
    edited = slope * y
    gap = edited[tag > 0].mean() - edited[tag < 0].mean()
    cost = ((x - edited) ** 2).mean()
    errors = int(((edited > 0) != (topic > 0)).sum())
    return np.round([gap, cost, errors], 3)


if __name__ == "__main__":
    rows, tag, topic = observations(1.)
    learned = fit(rows)
    assert np.isclose(learned, 1.)
    for scale in (1., 0.2):
        rows, tag, topic = observations(scale)
        for slope in (0., learned, fit(rows)):
            print(scale, slope, audit(rows, tag, topic, slope))
```

</div>
</div>

## Where it shows up

This two-column case makes one design choice behind LEACE visible. A representation's natural correlations can help preserve useful variation when removing a linear association. The general method can operate on many coordinates and labels. Our example assumes we already know which coordinate is stable.

{% include paper.html id="belrose-2023" %}

## Limits

The toy generator gives us the true topic and matched pairs. Real activations rarely offer either. Check other tasks and other populations. In a transformer the next layer can still read the tag at another position. Take that possibility into the [intervention workshop](/ai/abliteration/testing-an-intervention/).

## Check yourself

<details class="check">
<summary>What makes the second edit different from subtracting the same vector every time?</summary>
<p>The destination changes with the observed topic and the distance moved depends on the current x. When the destination lies between them, the two members move in opposite directions. With topic strength 0.2, y = 2 and the old slope one, both −0.6 and 1.4 move up to 2.</p>
</details>

<details class="check">
<summary>What should you do when the new client has a different background?</summary>
<p>Keep the original benchmark, estimate a new rule on authorised calibration data, then compare both rules on new examples using task outcomes as well as movement.</p>
</details>
