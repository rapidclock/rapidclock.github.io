---
title: "Clustering and PCA"
description: "Two tools for data with no labels: k-means groups similar points, and PCA finds the few directions along which the data actually varies."
level: Intermediate
time: 25 min
prereqs:
  - /ai/ml/learning-from-data/
  - /ai/math/rank-and-svd/
next:
  - /ai/neural-networks/embeddings/
papers:
  - arthur-2007
---

## The problem

You have a million customers, each described by fifty numbers: age, visits per month, average basket, and so on. Nobody has labelled anything. There is no "right answer" column to predict.

Two questions come up immediately, and neither is a prediction.

**Are there natural groups?** Perhaps the customers fall into a handful of types, and each type should be treated differently. Nobody knows the types in advance. That is the point.

**Can I look at it?** Fifty numbers per customer cannot be plotted. But perhaps most of the fifty move together, and two or three combined numbers would capture nearly everything, enough for a picture.

Learning from data without labels is called unsupervised learning. This page builds the classic tool for each question. Both are a few lines of NumPy, and both ideas return throughout the track.

## Building the idea

### Step 1: K-means, the loop

To group points you would like each group to have a centre, with every point belonging to its nearest centre. But that is circular. You cannot find the centres without knowing the groups, or the groups without the centres.

**K-means** breaks the circle by guessing and then improving. Decide on a number of groups, `k`. Put `k` centres anywhere. Then repeat two steps:

1. **Assign.** Give every point to its nearest centre.
2. **Move.** Move each centre to the average of the points it was given.

Watch it on six points on a line, 1, 2, 3, 10, 11, 12, with two centres badly placed at 1 and 2:

| Round | Centres | Points nearest the first | Points nearest the second |
| --- | --- | --- | --- |
| 1 | 1 and 2 | 1 | 2, 3, 10, 11, 12 |
| 2 | 1 and 7.6 | 1, 2, 3 | 10, 11, 12 |
| 3 | 2 and 11 | 1, 2, 3 | 10, 11, 12 |

After round 1 the second centre is dragged to 7.6, the average of its five points. That frees 2 and 3 to switch sides. One more move and nothing changes: the centres sit at 2 and 11, in the middle of the two obvious groups.

Each of the two steps can only reduce the sum of the **squared** distances from the points to their centres, or leave it unchanged. (That sum is what this page calls the total distance. The plain distances can add up to more after a move.) Every round that changes the groups makes the total smaller, so no way of grouping the points ever comes back, and there are only so many ways. So the loop always ends.

### Step 2: What it finds, and what it assumes

K-means always returns `k` groups. Whether they mean anything is another matter, and three assumptions are built in.

**It finds round blobs of similar size.** "Nearest centre" draws straight borders halfway between centres. Two interlocking crescents, or one tight group beside one sprawling group, will be cut in the wrong places.

**The start matters.** The loop stops at *a* stable arrangement, not necessarily the best. Two centres that start in the same blob may stay there and split it between them. So run it several times from different starts and keep the best result, or spread the starting centres out (a rule called k-means++).

**You must choose `k`.** The algorithm will give you seven groups as readily as three. A common guide: run it for several values of `k`, plot the total distance against `k`, and look for the bend where adding groups stops helping much.

### Step 3: PCA, the picture

Now the second question. Suppose a table has two columns: height in centimetres and height in inches. Two numbers per person, and plainly only one piece of information. Plotted, the points lie exactly on a line, and each person's position along that line says everything.

Real data is a blurred version of that. Take height and weight. They rise together, so the cloud of points is a stretched ellipse. Its long axis is something like "overall size". Most of the variation between people is along it. The short axis, at right angles, is "heavy or light for their height", and much less happens there.

**Principal component analysis**, PCA, finds those axes. The **first principal component** is the direction along which the data is most spread out. The second is the most spread-out direction at right angles to the first, and so on. Describe each point by its position along the first few and you keep most of what distinguishes one point from another, with far fewer numbers.

### Step 4: PCA, the method

Two steps. First **centre** the data: subtract each column's average, so the cloud sits around zero. Then ask linear algebra for the directions of greatest spread. One function call, the singular value decomposition ([Rank and the SVD](/ai/math/rank-and-svd/)), returns them all, in order, with a measure of how much of the total spread, the **variance**, each one carries.

The program builds data with ten columns that were secretly generated from only two hidden factors. PCA is told nothing about that:

```text
first two directions keep 99.9% of the spread
```

Ten columns, two real dimensions. PCA has found that the data lies on a flat two-dimensional sheet inside the ten-dimensional space, and you can now plot it, or hand the two numbers to another model, having lost almost nothing.

Centring is not optional. Skip it when the cloud lies far from zero, and the first direction simply points from zero towards the middle of the cloud. It tells you where the data *is*, not how it *varies*.

### Step 5: Why this matters later

Both tools rest on one observation: data with many columns usually has much less going on than the column count suggests. Points gather in groups, and they spread along a few directions.

That idea carries a long way. Embeddings put 50,000 words into a few hundred dimensions ([Embeddings](/ai/neural-networks/embeddings/)). LoRA fine-tunes a model by changing it along only a few directions ([Fine-tuning and LoRA](/ai/llms/fine-tuning-and-lora/)). And researchers who want to see what a network is doing inside look for directions in its numbers, one for each concept ([Interpretability and Safety](/ai/frontier/interpretability-and-safety/)).

## What people get wrong

- **"K-means discovers how many groups there are."** You tell it. It will return exactly `k` groups from data that has none.
- **"The clusters it finds are the real structure."** They are a stable split into `k` round blobs, and not always the best one. Whether that matches anything real is for you to check.
- **"K-means gives the same answer every time."** It depends on the starting centres. Run it more than once.
- **"The first principal component is the most important feature."** It is a *direction*, usually a blend of many features, and it is the one with the most spread. Most spread is not the same as most useful for your task.
- **"PCA with 99% of the variance loses nothing that matters."** It loses 1% of the spread. If the thing you care about is rare and small, such as fraud, it may live in exactly that 1%.
- **"Units do not matter."** Both methods work on distances. A column in grams will swamp a column in kilometres. Standardise first ([Preparing Data](/ai/ml/preparing-data/)).

## Try it yourself

{% include viz.html type="kmeans-pca" %}

In k-means mode, crosses are the centres and each point takes the colour of the centre it belongs to; press Play to watch the assign and move steps alternate. In PCA mode, a line turns through the middle of the cloud while the plot on the right tracks how spread out the points are along it.

1. On Three blobs, press Re-seed centres and go to the last step, until k-means settles on a poor answer, with two centres sharing one blob. (The third press gives one. About one start in ten does.) Then set `k` to 2 and see which blobs get merged. (From this start the top and the right one, which lie nearest each other. Other starts can merge another pair.)
2. Try Two moons, with `k` at 2. Every run cuts across both moons, and about 12 of the 40 points of each end up with the other one: k-means can only draw straight borders between round clusters.
3. In PCA mode, slide "how elongated" down to 1. With a round cloud the variance curve goes flat: no direction is special and PCA has nothing to find.

## Getting the data ready

- **Scale first.** Both methods work on distances and spread. Unscaled, k-means clusters by whichever column has the largest spread, and PCA reports that column as the main direction.
- **Centre the data for PCA**: subtract each column's mean. The program does this before the SVD.
- **Outliers distort both.** One far-away point can claim a cluster of its own or tilt the first principal direction. Look at the data before choosing k.
- **There are no labels to check against**, so preparation mistakes are silent. Inspect a few members of every cluster by eye.

## Build it by hand

**What you will have at the end.** Two tools that find structure when there are no labels: one that groups points, one that finds the few directions that matter.

**Before you start.** [NumPy for this track](/ai/math/numpy/), builds 4, 6, 7 and 8.

### Build 1: k-means: group points round centres

With no labels there is nothing to predict. The question becomes "what groups are in here?", which is **unsupervised learning**. k-means answers by repeating two steps.

```python
def kmeans(X: np.ndarray, k: int, rng: np.random.Generator, rounds: int = 20) -> tuple[np.ndarray, np.ndarray]:
    centres = X[rng.choice(len(X), k, replace=False)]        # start from k random points
    for _ in range(rounds):
        dist = np.linalg.norm(X[:, None] - centres[None], axis=2)
        label = dist.argmin(axis=1)                          # 1. each point joins its nearest centre
        centres = np.array([X[label == j].mean(axis=0) if (label == j).any() else centres[j]
                            for j in range(k)])              # 2. centres move to the middle
    return centres, label
```

`X[:, None] - centres[None]` is the broadcasting move from the NumPy primer: `(points, 1, 2) - (1, k, 2)` gives every point's offset from every centre, and the norm over the last axis turns that into a `(points, k)` table of distances. Step 1: each point joins its nearest centre. Step 2: each centre moves to the average of its points. A centre that got no points stays where it is: the average of nothing is `nan`, and in the next round `argmin` would hand every point to that `nan`. Repeat until nothing changes. Here 20 rounds are plenty. With thousands of points, go on until `label` stays the same.

### Build 2: Run it on three blobs

```python
rng = np.random.default_rng(3)
blobs = [rng.normal(c, 0.4, (50, 2)) for c in ([0, 0], [4, 0], [2, 3])]
X = np.vstack(blobs)
centres, label = kmeans(X, 3, rng)
order = np.argsort(centres[:, 0])
print("centres found:", np.round(centres[order], 1).tolist())
print("cluster sizes:", np.bincount(label)[order].tolist())
```

The blobs were made round (0, 0), (4, 0) and (2, 3). The centres found should be close to those, with about 50 points each.

### Build 3: PCA: find the directions that carry the spread

Data with many columns often varies in only a few independent ways. **Principal component analysis** (PCA) finds those directions, strongest first.

```python
def pca(X: np.ndarray, keep: int) -> tuple[np.ndarray, np.ndarray]:
    centred = X - X.mean(axis=0)
    _, s, vt = np.linalg.svd(centred, full_matrices=False)   # directions of most spread, in order
    explained = s ** 2 / np.sum(s ** 2)
    return centred @ vt[:keep].T, explained
```

Subtract each column's mean so the data is centred, then take the singular value decomposition. The rows of `vt` are directions in feature space, ordered by how much of the data's spread lies along them. `s ** 2`, as a share of its total, is the **explained variance**: the fraction of all variation that each direction accounts for. Projecting onto the first `keep` directions compresses the data. If these numbers feed another model, keep the column means and `vt[:keep]` from the training rows, and use the same ones for every new row: `(new - mean) @ vt[:keep].T`. Do not call `pca` on the new rows. It would find their own directions, and even the same direction can come back pointing the other way.

### Build 4: Ten columns hiding two

```python
# 10-dimensional data that secretly lives on a 2-D sheet, plus a little noise.
hidden = rng.normal(0, 1, (200, 2))
mixing = rng.normal(0, 1, (2, 10))
wide = hidden @ mixing + rng.normal(0, 0.05, (200, 10))
_, explained = pca(wide, 2)
print("variance explained by each direction:", np.round(explained[:4], 3).tolist())
print(f"first two directions keep {explained[:2].sum():.1%} of the spread")
```

The data is built from two hidden numbers per row, mixed into ten columns, plus a little noise. PCA reports that two directions carry nearly all of the spread and the rest carry almost none.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
centres found: [[0.0, -0.1], [2.0, 3.0], [4.0, 0.1]]
cluster sizes: [50, 50, 50]
variance explained by each direction: [0.682, 0.318, 0.0, 0.0]
first two directions keep 99.9% of the spread
```

Centres near the three true ones; the first two variance shares adding up to more than 99%.

**Break it on purpose.** Change `centred = X - X.mean(axis=0)` to `centred = X + 5.0` and run it again. (The columns of this data happen to average close to zero, so without centring hardly anything would change. Real columns, such as age or income, lie far from zero, and the `+ 5.0` imitates that.) These lines change:

```text
variance explained by each direction: [0.892, 0.074, 0.033, 0.0]
first two directions keep 96.7% of the spread
```

Without centring, the first direction mostly points from the origin to the middle of the data cloud, which tells you where the data is and not how it varies. The variance shares change and no longer describe the structure.

### Take it further

- Run k-means with `k=2` and `k=5` on the same blobs. It always returns exactly `k` clusters whether or not they exist. Plot the total distance against `k` and look for the bend. (The total is `((X - centres[label]) ** 2).sum()`. With the best of ten starts for each `k` from 1 to 5 it is 748, 357, 49, 42 and 36. The bend is at 3.)
- Start k-means from several random seeds and keep the best result. A bad start can leave two centres sharing one blob. (With `k=3` and the seeds 0 to 9, three runs end at a total of 350 or 381 instead of 49.)
- Rebuild the ten-column data from its two-number compression (`projected @ vt[:2] + mean`) and measure the error. Let `pca` return `vt` and the column means as well. (The root of the mean squared error is 0.045, close to the noise of 0.05 that was added. From one number per row it is 0.98.)
- Scale one column by 100 and watch both methods fixate on it. (For k-means take the second column of the blobs: all three centres end between 1.5 and 2.5 in the first column, so the blobs at (0, 0) and (4, 0) are mixed. The first column would do no harm, because it alone tells the three blobs apart. For PCA take any column of `wide`: the first direction then keeps more than 99%, and it is that column.) Standardise first ([Preparing Data](/ai/ml/preparing-data/)).

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
k_means(points, k):
    centres = k points chosen at random
    repeat until assignments stop changing:
        assign each point to its nearest centre
        move each centre to the mean of its points

pca(points, keep):
    centred = points - mean(points)
    directions = the directions of greatest variance of centred, in order
    return centred projected onto the first `keep` directions
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Finding structure without labels: k-means clustering and PCA."""
import numpy as np

def kmeans(X: np.ndarray, k: int, rng: np.random.Generator, rounds: int = 20) -> tuple[np.ndarray, np.ndarray]:
    centres = X[rng.choice(len(X), k, replace=False)]        # start from k random points
    for _ in range(rounds):
        dist = np.linalg.norm(X[:, None] - centres[None], axis=2)
        label = dist.argmin(axis=1)                          # 1. each point joins its nearest centre
        centres = np.array([X[label == j].mean(axis=0) if (label == j).any() else centres[j]
                            for j in range(k)])              # 2. centres move to the middle
    return centres, label

def pca(X: np.ndarray, keep: int) -> tuple[np.ndarray, np.ndarray]:
    centred = X - X.mean(axis=0)
    _, s, vt = np.linalg.svd(centred, full_matrices=False)   # directions of most spread, in order
    explained = s ** 2 / np.sum(s ** 2)
    return centred @ vt[:keep].T, explained

def main() -> None:
    rng = np.random.default_rng(3)
    blobs = [rng.normal(c, 0.4, (50, 2)) for c in ([0, 0], [4, 0], [2, 3])]
    X = np.vstack(blobs)
    centres, label = kmeans(X, 3, rng)
    order = np.argsort(centres[:, 0])
    print("centres found:", np.round(centres[order], 1).tolist())
    print("cluster sizes:", np.bincount(label)[order].tolist())

    # 10-dimensional data that secretly lives on a 2-D sheet, plus a little noise.
    hidden = rng.normal(0, 1, (200, 2))
    mixing = rng.normal(0, 1, (2, 10))
    wide = hidden @ mixing + rng.normal(0, 0.05, (200, 10))
    _, explained = pca(wide, 2)
    print("variance explained by each direction:", np.round(explained[:4], 3).tolist())
    print(f"first two directions keep {explained[:2].sum():.1%} of the spread")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
centres found: [[0.0, -0.1], [2.0, 3.0], [4.0, 0.1]]
cluster sizes: [50, 50, 50]
variance explained by each direction: [0.682, 0.318, 0.0, 0.0]
first two directions keep 99.9% of the spread
```

k-means recovers the three centres the data was generated around, about (0, 0), (2, 3) and (4, 0), with exactly 50 points in each cluster. The PCA lines say that the ten-column data really has two dimensions: the first direction carries 68.2% of the spread, the second 31.8%, and the other eight next to nothing (the program prints the first four shares). Together the first two keep 99.9%, so you could store two numbers per row instead of ten and lose almost nothing.

## Training it in practice

There are no labels, so nothing tells you that a run went wrong. You have to build that check yourself.

### Two runs give different clusters

K-means settles in the nearest valley from wherever it starts. Put two starting centres in one group and they may share it for ever, while another centre covers two groups. On six groups that anyone could circle by eye:

```text
1. 200 runs on six clear groups
   random start: right 59% of the time, worst total 2.7 times the best
   k-means++   : right 82% of the time, worst total 2.7 times the best
```

A single random start fails four times in ten, and it never tells you. The repair has two parts. **k-means++** picks starting centres one at a time, favouring points far from those already chosen, which spreads them out. The idea is from {% include paper.html id="arthur-2007" compact=true %}, and it is the default in scikit-learn. It still fails sometimes, so also run it ten times and keep the run with the smallest total distance. In scikit-learn you have to ask for that, with `KMeans(k, n_init=10)`: since version 1.4 it runs only once by default.

### How many clusters?

The smallest total distance cannot tell you, because it always falls as `k` grows. The bend can, and here it is plain: after 6 the total hardly falls any more. But points spread evenly, without any groups, show a bend too. So also ask whether the clusters are *real*: would different data have given the same ones? Split the data in half, cluster each half, and check how often the two answers agree on which points belong together:

```text
2. How many groups?
   k=2: total distance   4780, two halves agree 0.67
   k=3: total distance   3068, two halves agree 0.61
   k=4: total distance   2146, two halves agree 0.51
   k=5: total distance   1314, two halves agree 0.56
   k=6: total distance    564, two halves agree 0.97
   k=7: total distance    515, two halves agree 0.84
   k=8: total distance    480, two halves agree 0.75
   k=9: total distance    445, two halves agree 0.67
```

The total keeps falling after 6, but the halves stop agreeing. With 7 centres, some group must be cut in two, and each half of the data cuts a different one.

Real data is rarely this clean. If no `k` stands out, that is a finding: the data may be a continuous cloud with no groups in it. Then choose `k` for the use, such as "we can write five email campaigns", and do not claim that you discovered five kinds of customer.

### One cluster takes nearly everything

Check the scaling first: one column with a far larger spread than the others decides everything. Next look for a few extreme points holding centres of their own, and set them aside. If groups differ greatly in size or are long and thin, k-means is the wrong tool, because it assumes round groups of similar spread.

### PCA's first direction is boring

If the first direction is simply "the column with the biggest spread", you forgot to standardise. If it is "everything is larger", as in overall brightness of a photo, that is real but uninformative: look at the directions after it. To decide how many to keep when PCA feeds another model, treat the number as a setting and use the validation score.

<details class="check" markdown="1">
<summary>The program behind these numbers</summary>

```python
"""k-means is only as good as its starting centres. Measure how often it fails, and fix it."""
import numpy as np

def nearest(X: np.ndarray, centres: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    d = ((X[:, None] - centres[None]) ** 2).sum(axis=2)
    return d.argmin(axis=1), d.min(axis=1)

def random_start(X: np.ndarray, k: int, rng: np.random.Generator) -> np.ndarray:
    return X[rng.choice(len(X), k, replace=False)]

def plus_plus(X: np.ndarray, k: int, rng: np.random.Generator) -> np.ndarray:
    """k-means++: pick each new centre with a chance proportional to its squared distance from those chosen."""
    centres = [X[rng.integers(len(X))]]
    while len(centres) < k:
        _, d = nearest(X, np.array(centres))
        centres.append(X[rng.choice(len(X), p=d / d.sum())])
    return np.array(centres)

def kmeans(X: np.ndarray, k: int, start, rng: np.random.Generator) -> tuple[np.ndarray, float]:
    centres = start(X, k, rng)
    for _ in range(50):
        label, _ = nearest(X, centres)
        centres = np.array([X[label == c].mean(axis=0) if (label == c).any() else centres[c] for c in range(k)])
    label, d = nearest(X, centres)
    return label, d.sum()

def agreement(X: np.ndarray, k: int, rng: np.random.Generator) -> float:
    """Cluster two random halves; how often do they agree on which points belong together?"""
    scores = []
    for _ in range(10):
        halves, answers = np.array_split(rng.permutation(len(X)), 2), []
        for half in halves:
            label, _ = min((kmeans(X[half], k, plus_plus, rng) for _ in range(5)), key=lambda r: r[1])
            centres = np.array([X[half][label == c].mean(axis=0) for c in range(k)])
            who, _ = nearest(X, centres)
            answers.append(who[:, None] == who[None])
        both, either = (answers[0] & answers[1]).sum(), (answers[0] | answers[1]).sum()
        scores.append(both / either)
    return float(np.mean(scores))

def main() -> None:
    rng = np.random.default_rng(0)
    corners = np.array([[x, y] for x in (0, 6, 12) for y in (0, 6)])
    X = np.concatenate([c + rng.normal(0, 1, (50, 2)) for c in corners])

    print("1. 200 runs on six clear groups")
    for name, start in (("random start", random_start), ("k-means++", plus_plus)):
        totals = np.array([kmeans(X, 6, start, rng)[1] for _ in range(200)])
        good = np.mean(totals < 1.05 * totals.min())
        print(f"   {name:12s}: right {good:3.0%} of the time, worst total {totals.max() / totals.min():.1f} times the best")

    print("2. How many groups?")
    for k in (2, 3, 4, 5, 6, 7, 8, 9):
        total = min(kmeans(X, k, plus_plus, rng)[1] for _ in range(10))
        print(f"   k={k}: total distance {total:6.0f}, two halves agree {agreement(X, k, rng):.2f}")

if __name__ == "__main__":
    main()
```

</details>

## Where it shows up

- **Customer segmentation, image colour quantisation, anomaly detection.**
- **Vector databases** use k-means to build their indexes (IVF, see [Retrieval-augmented Generation](/ai/llms/retrieval-augmented-generation/)) and to compress vectors (product quantisation).
- **Visualising embeddings and activations** (PCA, and its non-linear relatives t-SNE and UMAP).
- **Data preprocessing:** removing redundant features and noise.

## Limits

- k-means needs `k`, assumes round clusters, and uses plain distance, which becomes less meaningful in very high dimensions.
- PCA sees only straight-line structure. Data on a curved surface needs non-linear methods, or an autoencoder.
- Neither comes with a right answer to check against. Judging the result is a human task.

## Check yourself

<details class="check">
<summary>Why does k-means always stop?</summary>
<p>Both steps can only lower the sum of the squared distances from the points to their centres, or leave it the same. Every round that changes the groups lowers it, so no grouping ever comes back, and there are only finitely many. So the loop reaches an arrangement where nothing changes.</p>
</details>

<details class="check">
<summary>Points at 0, 1, 9 and 10, with centres starting at 0 and 1. Where do the centres end up?</summary>
<p>First assignment: {0} and {1, 9, 10}. The second centre moves to 6.7. Now 1 is nearer the first centre, so the groups become {0, 1} and {9, 10}, and the centres settle at 0.5 and 9.5.</p>
</details>

<details class="check">
<summary>PCA says the first two components hold 99.9% of the variance of ten-dimensional data. What does that tell you?</summary>
<p>The data lies almost exactly on a flat two-dimensional surface inside the ten-dimensional space. Ten columns are carrying two numbers' worth of variation.</p>
</details>

<details class="check">
<summary>Give a dataset shape where k-means fails.</summary>
<p>Two interlocking crescents, a ring around a blob, or one small tight group next to a large loose one. K-means draws straight borders between round groups of similar size.</p>
</details>

<details class="check">
<summary>You run PCA without subtracting the column averages. What does the first direction show?</summary>
<p>If the cloud lies far from the origin, roughly the direction from the origin to its centre: where the cloud is, not how it varies.</p>
</details>
