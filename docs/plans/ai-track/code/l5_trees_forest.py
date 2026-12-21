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
