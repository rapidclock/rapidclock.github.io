import numpy as np


def route(h: np.ndarray) -> np.ndarray:
    return (h[:, 0] > 0).astype(int)


def predict(h: np.ndarray, ids: np.ndarray) -> np.ndarray:
    return h[:, 1] + 0.25 * h[:, 0] + np.where(ids == 1, 2., -2.)


if __name__ == "__main__":
    rows = np.array([[-2., 1.], [-0.2, -1.], [0.1, 1.], [2., -1.]])
    edited = rows.copy()
    edited[:, 0] *= 0.1
    for shift in (0., -0.03, -0.3):
        candidate = edited + [shift, 0.]
        before, after = route(rows), route(candidate)
        base = predict(rows, before)
        held = predict(candidate, before)
        actual = predict(candidate, after)
        print(shift, np.bincount(after, minlength=2), np.round(held - base, 3),
              np.round(actual - held, 3))
        np.testing.assert_allclose(actual - base, (held - base) + (actual - held))
