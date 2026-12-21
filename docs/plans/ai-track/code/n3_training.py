"""Training a small network with mini-batches, a validation set and early stopping."""
import numpy as np


def spirals(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Two interleaved spiral arms: no straight line separates them."""
    t = rng.uniform(0.5, 3.5, n)
    arm = rng.integers(0, 2, n)
    angle = t * 2.0 + arm * np.pi
    X = np.column_stack([t * np.cos(angle), t * np.sin(angle)]) / 3.5 + rng.normal(0, 0.06, (n, 2))
    return X, arm


class MLP:
    def __init__(self, sizes: list[int], rng: np.random.Generator) -> None:
        # He initialisation: scale by sqrt(2 / inputs) so signals neither die nor blow up.
        self.W = [rng.normal(0, np.sqrt(2 / a), (a, b)) for a, b in zip(sizes, sizes[1:])]
        self.b = [np.zeros(b) for b in sizes[1:]]

    def forward(self, X: np.ndarray) -> tuple[np.ndarray, list[np.ndarray]]:
        acts = [X]
        for W, b in zip(self.W[:-1], self.b[:-1]):
            acts.append(np.maximum(0, acts[-1] @ W + b))          # ReLU
        logits = acts[-1] @ self.W[-1] + self.b[-1]
        return 1 / (1 + np.exp(-logits[:, 0])), acts              # P(class 1)

    def step(self, X: np.ndarray, y: np.ndarray, lr: float) -> None:
        p, acts = self.forward(X)
        delta = ((p - y) / len(y))[:, None]                       # gradient at the output
        for i in reversed(range(len(self.W))):
            grad_W, grad_b = acts[i].T @ delta, delta.sum(0)
            if i > 0:                                             # pass the blame back a layer
                delta = (delta @ self.W[i].T) * (acts[i] > 0)
            self.W[i] -= lr * grad_W
            self.b[i] -= lr * grad_b


def loss_and_accuracy(model: MLP, X: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    p, _ = model.forward(X)
    p = np.clip(p, 1e-9, 1 - 1e-9)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))), float(np.mean((p > 0.5) == y))


def main() -> None:
    rng = np.random.default_rng(0)
    X_train, y_train = spirals(100, rng)            # a small training set...
    noisy = rng.random(100) < 0.15                  # ...with 15% wrong labels, like real data
    y_train = np.where(noisy, 1 - y_train, y_train)
    X_val, y_val = spirals(200, rng)                # held back: never trained on
    model = MLP([2, 64, 64, 1], rng)

    best_val, best_epoch = float("inf"), 0
    for epoch in range(1, 2001):
        order = rng.permutation(len(y_train))       # new shuffle each epoch
        for start in range(0, len(order), 32):      # mini-batches of 32
            batch = order[start:start + 32]
            model.step(X_train[batch], y_train[batch], lr=0.1)
        train_loss, _ = loss_and_accuracy(model, X_train, y_train)
        val_loss, val_acc = loss_and_accuracy(model, X_val, y_val)
        if val_loss < best_val:
            best_val, best_epoch = val_loss, epoch
        if epoch in (1, 100, 300, 2000):
            print(f"epoch {epoch:4d} train loss={train_loss:.3f} val loss={val_loss:.3f} val accuracy={val_acc:.2f}")
    print(f"validation loss was lowest at epoch {best_epoch}: stop there (early stopping)")


if __name__ == "__main__":
    main()
