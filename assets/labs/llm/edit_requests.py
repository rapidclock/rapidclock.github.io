import numpy as np


def one(w: np.ndarray, k: np.ndarray, value: np.ndarray, cost: np.ndarray) -> np.ndarray:
    residual = value - w @ k
    direction = np.linalg.solve(cost, k)
    return w + np.outer(residual, direction) / (k @ direction)


def together(w: np.ndarray, keys: np.ndarray, values: np.ndarray, cost: np.ndarray) -> np.ndarray:
    residuals = values - w @ keys
    return w + residuals @ np.linalg.solve(cost + keys @ keys.T, keys).T


def evaluate(name: str, w: np.ndarray, keys: np.ndarray, values: np.ndarray, cost: np.ndarray) -> None:
    errors = np.linalg.norm(w @ keys - values, axis=0)
    damage = np.trace(w @ cost @ w.T)
    print(name, errors.round(3), round(float(damage), 3))


if __name__ == "__main__":
    w = np.zeros((2, 2))
    cost = np.diag([9., 1.])
    keys = np.array([[1., 1.], [1., -1.]])
    values = np.eye(2)
    a, b = keys.T
    first = one(w, a, values[:, 0], cost)
    naive = one(w, a, values[:, 0], np.eye(2))
    sequential = one(first, b, values[:, 1], cost)
    for name, net in [("equal", naive), ("weighted", first), ("sequential", sequential),
                      ("joint", together(w, keys, values, cost)),
                      ("lighter", together(w, keys, values, 0.1 * cost))]:
        evaluate(name, net, keys, values, cost)
    np.testing.assert_allclose(first @ a, values[:, 0], atol=1e-12)
    np.testing.assert_allclose(sequential @ b, values[:, 1], atol=1e-12)
    assert not np.allclose(sequential @ a, values[:, 0])
