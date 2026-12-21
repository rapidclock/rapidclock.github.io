---
title: "Decision Trees and Random Forests"
description: "A decision tree learns a flowchart of yes-or-no questions. One tree overfits; a few hundred trees, each trained a little differently and asked to vote, make one of the most reliable models there is."
level: Intermediate
time: 20 min
prereqs:
  - /ai/ml/learning-from-data/
papers:
  - breiman-2001
---

## The problem

A bank wants a rule for approving loans that a human can read: "income over 40k? then: existing debt under 10k? then approve". Writing that flowchart by hand is guesswork. Can the data write it?

## Building the idea

### Step 1: A tree is nested if-statements

Each internal node asks one question about one feature ("income ≤ 40,000?"). Each leaf gives a prediction. To classify, start at the root and follow the answers down.

### Step 2: Choose the question that best sorts the labels

Try every feature and every threshold. A good split sends mostly one class left and mostly the other right. Measure the mix in a group with **Gini impurity**: the chance that two examples drawn from the group have different labels. A pure group scores 0; a 50/50 group scores 0.5. Pick the split with the lowest weighted impurity of its two sides. (Entropy from [Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/) works equally well.)

### Step 3: Recurse

Apply the same procedure to each side, and again, until the groups are pure or a depth limit is reached. The algorithm is greedy: it takes the best question now and never revisits it.

### Step 4: Deep trees memorise

With no depth limit, the tree keeps splitting until every training example has its own leaf: 100% on training, 71% on test in the program. Trees are also unstable: change a few training rows and the top split, and so the whole tree, can change.

### Step 5: Turn instability into strength

Train many deep trees, each on a **bootstrap sample** (draw as many rows as you have, with replacement, so each tree sees a slightly different dataset). Each overfits in its own way. Average their votes and the individual errors, which point in different directions, cancel. This is **bagging**.

### Step 6: Decorrelate the trees

If one feature is very strong, every tree splits on it first and they all make the same mistakes. So at each split, let the tree consider only a random subset of features. The trees become more different, and the average improves. Bagging plus random feature subsets is a **random forest**: 83% on the same test set where one deep tree scored 71%.

### Step 7: The other way to combine trees: boosting

Instead of independent trees, build them in sequence, each small tree trained to fix the errors of the ensemble so far. **Gradient boosting** (XGBoost, LightGBM, CatBoost) is usually a little more accurate than a forest and needs more tuning. On tables of business data it remains, in 2026, the method to beat.

## The paper

{% include paper.html id="breiman-2001" %}

**The problem he had.** Single trees are interpretable but inaccurate and unstable; bagging helped but the trees were too alike.

**The idea.** Inject randomness twice, in the rows and in the features, and average. Accuracy rises as trees become individually strong and mutually uncorrelated.

**What to read.** Sections 1 to 4; section 10 on measuring feature importance is the part practitioners use daily.

**What it changed.** A method that works well with default settings, needs no feature scaling, and reports which features mattered. Still a first choice for tabular data.

## Try it yourself

TODO-TRY tree-forest

<!--SPEC
Stage 720×400. Left: 2D points in two classes. Right: the tree being grown.

- **Tree mode.** Frames: candidate thresholds sweep across a feature (a vertical or horizontal line moving, with the impurity of each side in a panel), the best is kept (drawn as a `path`, region shaded by majority class), and the corresponding node appears in the tree diagram. A depth slider (1 to 8) shows the boundary going from blocky to jagged.
- **Forest mode.** Five small thumbnails of individual trees' regions (each from a different bootstrap sample), then the main panel shows the averaged vote as a `cell` grid shaded by the fraction of trees voting for each class: smooth where trees agree, soft at the border.
- Fields: mode, depth, number of trees (1 to 50), label noise, "New sample".
- Panel: training accuracy, test accuracy.

Things to try: raise depth and watch test accuracy peak then fall; in forest mode go from 1 to 50 trees and watch the boundary settle; press "New sample" in tree mode (boundary jumps) and in forest mode (barely moves). SPEC-->

## Getting the data ready

- **No scaling needed.** A split asks "is this value above a threshold?", and the answer does not depend on units. This is one reason trees are the first thing to try on a messy table.
- **Categories can stay as integer codes.** A tree can isolate any code with two splits, so one-hot encoding is optional and often unhelpful when a column has many values.
- **Gaps.** Many tree libraries handle missing values themselves by learning which side of each split they go to. Otherwise fill and flag as in [Preparing Data](/ai/ml/preparing-data/).
- **Remove columns that give the answer away.** A row id, a timestamp or a field filled in after the outcome was known will be found and used. A forest that scores near 100% is usually reading such a column.
- **Each tree gets its own resampled rows** (the bootstrap on this page), so no manual resampling is needed.

## Build it by hand

**What you will have at the end.** A decision tree grown from scratch, shown overfitting, and a forest of fifty trees that fixes it by voting.

**Before you start.** [Learning from Data](/ai/ml/learning-from-data/). [NumPy for this track](/ai/math/numpy/), builds 2, 3 and 7.

### Build 1: Measure how mixed a group is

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

### Build 2: Find the best question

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

### Build 3: Grow the tree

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

### Build 4: Predict and score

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

### Build 5: Data where trees overfit

```python
def make_data(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    X = rng.uniform(-1, 1, (n, 6))                # 6 features, only the first 2 matter
    y = ((X[:, 0] ** 2 + X[:, 1] ** 2) < 0.5).astype(int)
    flip = rng.random(n) < 0.1                    # 10% of labels are noise
    return X, np.where(flip, 1 - y, y)
```

Six features, of which only two matter, and one label in ten flipped at random. A deep tree will try to explain the flipped labels with the four useless features.

### Build 6: One tree, shallow and deep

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

### Build 7: A forest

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

### Check it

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

### Take it further

- Count how often each feature is used across the forest's splits. The two real features should dominate. This is a simple **feature importance**.
- Each tree never saw about a third of the rows. Use those **out-of-bag** rows to estimate test accuracy without a test set.
- Change the leaf to return the share of class 1 instead of the majority, so the forest outputs a probability.
- **Gradient boosting** builds trees one after another, each correcting the errors of the ones before. Try it: fit a depth-2 tree to the current errors, add a fraction of it, repeat.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
grow(examples, depth):
    if examples are all one class, or depth is 0:
        return leaf(most common class)
    best = the (feature, threshold) whose split has the lowest impurity
    left, right = split examples by best
    return node(best, grow(left, depth - 1), grow(right, depth - 1))

forest(examples, n_trees):
    for each tree:
        sample = draw len(examples) rows with replacement
        tree = grow(sample), considering a random subset of features at each split
    predict by majority vote
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""A decision tree from scratch, then a random forest that votes over many trees."""
import numpy as np

def gini(y: np.ndarray) -> float:
    """Chance that two random picks from this group disagree. 0 = pure."""
    if len(y) == 0:
        return 0.0
    p = np.mean(y)
    return 2 * p * (1 - p)

def best_split(X: np.ndarray, y: np.ndarray, features: np.ndarray) -> tuple[int, float] | None:
    best, best_score = None, gini(y)
    for f in features:
        for threshold in np.unique(X[:, f])[:-1]:
            left = X[:, f] <= threshold
            score = (left.sum() * gini(y[left]) + (~left).sum() * gini(y[~left])) / len(y)
            if score < best_score - 1e-12:
                best, best_score = (int(f), float(threshold)), score
    return best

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

def predict(tree, x: np.ndarray) -> int:
    while not isinstance(tree, int):
        f, t, left, right = tree
        tree = left if x[f] <= t else right
    return tree

def accuracy(model, X: np.ndarray, y: np.ndarray) -> float:
    return float(np.mean([model(x) == label for x, label in zip(X, y)]))

def make_data(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    X = rng.uniform(-1, 1, (n, 6))                # 6 features, only the first 2 matter
    y = ((X[:, 0] ** 2 + X[:, 1] ** 2) < 0.5).astype(int)
    flip = rng.random(n) < 0.1                    # 10% of labels are noise
    return X, np.where(flip, 1 - y, y)

def main() -> None:
    rng = np.random.default_rng(0)
    X_train, y_train = make_data(300, rng)
    X_test, y_test = make_data(1000, rng)

    stump = grow(X_train, y_train, depth=2)
    print(f"depth-2 tree   train={accuracy(lambda x: predict(stump, x), X_train, y_train):.2f} "
          f"test={accuracy(lambda x: predict(stump, x), X_test, y_test):.2f}")

    deep = grow(X_train, y_train, depth=20)
    print(f"deep tree      train={accuracy(lambda x: predict(deep, x), X_train, y_train):.2f} "
          f"test={accuracy(lambda x: predict(deep, x), X_test, y_test):.2f}")

    forest = []
    for _ in range(50):
        rows = rng.integers(0, len(y_train), len(y_train))   # bootstrap: sample with replacement
        forest.append(grow(X_train[rows], y_train[rows], depth=20, rng=rng))

    def vote(x: np.ndarray) -> int:
        return int(np.mean([predict(t, x) for t in forest]) > 0.5)

    print(f"forest of 50   train={accuracy(vote, X_train, y_train):.2f} test={accuracy(vote, X_test, y_test):.2f}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
depth-2 tree   train=0.67 test=0.66
deep tree      train=1.00 test=0.71
forest of 50   train=1.00 test=0.83
```

TODO-INCODE

<!--INCODE
`l5_trees_forest.py` is a complete tree and forest in about 60 lines. Data:
six features of which two matter, 10% label noise. Depth-2 tree 0.66 test,
deep tree 0.71, forest of 50 trees 0.83.
INCODE-->

## Where it shows up

- **Tabular data everywhere:** fraud detection, credit risk, churn, pricing, search ranking (LambdaMART). Kaggle competitions on tables are won by boosted trees.
- **scikit-learn, XGBoost, LightGBM, CatBoost** are the standard libraries.
- **Feature importance and SHAP values** from trees are a main route to explaining models to regulators.
- **Microsoft Kinect's** body-part recognition used random forests.

## Limits

- Trees cannot extrapolate: outside the range of the training data they predict the nearest leaf's value.
- Axis-aligned splits approximate a diagonal boundary with a staircase.
- Poor at raw images, audio and text, where the useful features must be learned. That is where neural networks win.
- A forest of 500 trees is no longer something you can read.

## Check yourself

<details class="check">
<summary>Why does averaging many overfitted trees not give an overfitted model?</summary>
<p>Each tree's errors come from the quirks of its own sample, so they differ between trees and largely cancel in the vote; what the trees agree on is the real pattern.</p>
</details>

<details class="check">
<summary>What is the purpose of considering only some features at each split?</summary>
<p>To make the trees less alike, so their errors are less correlated and averaging helps more.</p>
</details>

<details class="check">
<summary>Bagging and boosting both build many trees. What is the difference?</summary>
<p>Bagging builds them independently and averages. Boosting builds them in sequence, each correcting the errors left by the previous ones.</p>
</details>
