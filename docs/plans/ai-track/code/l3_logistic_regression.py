"""Logistic regression: a line that outputs probabilities, trained by gradient descent."""
import numpy as np


def sigmoid(z: np.ndarray) -> np.ndarray:
    return 1 / (1 + np.exp(-z))                  # squashes any number into (0, 1)


def main() -> None:
    # [hours studied, hours slept] -> passed the exam?
    X = np.array([[1, 5], [2, 4], [2, 7], [3, 5], [4, 6], [5, 4], [6, 7], [7, 5], [8, 6], [9, 7.0]])
    y = np.array([0, 0, 0, 0, 1, 0, 1, 1, 1, 1.0])

    w, b = np.zeros(2), 0.0
    for step in range(1, 20_001):
        p = sigmoid(X @ w + b)                   # predicted probability of passing
        w -= 0.05 * X.T @ (p - y) / len(y)       # gradient of cross-entropy loss
        b -= 0.05 * (p - y).mean()
        if step in (1, 100, 20_000):
            loss = -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))
            print(f"step {step:5d} loss={loss:.3f}")

    print(f"w={np.round(w, 2)} b={b:.2f}")
    accuracy = np.mean((sigmoid(X @ w + b) > 0.5) == y)
    print(f"training accuracy: {accuracy:.0%}")
    for hours, sleep in ((2, 6), (5, 6), (8, 6)):
        print(f"study {hours}h, sleep {sleep}h: P(pass)={sigmoid(np.array([hours, sleep]) @ w + b):.2f}")


if __name__ == "__main__":
    main()
