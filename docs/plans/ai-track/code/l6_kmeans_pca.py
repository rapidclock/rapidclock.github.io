"""Finding structure without labels: k-means clustering and PCA."""
import numpy as np


def kmeans(X: np.ndarray, k: int, rng: np.random.Generator, rounds: int = 20) -> tuple[np.ndarray, np.ndarray]:
    centres = X[rng.choice(len(X), k, replace=False)]        # start from k random points
    for _ in range(rounds):
        dist = np.linalg.norm(X[:, None] - centres[None], axis=2)
        label = dist.argmin(axis=1)                          # 1. each point joins its nearest centre
        centres = np.array([X[label == j].mean(axis=0) for j in range(k)])  # 2. centres move to the middle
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
