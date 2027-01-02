---
title: "Decision Trees and Random Forests"
description: "A decision tree learns a flowchart of yes-or-no questions. One tree overfits; a few hundred trees, each trained a little differently and asked to vote, make one of the most reliable models there is."
level: Intermediate
time: 25 min
prereqs:
  - /ai/ml/learning-from-data/
papers:
  - breiman-2001
  - erickson-2025
  - grinsztajn-2022
---

## The problem

A bank wants a rule for approving loans that a loan officer can read and a regulator can question: "Income over 40,000? Then: existing debt under 10,000? Then approve."

That is a flowchart. Writing one by hand is guesswork: which question first, and where exactly should the cut-offs be? The bank has records of ten thousand past loans and how each turned out. Can the data write the flowchart?

It can, and the method is simple enough to do on paper. The flowchart it writes has a serious flaw. The fix for that flaw is one of the most useful ideas in machine learning: many flawed models, made to disagree, beat one careful one.

## Building the idea

### Step 1: A tree is nested if-statements

A **decision tree** is a flowchart of yes-or-no questions. Each internal node asks one question about one feature: "income ≤ 40,000?" Each end point, called a **leaf**, gives a prediction. To classify a new applicant, start at the top and follow the answers down.

There is no arithmetic on the features at all, only comparisons. That is why a tree does not care about units or scaling, and why anyone can read one.

### Step 2: Choose the question that best sorts the labels

Which question goes first? The one that separates the classes best. To say that precisely you need a measure of how *mixed* a group is.

**Gini impurity** is the chance that two examples drawn at random from a group have different labels (the first one goes back before the second draw). A group that is all one class scores 0. A 50/50 group scores 0.5, the worst possible for two classes.

Take ten past applicants: 6 repaid and 4 defaulted. Impurity: `1 − (0.6² + 0.4²) = 0.48`. Now compare two candidate questions.

| Question | Left group | Right group | Weighted impurity |
| --- | --- | --- | --- |
| Income ≤ 40,000? | 1 repaid, 3 defaulted (0.375) | 5 repaid, 1 defaulted (0.278) | 0.4 × 0.375 + 0.6 × 0.278 = **0.32** |
| Age ≤ 35? | 3 repaid, 2 defaulted (0.48) | 3 repaid, 2 defaulted (0.48) | **0.48** |

The income question leaves two groups that are each much purer than the original. The age question leaves two groups exactly as mixed as before: it told us nothing. Income wins.

The algorithm simply tries every feature and every possible threshold, and keeps the question with the lowest weighted impurity.

### Step 3: Recurse

Now do the same thing inside each of the two groups. Then inside each of *their* groups. Stop when a group is pure, or when a depth limit is reached.

The procedure is **greedy**: it takes the best question available now and never goes back to reconsider it. That makes it fast, and it means the tree is not guaranteed to be the best possible one.

### Step 4: Deep trees memorise

Let the tree grow without limit and it keeps asking questions until every training example sits in a leaf with only its own kind. That is a perfect score on the training data, by construction, including on every mislabelled or freakish example. (Only two identical rows with different labels can prevent it.) The program's data has such noise:

```text
depth-2 tree   train=0.67 test=0.66
deep tree      train=1.00 test=0.71
```

The shallow tree is too simple. The deep one is perfect in training and 71% on new data. It has drawn a little box around each odd point.

Trees have a second weakness: they are *unstable*. Change a handful of training rows and the first question may change, and with it everything below. Two trees grown on nearly the same data can look nothing alike.

### Step 5: Turn instability into strength

Here is the turn. If trees are unstable, then small changes to the data give you *different* trees, each wrong in its own way. And errors that differ can cancel.

Picture 51 people who are each right 70% of the time, voting. If their mistakes are independent, the majority is right 99.9% of the time. The crowd is far better than any member, as long as they do not all make the same mistake.

So grow many deep trees, each on a slightly different dataset. For each tree, draw as many rows as you have *with replacement*: some rows appear twice, some not at all. This is a **bootstrap sample**. Let the trees vote. The method is called **bagging**.

### Step 6: Decorrelate the trees

Bagging alone falls short of the picture above, because the trees are not independent. If one feature is very strong, every tree asks about it first, and they all go on to make similar mistakes. Fifty copies of the same opinion are worth one.

So force them apart. At each split, let the tree choose only among a small random subset of the features. Some trees will be denied the strong feature at the top and must find another way in. Each tree gets a little worse. The forest usually gets better, because its members now disagree in useful ways.

Bagging plus random feature subsets is a **random forest**:

```text
forest of 50   train=1.00 test=0.83
```

From 71% to 83% on the same test set. It is not the 99.9% of the idealised vote. The trees still share a good deal. And one test label in ten was flipped at random, so even the true rule gets only 90% on this test set.

### Step 7: The other way to combine trees: boosting

A forest's trees are grown independently and averaged. **Boosting** grows them one after another. Each new tree is small, and is trained specifically on what the trees so far still get wrong. The final prediction is the sum of all of them.

**Gradient boosting**, in libraries such as XGBoost, LightGBM and CatBoost, is usually a little more accurate than a forest and needs more careful tuning. On tables of business data, the rows-and-columns kind, it was the standard to beat for years. In 2026 pretrained table models passed it in the benchmarks. It is still the usual first choice, because it is free to use and needs no graphics card.

## What people get wrong

- **"A deeper tree is a better tree."** A deeper tree fits the training data better. Past a point it is fitting noise.
- **"A forest works because each tree is good."** It works because the trees are better than guessing *and different*. Give them all the same rows and accuracy falls, as the experiment below shows.
- **"More trees will overfit."** Adding trees to a forest only steadies the average. The individual trees overfit, and the vote washes it out. (Boosting is different: too many rounds there can overfit.)
- **"Restricting the features at each split throws information away."** Each tree loses a little. The forest gains more from their disagreement.
- **"A forest is interpretable, like a tree."** One tree can be read. Five hundred cannot. You get importance scores, not a flowchart.
- **"Neural networks have replaced this."** For images, audio and text, yes. For tables, pretrained models now lead the benchmarks, and boosted trees are still what most people start with.

## Try it yourself

{% include viz.html type="tree-forest" %}

Circles and crosses are the two classes; the true boundary is a gentle wave, and "label noise" flips a share of the labels at random. In One tree mode, press Play to watch the first split being searched (it tries all 89 cuts on each feature and shows every 14th) and the rest being added one at a time, with the tree itself drawn on the right. In Random forest mode, the right side shows five of the trees and the big plot is shaded by the vote of all of them.

1. In One tree mode, raise the max depth from 1 to 8 and watch the test accuracy rise, peak, then fall as the tree starts boxing in single mislabelled points.
2. Switch to Random forest and slide the number of trees from 1 to 50. The jagged edges of single trees average out into a smooth border.
3. Press New sample a few times in each mode. A deep single tree changes shape every time; the forest changes only about half as much.

## Getting the data ready

- **No scaling needed.** A split asks "is this value above a threshold?", and the answer does not depend on units. This is one reason trees are the first thing to try on a messy table.
- **Categories can stay as integer codes.** A tree can isolate any code with two splits, so one-hot encoding is optional and often unhelpful when a column has many values.
- **Gaps.** Many tree libraries handle missing values themselves by learning which side of each split they go to. Otherwise fill and flag as in [Preparing Data](/ai/ml/preparing-data/).
- **Remove columns that give the answer away.** A row id, a timestamp or a field filled in after the outcome was known will be found and used. A forest that scores near 100% is usually reading such a column.
- **Each tree gets its own resampled rows** (the bootstrap on this page), so no manual resampling is needed.

## Build it by hand

**What you will have at the end.** A decision tree grown from scratch, shown overfitting, and a forest of fifty trees that fixes it by voting.

**Before you start.** [Learning from Data](/ai/ml/learning-from-data/). [NumPy for this track](/ai/math/numpy/), builds 2, 3, 7 and 8.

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

**Gini impurity**: the chance that two items drawn at random from the group have different labels. It is 0 for a pure group and 0.5 for an even mix of two classes. This short form needs the labels 0 and 1, because `p` is the share of ones. With −1 and +1, or with three classes, it calls a mixed group pure and says nothing: turn −1 into 0 first, and for more classes use `1 − (sum of the squared shares)` from Step 2, and the most common class in the leaf.

### Build 2: Find the best question

```python
def best_split(X: np.ndarray, y: np.ndarray, features: np.ndarray) -> tuple[int, float] | None:
    best, best_score = None, np.inf
    for f in features:
        for threshold in np.unique(X[:, f])[:-1]:
            left = X[:, f] <= threshold
            score = (left.sum() * gini(y[left]) + (~left).sum() * gini(y[~left])) / len(y)
            if score < best_score - 1e-12:
                best, best_score = (int(f), float(threshold)), score
    return best
```

Try every feature and every threshold that occurs in the data, except the largest, which would leave the right side empty. For each, split the rows into `left` and `right` and compute the two groups' impurity, weighted by their sizes. Keep the split with the lowest. It counts even if it lowers nothing: with the corners of a square, opposite corners in one class, no first question helps, but the second one then separates the classes. This is brute force. scikit-learn's trees search the same way, with faster bookkeeping. The boosting libraries first round each column to about 255 values and try only those.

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

Split, then do the same again inside each half. The **recursion** (a function calling itself) stops when a group is pure, no split is possible, or the depth limit is reached; then the node becomes a **leaf** holding the majority class. A tree is stored as nested tuples. The `rng` argument is for forests: when given, each split may only consider a random subset of the features.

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

Every tree now sees the same rows. The only variety left comes from the random feature subsets, so the trees are more alike and their votes cancel less noise. Averaging helps only to the extent that the models disagree. Now put the bootstrap back and remove the other source, `rng=rng`: you get 0.84, no worse than before. Random subsets pay when one strong column sits beside many weaker ones. Here two columns are useful and four are noise, so the trees lose in quality what they gain in variety.

### Take it further

- Which features does the forest rely on? Count how often each one is used across its splits. Then shuffle one column of the test set at a time and see how far the accuracy falls. Both are called **feature importance**. (The count says little: 467 and 495 splits for the two real features, about 400 for each useless one, because deep trees spend most questions on noise. Shuffling is clear: the accuracy falls from 0.83 to about 0.64 for each real feature, and by less than 0.01 for the others.)
- Each tree never saw about a third of the rows. Use those **out-of-bag** rows to estimate test accuracy without a test set: let each row be judged only by the trees that never saw it. (0.73, against 0.83 on the test set. Over many samples the gap is 0.015 on average. This training set is unlucky, with 46 flipped labels where 30 are expected, and only about 18 of the 50 trees judge each row.)
- Change the leaf to return the share of class 1 instead of the majority, so the forest outputs a probability. (`predict` must then loop `while isinstance(tree, tuple)`. At depth 20 all leaves are pure, so the shares are 0 and 1 and the average is simply the share of votes. It is too timid: of the test rows with 0.6 to 0.8, 84% are class 1, and of those with 0.2 to 0.4, 13%.)
- **Gradient boosting** builds trees one after another, each correcting the errors of the ones before. Try it: start from the average label, fit a depth-2 tree to the current errors, add a fraction of it, repeat. (Errors are numbers, not classes, so take `grow` and `predict` from the program under "Training it in practice". With a tenth of each tree and a cut at 0.5, the test accuracy is 0.83 after 10 trees and 0.76 after 300, when the training accuracy has reached 0.98.)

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
    best, best_score = None, np.inf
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

The depth-2 tree is too coarse: two thirds right on both sets. The deep tree scores 100% on its training rows and 71% on new ones, because with 10% of labels flipped at random it has grown leaves around noise. The forest of 50 deep trees also scores 100% on training, yet 83% on the test rows. Each tree overfits in its own way, and the vote cancels most of it out. Change the 50 in `range(50)` to 1, 5, 20 and 200 and watch where the gain flattens. (0.65, 0.77, 0.82 and 0.83 on the test set.)

## Training it in practice

### A forest needs almost no tuning

Add trees until the validation score stops moving. More trees never overfit, they only cost time. If the forest does overfit, raise the smallest number of rows allowed in a leaf. The one other setting worth trying is how many columns each question may choose from: fewer makes the trees more different and each one worse. (scikit-learn takes the square root of the number of columns for classes, and all columns for numbers, which is plain bagging. Set `max_features` to change it.) A forest with defaults is a fine first model for that reason.

### Boosting does need tuning, and one setting matters most

Boosted trees *can* overfit, because every new tree chases what is left over, and in the end what is left over is noise. Two settings control it, and they have to be chosen together. The **boosting learning rate** scales down each new tree's contribution. The number of rounds says how many trees to add:

```text
error that no model can remove: 0.25
rate  1.0: best error 0.617 after   4 trees, 0.710 after 300
rate  0.3: best error 0.391 after  41 trees, 0.421 after 300
rate  0.1: best error 0.408 after 280 trees, 0.416 after 600
rate 0.03: best error 0.406 after 930 trees, 0.408 after 1000
```

At rate 1.0 each tree's correction is taken at full strength, and after four trees the model is already fitting noise. At 0.3 it takes 41 trees and the result is far better. Below that, nothing more is gained here and the bill grows. The number of trees that is right at one rate is wrong at every other.

So do not search over the number of trees. Fix the rate at 0.05 to 0.1, allow thousands of rounds, and use early stopping: quit when the validation error has not improved for 50. Then tune the size of each tree (depth 4 to 8), and the share of rows and columns each tree sees. Lower the rate at the very end if the last fraction of a per cent is worth the time.

### Trees or a neural network?

For years the honest answer for tables was trees. {% include paper.html id="grinsztajn-2022" compact=true %} looked into why, and found three habits of tables that suit them. Useless columns hurt networks much more than trees. The target often jumps, and networks prefer smooth curves. And each column means something by itself, which a tree respects because it splits one column at a time.

The gap has closed. {% include paper.html id="erickson-2025" compact=true %}, a benchmark that is kept up to date, found in 2025 that boosted trees were still strong, that neural networks were level with them once tuned and averaged, and that pretrained table models led on small datasets. In its ranking of December 2026 the pretrained models lead on the larger ones too, and the best boosted trees stand at place 42 of 108. But they run on graphics cards, and seven of the first ten may not be used commercially. Its most useful finding for you: whatever the model, averaging several beats tuning one. Start with boosted trees. If accuracy matters more than simplicity, try a pretrained table model, or average in a network.

### The score is too good

A tree finds a leak faster than any other model. Look at which features the model relies on. If one column does nearly all the work, ask whether you would really have it at prediction time.

<details class="check" markdown="1">
<summary>The program behind these numbers</summary>

```python
"""Boosting: the learning rate and the number of trees are one decision, not two."""
import numpy as np

def grow(X: np.ndarray, r: np.ndarray, depth: int) -> tuple | float:
    """A small regression tree: each split removes as much squared error as it can."""
    if depth == 0 or len(r) < 10:
        return r.mean()
    best = (0.0, 0, -np.inf)
    for j in range(X.shape[1]):
        order = np.argsort(X[:, j])
        left, n = np.cumsum(r[order])[4:-5], np.arange(5, len(r) - 4)
        gain = left ** 2 / n + (r.sum() - left) ** 2 / (len(r) - n)
        x = X[order, j]
        gain[x[4:-5] == x[5:-4]] = 0                                 # equal values cannot be parted
        k = np.argmax(gain)
        if gain[k] > best[0]:
            best = (gain[k], j, X[order[k + 4], j])
    _, j, cut = best
    side = X[:, j] <= cut
    if side.all() or not side.any():
        return r.mean()
    return j, cut, grow(X[side], r[side], depth - 1), grow(X[~side], r[~side], depth - 1)

def predict(tree: tuple | float, X: np.ndarray) -> np.ndarray:
    if not isinstance(tree, tuple):
        return np.full(len(X), tree)
    j, cut, low, high = tree
    return np.where(X[:, j] <= cut, predict(low, X), predict(high, X))

def table(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    X = rng.uniform(-1, 1, (n, 5))                                   # two of the five columns are noise
    return X, np.sin(4 * X[:, 0]) + 2 * X[:, 1] * X[:, 2] + rng.normal(0, 0.5, n)

def main() -> None:
    rng = np.random.default_rng(0)
    (X, y), (X_val, y_val) = table(500, rng), table(2000, rng)
    print("error that no model can remove: 0.25")
    for rate, rounds in ((1.0, 300), (0.3, 300), (0.1, 600), (0.03, 1000)):
        fitted, guess, errors = np.zeros(len(y)), np.zeros(len(y_val)), []
        for _ in range(rounds):
            tree = grow(X, y - fitted, depth=3)                      # fit what is still wrong
            fitted += rate * predict(tree, X)
            guess += rate * predict(tree, X_val)
            errors.append(np.mean((guess - y_val) ** 2))
        best = int(np.argmin(errors))
        print(f"rate {rate:4}: best error {errors[best]:.3f} after {best + 1:3d} trees, {errors[-1]:.3f} after {rounds}")

if __name__ == "__main__":
    main()
```

</details>

## Where it shows up

- **Tabular data everywhere:** fraud detection, credit risk, churn, pricing, search ranking (LambdaMART). Kaggle competitions on tables are won by boosted trees.
- **scikit-learn, XGBoost, LightGBM, CatBoost** are the standard libraries.
- **Feature importance and SHAP values** from trees are a main route to explaining models to regulators.
- **Microsoft Kinect's** body-part recognition used random forests.

## The paper

{% include paper.html id="breiman-2001" %}

## Limits

- Trees cannot extrapolate: outside the range of the training data they predict the nearest leaf's value.
- Axis-aligned splits approximate a diagonal boundary with a staircase.
- Poor at raw images, audio and text, where the useful features must be learned. That is where neural networks win.
- A forest of 500 trees is no longer something you can read.

## Check yourself

<details class="check">
<summary>A group has 8 examples of one class and 2 of the other. What is its Gini impurity?</summary>
<p><code>1 − (0.8² + 0.2²) = 0.32</code>. Purer than a 50/50 group at 0.5, not as pure as a single-class group at 0.</p>
</details>

<details class="check">
<summary>Why does a tree with no depth limit score 100% on its training data?</summary>
<p>It keeps splitting until every leaf holds one class, so every training example ends up in a leaf that agrees with it, mislabelled ones included. Only two identical rows with different labels cannot be told apart.</p>
</details>

<details class="check">
<summary>Why does averaging many overfitted trees not give an overfitted model?</summary>
<p>Each tree overfits to the quirks of its own sample, and those quirks differ from tree to tree. In the vote the idiosyncratic errors cancel and what the trees agree on, the real pattern, remains.</p>
</details>

<details class="check">
<summary>What is the purpose of considering only some features at each split?</summary>
<p>To make the trees different from one another. Otherwise a strong feature dominates every tree, they make the same mistakes, and averaging gains little.</p>
</details>

<details class="check">
<summary>Bagging and boosting both build many trees. What is the difference?</summary>
<p>Bagging grows deep trees independently on resampled data and averages them. Boosting grows small trees in sequence, each one correcting the errors left by those before it.</p>
</details>
