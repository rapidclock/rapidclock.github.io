import numpy as np


def downstream(h, coupling):
    x, y = h.T
    return np.column_stack((x + coupling * x * y, y))


def audit(h, coupling):
    old = downstream(h, coupling)
    after_x = downstream(h * [0, 1], coupling)
    after_y = downstream(h * [1, 0], coupling)
    return np.abs(old[:, 1] - after_x[:, 1]), np.abs(old[:, 0] - after_y[:, 0])


if __name__ == "__main__":
    h = np.array([[2., 1.], [-2., 1.], [1., -2.], [-1., -2.]])
    cone = np.maximum(h, 0)
    residual = h - cone
    assert np.allclose((cone * residual).sum(1), 0)
    assert np.allclose(residual[[1, 3], 0], [-2, -1])
    print(residual)
    for gain in (0., 0.5):
        left, right = audit(h, gain)
        print(gain, left, right)
    alpha = np.linspace(0., 1., 11)
    rays = np.column_stack([alpha, 1 - alpha])
    rays /= np.linalg.norm(rays, axis=1, keepdims=True)
    x, y = rays.T
    scores = x + y - 4 * x * y
    assert scores[0] > 0 and scores[-1] > 0 and scores[5] < 0
    print(np.round(scores, 3))
