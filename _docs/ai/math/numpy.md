---
title: "NumPy for This Track"
description: "The programs on the way to your own GPT are written with NumPy or plain Python. This page teaches the NumPy that they need, in nine short builds, with a link to the official documentation for each feature."
level: Beginner
time: 25 min
prereqs:
  - /ai/math/functions-and-notation/
  - /ai/math/exponentials-and-logarithms/
next:
  - /ai/math/vectors/
  - /ai/math/derivatives/
  - /ai/math/probability/
  - /ai/pytorch/tensors/
papers:
  - harris-2020
---

## The problem

A model is millions of numbers, and training one means doing the same arithmetic to all of them, again and again. In plain Python that is a loop inside a loop, and it is slow: the program at the end of this page computes a thousand dot products with a loop and with one array expression, and the array version is several hundred times faster. NumPy is the library that makes the array version possible. Its difficulty is not the functions, which are simple. It is keeping track of the **shape** of every array, the size of its grid along each direction.

## Building the idea

Nine ideas, one per step. Each has a matching build further down where you type the code.

### Step 1: An array is a grid with a shape

An **array** is a grid of numbers of one type in one block of memory. Its shape is a tuple: `(2, 3)` is two rows of three. Each direction of the grid is an **axis**; axis 0 runs down the rows, axis 1 across the columns. Before reading any line of NumPy, ask what shape goes in and what shape comes out.

### Step 2: Indexing reaches inside

One entry per axis inside the square brackets. `:` means everything along that axis, `a:b` is a **slice**, and a True/False array used as an index, a **mask**, keeps the True positions. One trap: a slice is a **view**, a window onto the same memory, so writing through it changes the original. Build 2 shows it happening.

### Step 3: Arithmetic applies to every entry

`x * 2 + 1` and `np.exp(x)` work **elementwise**: on every entry at once, with no loop. A **reduction** such as `sum` or `mean` squashes one axis away; `axis=` says which.

### Step 4: Broadcasting

When two shapes differ, NumPy stretches the smaller array, without copying it, until they match. That is **broadcasting**. The rule: line the two shapes up from the right; each pair of sizes must be equal, or one of them must be 1 or missing. `(2, 3) + (3,)` works; `(2, 3) - (2,)` does not, which is why reductions take `keepdims=True`. Softmax, which turns a row of scores into probabilities, is the classic example: one broadcast subtraction and one broadcast division, with no loop.

### Step 5: The same numbers in a different shape

`reshape` re-reads the numbers in a new grid; transpose swaps axes; the stacking functions glue arrays together. A batch of sequences is stored with three axes: (batch, time steps, features).

### Step 6: The dot product and `@`

Multiply matching entries and add them up. The shape rule for `@` is `(rows, k) @ (k, cols) → (rows, cols)`. [Vectors](/ai/math/vectors/) and [Matrices](/ai/math/vectors-and-matrices/) explain what the operation means; here you only need to predict the shape.

### Step 7: Randomness you can repeat

Random numbers come from a **seeded generator**, for example `np.random.default_rng(0)`, so a program prints the same output on every run. The number that fixes the stream is the **seed**.

### Step 8: Sorting, ranking and counting

`argsort` returns positions, not values. With `cumsum` (a running total) and `searchsorted` (where a value would slot into a sorted list) it implements "the smallest set of words covering 80% of the probability" on the [sampling page](/ai/transformers/sampling/).

### Step 9: Why arrays and not loops

Replacing a Python loop with an array expression is called **vectorising**. The two give the same numbers; the array version runs in compiled code.

## What people get wrong

- **"NumPy is hard because there are so many functions."** The functions are simple. Nearly every difficulty is a *shape* you did not expect.
- **"If it runs without an error, the shapes were right."** Broadcasting stretches any shapes that happen to be compatible. `(3, 1) − (3,)` quietly gives a 3 × 3 table where you wanted three numbers.
- **"`b = a[0]` makes a copy."** It makes a view onto the same memory. Write to `b` and `a` changes.
- **"`axis=0` means rows."** It means the axis that gets *squashed*. Summing with `axis=0` adds down the rows and leaves one number per column.
- **"`*` multiplies matrices."** `*` multiplies matching entries. `@` is the matrix product.
- **"Loops are fine, just slower."** Several hundred times slower. At that ratio, a program that should take a second takes several minutes. (For a handful of numbers a loop is fine. Some later pages use one so that you see every step.)

## Try it yourself

{% include viz.html type="shape-explorer" %}

In **Broadcast** mode, pick two shapes and press Run to watch NumPy line them up from the right, stretch the sizes of 1 and add. In **Reduce** mode, collapse one axis of a grid.

1. Add `(2, 3)` and `(2,)` and read the error. Then fix it by choosing `(2, 1)` for `b`.
2. Add `(2, 1)` and `(1, 3)`. Neither shape is the result's shape. Predict the result's shape before you run it.
3. In Reduce mode, take the mean along `axis=1` with keepdims on: the result `(3, 1)` can be subtracted from the grid to centre each row. Turn keepdims off and predict what breaks.
4. Find the one reduction whose result is a position rather than a value.

## Build it by hand

**What you will have at the end.** One file that uses the NumPy features the rest of the track relies on most, and the habit of asking "what shape is this?" before every line.

**Before you start.** Python lists, loops and functions. Install NumPy with `pip install numpy`. Type each build into one file and call it from the bottom of the file as you go.

### Build 1: An array and its shape

Most programs in this track store their numbers in **arrays**: grids of numbers of one type, held in one block of memory. An array's **shape** is the size of the grid along each direction, written as a tuple. Start by making arrays and asking them what they are.

The file begins with `import numpy as np`. That loads NumPy under the short name `np`, so everything below that starts with `np.` comes from NumPy. You write this line once, at the top of every file that uses NumPy. Most builds on the later pages leave it out.

```python
import numpy as np

def arrays() -> None:
    a = np.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])      # a grid of numbers: 2 rows, 3 columns
    print("shape:", a.shape, "| dimensions:", a.ndim, "| items:", a.size, "| type:", a.dtype)
    print("zeros:", np.zeros(3), "| ones:", np.ones((2, 2)).tolist(), "| full:", np.full(3, 0.5))
    print("arange:", np.arange(5), "| linspace:", np.linspace(0, 1, 5), "| eye:", np.eye(2).tolist())
```

`a.shape` is `(2, 3)`: two rows, three columns. Each direction is called an **axis**: axis 0 runs down the rows, axis 1 runs across the columns. `dtype` (data type) is `float64`, a 64-bit decimal number, which is what you get whenever a literal has a decimal point. Without one you get whole numbers (`int64`), and an array keeps its type: write 0.7 into an array of whole numbers and it stores 0, without a warning. The second and third lines are the ways to make an array without typing it out: all zeros, all ones, one repeated value, a count (`arange`), evenly spaced points (`linspace`), and the identity matrix (`eye`), which has ones on the diagonal and zeros elsewhere.

### Build 2: Reaching inside: indexing and slicing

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

Inside the square brackets there is one entry per axis, separated by commas. If you leave out the last ones, you get everything along them: `a[1]` is the whole row 1. A bare `:` means "everything along this axis", `a:b` is a **slice** (from `a` up to but not including `b`), `0::2` means "every second one", and negative numbers count from the end. `a[a > 8]` uses a **mask**: an array of True and False that keeps only the True positions. The last expression on that line pairs two lists of positions, picking item 0 from row 0, item 1 from row 1 and item 3 from row 2. That pattern, `x[np.arange(n), targets]`, is how you look up "the probability the model gave to the right answer" for many examples at once. The final two lines are a warning: a slice is a **view**, a window onto the same memory, so writing through it changes the original. A mask or a list of positions gives you a copy instead: after `b = a[a > 8]` or `b = a[[2, 0]]`, writing into `b` leaves `a` alone. (`a[a > 8] = 0` in one line does change `a`.)

Later pages do two more things with masks. They join conditions with `&` (and) and `|` (or), and turn one round with `~` (not). Each condition needs its own brackets: `a[(a > 2) & (a < 8)]`. Python's own `and` stops with an error here. And True counts as 1, so `(a > 8).sum()` is how many entries are above 8, and `(a > 8).mean()` is their share.

### Build 3: Arithmetic on whole arrays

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

`np.maximum(0, x)` is the ReLU activation you will meet in neural networks, and `np.where(condition, a, b)` is an elementwise if-else. `np.clip` cuts every entry off at the two limits. `np.tanh` is a curve that squashes any number into the range from −1 to 1. The last two prints show **reductions**: they squash an axis away. `axis=0` adds down the rows and leaves one number per column; `axis=1` adds along each row. `keepdims=True` keeps the squashed axis as size 1, so a `(2, 3)` array reduces to `(2, 1)` and not `(2,)`. The next build shows why you want that.

### Build 4: Broadcasting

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

Read the shapes. `(2, 3) + ()` stretches the single number everywhere. `(2, 3) + (3,)` stretches the row down both rows. `(2, 3) - (2, 1)` stretches each row's mean across that row: this is the `keepdims` result from the last build, and without it the shapes `(2, 3)` and `(2,)` would not line up. `None` inside an index inserts a new axis of size 1, so a `(3, 1)` column times a `(1, 4)` row broadcasts to a full `(3, 4)` table. The last two lines are **softmax**, which turns each row of scores into probabilities that sum to 1; you will write it a dozen times in this track. It raises $$e$$ to each score and divides by the row's total. Taking away the row's largest score first does not change the result, and it keeps `exp` from overflowing. Apart from `exp`, that is one broadcast subtraction and one broadcast division.

### Build 5: Changing shape without changing data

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

`reshape` re-reads the same numbers in a new grid; the total count must not change. `.T` (**transpose**) swaps rows and columns. Both usually give you a view, like a slice: write into `grid`, and `a` changes too. The four stacking functions differ only in the direction they glue: `stack` makes a new axis, `vstack` puts arrays on top of each other, `hstack` side by side, and `column_stack` turns 1-D arrays into columns. On the last line, an array with three axes is how a batch of sequences is stored: `(batch, time steps, features)`. `swapaxes` and `transpose` reorder the axes.

### Build 6: Dot products and matrix products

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

### Build 7: Randomness you can repeat

Models start from random weights, shuffle their data and sample their outputs. To get the same result on every run, all of it comes from one **seeded generator**.

```python
def randomness() -> None:
    rng = np.random.default_rng(0)                        # a seed: the same "random" numbers every run
    print("normal:", np.round(rng.normal(0, 1, 3), 2), "| uniform:", np.round(rng.uniform(-1, 1, 3), 2), "| integers:", rng.integers(0, 10, 5))
    print("choice with weights:", rng.choice(3, size=8, p=[0.7, 0.2, 0.1]), "| shuffled order:", rng.permutation(5))
    print("true about 30% of the time:", (rng.random(10) < 0.3).astype(int))
```

`default_rng(0)` builds a generator whose stream of numbers is fixed by the **seed** 0. Every call takes the next numbers of that stream. So if you add a call, or run a piece a second time, all the numbers after it differ from the ones on the page. `normal(mean, spread, size)` draws from a bell curve, `uniform(low, high, size)` draws evenly between two limits, and `integers(low, high, size)` draws whole numbers below `high`. `choice` picks positions with the probabilities you give it: that is how a language model samples its next word. The same position can come up twice. `replace=False` prevents that. `rng.random(n) < 0.3` is the idiom for "True about 30% of the time".

### Build 8: Sorting, ranking and counting

Picking the most likely word, keeping the top few options and counting how often each class occurs all come down to five functions.

```python
def sorting_and_counting() -> None:
    p = np.array([0.1, 0.6, 0.05, 0.25])
    order = np.argsort(-p)                                # positions, largest first
    print("order:", order, "| running total:", np.cumsum(p[order]), "| first position reaching 0.8:", np.searchsorted(np.cumsum(p[order]), 0.8))
    labels = np.array([2, 0, 2, 1, 2])
    print("count of each label:", np.bincount(labels), "| distinct values:", np.unique(labels))
```

`argsort` returns positions, not values: the order you would have to read the array in to see it sorted. Negating the input sorts largest first. `cumsum` is a running total and `searchsorted` finds where a value would slot into a sorted array; together they implement the "smallest set of words covering 80% of the probability" rule on the sampling page. `bincount` counts how many times each whole number appears, starting from 0. With `minlength=5` the result has at least five entries, so a number that never came up gets a 0. `unique` lists the distinct values in order.

### Build 9: Why arrays and not loops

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

Both lines compute a thousand dot products. The loop runs twenty thousand multiplications through the Python interpreter one at a time; `X @ w` hands the whole job to compiled code. Writing array operations in place of loops is called **vectorising**, and here it is several hundred times faster. Most of the programs in this track are written that way.

### Check it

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

Apart from the random numbers, every line can be predicted before you run it. Cover the output, read a print statement, say what shape and values you expect, then look.

**Break it on purpose.** Change `(m - m.mean(axis=1, keepdims=True)).tolist()` to `(m - m.mean(axis=1)).tolist()` and run it again. These lines change:

```text
ValueError: operands could not be broadcast together with shapes (2,3) (2,)
```

Without `keepdims` the row means have shape `(2,)`. Lined up from the right against `(2, 3)`, the sizes 2 and 3 are neither equal nor 1, so NumPy refuses. This is the most common NumPy error you will meet. When you see "could not be broadcast together", print both shapes.

### Take it further

- Write `softmax(x, axis)` as a function and check that every row of its output sums to 1 for an input of shape `(4, 7)`.
- Compute the distance from each of 5 points to each of 3 centres without a loop, using `points[:, None] - centres[None]`. Say the shape of every intermediate result first. The clustering page uses exactly this line.
- Read the official guides for the three ideas that cause most confusion: [the absolute basics](https://numpy.org/doc/stable/user/absolute_beginners.html), [indexing](https://numpy.org/doc/stable/user/basics.indexing.html) and [broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html).

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

What one array expression does for you, written out as loops:

```text
softmax of each row of m, with loops:
    for each row r of m:
        biggest = largest entry of r
        for each entry: e = exp(entry - biggest)
        total = sum of the e values
        for each entry: result = e / total

the same in NumPy:
    p = exp(m - m.max(axis=1, keepdims=True))      # broadcast: (rows, cols) - (rows, 1)
    p / p.sum(axis=1, keepdims=True)               # broadcast again
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""NumPy in one sitting: the array features this track uses most, each shown once."""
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
```

</div>
</div>

Output:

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

The program has one function per build, and each prints a labelled block. Cover the output with your hand and predict each line before you read it: the shapes especially. The last block computes the same thousand dot products with a loop and with one array expression and confirms they agree. Time the two yourself with `time.perf_counter()`: on a laptop the array version is hundreds of times faster.

## The NumPy features of this track

Every NumPy feature used on the way to your own GPT, and some from the later sections, with a link to the official documentation. "Build" is the build on this page that teaches it. "Used on" names some of the pages whose programs use it.

| Feature | In one line | Build | Used on | Official docs |
| --- | --- | --- | --- | --- |
| `np.array` | Make an array from nested lists. | 1 | Vectors, Matrices, Gradients and the Chain Rule, Probability, Averages and Spread, Entropy and Cross-Entropy, Softmax and Likelihood, The Gradient of a Layer | <https://numpy.org/doc/stable/reference/generated/numpy.array.html> |
| `.shape`, `.ndim`, `.size`, `.dtype` | Ask an array for its grid size, number of axes, item count and number type. | 1 | Matrices, The Gradient of a Layer, Rank and the SVD, Preparing Data, Support Vector Machines, Trees and Forests, Convolutional Networks, Embeddings | <https://numpy.org/doc/stable/reference/generated/numpy.ndarray.shape.html> |
| `np.zeros`, `np.ones`, `np.full` | Arrays filled with 0, 1 or a value you choose. | 1 | Probability, Softmax and Likelihood, The Gradient of a Layer, Linear Regression, Preparing Data, Logistic Regression, Support Vector Machines, Evaluating Models | <https://numpy.org/doc/stable/reference/generated/numpy.zeros.html> |
| `np.arange`, `np.linspace` | Counting numbers; evenly spaced points between two ends. | 1 | Probability, Averages and Spread, Support Vector Machines, Trees and Forests, LSTM and GRU, Sequence to Sequence, GANs, The Transformer | <https://numpy.org/doc/stable/reference/generated/numpy.arange.html> |
| `np.eye` | The identity matrix: ones on the diagonal, zeros elsewhere. | 1 | Softmax and Likelihood, The Gradient of a Layer, Rank and the SVD, Recurrent Networks, LSTM and GRU, Sequence to Sequence, Attention | <https://numpy.org/doc/stable/reference/generated/numpy.eye.html> |
| `.tolist()`, `.astype(type)` | Convert to plain Python lists; convert to another number type. | 1 | Matrices, The Gradient of a Layer, Rank and the SVD, Preparing Data, Trees and Forests, Clustering and PCA, Convolutional Networks | <https://numpy.org/doc/stable/reference/generated/numpy.ndarray.astype.html> |
| `a[i]`, `a[i, j]`, `a[:, j]`, `a[a:b]`, `a[::2]`, `a[-1]` | Indexing and slicing: one entry per axis inside the brackets. | 2 | every NumPy program | <https://numpy.org/doc/stable/user/basics.indexing.html> |
| `a[mask]` | Keep the entries where a True/False array is True. | 2 | Entropy and Cross-Entropy, Trees and Forests, Clustering and PCA, Interpretability and Safety | <https://numpy.org/doc/stable/user/basics.indexing.html#boolean-array-indexing> |
| `a[rows, cols]` with lists or arrays | Pick specific positions, for example one item from each row. | 2 | The Gradient of a Layer, Preparing Data, Clustering and PCA, LSTM and GRU, Sequence to Sequence, GANs, Sampling, Build a GPT | <https://numpy.org/doc/stable/user/basics.indexing.html#integer-array-indexing> |
| `.copy()` | An independent copy. A slice is a view onto the same memory. | 2 | Gradients and the Chain Rule, Recurrent Networks, LSTM and GRU, Sequence to Sequence, The Transformer, Build a GPT, Fine-Tuning and LoRA, Interpretability and Safety | <https://numpy.org/doc/stable/user/basics.copies.html> |
| `+ - * / **` between arrays | Arithmetic applied to every entry at once (elementwise). | 3 | every NumPy program | <https://numpy.org/doc/stable/user/absolute_beginners.html#basic-array-operations> |
| `np.exp`, `np.tanh` (and `np.log`, `np.sqrt`, `np.sin`, `np.cos`, `np.abs`, `np.log2`) | Ordinary maths functions applied to every entry. | 3 | Probability, Averages and Spread, Entropy and Cross-Entropy, Softmax and Likelihood, The Gradient of a Layer, Rank and the SVD, Learning from Data, Preparing Data | <https://numpy.org/doc/stable/reference/routines.math.html> |
| `np.maximum(a, b)` | The larger of two values, entry by entry. `np.maximum(0, x)` is ReLU. | 3 | Training in Practice, Embeddings, GANs, The Transformer, Build a GPT, Mixture of Experts, Efficient Inference, Interpretability and Safety | <https://numpy.org/doc/stable/reference/generated/numpy.maximum.html> |
| `np.where(cond, a, b)` | An if-else applied to every entry. | 3 | Trees and Forests, Evaluating Models, Training in Practice, Attention, The Transformer, Build a GPT, Base Model to Assistant, Mixture of Experts | <https://numpy.org/doc/stable/reference/generated/numpy.where.html> |
| `np.clip(x, low, high)` | Limit every entry to a range. | 3 | Training in Practice, Recurrent Networks, LSTM and GRU, Sequence to Sequence, Efficient Inference | <https://numpy.org/doc/stable/reference/generated/numpy.clip.html> |
| `np.round` | Round every entry, for printing. | 3 | Vectors, Matrices, Gradients and the Chain Rule, Averages and Spread, Softmax and Likelihood, The Gradient of a Layer, Rank and the SVD, Linear Regression | <https://numpy.org/doc/stable/reference/generated/numpy.round.html> |
| `.sum()`, `.mean()`, `.max()`, `.min()`, `.std()` with `axis=` | Reductions: squash an axis into one number per row or column. | 3 | Vectors, Probability, Averages and Spread, Entropy and Cross-Entropy, Softmax and Likelihood, The Gradient of a Layer, Rank and the SVD, Learning from Data | <https://numpy.org/doc/stable/reference/generated/numpy.sum.html> |
| `keepdims=True` | Keep the squashed axis as size 1 so the result still lines up with the original. | 3 | The Gradient of a Layer, Embeddings, LSTM and GRU, Sequence to Sequence, Attention, The Transformer, Build a GPT, Mixture of Experts | <https://numpy.org/doc/stable/reference/generated/numpy.sum.html> |
| `.argmax()`, `.argmin()` | The position of the largest or smallest entry. | 3 | The Gradient of a Layer, Clustering and PCA, Recurrent Networks, LSTM and GRU, Sequence to Sequence, GANs, Sampling, Build a GPT | <https://numpy.org/doc/stable/reference/generated/numpy.argmax.html> |
| Broadcasting | How arrays of different shapes combine: line shapes up from the right; sizes must match or be 1. | 4 | every NumPy program | <https://numpy.org/doc/stable/user/basics.broadcasting.html> |
| `a[:, None]`, `a[None, :]` | Insert an axis of size 1 so two arrays broadcast into a table. | 4 | Support Vector Machines, Clustering and PCA, Training in Practice, GANs, The Transformer, Base Model to Assistant, Mixture of Experts, Reasoning Models | <https://numpy.org/doc/stable/user/basics.indexing.html#dimensional-indexing-tools> |
| `.reshape`, `.ravel()` | Re-read the same numbers in a new grid; flatten to one row. | 5 | Convolutional Networks, The Transformer, Build a GPT, Reasoning Models | <https://numpy.org/doc/stable/reference/generated/numpy.reshape.html> |
| `.T`, `.transpose`, `np.swapaxes` | Swap rows and columns; reorder axes. | 5 | Matrices, The Gradient of a Layer, Rank and the SVD, Linear Regression, Preparing Data, Logistic Regression, Clustering and PCA, Training in Practice | <https://numpy.org/doc/stable/reference/generated/numpy.transpose.html> |
| `np.stack`, `np.vstack`, `np.hstack`, `np.column_stack` | Join arrays along a new axis, on top of each other, side by side, or as columns. | 5 | Rank and the SVD, Linear Regression, Preparing Data, Support Vector Machines, Clustering and PCA, Training in Practice, LSTM and GRU, Sequence to Sequence | <https://numpy.org/doc/stable/reference/generated/numpy.stack.html> |
| `a @ b` | Dot product and matrix product; on arrays with more axes, a product for every leading index. | 6 | Matrices, Gradients and the Chain Rule, Probability, The Gradient of a Layer, Rank and the SVD, Linear Regression, Preparing Data, Logistic Regression | <https://numpy.org/doc/stable/reference/generated/numpy.matmul.html> |
| `np.outer` | Every entry of one vector times every entry of another, as a table. | 6 | The Gradient of a Layer, Rank and the SVD, Recurrent Networks, Reasoning Models, Efficient Inference | <https://numpy.org/doc/stable/reference/generated/numpy.outer.html> |
| `np.linalg.norm` | The length of a vector. | 6 | Vectors, Gradients and the Chain Rule, Rank and the SVD, Support Vector Machines, Clustering and PCA, Embeddings, Recurrent Networks, GANs | <https://numpy.org/doc/stable/reference/generated/numpy.linalg.norm.html> |
| `np.linalg.svd` | Split a matrix into its strongest directions, strongest first. | 6 | Rank and the SVD, Clustering and PCA, Embeddings, Fine-Tuning and LoRA, Retrieval (RAG) | <https://numpy.org/doc/stable/reference/generated/numpy.linalg.svd.html> |
| `np.allclose` | Are two arrays equal up to rounding error? | 6 | The Gradient of a Layer, Rank and the SVD, The Transformer, The Modern Stack | <https://numpy.org/doc/stable/reference/generated/numpy.allclose.html> |
| `np.random.default_rng(seed)` | A random generator that gives the same numbers on every run. | 7 | Vectors, Matrices, Probability, Averages and Spread, The Gradient of a Layer, Rank and the SVD, Learning from Data, Preparing Data | <https://numpy.org/doc/stable/reference/random/generator.html> |
| `rng.normal`, `rng.uniform`, `rng.random` | Draw from a bell curve; evenly between two limits; evenly between 0 and 1. | 7 | Vectors, Matrices, Averages and Spread, The Gradient of a Layer, Rank and the SVD, Learning from Data, Preparing Data, Support Vector Machines | <https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.normal.html> |
| `rng.integers` | Draw whole numbers. | 7 | Averages and Spread, Preparing Data, Trees and Forests, Training in Practice, LSTM and GRU, Sequence to Sequence, GANs, Build a GPT | <https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.integers.html> |
| `rng.choice(n, p=...)` | Pick positions with given probabilities. This is sampling. | 7 | Probability, Preparing Data, Trees and Forests, Clustering and PCA, Sampling, Build a GPT, Efficient Inference | <https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.choice.html> |
| `rng.permutation` | A shuffled order. | 7 | Preparing Data, Training in Practice, Reasoning Models | <https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.permutation.html> |
| `np.argsort` | The positions that would sort an array. | 8 | Clustering and PCA, Sampling | <https://numpy.org/doc/stable/reference/generated/numpy.argsort.html> |
| `np.cumsum` | A running total. | 8 | Sampling, Reasoning Models | <https://numpy.org/doc/stable/reference/generated/numpy.cumsum.html> |
| `np.searchsorted` | Where a value would slot into a sorted array. | 8 | Sampling | <https://numpy.org/doc/stable/reference/generated/numpy.searchsorted.html> |
| `np.bincount`, `np.unique` | Count how often each whole number occurs; list the distinct values. | 8 | Probability, Trees and Forests, Clustering and PCA, GANs, Efficient Inference | <https://numpy.org/doc/stable/reference/generated/numpy.bincount.html> |

The features below are not part of the nine builds. Look here when you meet one of them in a program. The later sections, such as Monte Carlo, use still others, and the [NumPy reference](https://numpy.org/doc/stable/reference/) has them all.

| Feature | In one line | Used on | Official docs |
| --- | --- | --- | --- |
| `np.zeros_like`, `np.ones_like`, `np.empty_like` | A new array with the same shape as an existing one. | Gradients and the Chain Rule, The Gradient of a Layer, Recurrent Networks, LSTM and GRU, Sequence to Sequence, GANs, Sampling, Build a GPT | <https://numpy.org/doc/stable/reference/generated/numpy.zeros_like.html> |
| `np.concatenate` | Join arrays end to end along an existing axis (the general form of `vstack` and `hstack`). | Sequence to Sequence | <https://numpy.org/doc/stable/reference/generated/numpy.concatenate.html> |
| `np.append` | Add entries at the end of an array. The result is a new array. | Logistic Regression | <https://numpy.org/doc/stable/reference/generated/numpy.append.html> |
| `np.diag` | Build a matrix from a diagonal, or read the diagonal of a matrix. | Recurrent Networks, Attention, Efficient Inference | <https://numpy.org/doc/stable/reference/generated/numpy.diag.html> |
| `np.tri` | A triangle of ones: the causal mask that hides future tokens. | Attention, The Transformer, Build a GPT | <https://numpy.org/doc/stable/reference/generated/numpy.tri.html> |
| `np.triu_indices` | The positions above the diagonal, for "every pair once". | Interpretability and Safety | <https://numpy.org/doc/stable/reference/generated/numpy.triu_indices.html> |
| `np.inf`, `np.pi` | Infinity and pi as constants. | Softmax and Likelihood, Support Vector Machines, Training in Practice, GANs, Attention, The Transformer | <https://numpy.org/doc/stable/reference/constants.html> |
| `np.isfinite`, `np.isclose` | Entry by entry: is it a real number (not infinity or missing)? Are two values equal up to rounding? | Preparing Data, The Modern Stack | <https://numpy.org/doc/stable/reference/generated/numpy.isfinite.html> |
| `np.flatnonzero` | The positions where a condition holds. | Sequence to Sequence | <https://numpy.org/doc/stable/reference/generated/numpy.flatnonzero.html> |
| `np.median`, `np.percentile` | The middle value; the value below which a given share of the data falls. | Preparing Data, Evaluating LLMs | <https://numpy.org/doc/stable/reference/generated/numpy.percentile.html> |
| `.prod()`, `.all()` | Multiply all entries together; are all entries True? | Probability, Sequence to Sequence | <https://numpy.org/doc/stable/reference/generated/numpy.prod.html> |
| `np.sort` | A sorted copy of an array, along an axis if you name one. | Mixture of Experts | <https://numpy.org/doc/stable/reference/generated/numpy.sort.html> |
| `np.sign` | −1, 0 or +1 for each entry, by its sign. | Rank and the SVD, Mixture of Experts | <https://numpy.org/doc/stable/reference/generated/numpy.sign.html> |
| `np.nonzero` | The positions of the entries that are not zero (or are True). | Mixture of Experts | <https://numpy.org/doc/stable/reference/generated/numpy.nonzero.html> |
| `np.corrcoef` | How strongly two lists of numbers rise and fall together, from −1 to +1. | Interpretability and Safety | <https://numpy.org/doc/stable/reference/generated/numpy.corrcoef.html> |
| `np.linalg.inv` | The inverse of a square matrix: the matrix that undoes it. | Efficient Inference | <https://numpy.org/doc/stable/reference/generated/numpy.linalg.inv.html> |
| `np.linalg.solve` | Solve a system of linear equations, without computing the inverse. | Linear Regression | <https://numpy.org/doc/stable/reference/generated/numpy.linalg.solve.html> |
| `np.linalg.lstsq` | Solve a least-squares fit directly. | Linear Regression | <https://numpy.org/doc/stable/reference/generated/numpy.linalg.lstsq.html> |
| `np.linalg.qr` | Turn a random matrix into one whose columns are at right angles. | Recurrent Networks | <https://numpy.org/doc/stable/reference/generated/numpy.linalg.qr.html> |
| `np.polyfit`, `np.polyval` | Fit a polynomial to points; evaluate it. | Learning from Data | <https://numpy.org/doc/stable/reference/generated/numpy.polyfit.html> |
| `np.add.at(a, positions, values)` | Add into chosen positions, counting repeated positions every time. | Build a GPT | <https://numpy.org/doc/stable/reference/generated/numpy.ufunc.at.html> |
| `np.ndindex` | Every position in a grid, one at a time, for a loop that must visit each entry. | The Gradient of a Layer | <https://numpy.org/doc/stable/reference/generated/numpy.ndindex.html> |
| `np.linalg.matrix_rank` | How many independent patterns a matrix is made of. | Rank and the SVD | <https://numpy.org/doc/stable/reference/generated/numpy.linalg.matrix_rank.html> |
| `rng.binomial` | How many successes in n tries, each with the same chance. | Averages and Spread | <https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.binomial.html> |
| `np.errstate` | Silence overflow warnings in a block that is meant to blow up. | Preparing Data | <https://numpy.org/doc/stable/reference/generated/numpy.errstate.html> |
| `np.float32`, `np.float64`, `np.asarray` | Number types with 32 or 64 bits; convert to an array without copying if it already is one. | Build a GPT, Efficient Inference | <https://numpy.org/doc/stable/user/basics.types.html> |
| `np.ndarray`, `np.random.Generator` in type hints | The types of an array and of a generator, used only to annotate function signatures. | Vectors, Matrices, Gradients and the Chain Rule, Averages and Spread, Entropy and Cross-Entropy, Softmax and Likelihood, The Gradient of a Layer, Rank and the SVD | <https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html> |

Three official guides are worth reading in full after this page: [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html), [Indexing on ndarrays](https://numpy.org/doc/stable/user/basics.indexing.html) and [Broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html).

## Where it shows up

- **On the whole way to your own GPT.** The programs there use NumPy or the standard library and nothing else.
- **Underneath the tools used at work.** PyTorch tensors and JAX arrays copy NumPy's indexing, broadcasting and axis rules almost exactly, so most of this page transfers. (Some functions differ. In PyTorch `m.max(axis=1)` gives you the values and their positions, and a JAX array cannot be changed in place.) scikit-learn works on NumPy arrays, and pandas stores its numbers in them.
- **Science generally.** The NumPy paper ({% include paper.html id="harris-2020" compact=true %}) describes how one array library came to sit under most of scientific Python.

## Limits

- NumPy runs on the CPU and does not compute gradients. Training real models needs a framework that does both on a GPU; [Training in Practice](/ai/neural-networks/training-in-practice/) shows the same training loop in PyTorch, and [PyTorch](/ai/pytorch/) is a course of its own.
- Broadcasting hides mistakes: two shapes that happen to be compatible give an answer, not an error. Print shapes while building.
- A slice is a view. Forgetting `.copy()` is the classic silent bug.

## Check yourself

<details class="check">
<summary>What is the shape of <code>np.zeros((4, 3)).sum(axis=0)</code>? With <code>keepdims=True</code>?</summary>
<p><code>(3,)</code>, and <code>(1, 3)</code>.</p>
</details>

<details class="check">
<summary>Do the shapes <code>(5, 1)</code> and <code>(3,)</code> broadcast, and to what?</summary>
<p>Yes, to <code>(5, 3)</code>: lined up from the right, 1 against 3 stretches, and the missing size stretches to 5.</p>
</details>

<details class="check">
<summary><code>b = a[0]; b[0] = 7</code>. Has <code>a</code> changed?</summary>
<p>Yes. <code>b</code> is a view of <code>a</code>'s first row.</p>
</details>

<details class="check">
<summary>What is the shape of <code>A @ B</code> for <code>A</code> of shape <code>(8, 5, 16)</code> and <code>B</code> of shape <code>(16, 4)</code>?</summary>
<p><code>(8, 5, 4)</code>: <code>@</code> works on the last two axes.</p>
</details>
