# Build it by hand: L6. Clustering and PCA

Program: `code/l6_kmeans_pca.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** Two tools that find structure when there are no labels: one that groups points, one that finds the few directions that matter.

**Before you start.** [NumPy for this track](m0-numpy.md), builds 4 and 6.

## Build 1: k-means: group points round centres

With no labels there is nothing to predict. The question becomes "what groups are in here?", which is **unsupervised learning**. k-means answers by repeating two steps.

```python
def kmeans(X: np.ndarray, k: int, rng: np.random.Generator, rounds: int = 20) -> tuple[np.ndarray, np.ndarray]:
    centres = X[rng.choice(len(X), k, replace=False)]        # start from k random points
    for _ in range(rounds):
        dist = np.linalg.norm(X[:, None] - centres[None], axis=2)
        label = dist.argmin(axis=1)                          # 1. each point joins its nearest centre
        centres = np.array([X[label == j].mean(axis=0) for j in range(k)])  # 2. centres move to the middle
    return centres, label
```

`X[:, None] - centres[None]` is the broadcasting move from the NumPy primer: `(points, 1, 2) - (1, k, 2)` gives every point's offset from every centre, and the norm over the last axis turns that into a `(points, k)` table of distances. Step 1: each point joins its nearest centre. Step 2: each centre moves to the average of its points. Repeat until nothing changes.

## Build 2: Run it on three blobs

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

## Build 3: PCA: find the directions that carry the spread

Data with many columns often varies in only a few independent ways. **Principal component analysis** (PCA) finds those directions, strongest first.

```python
def pca(X: np.ndarray, keep: int) -> tuple[np.ndarray, np.ndarray]:
    centred = X - X.mean(axis=0)
    _, s, vt = np.linalg.svd(centred, full_matrices=False)   # directions of most spread, in order
    explained = s ** 2 / np.sum(s ** 2)
    return centred @ vt[:keep].T, explained
```

Subtract each column's mean so the data is centred, then take the singular value decomposition. The rows of `vt` are directions in feature space, ordered by how much of the data's spread lies along them. `s ** 2`, as a share of its total, is the **explained variance**: the fraction of all variation that each direction accounts for. Projecting onto the first `keep` directions compresses the data.

## Build 4: Ten columns hiding two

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

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
centres found: [[0.0, -0.1], [2.0, 3.0], [4.0, 0.1]]
cluster sizes: [50, 50, 50]
variance explained by each direction: [0.682, 0.318, 0.0, 0.0]
first two directions keep 99.9% of the spread
```

Centres near the three true ones; the first two variance shares adding up to more than 99%.

**Break it on purpose.** Change `centred = X - X.mean(axis=0)` to `centred = X + 5.0` and run it again. These lines change:

```text
variance explained by each direction: [0.892, 0.074, 0.033, 0.0]
first two directions keep 96.7% of the spread
```

Without centring, the first direction mostly points from the origin to the middle of the data cloud, which tells you where the data is and not how it varies. The variance shares change and no longer describe the structure.

## Take it further

- Run k-means with `k=2` and `k=5` on the same blobs. It always returns exactly `k` clusters whether or not they exist. Plot the total within-cluster distance against `k` and look for the bend.
- Start k-means from several random seeds and keep the best result. A bad start can leave two centres sharing one blob.
- Rebuild the ten-column data from its two-number compression (`projected @ vt[:2] + mean`) and measure the error.
- Scale one column by 100 and watch both methods fixate on it. Standardise first (D1).
