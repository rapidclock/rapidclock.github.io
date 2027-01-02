---
title: "When One Direction Is Not Enough"
description: "Separate two overlapping effects, choose how many directions to remove and measure the useful information lost. See why a geometric test can pass while a behavioural test fails."
level: Advanced
time: 32 min
requires:
  python: [numpy]
prereqs:
  - /ai/abliteration/editing-weights/
  - /ai/math/rank-and-svd/
next:
  - /ai/abliteration/testing-mixtures/
  - /ai/abliteration/testing-an-intervention/
papers:
  - wollschlager-2025
  - belrose-2023
---

## The problem

Two support clients mark forwarded tickets in different ways. Compare the same message with and without each mark. The first mark adds (2, 0, 0) to an internal row. The second adds (1, 1, 0). A teammate has already written a function to remove one direction. You call it twice.

The first coordinate, zero after the first call, comes back as −0.5. Why did the second fix undo part of the first, and how much useful signal must you give up to fix both?

## Building the idea

### Step 1: Follow a single point

Call the two differences A and B. The incoming row is (3, 1, 2). Removing the part along A sets the first entry to zero. Removing B means subtracting the average of the first two entries from each, as in [Removing a Direction](/ai/abliteration/removing-a-direction/).

```text
start            ( 3,    1,    2)
after A          ( 0,    1,    2)
part along B     ( 0.5,  0.5,  0)
after B          (−0.5,  0.5,  2)
```

Take the dot product with A. It is −1. We subtracted an arrow that pointed partly along A. Reverse the order. Removing B first leaves (1, −1, 2), then removing A leaves (0, −1, 2). The operators disagree.

### Step 2: Give each line a separate job

The set of all combinations of A and B is their **span**. Here it is the whole plane of the first two coordinates. We can describe the same plane with better rulers.

1. Shorten A to length one, giving u = (1, 0, 0).
2. From B subtract the part already explained by u. This leaves (0, 1, 0).
3. Normalise that remainder to get v. Its length happens to be one already.

These two rows form an **orthonormal basis**. Each has unit length, their dot product is zero and together they cover the plane. This construction is called Gram–Schmidt. If the remainder vanishes, the second example gave us no new line.

Remove three units of u and one unit of v. The result (0, 0, 2) has zero dot product with A and B. Now either order gives the same answer.

{% include drill.html id="span-rank" %}

### Step 3: Learn the plane from noisy examples

In a real collection of pairs, the second difference rarely lands exactly on the first. A rounding error or a change of punctuation can add a tiny new component. If every nonzero difference earns another line, eventually we delete most of the model's working space.

Stack the paired differences as rows of G. Use the [singular value decomposition](/ai/math/rank-and-svd/) to find perpendicular directions ordered by how much squared movement they explain. Its row patterns, called the **right singular vectors**, are the rulers in our hidden space. Their singular values measure how much the examples moved along each ruler in aggregate.

We deliberately keep the common shift. If every pair moves by exactly (2, 0, 0), subtracting the mean difference from every row would leave zeros. **Centre the differences only if you want variation around the shared effect.**

### Step 4: Turn the rulers into code

Let Q contain the first k rulers as rows. For k = 2 with our hand-picked axes, the first product gives (3, 1). The second puts the arrow back in three dimensions as (3, 1, 0).

| Operation | With one row h | With n rows of width d |
| --- | --- | --- |
| Measure along each ruler | `h @ Q.T` | n by k |
| Reconstruct just those parts | `(h @ Q.T) @ Q` | n by d |
| Keep the remainder | `h - (h @ Q.T) @ Q` | n by d |

This avoids a d by d matrix. With width 4,096 and four rulers, Q stores 16,384 values. A dense square matrix would store 16,777,216. The same operation on rows of W gives the saved edit from [Editing Weights](/ai/abliteration/editing-weights/).

### Step 5: Ask what the plane costs

A separate experiment finds that a useful distinction between two ticket types moves the hidden row by (0, 1, 2). We want this difference to survive. Compare two quantities.

- **Tag left** is the length of the array of both edited tag differences. Square every entry, add and take the square root. This is the Frobenius norm.
- **Useful change** is the length of the piece removed from the useful difference. Zero means it stayed intact.

| Rulers taken from SVD | Tag left | Useful change |
| --- | --- | --- |
| One | 0.874 | 0.230 |
| Two | 0 | 1 |

The best single line for this table tilts towards B, so it already costs a little useful movement. Two lines delete the second coordinate completely. No linear map can kill both tags and preserve that whole useful distinction while keeping the third axis unchanged. The second axis equals B minus half of A.

If a test requires less than 0.9 tag left and at most 0.3 useful change, one ruler passes. For limits of 0.1 and 0.3 neither tested rank passes. Those units are convenient for this layer. In a service, choose on downstream errors, with independent pairs and several clients.

## What people get wrong

- **“Two names mean two directions.”** Two clients may write proportional changes. Check the rank.
- **“Order cannot matter because both calls subtract.”** The second call measures the already changed vector.
- **“The biggest singular value is the most important feature.”** It measures movement in the sample. A tiny coordinate can have a large downstream weight.
- **“Perpendicular means independent.”** A later operation can combine both values. Try multiplying the two coordinates. Removing either one then changes the same output.

## Try it yourself

{% include viz.html type="tag-plane" %}

1. Set **Method** to **A then B**. Follow the first two coordinates and check which dot product is still nonzero.
2. Switch to **B then A**, then **Joint**. Which method leaves both measurements at zero?
3. Set **B tilt** to 0. The two differences are now identical in direction. Explain why removing their span leaves the second coordinate intact.
4. Restore **B tilt** to 1. Try **Best single**. Compare both costs with the table before choosing a rank.

<details class="check" markdown="1">
<summary>Check the four trials</summary>

- A then B leaves (−0.5, 0.5, 2). The two readings against A and B are −1 and 0. The second repair disturbed the first.
- B then A leaves (0, −1, 2), with readings 0 and −1. Joint removal leaves (0, 0, 2), so both readings vanish.
- At zero tilt, B asks for exactly the same kind of change as A. Both now measure only the first coordinate. The second entry of 1 survives a joint repair.
- With the original tilt, the best single ruler leaves 0.874 tag movement and loses 0.230 useful movement. Choose it under the 0.9 and 0.3 limits above. Adding a second ruler would break the second limit.

</details>

## Build it by hand

Save the pieces as `plane.py`. Use plain NumPy. Our differences come from a known model, so the rank check can use a tiny cutoff. For noisy measurements, use held-out evidence to set the useful rank.

### Build 1: Find the rulers

```python
import numpy as np


def basis(gaps: np.ndarray, rank: int) -> np.ndarray:
    _, sizes, rows = np.linalg.svd(gaps, full_matrices=False)
    if not 1 <= rank <= np.count_nonzero(sizes > 1e-9):
        raise ValueError("Check the number of independent directions")
    return rows[:rank]
```

NumPy returns the right singular vectors as rows in the third result. The first result describes the examples and is the wrong shape for the hidden row. The cutoff prevents a duplicate from contributing an arbitrary extra ruler.

Try `print(gaps.shape, sizes.shape, rows.shape)` inside `basis`. The first call in Build 4 passes `gaps[:1]`, a table of shape (1, 3). Using `gaps[0]` would drop the row dimension and leave a flat array that this routine cannot decompose. The two-row call produces two sizes and a (2, 3) table of rulers. `rows[:rank]` keeps the first requested rows. The underscore means we deliberately ignore one result.

### Build 2: Subtract the measured part

Implement this for one row and for a whole table with the same two matrix products. Try it with the first two rows of `np.eye(3)` before reading the solution.

<details class="check" markdown="1">
<summary>Check both products</summary>

```python
def remove(h: np.ndarray, rows: np.ndarray) -> np.ndarray:
    return h - (h @ rows.T) @ rows
```

For a table the last dimension still holds the coordinates. The same rulers apply to every row.

</details>

### Build 3: Measure before deciding

```python
def length(h: np.ndarray) -> float:
    return float(np.linalg.norm(h))
```

For a table with no axis specified, NumPy takes the square root of the sum of squares across all entries. If you compare samples of different sizes, divide this result by the square root of the number of rows for a root mean square length per example.

### Build 4: Check orthogonality and repeatability

```python
gaps = np.array([[2., 0., 0.], [1., 1., 0.]])
h = np.array([3., 1., 2.])
first = remove(h, basis(gaps[:1], 1))
twice = remove(first, basis(gaps[1:], 1))
print("in sequence", twice.round(3))
keep = np.array([0., 1., 2.])
for k in [1, 2]:
    rows = basis(gaps, k)
    clean = remove(h, rows)
    print(k, clean.round(3), "tag left", round(length(remove(gaps, rows)), 3),
          "useful change", round(length(keep - remove(keep, rows)), 3))
    assert np.allclose(rows @ rows.T, np.eye(k))
    assert np.allclose(remove(clean, rows), clean)
```

`rows @ rows.T` should give ones on the diagonal and zero elsewhere. Repeating full removal must leave the result unchanged. Flipping the sign of a ruler has no effect because it occurs in both products.

### Check it

Run `python plane.py`. Ignore the sign of a printed zero.

```text
in sequence [-0.5  0.5  2. ]
1 [-0.065  0.276  2.   ] tag left 0.874 useful change 0.23
2 [0. 0. 2.] tag left 0.0 useful change 1.0
```

**Break it on purpose.** Change the second row of `gaps` to `[1., 0., 0.]`. Rank one leaves zero tag movement and zero useful change. Asking for rank two raises `ValueError`. Silently accepting the second vector from the decomposition could delete useful information for no reason.

### Take it further

1. Write a second implementation using the three hand steps. Check the result on 100 unseen rows against the joint SVD method.
2. Construct a downstream score where the third coordinate, untouched in every test above, makes the first coordinate nonzero again. Has the original tag become readable?

<details class="check" markdown="1">
<summary>Hints</summary>

Test projections, since two different bases can describe the same plane. For the second task let a later layer add a copy of the third coordinate to the first.

</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

Replace Build 4 with this test. The projection is still correct at its own output. The next layer can write along the same axis again. That alone cannot recover which tag we removed. The three rows below become identical. To recover the tag, a later layer would need extra information, for example from a different position.

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    g = np.array([[2., 0., 0.], [1., 1., 0.]])
    u = g[0] / length(g[0])
    rest = g[1] - (g[1] @ u) * u
    q = np.array([u, rest / length(rest)])
    batch = np.random.default_rng(7).normal(size=(100, 3))
    assert np.allclose(remove(batch, q), remove(batch, basis(g, 2)))
    start = np.array([3., 1., 2.])
    h = remove(np.vstack([start, start + g]), q)
    h[:, 0] += h[:, 2]
    assert np.allclose(h, [2, 0, 2])
    print(h @ u)  # [2. 2. 2.]
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
try both original lines in sequence
for each candidate rank
    find perpendicular rulers for the paired differences
    subtract the measured parts together
    compare remaining movement with the useful movement lost
    check that a second pass changes nothing
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import numpy as np


def basis(gaps: np.ndarray, rank: int) -> np.ndarray:
    _, sizes, rows = np.linalg.svd(gaps, full_matrices=False)
    if not 1 <= rank <= np.count_nonzero(sizes > 1e-9):
        raise ValueError("Check the number of independent directions")
    return rows[:rank]


def remove(h: np.ndarray, rows: np.ndarray) -> np.ndarray:
    return h - (h @ rows.T) @ rows


def length(h: np.ndarray) -> float:
    return float(np.linalg.norm(h))


if __name__ == "__main__":
    gaps = np.array([[2., 0., 0.], [1., 1., 0.]])
    h = np.array([3., 1., 2.])
    first = remove(h, basis(gaps[:1], 1))
    twice = remove(first, basis(gaps[1:], 1))
    print("in sequence", twice.round(3))
    keep = np.array([0., 1., 2.])
    for k in [1, 2]:
        rows = basis(gaps, k)
        clean = remove(h, rows)
        print(k, clean.round(3), "tag left", round(length(remove(gaps, rows)), 3),
              "useful change", round(length(keep - remove(keep, rows)), 3))
        assert np.allclose(rows @ rows.T, np.eye(k))
        assert np.allclose(remove(clean, rows), clean)
```

</div>
</div>

## Where it shows up

One application is testing which information a representation exposes to a linear predictor. A separate question is which parts of that representation the model uses. The first paper studies geometry and behaviour in chat models. The second asks how to remove a linear association while changing representations as little as possible.

{% include paper.html id="wollschlager-2025" %}

{% include paper.html id="belrose-2023" %}

## Limits

A plane covers both signs of every line. A **cone** can describe a smaller set, for example the combinations of two arrows with nonnegative weights. Removing their whole span also affects opposite directions that may serve a different purpose. And even when two groups have equal means, they may have different spreads. A classifier taking absolute values could separate (−1, 1) from (−3, 3) perfectly if those are the two groups of scalar observations.

## Check yourself

<details class="check">
<summary>What if the two largest singular values are tied?</summary>
<p>Different runs can choose different first rulers with equal reconstruction error. Compare the whole tied subspace, downstream results and stability across resampled pairs.</p>
</details>

<details class="check">
<summary>One client supplied 100 times more pairs. What could go wrong?</summary>
<p>The most common client can dominate the sum of squares. Compare client-balanced sampling with traffic-weighted sampling and report each client's errors separately.</p>
</details>

<details class="check">
<summary>Does zero tag movement prove the final decision ignores the tag?</summary>
<p>Only the sampled differences vanished here. Another position or a later input path may still carry it. Test actual decisions on fresh pairs.</p>
</details>
