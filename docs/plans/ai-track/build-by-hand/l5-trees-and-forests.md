# Build it by hand: L5. Decision trees and random forests

Program: `code/l5_trees_forest.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A decision tree grown from scratch, shown overfitting, and a forest of fifty trees that fixes it by voting.

**Before you start.** L1. [NumPy for this track](m0-numpy.md), builds 2, 3 and 7.

## Build 1: Measure how mixed a group is

A tree splits data into groups by asking yes/no questions. A good question leaves each group mostly one class. First, a number for how mixed a group is.

```python
def gini(y: np.ndarray) -> float:
    """Chance that two random picks from this group disagree. 0 = pure."""
    if len(y) == 0:
        return 0.0
    p = np.mean(y)
    return 2 * p * (1 - p)
```

**Gini impurity**: the chance that two items drawn at random from the group have different labels. It is 0 for a pure group and 0.5 for an even mix of two classes.

## Build 2: Find the best question

```python
def best_split(X: np.ndarray, y: np.ndarray, features: np.ndarray) -> tuple[int, float] | None:
    best, best_score = None, gini(y)
    for f in features:
        for threshold in np.unique(X[:, f])[:-1]:
            left = X[:, f] <= threshold
            score = (left.sum() * gini(y[left]) + (~left).sum() * gini(y[~left])) / len(y)
            if score < best_score - 1e-12:
                best, best_score = (int(f), float(threshold)), score
    return best
```

Try every feature and every threshold that occurs in the data. For each, split the rows into `left` and `right` and compute the two groups' impurity, weighted by their sizes. Keep the split that lowers impurity the most. It is brute force and it is how real implementations work, with faster bookkeeping.

## Build 3: Grow the tree

```python
def grow(X: np.ndarray, y: np.ndarray, depth: int, rng: np.random.Generator | None = None):
    """A tree is either a leaf (a class) or (feature, threshold, left, right)."""
    n_features = X.shape[1]
    features = np.arange(n_features)
    if rng is not None:                           # forest: look at a random subset
        features = rng.choice(n_features, max(1, int(np.sqrt(n_features))), replace=False)
    split = best_split(X, y, features) if depth > 0 and gini(y) > 0 else None
    if split is None:
        return int(round(float(np.mean(y))))
    f, t = split
    left = X[:, f] <= t
    return f, t, grow(X[left], y[left], depth - 1, rng), grow(X[~left], y[~left], depth - 1, rng)
```

Split, then do the same again inside each half. The **recursion** (a function calling itself) stops when a group is pure, no split helps, or the depth limit is reached; then the node becomes a **leaf** holding the majority class. A tree is stored as nested tuples. The `rng` argument is for forests: when given, each split may only consider a random subset of the features.

## Build 4: Predict and score

```python
def predict(tree, x: np.ndarray) -> int:
    while not isinstance(tree, int):
        f, t, left, right = tree
        tree = left if x[f] <= t else right
    return tree

def accuracy(model, X: np.ndarray, y: np.ndarray) -> float:
    return float(np.mean([model(x) == label for x, label in zip(X, y)]))
```

To classify a row, start at the top and follow the answers until you reach a leaf.

## Build 5: Data where trees overfit

```python
def make_data(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    X = rng.uniform(-1, 1, (n, 6))                # 6 features, only the first 2 matter
    y = ((X[:, 0] ** 2 + X[:, 1] ** 2) < 0.5).astype(int)
    flip = rng.random(n) < 0.1                    # 10% of labels are noise
    return X, np.where(flip, 1 - y, y)
```

Six features, of which only two matter, and one label in ten flipped at random. A deep tree will try to explain the flipped labels with the four useless features.

## Build 6: One tree, shallow and deep

```python
rng = np.random.default_rng(0)
X_train, y_train = make_data(300, rng)
X_test, y_test = make_data(1000, rng)

stump = grow(X_train, y_train, depth=2)
print(f"depth-2 tree   train={accuracy(lambda x: predict(stump, x), X_train, y_train):.2f} "
      f"test={accuracy(lambda x: predict(stump, x), X_test, y_test):.2f}")

deep = grow(X_train, y_train, depth=20)
print(f"deep tree      train={accuracy(lambda x: predict(deep, x), X_train, y_train):.2f} "
      f"test={accuracy(lambda x: predict(deep, x), X_test, y_test):.2f}")
```

The deep tree scores 100% on the training set, because it keeps splitting until every leaf is pure, flipped labels included. On new data it does worse than its training score suggests. That gap is overfitting made visible.

## Build 7: A forest

```python
forest = []
for _ in range(50):
    rows = rng.integers(0, len(y_train), len(y_train))   # bootstrap: sample with replacement
    forest.append(grow(X_train[rows], y_train[rows], depth=20, rng=rng))

def vote(x: np.ndarray) -> int:
    return int(np.mean([predict(t, x) for t in forest]) > 0.5)

print(f"forest of 50   train={accuracy(vote, X_train, y_train):.2f} test={accuracy(vote, X_test, y_test):.2f}")
```

Two sources of randomness make the trees differ. Each is trained on a **bootstrap sample**: rows drawn with replacement, so some repeat and some are left out. And each split sees only some features. Every tree still overfits, but to different noise, and a majority vote cancels much of it. Training many models on resampled data and averaging them is called **bagging**.

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
depth-2 tree   train=0.67 test=0.66
deep tree      train=1.00 test=0.71
forest of 50   train=1.00 test=0.83
```

The forest's test accuracy should clearly beat the single deep tree's.

**Break it on purpose.** Change `rows = rng.integers(0, len(y_train), len(y_train))` to `rows = np.arange(len(y_train))` and run it again. These lines change:

```text
forest of 50   train=1.00 test=0.79
```

Every tree now sees the same rows. The only variety left comes from the random feature subsets, so the trees are more alike and their votes cancel less noise. Averaging helps only to the extent that the models disagree.

## Take it further

- Count how often each feature is used across the forest's splits. The two real features should dominate. This is a simple **feature importance**.
- Each tree never saw about a third of the rows. Use those **out-of-bag** rows to estimate test accuracy without a test set.
- Change the leaf to return the share of class 1 instead of the majority, so the forest outputs a probability.
- **Gradient boosting** builds trees one after another, each correcting the errors of the ones before. Try it: fit a depth-2 tree to the current errors, add a fraction of it, repeat.
