---
title: "Support Vector Machines"
description: "Among all the lines that separate two classes, pick the one with the widest empty street around it. Then learn the trick that lets a straight line draw a circle."
level: Intermediate
time: 20 min
prereqs:
  - /ai/ml/logistic-regression/
papers:
  - cortes-1995
---

## The problem

Two clusters of points can be separated by many different lines. Logistic regression picks one that depends on every point. Which line would you trust most on new data? Intuitively, the one that stays as far as possible from both classes, so a slightly unusual new point still lands on the right side.

## Building the idea

### Step 1: The street

Imagine the boundary as the centre line of a street, and widen the street until its kerbs touch the nearest points of each class. The SVM chooses the line with the **widest street** (the maximum **margin**).

### Step 2: Only the kerb points matter

The points touching the kerbs are the **support vectors**. Delete any other point and the answer is unchanged. In the program, 3 of 40 points define the boundary; the street is 1.37 wide, which is the gap between the two closest opposing points.

### Step 3: Hinge loss says it as an optimisation

Label the classes +1 and −1. A point is fine if it is on the right side *and* outside the street: `y × (w · x + b) ≥ 1`. Otherwise it pays in proportion to how far inside it is: `max(0, 1 − y × (w · x + b))`. Add a penalty on the size of `w`: since the street's width is `2 / |w|`, small weights mean a wide street. Minimise both by gradient descent.

### Step 4: Soft margins

Real data overlaps. A setting, usually called `C`, controls how much you care about violations versus width. Large `C`: narrow street, few violations, risk of overfitting. Small `C`: wide street, tolerant of a few points on the wrong side.

### Step 5: When no line works, add a dimension

A ring of points around a blob cannot be split by a line: 69% accuracy. Add one feature, the squared distance from the centre, `x² + y²`. In three dimensions the ring sits high and the blob low, and a flat plane separates them: 100%. Straight in the new space, a circle in the old.

### Step 6: The kernel trick

The SVM's maths only ever uses dot products between pairs of points. A **kernel** is a function that returns the dot product two points *would* have in some richer feature space, without building that space. The RBF kernel corresponds to infinitely many features and costs one exponential per pair. You get curved boundaries at the price of comparing each new point against the support vectors.

### Step 7: Where it stands now

From about 1995 to 2012, SVMs with kernels were the best general-purpose classifiers. Deep networks, which learn their features instead of having a kernel chosen for them, took over on images, text and audio. SVMs remain strong on small and medium datasets with clean features, and the ideas, margins, kernels, similarity as dot product, run through everything later.

## The paper

{% include paper.html id="cortes-1995" %}

**The problem they had.** The maximum-margin idea existed but demanded perfectly separable data, which real data never is.

**The idea.** Allow violations, charged by a penalty (the soft margin), and combine that with kernels so the boundary can curve.

**What to read.** Sections 1 to 3; the handwritten-digit experiments at the end show it matching the neural networks of the day.

**What it changed.** It made SVMs practical and they dominated applied ML for fifteen years.

## Try it yourself

{% include viz.html type="svm-margin" %}

The solid line is the boundary and the dashed lines are the kerbs; the blank band between them is the street. Ringed points are the support vectors. Click a point to delete it, or click empty space to add one.

1. Delete a point far from the street and confirm that nothing changes. Then delete a ringed one.
2. Choose Overlapping and lower `C`. Violations get cheaper, so the street widens and more points end up on or inside it.
3. Choose Ring. A straight line fails at any `C`. Switch the kernel to Add radius feature, and the right panel shows the one added number that splits the classes. Then try RBF on Ring and on Two moons.

## Getting the data ready

- **Scaling is not optional here.** The margin is a distance, and a feature measured in large units dominates every distance. Standardise first ([Preparing Data](/ai/ml/preparing-data/)).
- **Labels are −1 and +1**, not 0 and 1. The hinge loss relies on the sign.
- **Kernels and size.** A kernel SVM compares every training row with every other, so its cost grows with the square of the row count. Above some tens of thousands of rows, sample the data or use a linear SVM.
- **Duplicates matter more than usual**: repeated points near the boundary all become support vectors.

## Build it by hand

**What you will have at the end.** A classifier that finds the widest gap between two groups, trained in ten lines, and a demonstration that adding one feature makes an impossible problem easy.

**Before you start.** [Logistic Regression](/ai/ml/logistic-regression/). [NumPy for this track](/ai/math/numpy/), builds 2 and 4.

### Build 1: The loss that asks for a margin

Logistic regression is content with any line that separates the classes. A **support vector machine** (SVM) wants the line with the most room to spare on both sides. Label the classes +1 and -1 and call `y * (X @ w + b)` a point's **margin**: positive when it is on the correct side, larger the further in it sits. Then penalise every point whose margin is below 1.

```python
def train_svm(X: np.ndarray, y: np.ndarray, lam: float = 0.01,
              lr: float = 0.01, steps: int = 50_000) -> tuple[np.ndarray, float]:
    """y must be +1 or -1. Minimises hinge loss plus a penalty on large weights."""
    w, b = np.zeros(X.shape[1]), 0.0
    for _ in range(steps):
        margins = y * (X @ w + b)
        inside = margins < 1                      # points that are wrong or too close
        w -= lr * (lam * w - (y[inside, None] * X[inside]).sum(0) / len(y))
        b += lr * y[inside].sum() / len(y)
    return w, b
```

`inside` marks the points that are wrong or too close to the line. Only those points pull on `w`; a point comfortably on its own side contributes nothing. This penalty is the **hinge loss**. The `lam * w` term shrinks the weights at every step, and because the gap between the two margin lines is `2 / length of w`, smaller weights mean a wider gap. The two forces settle on the widest street that the data allows.

### Build 2: Two blobs

```python
rng = np.random.default_rng(0)

# 1. Two blobs a straight line can separate.
X = np.vstack([rng.normal([2, 2], 0.5, (20, 2)), rng.normal([4, 4], 0.5, (20, 2))])
y = np.array([-1] * 20 + [1] * 20)
w, b = train_svm(X, y)
margins = y * (X @ w + b)
print(f"accuracy: {np.mean(margins > 0):.0%}")
print(f"street width: {2 / np.linalg.norm(w):.2f}")
print(f"points on or inside the street (support vectors): {int(np.sum(margins <= 1.01))} of {len(y)}")
```

The street width printed here can be checked independently: it should be close to the distance between the two nearest points of opposite classes. The points on or inside the street are the **support vectors**. Delete every other point and train again, and you get the same line.

### Build 3: A problem no line can solve

```python
# 2. A ring around a blob: no straight line works...
angle = np.linspace(0, 2 * np.pi, 40, endpoint=False)
ring = np.column_stack([3 * np.cos(angle), 3 * np.sin(angle)]) + rng.normal(0, 0.2, (40, 2))
blob = rng.normal(0, 0.5, (40, 2))
X2, y2 = np.vstack([blob, ring]), np.array([-1] * 40 + [1] * 40)
w, b = train_svm(X2, y2)
print(f"ring data, raw features:        {np.mean(y2 * (X2 @ w + b) > 0):.0%}")
```

A ring around a blob. Any straight line leaves part of the ring on the wrong side, so accuracy is stuck well below 100%.

### Build 4: Add a feature and try again

```python
# ...until we add one feature: squared distance from the centre.
lifted = np.column_stack([X2, (X2 ** 2).sum(1)])
w, b = train_svm(lifted, y2)
print(f"ring data, plus x^2 + y^2:      {np.mean(y2 * (lifted @ w + b) > 0):.0%}")
```

Give each point a third coordinate: its squared distance from the centre. Ring points now sit high and blob points low, and a flat plane separates them. Computing new features so that a linear method can solve a non-linear problem is the idea behind the **kernel trick**; a kernel SVM does this implicitly, for very many features at once, without ever building them.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
accuracy: 100%
street width: 1.37
points on or inside the street (support vectors): 3 of 40
ring data, raw features:        69%
ring data, plus x^2 + y^2:      100%
```

Blobs: 100% and a street about 1.4 wide. Ring: about 69% raw, 100% lifted.

**Break it on purpose.** Change `y = np.array([-1] * 20 + [1] * 20)` to `y = np.array([0] * 20 + [1] * 20)` and run it again. These lines change:

```text
accuracy: 50%
street width: 12.54
points on or inside the street (support vectors): 22 of 40
```

The hinge loss assumes labels of +1 and -1. With a label of 0, `y * (X @ w + b)` is always 0, so those twenty points never pull on the line and can never count as correct. Accuracy drops to 50% and the "street" is meaningless. Logistic regression wants 0 and 1, SVMs want -1 and +1; mixing the two conventions is a classic bug.

### Take it further

- Multiply one feature of the blob data by 100 and retrain. SVMs measure distance, so they are sensitive to scale; fix it by standardising as in [Preparing Data](/ai/ml/preparing-data/).
- Move one point of each class across the gap so the blobs overlap. Watch the support-vector count rise as `lam` changes. This is the **soft margin**.
- Implement the RBF kernel `exp(-gamma * squared distance)` between all pairs of points, and classify the ring by a weighted vote of training points.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
repeat:
    for each example (x, y) with y in {+1, -1}:
        if y * (w · x + b) < 1:            # wrong side, or inside the street
            w = w - lr * (lambda * w - y * x)
            b = b + lr * y
        else:
            w = w - lr * lambda * w        # only widen the street
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""A linear SVM trained with hinge loss, then the kernel idea on ring-shaped data."""
import numpy as np

def train_svm(X: np.ndarray, y: np.ndarray, lam: float = 0.01,
              lr: float = 0.01, steps: int = 50_000) -> tuple[np.ndarray, float]:
    """y must be +1 or -1. Minimises hinge loss plus a penalty on large weights."""
    w, b = np.zeros(X.shape[1]), 0.0
    for _ in range(steps):
        margins = y * (X @ w + b)
        inside = margins < 1                      # points that are wrong or too close
        w -= lr * (lam * w - (y[inside, None] * X[inside]).sum(0) / len(y))
        b += lr * y[inside].sum() / len(y)
    return w, b

def main() -> None:
    rng = np.random.default_rng(0)

    # 1. Two blobs a straight line can separate.
    X = np.vstack([rng.normal([2, 2], 0.5, (20, 2)), rng.normal([4, 4], 0.5, (20, 2))])
    y = np.array([-1] * 20 + [1] * 20)
    w, b = train_svm(X, y)
    margins = y * (X @ w + b)
    print(f"accuracy: {np.mean(margins > 0):.0%}")
    print(f"street width: {2 / np.linalg.norm(w):.2f}")
    print(f"points on or inside the street (support vectors): {int(np.sum(margins <= 1.01))} of {len(y)}")

    # 2. A ring around a blob: no straight line works...
    angle = np.linspace(0, 2 * np.pi, 40, endpoint=False)
    ring = np.column_stack([3 * np.cos(angle), 3 * np.sin(angle)]) + rng.normal(0, 0.2, (40, 2))
    blob = rng.normal(0, 0.5, (40, 2))
    X2, y2 = np.vstack([blob, ring]), np.array([-1] * 40 + [1] * 40)
    w, b = train_svm(X2, y2)
    print(f"ring data, raw features:        {np.mean(y2 * (X2 @ w + b) > 0):.0%}")

    # ...until we add one feature: squared distance from the centre.
    lifted = np.column_stack([X2, (X2 ** 2).sum(1)])
    w, b = train_svm(lifted, y2)
    print(f"ring data, plus x^2 + y^2:      {np.mean(y2 * (lifted @ w + b) > 0):.0%}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
accuracy: 100%
street width: 1.37
points on or inside the street (support vectors): 3 of 40
ring data, raw features:        69%
ring data, plus x^2 + y^2:      100%
```

Every point ends up on the right side, and the street is 1.37 wide. Only 3 of the 40 points touch or cross the kerbs. Those three are the support vectors, and deleting any of the other 37 would leave the line where it is. On the ring, the best straight line reaches 69%, little better than labelling everything "ring". Add the single column `x² + y²` and the same training loop reaches 100%: the model did not change, the features did.

## Where it shows up

- **scikit-learn's `SVC` and LIBSVM** remain standard for small tabular, text-classification and bioinformatics problems.
- **Historically:** handwritten digit recognition, face detection, text categorisation.
- **Conceptually today:** contrastive learning (CLIP, [Multimodal Models](/ai/frontier/multimodal-models/)) trains with margin-like objectives, and similarity search is kernel thinking.

## Limits

- Kernel SVMs compare each pair of training points: training cost grows roughly with the square of the dataset size. Past a few hundred thousand examples they are impractical.
- You must choose the kernel and `C`. The model does not learn features.
- No probabilities by default.

## Check yourself

<details class="check">
<summary>You delete a training point that is far from the boundary. What happens to the SVM?</summary>
<p>Nothing. Only support vectors determine the boundary.</p>
</details>

<details class="check">
<summary>Why does a small <code>|w|</code> mean a wide street?</summary>
<p>The kerbs are where <code>w · x + b = ±1</code>; the distance between them is <code>2 / |w|</code>.</p>
</details>

<details class="check">
<summary>What does the kernel trick avoid?</summary>
<p>Computing the coordinates in the high-dimensional feature space. It computes only the dot products there.</p>
</details>
