import numpy as np


def observations(scale: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    topic = np.repeat([-2., -1., 1., 2.], 2)
    tag = np.tile([-1., 1.], 4)
    rows = np.column_stack([scale * topic + tag, topic])
    return rows, tag, topic


def fit(rows: np.ndarray) -> float:
    x, y = rows.T
    y = y - y.mean()
    if y @ y < 1e-8:
        raise ValueError("No variation in the second slot")
    return float((y @ (x - x.mean())) / (y @ y))


def audit(rows: np.ndarray, tag: np.ndarray, topic: np.ndarray, slope: float):
    x, y = rows.T
    edited = slope * y
    gap = edited[tag > 0].mean() - edited[tag < 0].mean()
    cost = ((x - edited) ** 2).mean()
    errors = int(((edited > 0) != (topic > 0)).sum())
    return np.round([gap, cost, errors], 3)


if __name__ == "__main__":
    rows, tag, topic = observations(1.)
    learned = fit(rows)
    assert np.isclose(learned, 1.)
    for scale in (1., 0.2):
        rows, tag, topic = observations(scale)
        for slope in (0., learned, fit(rows)):
            print(scale, slope, audit(rows, tag, topic, slope))
