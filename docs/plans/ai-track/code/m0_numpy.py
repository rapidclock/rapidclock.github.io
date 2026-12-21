"""NumPy in one sitting: every array feature this track uses, each shown once."""
import numpy as np


def arrays() -> None:
    a = np.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])      # a grid of numbers: 2 rows, 3 columns
    print("shape:", a.shape, "| dimensions:", a.ndim, "| items:", a.size, "| type:", a.dtype)
    print("zeros:", np.zeros(3), "| ones:", np.ones((2, 2)).tolist(), "| full:", np.full(3, 0.5))
    print("arange:", np.arange(5), "| linspace:", np.linspace(0, 1, 5), "| eye:", np.eye(2).tolist())


def indexing() -> None:
    a = np.arange(12).reshape(3, 4)                       # 0..11 laid out as 3 rows of 4
    print("row 1:", a[1], "| column 2:", a[:, 2], "| one item:", a[2, 3], "| last row:", a[-1])
    print("every other column:", a[0, 0::2], "| first two rows, last two columns:", a[:2, -2:].tolist())
    print("mask:", a[a > 8], "| pick rows 2 and 0:", a[[2, 0], 0], "| one item per row:", a[np.arange(3), [0, 1, 3]])
    view = a[0]                                           # a slice is a window onto the same memory
    view[0] = 99
    print("changing a slice changes the original:", a[0, 0], "| .copy() gives independent data")


def maths() -> None:
    x = np.array([-1.0, 0.0, 2.0])
    print("elementwise:", x * 2 + 1, "| exp:", np.round(np.exp(x), 2), "| maximum(0, x):", np.maximum(0, x))
    print("where:", np.where(x > 0, 1, -1), "| clip:", np.clip(x, -0.5, 0.5), "| tanh:", np.round(np.tanh(x), 2))
    m = np.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])
    print("sum of everything:", m.sum(), "| down the rows (axis=0):", m.sum(axis=0), "| along each row (axis=1):", m.sum(axis=1))
    print("mean per row, kept as a column:", m.mean(axis=1, keepdims=True).tolist(), "| largest per row at:", m.argmax(axis=1))


def broadcasting() -> None:
    m = np.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])      # shape (2, 3)
    print("matrix + one number:", (m + 10).tolist())
    print("matrix + one row (3,):", (m + np.array([100.0, 200.0, 300.0])).tolist())
    print("matrix - its row means (2, 1):", (m - m.mean(axis=1, keepdims=True)).tolist())
    col, row = np.arange(3)[:, None], np.arange(4)[None, :]   # None adds an axis of length 1
    print("column (3, 1) * row (1, 4) ->", (col * row).shape, (col * row).tolist())
    p = np.exp(m - m.max(axis=1, keepdims=True))
    print("softmax of each row:", np.round(p / p.sum(axis=1, keepdims=True), 2).tolist())


def shapes() -> None:
    a = np.arange(6)
    grid = a.reshape(2, 3)
    print("reshape:", grid.tolist(), "| transpose:", grid.T.tolist(), "| flat again:", grid.ravel())
    print("stack as rows:", np.stack([a[:3], a[3:]]).shape, "| vstack:", np.vstack([grid, grid]).shape,
          "| hstack:", np.hstack([grid, grid]).shape, "| column_stack:", np.column_stack([a[:3], a[3:]]).shape)
    batch = np.zeros((8, 5, 16))                          # (batch, time steps, features)
    print("swap the last two axes:", np.swapaxes(batch, -1, -2).shape, "| reorder all three:", batch.transpose(1, 0, 2).shape)


def linear_algebra() -> None:
    v, w = np.array([1.0, 2.0, 3.0]), np.array([0.5, 0.0, -1.0])
    m = np.array([[1.0, 0.0, 2.0], [0.0, 1.0, -1.0]])     # shape (2, 3)
    print("dot product:", v @ w, "| matrix @ vector:", m @ v, "| shapes (2, 3) @ (3, 2) ->", (m @ m.T).shape)
    print("length of v:", round(float(np.linalg.norm(v)), 3), "| outer product shape:", np.outer(v, w).shape)
    batch = np.ones((8, 5, 16))
    print("@ works on the last two axes: (8, 5, 16) @ (16, 4) ->", (batch @ np.ones((16, 4))).shape)
    u, s, vt = np.linalg.svd(m, full_matrices=False)
    print("svd strengths:", np.round(s, 3), "| rebuilt exactly:", bool(np.allclose(u * s @ vt, m)))


def randomness() -> None:
    rng = np.random.default_rng(0)                        # a seed: the same "random" numbers every run
    print("normal:", np.round(rng.normal(0, 1, 3), 2), "| uniform:", np.round(rng.uniform(-1, 1, 3), 2), "| integers:", rng.integers(0, 10, 5))
    print("choice with weights:", rng.choice(3, size=8, p=[0.7, 0.2, 0.1]), "| shuffled order:", rng.permutation(5))
    print("true about 30% of the time:", (rng.random(10) < 0.3).astype(int))


def sorting_and_counting() -> None:
    p = np.array([0.1, 0.6, 0.05, 0.25])
    order = np.argsort(-p)                                # positions, largest first
    print("order:", order, "| running total:", np.cumsum(p[order]), "| first position reaching 0.8:", np.searchsorted(np.cumsum(p[order]), 0.8))
    labels = np.array([2, 0, 2, 1, 2])
    print("count of each label:", np.bincount(labels), "| distinct values:", np.unique(labels))


def loops_versus_arrays() -> None:
    rng = np.random.default_rng(1)
    X, w = rng.normal(0, 1, (1000, 20)), rng.normal(0, 1, 20)
    slow = np.array([sum(X[i, j] * w[j] for j in range(20)) for i in range(1000)])
    fast = X @ w                                          # the same 20,000 multiplications, done in C
    print("loop and array versions agree:", bool(np.allclose(slow, fast)))


def main() -> None:
    for part in (arrays, indexing, maths, broadcasting, shapes, linear_algebra, randomness,
                 sorting_and_counting, loops_versus_arrays):
        print(f"--- {part.__name__.replace('_', ' ')}")
        part()


if __name__ == "__main__":
    main()
