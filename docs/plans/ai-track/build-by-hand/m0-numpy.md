# Build it by hand: M0. NumPy for this track

Program: `code/m0_numpy.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** One file that uses every NumPy feature the rest of the track relies on, and the habit of asking "what shape is this?" before every line.

**Before you start.** Python lists, loops and functions. Install NumPy with `pip install numpy`. Type each build into one file and call it from the bottom of the file as you go.

## Build 1: An array and its shape

Every program in this track stores its numbers in **arrays**: grids of numbers of one type, held in one block of memory. An array's **shape** is the size of the grid along each direction, written as a tuple. Start by making arrays and asking them what they are.

```python
def arrays() -> None:
    a = np.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])      # a grid of numbers: 2 rows, 3 columns
    print("shape:", a.shape, "| dimensions:", a.ndim, "| items:", a.size, "| type:", a.dtype)
    print("zeros:", np.zeros(3), "| ones:", np.ones((2, 2)).tolist(), "| full:", np.full(3, 0.5))
    print("arange:", np.arange(5), "| linspace:", np.linspace(0, 1, 5), "| eye:", np.eye(2).tolist())
```

`a.shape` is `(2, 3)`: two rows, three columns. Each direction is called an **axis**: axis 0 runs down the rows, axis 1 runs along the columns. `dtype` (data type) is `float64`, a 64-bit decimal number, which is what you get whenever a literal has a decimal point. The second and third lines are the ways to make an array without typing it out: all zeros, all ones, one repeated value, a count (`arange`), evenly spaced points (`linspace`), and the identity matrix (`eye`), which has ones on the diagonal and zeros elsewhere.

## Build 2: Reaching inside: indexing and slicing

A model constantly needs "row 3", "the last column" or "the entries that are positive". NumPy has one notation for all of them.

```python
def indexing() -> None:
    a = np.arange(12).reshape(3, 4)                       # 0..11 laid out as 3 rows of 4
    print("row 1:", a[1], "| column 2:", a[:, 2], "| one item:", a[2, 3], "| last row:", a[-1])
    print("every other column:", a[0, 0::2], "| first two rows, last two columns:", a[:2, -2:].tolist())
    print("mask:", a[a > 8], "| pick rows 2 and 0:", a[[2, 0], 0], "| one item per row:", a[np.arange(3), [0, 1, 3]])
    view = a[0]                                           # a slice is a window onto the same memory
    view[0] = 99
    print("changing a slice changes the original:", a[0, 0], "| .copy() gives independent data")
```

Inside the square brackets there is one entry per axis, separated by commas. A bare `:` means "everything along this axis", `a:b` is a **slice** (from `a` up to but not including `b`), `0::2` means "every second one", and negative numbers count from the end. `a[a > 8]` uses a **mask**: an array of True and False that keeps only the True positions. The last expression on that line pairs two lists of positions, picking item 0 from row 0, item 1 from row 1 and item 3 from row 2. That pattern, `x[np.arange(n), targets]`, is how every classifier in this track looks up "the probability the model gave to the right answer". The final two lines are a warning: a slice is a **view**, a window onto the same memory, so writing through it changes the original.

## Build 3: Arithmetic on whole arrays

You almost never loop over an array's entries. Operators and functions apply to every entry at once, which is called working **elementwise**.

```python
def maths() -> None:
    x = np.array([-1.0, 0.0, 2.0])
    print("elementwise:", x * 2 + 1, "| exp:", np.round(np.exp(x), 2), "| maximum(0, x):", np.maximum(0, x))
    print("where:", np.where(x > 0, 1, -1), "| clip:", np.clip(x, -0.5, 0.5), "| tanh:", np.round(np.tanh(x), 2))
    m = np.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])
    print("sum of everything:", m.sum(), "| down the rows (axis=0):", m.sum(axis=0), "| along each row (axis=1):", m.sum(axis=1))
    print("mean per row, kept as a column:", m.mean(axis=1, keepdims=True).tolist(), "| largest per row at:", m.argmax(axis=1))
```

`np.maximum(0, x)` is the ReLU activation you will meet in neural networks, and `np.where(condition, a, b)` is an elementwise if-else. The last four prints are **reductions**: they squash an axis away. `axis=0` adds down the rows and leaves one number per column; `axis=1` adds along each row. `keepdims=True` keeps the squashed axis as size 1, so a `(2, 3)` array reduces to `(2, 1)` and not `(2,)`. The next build shows why you want that.

## Build 4: Broadcasting

What should `matrix + 10` mean, or a `(2, 3)` matrix plus a row of three numbers? NumPy's answer is **broadcasting**: when two shapes differ, it stretches the smaller array, without copying it, until the shapes match. The rule: line the two shapes up from the right; each pair of sizes must be equal, or one of them must be 1 (or missing), and the 1 is stretched.

```python
def broadcasting() -> None:
    m = np.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])      # shape (2, 3)
    print("matrix + one number:", (m + 10).tolist())
    print("matrix + one row (3,):", (m + np.array([100.0, 200.0, 300.0])).tolist())
    print("matrix - its row means (2, 1):", (m - m.mean(axis=1, keepdims=True)).tolist())
    col, row = np.arange(3)[:, None], np.arange(4)[None, :]   # None adds an axis of length 1
    print("column (3, 1) * row (1, 4) ->", (col * row).shape, (col * row).tolist())
    p = np.exp(m - m.max(axis=1, keepdims=True))
    print("softmax of each row:", np.round(p / p.sum(axis=1, keepdims=True), 2).tolist())
```

Read the shapes. `(2, 3) + ()` stretches the single number everywhere. `(2, 3) + (3,)` stretches the row down both rows. `(2, 3) - (2, 1)` stretches each row's mean across that row: this is the `keepdims` result from the last build, and without it the shapes `(2, 3)` and `(2,)` would not line up. `None` inside an index inserts a new axis of size 1, so a `(3, 1)` column times a `(1, 4)` row broadcasts to a full `(3, 4)` table. The last two lines are **softmax**, which turns each row of scores into probabilities that sum to 1; you will write it a dozen times in this track, and it is nothing but a broadcast subtraction and a broadcast division.

## Build 5: Changing shape without changing data

The same twelve numbers can be a row of 12, a `(3, 4)` grid or a `(2, 2, 3)` block. Transformers do this to split one vector into several attention heads.

```python
def shapes() -> None:
    a = np.arange(6)
    grid = a.reshape(2, 3)
    print("reshape:", grid.tolist(), "| transpose:", grid.T.tolist(), "| flat again:", grid.ravel())
    print("stack as rows:", np.stack([a[:3], a[3:]]).shape, "| vstack:", np.vstack([grid, grid]).shape,
          "| hstack:", np.hstack([grid, grid]).shape, "| column_stack:", np.column_stack([a[:3], a[3:]]).shape)
    batch = np.zeros((8, 5, 16))                          # (batch, time steps, features)
    print("swap the last two axes:", np.swapaxes(batch, -1, -2).shape, "| reorder all three:", batch.transpose(1, 0, 2).shape)
```

`reshape` re-reads the same numbers in a new grid; the total count must not change. `.T` (**transpose**) swaps rows and columns. The four stacking functions differ only in the direction they glue: `stack` makes a new axis, `vstack` puts arrays on top of each other, `hstack` side by side, and `column_stack` turns 1-D arrays into columns. On the last line, an array with three axes is how a batch of sequences is stored: `(batch, time steps, features)`. `swapaxes` and `transpose` reorder the axes.

## Build 6: Dot products and matrix products

The one operation every model is made of is "multiply matching entries and add them up": the **dot product**. The `@` operator does it for vectors, matrices and whole batches.

```python
def linear_algebra() -> None:
    v, w = np.array([1.0, 2.0, 3.0]), np.array([0.5, 0.0, -1.0])
    m = np.array([[1.0, 0.0, 2.0], [0.0, 1.0, -1.0]])     # shape (2, 3)
    print("dot product:", v @ w, "| matrix @ vector:", m @ v, "| shapes (2, 3) @ (3, 2) ->", (m @ m.T).shape)
    print("length of v:", round(float(np.linalg.norm(v)), 3), "| outer product shape:", np.outer(v, w).shape)
    batch = np.ones((8, 5, 16))
    print("@ works on the last two axes: (8, 5, 16) @ (16, 4) ->", (batch @ np.ones((16, 4))).shape)
    u, s, vt = np.linalg.svd(m, full_matrices=False)
    print("svd strengths:", np.round(s, 3), "| rebuilt exactly:", bool(np.allclose(u * s @ vt, m)))
```

The shape rule for `@` is `(rows, k) @ (k, cols) -> (rows, cols)`: the two inner sizes must match and they disappear. With more than two axes, `@` treats the last two as the matrix and repeats the product for every leading index, which is how one line processes a whole batch. `np.linalg.norm` is a vector's length. `np.linalg.svd` (singular value decomposition) splits a matrix into its strongest directions, strongest first; the clustering and embeddings pages use it to compress data.

## Build 7: Randomness you can repeat

Models start from random weights, shuffle their data and sample their outputs. To get the same result on every run, all of it comes from one **seeded generator**.

```python
def randomness() -> None:
    rng = np.random.default_rng(0)                        # a seed: the same "random" numbers every run
    print("normal:", np.round(rng.normal(0, 1, 3), 2), "| uniform:", np.round(rng.uniform(-1, 1, 3), 2), "| integers:", rng.integers(0, 10, 5))
    print("choice with weights:", rng.choice(3, size=8, p=[0.7, 0.2, 0.1]), "| shuffled order:", rng.permutation(5))
    print("true about 30% of the time:", (rng.random(10) < 0.3).astype(int))
```

`default_rng(0)` builds a generator whose stream of numbers is fixed by the **seed** 0. `normal(mean, spread, size)` draws from a bell curve, `uniform(low, high, size)` draws evenly between two limits, and `integers(low, high, size)` draws whole numbers below `high`. `choice` picks positions with the probabilities you give it: that is how a language model samples its next word. `rng.random(n) < 0.3` is the idiom for "True about 30% of the time".

## Build 8: Sorting, ranking and counting

Picking the most likely word, keeping the top few options and counting how often each class occurs all come down to four functions.

```python
def sorting_and_counting() -> None:
    p = np.array([0.1, 0.6, 0.05, 0.25])
    order = np.argsort(-p)                                # positions, largest first
    print("order:", order, "| running total:", np.cumsum(p[order]), "| first position reaching 0.8:", np.searchsorted(np.cumsum(p[order]), 0.8))
    labels = np.array([2, 0, 2, 1, 2])
    print("count of each label:", np.bincount(labels), "| distinct values:", np.unique(labels))
```

`argsort` returns positions, not values: the order you would have to read the array in to see it sorted. Negating the input sorts largest first. `cumsum` is a running total and `searchsorted` finds where a value would slot into a sorted array; together they implement the "smallest set of words covering 80% of the probability" rule on the sampling page. `bincount` counts how many times each whole number appears.

## Build 9: Why arrays and not loops

One last build to make the point of everything above.

```python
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
```

Both lines compute a thousand dot products. The loop runs twenty thousand multiplications through the Python interpreter one at a time; `X @ w` hands the whole job to compiled code. Writing array operations in place of loops is called **vectorising**, and here it is several hundred times faster. Everything else in this track is written that way.

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
--- arrays
shape: (2, 3) | dimensions: 2 | items: 6 | type: float64
zeros: [0. 0. 0.] | ones: [[1.0, 1.0], [1.0, 1.0]] | full: [0.5 0.5 0.5]
arange: [0 1 2 3 4] | linspace: [0.   0.25 0.5  0.75 1.  ] | eye: [[1.0, 0.0], [0.0, 1.0]]
--- indexing
row 1: [4 5 6 7] | column 2: [ 2  6 10] | one item: 11 | last row: [ 8  9 10 11]
every other column: [0 2] | first two rows, last two columns: [[2, 3], [6, 7]]
mask: [ 9 10 11] | pick rows 2 and 0: [8 0] | one item per row: [ 0  5 11]
changing a slice changes the original: 99 | .copy() gives independent data
--- maths
elementwise: [-1.  1.  5.] | exp: [0.37 1.   7.39] | maximum(0, x): [0. 0. 2.]
where: [-1 -1  1] | clip: [-0.5  0.   0.5] | tanh: [-0.76  0.    0.96]
sum of everything: 21.0 | down the rows (axis=0): [5. 7. 9.] | along each row (axis=1): [ 6. 15.]
mean per row, kept as a column: [[2.0], [5.0]] | largest per row at: [2 2]
--- broadcasting
matrix + one number: [[11.0, 12.0, 13.0], [14.0, 15.0, 16.0]]
matrix + one row (3,): [[101.0, 202.0, 303.0], [104.0, 205.0, 306.0]]
matrix - its row means (2, 1): [[-1.0, 0.0, 1.0], [-1.0, 0.0, 1.0]]
column (3, 1) * row (1, 4) -> (3, 4) [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 4, 6]]
softmax of each row: [[0.09, 0.24, 0.67], [0.09, 0.24, 0.67]]
--- shapes
reshape: [[0, 1, 2], [3, 4, 5]] | transpose: [[0, 3], [1, 4], [2, 5]] | flat again: [0 1 2 3 4 5]
stack as rows: (2, 3) | vstack: (4, 3) | hstack: (2, 6) | column_stack: (3, 2)
swap the last two axes: (8, 16, 5) | reorder all three: (5, 8, 16)
--- linear algebra
dot product: -2.5 | matrix @ vector: [ 7. -1.] | shapes (2, 3) @ (3, 2) -> (2, 2)
length of v: 3.742 | outer product shape: (3, 3)
@ works on the last two axes: (8, 5, 16) @ (16, 4) -> (8, 5, 4)
svd strengths: [2.449 1.   ] | rebuilt exactly: True
--- randomness
normal: [ 0.13 -0.13  0.64] | uniform: [-0.97  0.63  0.83] | integers: [5 6 9 7 6]
choice with weights: [2 1 0 1 0 1 0 1] | shuffled order: [2 4 3 0 1]
true about 30% of the time: [1 1 0 0 0 0 0 0 0 0]
--- sorting and counting
order: [1 3 0 2] | running total: [0.6  0.85 0.95 1.  ] | first position reaching 0.8: 1
count of each label: [1 1 3] | distinct values: [0 1 2]
--- loops versus arrays
loop and array versions agree: True
```

Every line can be predicted before you run it. Cover the output, read a print statement, say what shape and values you expect, then look.

**Break it on purpose.** Change `(m - m.mean(axis=1, keepdims=True)).tolist()` to `(m - m.mean(axis=1)).tolist()` and run it again. These lines change:

```text
ValueError: operands could not be broadcast together with shapes (2,3) (2,)
```

Without `keepdims` the row means have shape `(2,)`. Lined up from the right against `(2, 3)`, the sizes 2 and 3 are neither equal nor 1, so NumPy refuses. This is the most common NumPy error you will meet. When you see "could not be broadcast together", print both shapes.

## Take it further

- Write `softmax(x, axis)` as a function and check that every row of its output sums to 1 for an input of shape `(4, 7)`.
- Compute the distance from each of 5 points to each of 3 centres without a loop, using `points[:, None] - centres[None]`. Say the shape of every intermediate result first. The clustering page uses exactly this line.
- Read the official guides for the three ideas that cause most confusion: [the absolute basics](https://numpy.org/doc/stable/user/absolute_beginners.html), [indexing](https://numpy.org/doc/stable/user/basics.indexing.html) and [broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html).
