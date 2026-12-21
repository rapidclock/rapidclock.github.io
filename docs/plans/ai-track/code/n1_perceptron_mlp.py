"""A perceptron learns AND, fails on XOR, and one hidden layer fixes it."""
import numpy as np

INPUTS = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])


def step(z: np.ndarray) -> np.ndarray:
    return (z > 0).astype(int)                    # fire or don't


def train_perceptron(targets: np.ndarray, epochs: int = 25) -> tuple[np.ndarray, float, int]:
    w, b = np.zeros(2), 0.0
    for _ in range(epochs):
        for x, t in zip(INPUTS, targets):
            error = t - step(x @ w + b)           # -1, 0 or +1
            w += error * x                        # Rosenblatt's rule: nudge toward the answer
            b += error
    wrong = int(np.sum(step(INPUTS @ w + b) != targets))
    return w, b, wrong


def main() -> None:
    for name, targets in (("AND", [0, 0, 0, 1]), ("OR", [0, 1, 1, 1]), ("XOR", [0, 1, 1, 0])):
        w, b, wrong = train_perceptron(np.array(targets))
        print(f"{name:3s} w={w} b={b:+.0f} mistakes={wrong}")

    # XOR needs two lines. A hidden layer provides them:
    # h1 fires for "at least one input", h2 fires for "both inputs".
    W1 = np.array([[1, 1], [1, 1]])               # each column feeds one hidden neuron
    b1 = np.array([-0.5, -1.5])
    hidden = step(INPUTS @ W1 + b1)
    out = step(hidden @ np.array([1, -1]) - 0.5)  # "at least one" AND NOT "both"
    print("hidden:", hidden.tolist())
    print("XOR with a hidden layer:", out.tolist())


if __name__ == "__main__":
    main()
