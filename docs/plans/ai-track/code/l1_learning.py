"""Underfitting and overfitting: fit curves of rising flexibility to noisy data."""
import numpy as np


def make_data(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    x = rng.uniform(-1, 1, n)
    y = np.sin(3 * x) + rng.normal(0, 0.2, n)      # true pattern + noise
    return x, y


def mse(coeffs: np.ndarray, x: np.ndarray, y: np.ndarray) -> float:
    return float(np.mean((np.polyval(coeffs, x) - y) ** 2))


def main() -> None:
    rng = np.random.default_rng(1)
    x_train, y_train = make_data(15, rng)          # what the model sees
    x_test, y_test = make_data(200, rng)           # what it will meet later
    print("degree  train error  test error")
    for degree in (1, 3, 9):
        coeffs = np.polyfit(x_train, y_train, degree)
        print(f"{degree:6d}  {mse(coeffs, x_train, y_train):11.3f}  {mse(coeffs, x_test, y_test):10.3f}")


if __name__ == "__main__":
    main()
