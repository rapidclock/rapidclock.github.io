# Build it by hand: L4. Support vector machines

Program: `code/l4_svm.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A classifier that finds the widest gap between two groups, trained in ten lines, and a demonstration that adding one feature makes an impossible problem easy.

**Before you start.** L3. [NumPy for this track](m0-numpy.md), builds 2 and 4.

## Build 1: The loss that asks for a margin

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

## Build 2: Two blobs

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

## Build 3: A problem no line can solve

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

## Build 4: Add a feature and try again

```python
# ...until we add one feature: squared distance from the centre.
lifted = np.column_stack([X2, (X2 ** 2).sum(1)])
w, b = train_svm(lifted, y2)
print(f"ring data, plus x^2 + y^2:      {np.mean(y2 * (lifted @ w + b) > 0):.0%}")
```

Give each point a third coordinate: its squared distance from the centre. Ring points now sit high and blob points low, and a flat plane separates them. Computing new features so that a linear method can solve a non-linear problem is the idea behind the **kernel trick**; a kernel SVM does this implicitly, for very many features at once, without ever building them.

## Check it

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

## Take it further

- Multiply one feature of the blob data by 100 and retrain. SVMs measure distance, so they are sensitive to scale; fix it by standardising as in D1.
- Move one point of each class across the gap so the blobs overlap. Watch the support-vector count rise as `lam` changes. This is the **soft margin**.
- Implement the RBF kernel `exp(-gamma * squared distance)` between all pairs of points, and classify the ring by a weighted vote of training points.
