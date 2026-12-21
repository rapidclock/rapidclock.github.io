"""Linear regression two ways: gradient descent and the exact formula."""
import numpy as np


def main() -> None:
    # Flats: [size in 10 m^2, rooms] -> rent in hundreds of euros.
    X = np.array([[3.0, 1], [4.5, 2], [5.0, 2], [6.5, 3], [8.0, 3], [9.5, 4]])
    y = np.array([7.0, 9.5, 10.0, 13.0, 15.0, 18.5])

    # 1. Gradient descent on mean squared error.
    w, b = np.zeros(2), 0.0
    for step in range(20_000):
        error = X @ w + b - y                    # prediction minus truth, per flat
        w -= 0.01 * (2 / len(y)) * (X.T @ error)  # slope of the loss for each weight
        b -= 0.01 * (2 / len(y)) * error.sum()
    print(f"gradient descent: w={np.round(w, 3)} b={b:.3f}")

    # 2. The exact answer (least squares), by solving a linear system.
    Xb = np.column_stack([X, np.ones(len(y))])   # a column of 1s learns the bias
    exact, *_ = np.linalg.lstsq(Xb, y, rcond=None)
    print(f"exact solution:   w={np.round(exact[:2], 3)} b={exact[2]:.3f}")

    flat = np.array([7.0, 3])
    print(f"predicted rent for 70 m^2, 3 rooms: {100 * (flat @ w + b):.0f} euros")
    print(f"mean squared error: {np.mean((X @ w + b - y) ** 2):.4f}")


if __name__ == "__main__":
    main()
