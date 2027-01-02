---
title: "Support Vector Machines"
description: "Among all the lines that separate two classes, pick the one with the widest empty street around it. Then learn the trick that lets a straight line draw a circle."
level: Intermediate
time: 25 min
prereqs:
  - /ai/ml/logistic-regression/
papers:
  - cortes-1995
---

## The problem

Two clusters of points, clearly apart. Draw a line that separates them.

There are infinitely many such lines. Some pass within a hair of one cluster. Some sit comfortably in the middle. All of them get every training point right, so the training data cannot tell them apart.

New data can. A line that skims past a cluster will misclassify the first new point that lands a little outside it. A line through the middle of the gap has room for error on both sides.

Logistic regression does not ask this question. Its line depends on every point, including those far from the boundary that were never in doubt. The support vector machine starts from the question directly: of all the lines that work, which one leaves the most room?

## Building the idea

### Step 1: The street

Picture the boundary as the centre line of a street. Widen the street, equally on both sides, until its kerbs touch the nearest point of each class.

Different lines allow streets of different widths. The **support vector machine**, or SVM, chooses the line with the widest one. The width is called the **margin**.

### Step 2: Only the kerb points matter

The points touching the kerbs are the **support vectors**. They alone hold the street where it is. Take any other point, well behind its kerb, and move it or delete it: the widest street is unchanged.

In the program, 40 points define the problem and 3 define the answer:

```text
street width: 1.37
points on or inside the street (support vectors): 3 of 40
```

This is a different attitude to data. Most models average over everything. An SVM is decided entirely by its hardest cases.

### Step 3: Say it as a loss

To find the street by gradient descent, it has to be written as something to minimise.

Label the classes +1 and −1, and let the model compute a score, `w · x + b`, as before. Put the kerbs where the score is exactly +1 and −1. Then a point is "fine" when it is on the correct side *and* behind its kerb:

```text
y × (w · x + b) ≥ 1
```

A point that falls short pays in proportion to how far short: `max(0, 1 − y × (w · x + b))`. This is the **hinge loss**. It is exactly zero for every point behind its kerb, which is why those points have no influence. Compare logistic regression, where even a comfortably correct point still pulls a little.

Now the width. The score climbs from −1 to +1 across the street. If the weights are large, the score changes quickly as you move, and that climb happens over a short distance: a narrow street. Small weights mean a slow climb and a wide street. Precisely, the width is `2 / |w|`.

So minimise two things together: the hinge loss, and the size of `w`. The first keeps points out of the street. The second makes the street wide.

### Step 4: Soft margins

Real data overlaps. If one stray point sits among the other class, no street exists at all, and insisting on one gives no answer.

So allow violations, at a price. A setting, usually called `C`, is that price. With a large `C`, violations are expensive: the street narrows and turns to accommodate nearly every point, including the strays. With a small `C` they are cheap: the street stays wide and simply tolerates a few points inside it or on the wrong side.

`C` is the SVM's dial between overfitting and underfitting.

### Step 5: When no line works, add a dimension

Now a harder dataset: a blob of one class, surrounded by a ring of the other. No straight line separates a ring from its centre:

```text
ring data, raw features:        69%
```

Add one feature: each point's squared distance from the centre, `x² + y²`. Think of it as height. The blob, near the centre, sits low. The ring sits high. Between them you can slide a flat sheet:

```text
ring data, plus x^2 + y^2:      100%
```

The boundary is flat in the new three-dimensional space. Seen from above, in the original two dimensions, it is a circle. A linear method has drawn a curve, because the *features* were curved.

### Step 6: The kernel trick

That worked because we guessed the right feature. In general you would want to add many: all the squares, all the products of pairs, perhaps all the cubes. The feature list explodes.

Here is the escape. When you work through the SVM's mathematics, the data only ever appears in one form: the dot product of one point with another. So you never need the long feature lists themselves. You only need to know what their dot product *would be*.

And that can be far cheaper. Take two points, (1, 2) and (3, 1). Their ordinary dot product is 5. Square it: 25. That 25 is exactly the dot product the two points would have after expanding each into the three features `(x², √2·xy, y²)`: here `(1, 2.83, 4)` and `(9, 4.24, 1)`, giving `9 + 12 + 4 = 25`. One short dot product and a square stood in for building the features.

A function like this, which returns the dot product in a richer space without going there, is a **kernel**. The popular RBF kernel corresponds to *infinitely* many features and costs one exponential per pair of points. This is the **kernel trick**: curved boundaries of almost any shape, with the machinery of a straight line.

The price is paid at prediction time. Each new point must be compared against the support vectors.

### Step 7: Where it stands now

From about 1995 to 2012, SVMs with kernels were among the best general-purpose classifiers there were, beside the forests and boosted trees of the [next page](/ai/ml/trees-and-forests/). Then deep networks, which *learn* their features where an SVM has a kernel chosen for it, took over on images, text and audio.

SVMs remain a strong choice for small and medium datasets with well-made features. And the ideas outlived the method. Margins, hinge-like losses and "similarity is a dot product" appear all over modern machine learning, including in the way CLIP matches images to captions ([Images and Text in One Space](/ai/multimodal/images-and-text/)).

## What people get wrong

- **"The SVM uses all the data to place the line."** Only the support vectors. Every other point could vanish and the answer would not change.
- **"A wider margin fits the training data better."** Every separating line fits the training data perfectly. The margin is about the data you have not seen.
- **"The kernel trick transforms the data."** It never does. It computes what the dot product would be after a transformation, and that is all the algorithm needs.
- **"Large `C` is the safe setting."** Large `C` chases every stray point and overfits. Small `C` is the cautious one.
- **"Labels are labels."** The hinge loss assumes +1 and −1. Feed it 0 and 1 and half the data silently stops counting, as the experiment below shows.
- **"SVMs are obsolete."** On a few thousand rows with good features, they are still hard to beat, and quick.

## Try it yourself

{% include viz.html type="svm-margin" %}

The solid line is the boundary and the dashed lines are the kerbs; the blank band between them is the street. Ringed points are the support vectors. Click a point to delete it, or click empty space to add one.

1. Delete a point far from the street and confirm that nothing changes. Then delete a ringed one.
2. Choose Overlapping and lower `C`. Violations get cheaper, so the street widens and more points end up on or inside it.
3. Choose Ring. A straight line fails at any `C`. Switch the kernel to Add radius feature, and the right panel shows the one added number that splits the classes. Then try RBF on Ring and on Two moons.

## Getting the data ready

- **Scaling is not optional here.** The margin is a distance, and the feature with the largest spread dominates it, such as a length in millimetres beside one in metres. Standardise first ([Preparing Data](/ai/ml/preparing-data/)).
- **Labels are −1 and +1**, not 0 and 1. The hinge loss relies on the sign.
- **Kernels and size.** A kernel SVM compares every training row with every other, so its cost grows with the square of the row count. Above some tens of thousands of rows, sample the data or use a linear SVM.
- **Duplicates matter only inside the street.** A copy of a point behind its kerb changes nothing. Each copy of a point inside the street pays once more, and becomes one more support vector.

## Build it by hand

**What you will have at the end.** A classifier that finds the widest gap between two groups, trained in ten lines, and a demonstration that adding one feature makes an impossible problem easy.

**Before you start.** [Logistic Regression](/ai/ml/logistic-regression/). [NumPy for this track](/ai/math/numpy/), builds 2 and 4.

### Build 1: The loss that asks for a margin

Logistic regression is content with any line that separates the classes. A **support vector machine** (SVM) wants the line with the most room to spare on both sides. Label the classes +1 and -1 and call `y * (X @ w + b)` a point's **margin**: positive when it is on the correct side, larger the further in it sits. This margin belongs to one point. The margin of Step 1 is the width of the whole street. Then penalise every point whose margin is below 1.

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

`inside` marks the points that are wrong or too close to the line. Only those points pull on `w`; a point comfortably on its own side contributes nothing. This penalty is the **hinge loss**. The `lam * w` term shrinks the weights at every step, and because the gap between the two margin lines is `2 / length of w`, smaller weights mean a wider gap. The two forces settle on the widest street that the data allows. `lam` is the dial `C` of Step 4, turned the other way: a large `lam` means a small `C`. In numbers, `C` is 1 / (`lam` × number of points), here 1 / (0.01 × 40) = 2.5. So if you train on fewer points, raise `lam` in step.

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

The street width printed here can be checked independently: with no point inside it, a street is never wider than the distance between the two nearest points of opposite classes. That distance is 1.37 here too, so this street is as wide as any can be. The points on or inside the street are the **support vectors**. Delete every other point and train again, and you get the same line, give or take the jitter of the loop (it then prints 1.34).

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

- Multiply one feature of the blob data by 100 and retrain. SVMs measure distance, so they are sensitive to scale; fix it by standardising as in [Preparing Data](/ai/ml/preparing-data/). (Second feature: 52% right. First feature: still 100%, but look at the other lines: a street 1.26 wide with no point on its kerbs. Steps that suit one column are far too long for the other, and the loop never settles. Standardised, both give 100%, a width of 1.16 and 2 points on the kerbs.)
- Move one point of each class across the gap so the blobs overlap. Watch the support-vector count rise as `lam` grows. This is the **soft margin**. (With `X[0], X[20] = [4, 4], [2, 2]` and `lam` at 0.01, 0.1 and 1, there are 8, 10 and 26 points on or inside the street. 95% are right each time: the two that you moved stay wrong.)
- Implement the RBF kernel `exp(-gamma * squared distance)` between all pairs of points, and classify the ring by a weighted vote of training points: each votes with its label, +1 or -1, times its similarity. (100% with `gamma = 1`. With `gamma = 0.1` only 50%, because every point is called "blob": similarity now fades so slowly that a point on the ring is, on average, more like the blob in the middle than like its own ring.)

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

Every point ends up on the right side, and the street is 1.37 wide. Only 3 of the 40 points touch or cross the kerbs. Those three are the support vectors, and deleting any of the other 37 would leave the line where it is. On the ring, the straight line that the loop finds gets 55 of the 80 points right, which is 69%. No straight line gets more than 58, and calling every point "ring" gets 40. Add the single column `x² + y²` and the same training loop reaches 100%: the model did not change, the features did.

## Training it in practice

The fitting has one best answer. All the difficulty is in two settings, and an SVM with the wrong ones looks like an SVM that does not work.

### It predicts the same class for everything

Usually the features were not scaled. The RBF kernel measures distance, and a column with a large spread drowns the others. The authors of LIBSVM, the most used SVM library, tell beginners in their [practical guide](https://www.csie.ntu.edu.tw/~cjlin/papers/guide/guide.pdf) to scale first. On one vehicle dataset they got 2% accuracy raw, 12% after scaling, and 88% once `C` and gamma were tuned as well.

### Which `C`, and which gamma?

`C` is the price of a violation. **Gamma** belongs to the RBF kernel and says how quickly similarity fades with distance. Small gamma: every point influences the whole plane, and the boundary is nearly straight. Large gamma: every point rules only its own neighbourhood.

Nobody picks these by thought. Try values ten times apart, both at once, because they trade against each other. Two crescent-shaped classes that overlap:

```text
validation accuracy (support vectors, out of 150)
   gamma:          0.01         0.1           1          10         100
   C=0.1     78% (150)   81% (120)   87% ( 96)   92% (150)   91% (150)
   C=1       81% (110)   85% ( 67)   91% ( 49)   93% ( 81)   86% (143)
   C=10      85% ( 68)   87% ( 52)   94% ( 34)   92% ( 69)   86% (141)
   C=100     85% ( 58)   88% ( 62)   92% ( 35)   89% ( 55)   86% (141)
```

Read the number of support vectors as well as the accuracy. It is a free warning light. Near 150 of 150, the model needs every training point: either `C` is so small that nearly everything sits inside the street (top left), or gamma is so large that each point is an island (right-hand column). A good fit usually needs a modest share of the points.

Notice how flat the middle is. Several cells are within two points of the best, and no finer search is worth much. This table had 1,000 validation points. With 100, only two answers separate 92% from 94%, so use cross-validation and take the *simplest* of the good cells: smaller gamma, smaller `C`.

The last line of the program repeats a good cell with one feature in units 100 times smaller. Accuracy falls to 61% and every point becomes a support vector.

### It has been training since yesterday

Kernel SVMs compare all pairs of rows. Beyond some tens of thousands, train a *linear* SVM, tune on a sample of the rows, or switch to boosted trees.

<details class="check" markdown="1">
<summary>The program behind these numbers</summary>

```python
"""Tune an RBF support vector machine the way practitioners do: scale, then a coarse grid."""
import numpy as np

def moons(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    y = np.where(np.arange(n) % 2 == 0, 1, -1)
    t = rng.uniform(0, np.pi, n)
    X = np.stack([np.cos(t) * y + (y < 0), np.sin(t) * y + 0.5 * (y < 0)], axis=1)
    return X + rng.normal(0, 0.25, (n, 2)), y

def rbf(A: np.ndarray, B: np.ndarray, gamma: float) -> np.ndarray:
    return np.exp(-gamma * ((A[:, None] - B[None]) ** 2).sum(axis=2)) + 1      # + 1 stands in for the bias

def fit(X: np.ndarray, y: np.ndarray, C: float, gamma: float, sweeps: int = 300) -> np.ndarray:
    """One importance per training point, between 0 and C, improved one point at a time."""
    K, a = rbf(X, X, gamma), np.zeros(len(X))
    for _ in range(sweeps):
        for i in range(len(X)):
            a[i] = np.clip(a[i] + (1 - y[i] * (K[i] @ (a * y))) / K[i, i], 0, C)
    return a

def main() -> None:
    rng = np.random.default_rng(0)
    X, y = moons(150, rng)
    X_val, y_val = moons(1000, rng)

    def report(C: float, gamma: float, units: np.ndarray) -> str:
        a = fit(X * units, y, C, gamma)
        right = np.mean(np.sign(rbf(X_val * units, X * units, gamma) @ (a * y)) == y_val)
        return f"{right:5.0%} ({np.sum(a > 0):3d})"

    print("validation accuracy (support vectors, out of 150)")
    print("   gamma:  " + "".join(f"{g:>12}" for g in (0.01, 0.1, 1, 10, 100)))
    for C in (0.1, 1, 10, 100):
        print(f"   C={C:<5} " + " ".join(report(C, g, np.ones(2)) for g in (0.01, 0.1, 1, 10, 100)))
    print("C=1, gamma=10, one feature in units 100 times smaller:", report(1, 10, np.array([1, 100])))

if __name__ == "__main__":
    main()
```

</details>

## Where it shows up

- **scikit-learn's `SVC` and LIBSVM** remain standard for small tabular, text-classification and bioinformatics problems.
- **Historically:** handwritten digit recognition, face detection, text categorisation.
- **Conceptually today:** "similarity is a dot product" is the idea behind CLIP ([Images and Text in One Space](/ai/multimodal/images-and-text/)) and behind similarity search.

## The paper

{% include paper.html id="cortes-1995" %}

## Limits

- Kernel SVMs compare each pair of training points: training cost grows at least with the square of the dataset size. Past some tens of thousands of examples they become impractical.
- You must choose the kernel and `C`. The model does not learn features.
- No probabilities by default.

## Check yourself

<details class="check">
<summary>You delete a training point that is far from the boundary. What happens to the SVM?</summary>
<p>Nothing. Its hinge loss was zero, so it exerted no pull. Only the support vectors determine the street.</p>
</details>

<details class="check">
<summary>Why does a small <code>|w|</code> mean a wide street?</summary>
<p>The kerbs are where the score equals +1 and −1. With small weights the score changes slowly as you move, so it takes more distance to climb from −1 to +1. The width is <code>2 / |w|</code>.</p>
</details>

<details class="check">
<summary>A point of class +1 has a score of 0.3. Is it correctly classified? What is its hinge loss?</summary>
<p>Correctly classified, since the score is positive, but it is inside the street. Its loss is <code>max(0, 1 − 0.3) = 0.7</code>, and it is a support vector.</p>
</details>

<details class="check">
<summary>What does the kernel trick avoid?</summary>
<p>Building the long, possibly infinite, list of new features for every point. The kernel returns the dot product those features would have, directly from the original points.</p>
</details>

<details class="check">
<summary>Your SVM gets 100% on training data and does poorly on test data. Which way do you move <code>C</code>?</summary>
<p>Down. A smaller <code>C</code> makes violations cheaper, so the street widens and stops bending around individual points.</p>
</details>
