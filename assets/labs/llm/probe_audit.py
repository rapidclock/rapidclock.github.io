import numpy as np


def make(size: int, seed: int):
    rng = np.random.default_rng(seed)
    topic = rng.choice([-1., 1.], size)
    tag = rng.choice([-1., 1.], size)
    rows = np.column_stack((tag, topic, tag * topic))
    return rows, tag, topic


def features(h, product):
    parts = [h, np.ones((len(h), 1))]
    if product:
        parts.append((h[:, 1] * h[:, 2])[:, None])
    return np.column_stack(parts)


def accuracy(train, labels, test, truth, product):
    w = np.linalg.lstsq(features(train, product), labels, rcond=None)[0]
    guess = features(test, product) @ w > 0
    return np.mean(guess == (truth > 0))


if __name__ == "__main__":
    a, labels, _ = make(256, 1)
    b, truth, topic = make(1024, 2)
    rng = np.random.default_rng(3)
    for keep in ([1, 1, 1], [0, 1, 1], [0, 1, 0]):
        x, y = a * keep, b * keep
        linear = accuracy(x, labels, y, truth, False)
        interaction = accuracy(x, labels, y, truth, True)
        control = np.mean([accuracy(x, rng.permutation(labels), y, truth, True)
                           for _ in range(100)])
        usable = np.mean(y[:, 1] == topic)
        print(keep, np.round([linear, interaction, control, usable], 3))
