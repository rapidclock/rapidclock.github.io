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
