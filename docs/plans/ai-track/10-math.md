# Section 1: the maths toolkit

Six short pages. The first, M0, is a NumPy primer that covers every NumPy
feature the track uses, so later pages never stop to explain a line of code.
The other five are not a maths course; they give the
reader five mental pictures that every later page relies on, each backed by a
program they can run. A reader who knows this material should be able to
confirm that in two minutes per page from the visual and the "Check yourself"
questions.

How to read a page spec in this plan: the prose under each heading is the
content, written close to final. The implementer turns it into a page using
the `concept` template, pastes the named program from `code/` into the Python
tab, builds the visual from its spec, and keeps the voice.

---

## M0. NumPy for this track

| Field | Value |
| --- | --- |
| URL | `/ai/math/numpy/` |
| Level, time | Beginner, 25 min |
| Builds on | none (Python lists, loops and functions) |
| Leads to | M1, M2, M3, and every page whose program uses NumPy |
| Program | `code/m0_numpy.py` |
| Visual | `shape-explorer` (tier 1) |
| Papers | in a sentence: `harris-2020` |
| Description | Every program in this track is written with NumPy and nothing else. This page teaches all of it that the track uses, in nine short builds, with a link to the official documentation for each feature. |

This page is a tool page, not a maths page. It comes first so that no later
page has to stop and explain a line of NumPy. Every later "Build it by hand"
section starts with a "Before you start" line that names the builds of this
page it relies on, so a reader can also come here on demand.

### The problem

A model is millions of numbers, and training one means doing the same
arithmetic to all of them, again and again. In plain Python that is a loop
inside a loop, and it is slow: the program at the end of this page computes a
thousand dot products with a loop and with one array expression, and the
array version is several hundred times faster. NumPy is the library that
makes the array version possible. Its difficulty is not the functions, which
are simple. It is keeping track of the **shape** of every array, the size of
its grid along each direction.

### Building the idea

The steps follow the nine builds of the walkthrough, one idea each. The
walkthrough has the code; the page text between the code blocks is below.

**Step 1: an array is a grid with a shape.** An **array** is a grid of
numbers of one type in one block of memory. Its shape is a tuple: `(2, 3)` is
two rows of three. Each direction of the grid is an **axis**; axis 0 runs
down the rows, axis 1 along the columns. Before reading any line of NumPy,
ask what shape goes in and what shape comes out.

**Step 2: indexing reaches inside.** One entry per axis inside the square
brackets. `:` means everything along that axis, `a:b` is a **slice**, and a
True/False array used as an index, a **mask**, keeps the True positions.
Warning with a demonstration: a slice is a **view**, a window onto the same
memory, so writing through it changes the original.

**Step 3: arithmetic applies to every entry.** `x * 2 + 1` and `np.exp(x)`
work **elementwise**: on every entry at once, with no loop. A **reduction**
such as `sum` or `mean` squashes one axis away; `axis=` says which.

**Step 4: broadcasting.** When two shapes differ, NumPy stretches the smaller
array, without copying it, until they match. That is **broadcasting**. The
rule: line the two shapes up from the right; each pair of sizes must be
equal, or one of them must be 1 or missing. `(2, 3) + (3,)` works; `(2, 3) -
(2,)` does not, which is why reductions take `keepdims=True`. Show softmax as
the worked example: one broadcast subtraction and one broadcast division.

**Step 5: the same numbers in a different shape.** `reshape` re-reads the
numbers in a new grid; transpose swaps axes; the stacking functions glue
arrays together. A batch of sequences is stored with three axes: (batch, time
steps, features).

**Step 6: the dot product and `@`.** Multiply matching entries and add them
up. The shape rule for `@` is `(rows, k) @ (k, cols) → (rows, cols)`. M1
explains what the operation means; here the reader only learns to predict the
shape.

**Step 7: randomness you can repeat.** All random numbers come from one
**seeded generator**, `np.random.default_rng(0)`, so every program prints the
same output on every run. The number that fixes the stream is the **seed**.

**Step 8: sorting, ranking and counting.** `argsort` returns positions, not
values. With `cumsum` and `searchsorted` it implements "the smallest set of
words covering 80% of the probability" on the sampling page.

**Step 9: why arrays and not loops.** Replacing a Python loop with an array
expression is called **vectorising**. The two give the same numbers; the
array version runs in compiled code.

### Pseudocode

The Pseudocode tab on this page shows what one array expression means as
plain loops, so the reader can see what NumPy is doing for them.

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

### Every NumPy feature the track uses

The page ends with this reference table, and each row links to the official
documentation. "Build" is the build of this page's walkthrough that teaches
the feature. "Used on" comes from a scan of the 45 programs in `code/`.

| Feature | In one line | Build | Used on | Official docs |
| --- | --- | --- | --- | --- |
| `np.array` | Make an array from nested lists. | 1 | M1, M3, M4, L2, D1, L3, L4, L6 and 6 more | <https://numpy.org/doc/stable/reference/generated/numpy.array.html> |
| `.shape`, `.ndim`, `.size`, `.dtype` | Ask an array for its grid size, number of axes, item count and number type. | 1 | M1, D1, L4, L5, N4, N5, N6, N7 and 7 more | <https://numpy.org/doc/stable/reference/generated/numpy.ndarray.shape.html> |
| `np.zeros`, `np.ones`, `np.full` | Arrays filled with 0, 1 or a value you choose. | 1 | M1, M3, L2, D1, L3, L4, L7, N1 and 10 more | <https://numpy.org/doc/stable/reference/generated/numpy.zeros.html> |
| `np.arange`, `np.linspace` | Counting numbers; evenly spaced points between two ends. | 1 | M3, L4, L5, N7, N8, N9, T4, T6 and 2 more | <https://numpy.org/doc/stable/reference/generated/numpy.arange.html> |
| `np.eye` | The identity matrix: ones on the diagonal, zeros elsewhere. | 1 | N6, N7, N8, T3 | <https://numpy.org/doc/stable/reference/generated/numpy.eye.html> |
| `.tolist()`, `.astype(type)` | Convert to plain Python lists; convert to another number type. | 1 | D1, L5, L6, N1, N4, N8, T3, F2, F5 | <https://numpy.org/doc/stable/reference/generated/numpy.ndarray.astype.html> |
| `a[i]`, `a[i, j]`, `a[:, j]`, `a[a:b]`, `a[::2]`, `a[-1]` | Indexing and slicing: one entry per axis inside the brackets. | 2 | every NumPy program | <https://numpy.org/doc/stable/user/basics.indexing.html> |
| `a[mask]` | Keep the entries where a True/False array is True. | 2 | M4, L5, L6, F6 | <https://numpy.org/doc/stable/user/basics.indexing.html#boolean-array-indexing> |
| `a[rows, cols]` with lists or arrays | Pick specific positions, for example one item from each row. | 2 | D1, L6, N7, N8, N9, T5, T6, G6, F4 | <https://numpy.org/doc/stable/user/basics.indexing.html#integer-array-indexing> |
| `.copy()` | An independent copy. A slice is a view onto the same memory. | 2 | N6, N7, N8, T4, T6 | <https://numpy.org/doc/stable/user/basics.copies.html> |
| `+ - * / **` between arrays | Arithmetic applied to every entry at once (elementwise). | 3 | every NumPy program | <https://numpy.org/doc/stable/user/absolute_beginners.html#basic-array-operations> |
| `np.exp`, `np.tanh` (and `np.log`, `np.sqrt`, `np.sin`, `np.cos`, `np.abs`, `np.log2`) | Ordinary maths functions applied to every entry. | 3 | M3, M4, L1, D1, L3, L4, L5, N3 and 15 more | <https://numpy.org/doc/stable/reference/routines.math.html> |
| `np.maximum(a, b)` | The larger of two values, entry by entry. `np.maximum(0, x)` is ReLU. | 3 | N3, N5, N9, T4, T6, F2 | <https://numpy.org/doc/stable/reference/generated/numpy.maximum.html> |
| `np.where(cond, a, b)` | An if-else applied to every entry. | 3 | L5, L7, N3, T3, T4, T6, F6 | <https://numpy.org/doc/stable/reference/generated/numpy.where.html> |
| `np.clip(x, low, high)` | Limit every entry to a range. | 3 | N3, N6, N7, N8 | <https://numpy.org/doc/stable/reference/generated/numpy.clip.html> |
| `np.round` | Round every entry, for printing. | 3 | M1, L2, D1, L3, L6, T3, F2, F5 | <https://numpy.org/doc/stable/reference/generated/numpy.round.html> |
| `.sum()`, `.mean()`, `.max()`, `.min()`, `.std()` with `axis=` | Reductions: squash an axis into one number per row or column. | 3 | M3, M4, L1, L2, D1, L3, L4, L5 and 20 more | <https://numpy.org/doc/stable/reference/generated/numpy.sum.html> |
| `keepdims=True` | Keep the squashed axis as size 1 so the result still lines up with the original. | 3 | N5, N7, N8, T3, T4, T6, F4, F5, F6 | <https://numpy.org/doc/stable/reference/generated/numpy.sum.html> |
| `.argmax()`, `.argmin()` | The position of the largest or smallest entry. | 3 | L6, N6, N7, N8, N9, T5, T6 | <https://numpy.org/doc/stable/reference/generated/numpy.argmax.html> |
| Broadcasting | How arrays of different shapes combine: line shapes up from the right; sizes must match or be 1. | 4 | every NumPy program | <https://numpy.org/doc/stable/user/basics.broadcasting.html> |
| `a[:, None]`, `a[None, :]` | Insert an axis of size 1 so two arrays broadcast into a table. | 4 | L4, L6, N3, N9, T4 | <https://numpy.org/doc/stable/user/basics.indexing.html#dimensional-indexing-tools> |
| `.reshape`, `.ravel()` | Re-read the same numbers in a new grid; flatten to one row. | 5 | N4, T4, T6, F2, F4 | <https://numpy.org/doc/stable/reference/generated/numpy.reshape.html> |
| `.T`, `.transpose`, `np.swapaxes` | Swap rows and columns; reorder axes. | 5 | L2, D1, L3, L6, N3, N6, N7, N8 and 8 more | <https://numpy.org/doc/stable/reference/generated/numpy.transpose.html> |
| `np.stack`, `np.vstack`, `np.hstack`, `np.column_stack` | Join arrays along a new axis, on top of each other, side by side, or as columns. | 5 | M1, L2, D1, L4, L6, N3, N7, N8 and 2 more | <https://numpy.org/doc/stable/reference/generated/numpy.stack.html> |
| `a @ b` | Dot product and matrix product; on arrays with more axes, a product for every leading index. | 6 | M1, M3, L2, D1, L3, L4, L6, N1 and 15 more | <https://numpy.org/doc/stable/reference/generated/numpy.matmul.html> |
| `np.outer` | Every entry of one vector times every entry of another, as a table. | 6 | N6, F6 | <https://numpy.org/doc/stable/reference/generated/numpy.outer.html> |
| `np.linalg.norm` | The length of a vector. | 6 | M1, L4, L6, N5, N6, N9, F4, F5, F6 | <https://numpy.org/doc/stable/reference/generated/numpy.linalg.norm.html> |
| `np.linalg.svd` | Split a matrix into its strongest directions, strongest first. | 6 | L6, N5 | <https://numpy.org/doc/stable/reference/generated/numpy.linalg.svd.html> |
| `np.allclose` | Are two arrays equal up to rounding error? | 6 | T4, F1 | <https://numpy.org/doc/stable/reference/generated/numpy.allclose.html> |
| `np.random.default_rng(seed)` | A random generator that gives the same numbers on every run. | 7 | M3, L1, D1, L4, L5, L6, L7, N3 and 14 more | <https://numpy.org/doc/stable/reference/random/generator.html> |
| `rng.normal`, `rng.uniform`, `rng.random` | Draw from a bell curve; evenly between two limits; evenly between 0 and 1. | 7 | L1, D1, L4, L5, L6, L7, N3, N6 and 12 more | <https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.normal.html> |
| `rng.integers` | Draw whole numbers. | 7 | D1, L5, N3, N7, N8, N9, T6, G6 | <https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.integers.html> |
| `rng.choice(n, p=...)` | Pick positions with given probabilities. This is sampling. | 7 | M3, D1, L5, L6, T5, T6 | <https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.choice.html> |
| `rng.permutation` | A shuffled order. | 7 | D1, N3 | <https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.permutation.html> |
| `np.argsort` | The positions that would sort an array. | 8 | L6, T5, F2 | <https://numpy.org/doc/stable/reference/generated/numpy.argsort.html> |
| `np.cumsum` | A running total. | 8 | T5 | <https://numpy.org/doc/stable/reference/generated/numpy.cumsum.html> |
| `np.searchsorted` | Where a value would slot into a sorted array. | 8 | T5 | <https://numpy.org/doc/stable/reference/generated/numpy.searchsorted.html> |
| `np.bincount`, `np.unique` | Count how often each whole number occurs; list the distinct values. | 8 | M3, L5, L6, N9, F2 | <https://numpy.org/doc/stable/reference/generated/numpy.bincount.html> |

Seventeen more features appear on only a few pages. They are not part of the
nine builds. Each is explained in a sentence on the page that uses it (in
that page's "Build it by hand" section) and listed here so the primer is
complete.

| Feature | In one line | Used on | Official docs |
| --- | --- | --- | --- |
| `np.zeros_like`, `np.ones_like`, `np.empty_like` | A new array with the same shape as an existing one. | N6, N7, N8, N9, T5, T6, F1, F2 | <https://numpy.org/doc/stable/reference/generated/numpy.zeros_like.html> |
| `np.concatenate` | Join arrays end to end along an existing axis (the general form of `vstack` and `hstack`). | N8 | <https://numpy.org/doc/stable/reference/generated/numpy.concatenate.html> |
| `np.diag` | Build a matrix from a diagonal, or read the diagonal of a matrix. | N6, T3 | <https://numpy.org/doc/stable/reference/generated/numpy.diag.html> |
| `np.tri` | A triangle of ones: the causal mask that hides future tokens. | T3, T4, T6 | <https://numpy.org/doc/stable/reference/generated/numpy.tri.html> |
| `np.triu_indices` | The positions above the diagonal, for "every pair once". | F6 | <https://numpy.org/doc/stable/reference/generated/numpy.triu_indices.html> |
| `np.inf`, `np.pi` | Infinity and pi as constants. | L4, N3, N9, T3, T4 | <https://numpy.org/doc/stable/reference/constants.html> |
| `np.isfinite`, `np.isclose` | Entry by entry: is it a real number (not infinity or missing)? Are two values equal up to rounding? | D1, F1 | <https://numpy.org/doc/stable/reference/generated/numpy.isfinite.html> |
| `np.flatnonzero` | The positions where a condition holds. | N8 | <https://numpy.org/doc/stable/reference/generated/numpy.flatnonzero.html> |
| `np.median`, `np.percentile` | The middle value; the value below which a given share of the data falls. | D1, G6 | <https://numpy.org/doc/stable/reference/generated/numpy.percentile.html> |
| `.prod()`, `.all()` | Multiply all entries together; are all entries True? | M3, N8 | <https://numpy.org/doc/stable/reference/generated/numpy.prod.html> |
| `np.linalg.lstsq` | Solve a least-squares fit directly. | L2 | <https://numpy.org/doc/stable/reference/generated/numpy.linalg.lstsq.html> |
| `np.linalg.qr` | Turn a random matrix into one whose columns are at right angles. | N6 | <https://numpy.org/doc/stable/reference/generated/numpy.linalg.qr.html> |
| `np.polyfit`, `np.polyval` | Fit a polynomial to points; evaluate it. | L1 | <https://numpy.org/doc/stable/reference/generated/numpy.polyfit.html> |
| `np.add.at(a, positions, values)` | Add into chosen positions, counting repeated positions every time. | T6 | <https://numpy.org/doc/stable/reference/generated/numpy.ufunc.at.html> |
| `np.errstate` | Silence overflow warnings in a block that is meant to blow up. | D1 | <https://numpy.org/doc/stable/reference/generated/numpy.errstate.html> |
| `np.float32`, `np.float64`, `np.asarray` | Number types with 32 or 64 bits; convert to an array without copying if it already is one. | T6, F5 | <https://numpy.org/doc/stable/user/basics.types.html> |
| `np.ndarray`, `np.random.Generator` in type hints | The types of an array and of a generator, used only to annotate function signatures. | M1, M4, L1, D1, L3, L4, L5, L6 and 17 more | <https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html> |

Three official guides are worth reading in full after this page:
[NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html),
[Indexing on ndarrays](https://numpy.org/doc/stable/user/basics.indexing.html) and
[Broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html).

Notes for the implementer:

- The two tables hold 54 distinct links. I opened twelve of them while
  writing this plan, at least one of each kind (a function page, an array
  attribute, a generator method, a user guide and its section anchors, the
  constants page), and all resolved to the NumPy 2.5 manual. The rest follow
  the same URL patterns and were not opened. The site's link checker (lychee)
  runs on the built page; fix any link it reports.
- Add a validator rule: every `np.` name used in a program under `ai/` must
  appear in this page's table. `scripts/numpy_features.py` (to write) scans
  the programs the way the planning scan did and fails on a name the table
  lacks, so the primer cannot fall behind the track.
- The NumPy paper (`harris-2020`) gets one sentence under "Where it shows
  up", not a card.

### Try it yourself: `shape-explorer`

Stage 720×360, two modes. Arrays are drawn as grids of `cell` primitives with
their shape written above.

- **Broadcast mode.** Two fields choose the shapes of `a` and `b` from short
  lists (`(2, 3)`, `(3,)`, `(2, 1)`, `(1, 3)`, `(2,)`, `()`). Frames line the
  two shapes up from the right, compare each pair of sizes, stretch the 1s
  (the copied cells fade in), and show `a + b` with real numbers. When the
  shapes do not fit, the offending pair turns rose and the caption gives
  NumPy's actual error text and the fix.
- **Reduce mode.** A `(3, 4)` grid. Fields: operation (sum, mean, max,
  argmax), axis (0, 1, none), keepdims (on, off). Frames sweep along the
  chosen axis, collapsing it, and show the result's shape.
- Panel: the two input shapes and the output shape.

Things to try: add `(2, 3)` and `(2,)` and read the error; fix it by choosing
`(2, 1)`; subtract each row's mean from a grid using reduce mode with
keepdims on, then turn keepdims off and predict what breaks.

### Build it by hand

The full section is written out in
[build-by-hand/m0-numpy.md](build-by-hand/m0-numpy.md) and goes on the page as
it stands, between "Try it yourself" and "In code". Every code fragment in it
is cut from this page's program.

- **The reader ends with:** one file that uses every NumPy feature the rest of
  the track relies on, and the habit of asking "what shape is this?" before
  every line.
- **Before starting:** Python lists, loops and functions. Install NumPy with
  `pip install numpy`. Type each build into one file and call it from the
  bottom of the file as you go.
- **The builds:**
  1. An array and its shape
  2. Reaching inside: indexing and slicing
  3. Arithmetic on whole arrays
  4. Broadcasting
  5. Changing shape without changing data
  6. Dot products and matrix products
  7. Randomness you can repeat
  8. Sorting, ranking and counting
  9. Why arrays and not loops
- **Check it:** the program's full output, then one deliberate bug
  (`(m - m.mean(axis=1, keepdims=True)).tolist()` becomes
  `(m - m.mean(axis=1)).tolist()`) with the output it really produces.
- **Take it further:** 3 exercises.

### In code

`m0_numpy.py` has one function per build and prints one labelled block for
each. The reader is asked to cover the output and predict each line.

### Where it shows up

- **Everywhere in this track.** All 45 programs use NumPy or the standard
  library and nothing else.
- **Underneath the tools used at work.** PyTorch tensors and JAX arrays copy
  NumPy's indexing, broadcasting and axis rules almost exactly, so everything
  on this page transfers. pandas and scikit-learn store their data in NumPy
  arrays.
- **Science generally.** The NumPy paper (`harris-2020`) describes how one
  array library came to sit under most of scientific Python.

### Limits

- NumPy runs on one CPU and does not compute gradients. Training real models
  needs a framework that does both on a GPU; pages from N3 onward show the
  matching PyTorch fragment.
- Broadcasting hides mistakes: two shapes that happen to be compatible give
  an answer, not an error. Print shapes while building.
- A slice is a view. Forgetting `.copy()` is the classic silent bug.

### Check yourself

- *What is the shape of `np.zeros((4, 3)).sum(axis=0)`? With `keepdims=True`?*
  `(3,)`, and `(1, 3)`.
- *Do the shapes `(5, 1)` and `(3,)` broadcast, and to what?* Yes, to
  `(5, 3)`: lined up from the right, 1 against 3 stretches, and the missing
  size stretches to 5.
- *`b = a[0]; b[0] = 7`. Has `a` changed?* Yes. `b` is a view of `a`'s first
  row.
- *What is the shape of `A @ B` for `A` of shape `(8, 5, 16)` and `B` of
  shape `(16, 4)`?* `(8, 5, 4)`: `@` works on the last two axes.

---

## M1. Vectors and matrices

| Field | Value |
| --- | --- |
| URL | `/ai/math/vectors-and-matrices/` |
| Level, time | Beginner, 15 min |
| Builds on | nothing |
| Leads to | L1, N5, T3 |
| Program | `code/m1_vectors.py` |
| Visual | `vector-playground` (tier 1) |
| Description | Turn things into lists of numbers, measure how alike two of them are, and transform them all at once. These three moves are most of what a neural network does. |

### The problem

A streaming service has to answer "which film is most like the ones this
person enjoys?" Films are not numbers, and "like" is not an operation a
computer has. Machine learning's first trick is to make both true: describe
each thing as a list of numbers, so that "similar" becomes arithmetic.

### Building the idea

**Step 1: a vector is a thing described by numbers.** Score every film on
three scales, action, romance and comedy, from 0 to 1. *Mad Max* is
`[0.9, 0.1, 0.1]`. That list is a vector. With two numbers you can draw it as
an arrow on paper; with three, an arrow in a room; with 768, you cannot draw
it, but every rule stays the same. The count of numbers is the vector's
**dimension**.

**Step 2: the dot product measures agreement.** Multiply the matching entries
of two vectors and add the results. If you like action (0.8) and the film has
action (0.9), that pair contributes a lot. If you ignore romance (0.0), the
film's romance score contributes nothing. One number comes out: large when the
two vectors point the same way, zero when they have nothing in common,
negative when they oppose. A neuron, an attention score and a search over
embeddings are all dot products.

**Step 3: cosine similarity ignores length.** A film scored `[1.0, 0.1, 0.0]`
wins dot products partly because its numbers are bigger. Divide the dot
product by both vectors' lengths and only direction remains: 1 means the same
direction, 0 unrelated, −1 opposite. In the program, *Mad Max* has the smaller
dot product but the higher cosine: it matches your taste's *shape* better.

**Step 4: a matrix is a stack of vectors, and multiplying by it does many dot
products at once.** Stack the three films as rows. Matrix times your taste
vector gives three scores in one operation. That is the whole reason GPUs
matter: a matrix product is millions of dot products done in parallel.

**Step 5: a matrix is also a machine that moves points.** Multiply every point
in the plane by the same 2×2 matrix and the whole plane rotates, stretches or
shears. A neural network layer is exactly this, followed by a bend (Step 3 of
page N1). "Learning" means finding the matrix.

**Step 6: shapes are the type system.** A `(rows, k)` matrix times a `(k,
cols)` matrix gives `(rows, cols)`; the inner numbers must match. Most bugs in
ML code are shape bugs. Read shapes aloud when you read code: "5 tokens by 16
numbers, times 16 by 16, gives 5 by 16."

### Pseudocode

```text
dot(a, b):
    total = 0
    for i in 0 .. length(a) - 1:
        total = total + a[i] * b[i]
    return total

cosine(a, b):
    return dot(a, b) / (length_of(a) * length_of(b))

matrix_times_vector(M, v):
    return [dot(row, v) for each row in M]
```

### Try it yourself: `vector-playground`

Stage 640×360. Left: a 2D plane with axes, two arrows `a` (amber) and `b`
(rose) from the origin. Right: a panel with `a · b`, `|a|`, `|b|`, cosine, and
the angle.

- Fields: `ax, ay, bx, by` as `range` sliders (−3 to 3, step 0.1, live), and a
  `mode` select: "Dot product" or "Matrix as a machine".
- Dot-product mode: as sliders move, draw the projection of `b` onto `a` as a
  dashed line and a shaded bar whose length is the dot product. Caption states
  the sign in words: "b points mostly along a, so the dot product is positive
  (4.2)."
- Matrix mode: a 2×2 matrix with four sliders and presets (Rotate 90°, Stretch
  x, Shear, Flip, Squash to a line). A faint grid of dots and a unit square
  are drawn; pressing Play tweens every dot from `p` to `M p`. The squash
  preset shows information being lost (the square becomes a line), which sets
  up "dimension reduction" later.
- Things to try: make the dot product exactly 0 (perpendicular); double `b`
  and watch the dot product double while cosine stays put; find a matrix that
  undoes the shear.

### Build it by hand

The full section is written out in
[build-by-hand/m1-vectors.md](build-by-hand/m1-vectors.md) and goes on the
page as it stands, between "Try it yourself" and "In code". Every code
fragment in it is cut from this page's program.

- **The reader ends with:** a film recommender in thirty lines that scores
  films against your taste with a dot product, then the same scores from one
  matrix product.
- **Before starting:** [NumPy for this track](build-by-hand/m0-numpy.md),
  builds 1 and 6.
- **The builds:**
  1. Describe things as vectors
  2. Measure agreement with a dot product
  3. Stack the vectors into a matrix
  4. A matrix is also a function
  5. Make the shapes line up
- **Check it:** the program's full output, then one deliberate bug
  (`A, B = np.ones((2, 3)), np.ones((3, 4))` becomes
  `A, B = np.ones((2, 3)), np.ones((4, 3))`) with the output it really
  produces.
- **Take it further:** 4 exercises.

### In code

`m1_vectors.py` prints dot and cosine for three films, the same scores from
one matrix product, a 90° rotation of `[1, 0]`, and the shape of a `(2, 3)` by
`(3, 4)` product. Point out in the text: the matrix line `M @ you` replaces
the loop, and `@` is Python's matrix-multiply operator.

### Where it shows up

- **Embeddings.** Words, images and users become vectors; "similar" is cosine
  (page N5). Vector databases are indexes over dot products.
- **Every neural network layer** is `output = bend(W @ input + b)`.
- **Attention** scores each pair of tokens with a dot product (page T3).
- **Recommenders and search** rank by dot product between a query vector and
  item vectors.

### Limits

- A hand-made vector is only as good as the scales you chose. The point of
  deep learning is that the network *learns* the scales.
- In high dimensions intuition from 2D drawings misleads: almost all random
  vectors are nearly perpendicular. Page F6 uses this.
- Dot products mix direction and length; decide which you mean.

### Check yourself

- *Two vectors have a dot product of 0. What does that say about them?* They
  share nothing along any scale that matters to both: they are perpendicular.
  Knowing one tells you nothing about the other.
- *You double every number in a film's vector. What happens to its dot product
  with your taste, and to its cosine?* The dot product doubles; the cosine does
  not change, because direction is unchanged.
- *A layer has a weight matrix of shape (768, 3072). What goes in and what
  comes out?* With the row-vector convention used on this site (`x @ W`), a
  768-number vector goes in and a 3072-number vector comes out.
- *Why does squashing the plane onto a line lose information?* Many different
  points land on the same spot, so you cannot tell afterwards which one you
  started from.

---

## M2. Derivatives and gradients

| Field | Value |
| --- | --- |
| URL | `/ai/math/derivatives-and-gradients/` |
| Level, time | Beginner, 15 min |
| Builds on | nothing |
| Leads to | M5, N2 |
| Program | `code/m2_gradients.py` |
| Visual | `slope-explorer` (tier 1) |
| Description | A derivative answers "if I nudge this input, how much does the output move?" A gradient asks that for every input at once, and the chain rule carries the answer through a pipeline. |

### The problem

You have a machine with a million dials and one gauge that reads "error". You
want the error lower. Trying each dial in turn, a million tries per
improvement, is hopeless. You need to know, for every dial at once, which way
to turn it and how much it matters. That is what a gradient gives you.

### Building the idea

**Step 1: a derivative is a slope you can measure by nudging.** Take `f(x) =
x²` at `x = 3`. Nudge `x` to 3.001; `f` moves from 9 to 9.006. Output moved
six times as far as the input: the slope is 6. No formula needed, just
"change in output divided by change in input, for a tiny change". Calculus is
the shortcut that gives the answer (`2x`) without nudging.

**Step 2: the sign says which way, the size says how much.** Slope +6: raising
`x` raises `f`, strongly. Slope −0.1: raising `x` lowers `f`, weakly. Slope 0:
you are at a flat spot, possibly the bottom.

**Step 3: with many inputs, take one slope per input.** For `loss(w, b)`,
nudge `w` alone and record the slope, then `b` alone. The list of slopes
`(−6, 4)` is the **gradient**. It is a vector, and it points in the direction
that increases the loss fastest. Walk the opposite way to go downhill. (Page
M5 does the walking.)

**Step 4: the chain rule: slopes multiply through a pipeline.** If `x` feeds
`f`, and `f`'s output feeds `g`, then nudging `x` moves `f`'s output by
"slope of f", and that moves `g`'s output by "slope of g". The total effect is
the product. A gear train is the right picture: gear ratios multiply. A neural
network is a long pipeline, and backpropagation (page N2) is this rule applied
carefully, once per gear.

**Step 5: you never do this by hand.** Software differentiates for you. What
you need is the picture: every number in a model has a slope attached that
says how the error would change if that number moved.

### Pseudocode

```text
slope(f, x):
    h = a very small number
    return (f(x + h) - f(x - h)) / (2 * h)

gradient(f, inputs):
    for each input i:
        g[i] = slope of f when only input i is nudged
    return g

chain_rule(slope_of_outer, slope_of_inner):
    return slope_of_outer * slope_of_inner
```

### Try it yourself: `slope-explorer`

Stage 640×360, three modes.

- **Curve.** Plot of `f(x)` (select: `x²`, `sin x`, a bumpy curve). A `range`
  slider moves a point along it; the tangent line is drawn through the point
  and a panel shows the slope. A second slider, "nudge size", shrinks a
  secant triangle (rise over run) toward the tangent so the reader sees the
  nudge estimate converge.
- **Two dials.** A contour map of the bowl from the program (`plot` helper
  plus `path` contours). Click anywhere (or use two sliders): an arrow shows
  the gradient (uphill, rose) and its opposite (downhill, teal). Panel shows
  both partial slopes.
- **Pipeline.** Three boxes `x → [×3 + 1] → [sin] → y` with the value on each
  wire. Stepping forward fills values left to right; stepping on fills slopes
  right to left, each labelled with its local slope and the running product.

Things to try: find where the slope is zero on each curve; on the contour map,
notice the arrow is always perpendicular to the contour line; in the pipeline,
change `x` and predict the final slope before stepping.

### Build it by hand

The full section is written out in
[build-by-hand/m2-gradients.md](build-by-hand/m2-gradients.md) and goes on the
page as it stands, between "Try it yourself" and "In code". Every code
fragment in it is cut from this page's program.

- **The reader ends with:** a function that measures any slope by nudging, and
  a hand-computed gradient and chain rule that it confirms.
- **The builds:**
  1. Measure a slope by nudging
  2. A loss with two inputs
  3. Check the hand-derived gradient
  4. The chain rule
- **Check it:** the program's full output, then one deliberate bug
  (`return 2 * (w - 3), 4 * (b + 1)` becomes
  `return 2 * (w - 3), 2 * (b + 1)`) with the output it really produces.
- **Take it further:** 3 exercises.

### In code

`m2_gradients.py` checks three facts by nudging: the slope of `x²` at 3 is 6,
the gradient of the bowl at `(0, 0)` is `(−6, 4)`, and the chain rule matches
a direct nudge to four decimal places.

### Where it shows up

- **Training anything.** Every learning algorithm on this track after page L2
  computes a gradient and steps against it.
- **Automatic differentiation** in PyTorch, JAX and TensorFlow is the chain
  rule run by the framework (page N2 builds a tiny one).
- **Sensitivity analysis and saliency maps:** "which input pixels would change
  the output most?" is a gradient with respect to the input.

### Limits

- A gradient is local. It tells you about the slope under your feet, not about
  the valley on the other side of the hill.
- Flat regions give gradients near zero, so learning stalls even when the
  answer is still wrong. This is the vanishing-gradient problem of page N6.
- Functions with jumps (a step function) have no useful slope. Page N1 shows
  why this forced neural networks to switch to smooth activations.

### Check yourself

- *The slope of the loss with respect to a weight is −2. Should you increase
  or decrease the weight?* Increase it: a negative slope means the loss falls
  as the weight rises.
- *A pipeline has three stages with slopes 0.5, 0.5 and 0.5. What is the slope
  end to end, and what happens with 50 such stages?* 0.125; with 50 stages it
  is about 10⁻¹⁵, effectively zero. Long chains of small slopes vanish.
- *Why estimate a slope with `(f(x+h) − f(x−h)) / 2h` instead of trusting the
  formula?* As a test. If your hand-derived gradient disagrees with the nudge
  estimate, the formula is wrong. Frameworks call this a gradient check.

---

## M3. Probability

| Field | Value |
| --- | --- |
| URL | `/ai/math/probability/` |
| Level, time | Beginner, 15 min |
| Builds on | nothing |
| Leads to | M4, T1 |
| Program | `code/m3_probability.py` |
| Visual | `probability-sampler` (tier 1) |
| Description | Models do not output answers, they output how sure they are of each possible answer. Learn to read a distribution, update it with evidence, average over it and sample from it. |

### The problem

Ask a language model to continue "the cat sat on the" and it does not reply
"mat". Internally it replies: mat 60%, sofa 25%, dog 10%, moon 5%. Everything
it does next, and everything about how it was trained, is phrased in terms of
that list. To follow the rest of the track you need four operations on such a
list.

### Building the idea

**Step 1: a distribution is a list of non-negative numbers that sum to 1.**
One number per possible outcome. That is all. A classifier outputs one over
classes; a language model outputs one over its whole vocabulary, around
100,000 entries, at every step.

**Step 2: conditional probability means "given what I already know".** `P(mat
| the cat sat on the)` is read "probability of mat, given the words so far".
Change the given and the whole distribution changes. A language model is a
function from context to distribution, nothing more.

**Step 3: Bayes' rule turns evidence into an updated belief.** A test for a
rare condition (1 in 1,000 people) is 99% accurate. You test positive. The
chance you are ill is about 9%, not 99%. Picture 100,000 people: 100 are ill
and 99 of them test positive; 99,900 are healthy and 999 of them test positive
too. Of 1,098 positives, 99 are real. Rare things stay unlikely even after
good evidence; the prior matters. The program computes this in three lines.

**Step 4: expectation is the long-run average.** Weight each outcome by its
probability and add: a fair die averages 3.5. A "loss" in machine learning is
always an expectation: the average error over all the examples you might see.

**Step 5: sampling means drawing an outcome in proportion to its
probability.** Draw from the next-word distribution 10,000 times and "mat"
comes up about 6,000 times. Generation is sampling, repeated (page T5).

**Step 6: multiply probabilities of independent steps; in practice, add their
logs.** A sentence's probability is the product of its words' probabilities,
and products of many small numbers underflow to zero. Logs turn the product
into a sum and keep the numbers manageable. This is why you will see "log
probability" everywhere.

### Pseudocode

```text
bayes(prior, hit_rate, false_alarm_rate):
    true_positives  = hit_rate * prior
    false_positives = false_alarm_rate * (1 - prior)
    return true_positives / (true_positives + false_positives)

expectation(values, probabilities):
    return sum of value * probability over all outcomes

sample(outcomes, probabilities):
    r = random number between 0 and 1
    walk through outcomes, subtracting each probability from r
    return the outcome where r drops below 0
```

### Try it yourself: `probability-sampler`

Stage 640×340, two modes.

- **Sampling.** Top: bars for four words with editable probabilities (four
  `range` sliders that renormalise to sum to 1). Bottom: an empty histogram.
  "Draw 1", "Draw 10", "Draw 1000" actions drop tokens into the histogram
  (seeded RNG); with few draws the histogram is ragged, with many it matches
  the bars. Panel: draws so far, largest gap between target and observed.
- **Bayes.** A 50×20 grid of 1,000 dots, one person each. Sliders: how common
  the condition is, hit rate, false-alarm rate. Frames: colour the ill (rose),
  then mark everyone who tests positive (amber ring), then fade everyone else.
  The caption counts: "10 positives are ill, 50 positives are healthy: a
  positive test means a 17% chance."

Things to try: set one word's probability to 0 and confirm it is never drawn;
make the condition common (30%) and watch the same test become trustworthy.

### Build it by hand

The full section is written out in
[build-by-hand/m3-probability.md](build-by-hand/m3-probability.md) and goes on
the page as it stands, between "Try it yourself" and "In code". Every code
fragment in it is cut from this page's program.

- **The reader ends with:** five short experiments: a distribution, Bayes'
  rule, an expected value, ten thousand samples, and the reason models work
  with logarithms.
- **Before starting:** [NumPy for this track](build-by-hand/m0-numpy.md),
  builds 7 and 8.
- **The builds:**
  1. A distribution
  2. Update a belief with Bayes' rule
  3. The long-run average
  4. Draw samples
  5. Why everything is done in logarithms
- **Check it:** the program's full output, then one deliberate bug
  (`draws = rng.choice(len(words), size=10_000, p=p)` becomes
  `draws = rng.choice(len(words), size=20, p=p)`) with the output it really
  produces.
- **Take it further:** 3 exercises.

### In code

`m3_probability.py`: the distribution sums to 1; Bayes gives 0.090; a die
averages 3.5; 10,000 seeded draws match the target to two decimals; a product
of four probabilities equals the exponent of the sum of their logs.

### Where it shows up

- **Every classifier's output** is a distribution (logistic regression, page
  L3; softmax, page T1).
- **Language models** are conditional distributions over the next token.
- **Spam filters and medical screening** are Bayes' rule in production.
- **Evaluation:** the base rate decides whether 99% accuracy is impressive
  (page L7).

### Limits

- A model's probabilities are only useful if they are **calibrated**: of the
  things it calls 70% likely, about 70% should happen. Many models are
  overconfident.
- Independence is an assumption, and it is usually false for words in a
  sentence. That is why bigram models (page T1) are weak.

### Check yourself

- *A model says P(spam) = 0.9 for an email. What does that mean, if the model
  is well calibrated?* Of all emails it scores 0.9, about nine in ten are
  spam.
- *Why does a 99%-accurate test for a 1-in-1,000 condition give mostly false
  positives?* Healthy people outnumber ill people 999 to 1, so 1% of the
  healthy is a much larger group than 99% of the ill.
- *Why do ML systems store log-probabilities?* Products of many probabilities
  underflow to zero in floating point; sums of logs do not.

---

## M4. Entropy and cross-entropy

| Field | Value |
| --- | --- |
| URL | `/ai/math/entropy-and-cross-entropy/` |
| Level, time | Beginner, 12 min |
| Builds on | M3 |
| Leads to | L3, T1 |
| Program | `code/m4_entropy.py` |
| Visual | `entropy-bars` (tier 1) |
| Paper | `shannon-1948` |
| Description | The loss function behind every classifier and every language model, explained as one idea: how surprised was the model by what actually happened? |

### The problem

A forecaster says 60% sun, 30% cloud, 10% rain. It rains. How wrong was that
forecast, as a number? "Wrong" is not yes or no: saying 10% rain is less wrong
than saying 1%. To train a model you need a score that rewards putting
probability on what actually happens. There is essentially one sensible
choice.

### Building the idea

**Step 1: surprise.** If something you gave 50% happens, you are mildly
surprised. If something you gave 0.1% happens, you are very surprised. Define
surprise as `−log(p)`. It is 0 when `p = 1` (no surprise), and grows without
limit as `p` approaches 0. With log base 2 the unit is bits: a coin flip is 1
bit of surprise, a 1-in-1,000 event about 10 bits.

**Step 2: why a log?** Because surprises should add. Two independent coin
flips are a 1-in-4 event; you want that to be 1 + 1 = 2 bits, and the log is
the function that turns multiplying probabilities into adding surprises.

**Step 3: entropy is average surprise when you know the truth.** If the real
weather is 70/20/10 and you know it, your average surprise per day is 1.16
bits. That floor is the **entropy** of the weather: its built-in
unpredictability. No forecaster can beat it.

**Step 4: cross-entropy is average surprise when you predict with the wrong
distribution.** Reality is 70/20/10, you forecast 60/30/10: you average 1.20
bits. A confident, wrong forecaster (10/10/80) averages 3.02. Cross-entropy is
always at least the entropy, and equal only when the forecast matches reality.

**Step 5: the gap is KL divergence.** Cross-entropy minus entropy is the
*extra* surprise you pay for having the wrong distribution: 0.04 bits for the
good forecaster. Training cannot lower the entropy, so minimising
cross-entropy is the same as minimising this gap.

**Step 6: in training, the truth is one answer, so the loss collapses to one
term.** The "true distribution" for a training example is 100% on the correct
label. Cross-entropy becomes simply `−log(probability the model gave the
correct answer)`. Gave it 0.6: loss 0.51. Gave it 0.05: loss 3.0. That single
expression is the loss for logistic regression (L3), for neural classifiers,
and for every LLM (T1). ML code uses the natural log, so the unit is nats, not
bits; nothing else changes.

### Pseudocode

```text
surprise(p):
    return -log(p)

cross_entropy(truth, prediction):
    return sum over outcomes of truth[o] * surprise(prediction[o])

training_loss(prediction, correct_answer):
    return surprise(prediction[correct_answer])
```

### The paper

`shannon-1948`, "A Mathematical Theory of Communication".

- **The problem he had.** Bell Labs needed to know how much a phone line could
  carry. Nobody had a unit for "amount of message".
- **The idea.** Information is the resolution of uncertainty. Measure a
  message by how surprising it is, in bits. The average surprise of a source,
  its entropy, is the fewest bits per symbol any code can achieve.
- **What to read.** The introduction and section 6 (the definition of
  entropy). Section 3 builds sentences from letter and word statistics by
  sampling, which is a 1948 language model and a direct ancestor of page T1.
- **What it changed.** It founded information theory, gave us compression and
  error-correcting codes, and supplied the loss function of modern machine
  learning.

### Try it yourself: `entropy-bars`

Stage 640×340. Two rows of bars over the same four outcomes: "truth" (teal)
and "prediction" (amber), each with `range` sliders that renormalise. Under
each outcome, a thin bar shows that outcome's surprise under the prediction.
Panels: entropy of the truth, cross-entropy, and the gap (KL), drawn as a
stacked bar so the reader sees "cross-entropy = entropy + gap".

A "One-hot truth" toggle sets the truth to 100% on one outcome; the panel then
shows the training loss and a small plot of `−log(p)` with a dot at the
current `p`.

Things to try: make prediction equal truth (gap goes to 0, cross-entropy does
not); put 1% on the true outcome and watch the loss explode; flatten the truth
to 25/25/25/25 and see entropy reach its maximum of 2 bits.

### Build it by hand

The full section is written out in
[build-by-hand/m4-entropy.md](build-by-hand/m4-entropy.md) and goes on the
page as it stands, between "Try it yourself" and "In code". Every code
fragment in it is cut from this page's program.

- **The reader ends with:** three small functions that score any prediction,
  and the one-line loss that trains every classifier and language model in
  this track.
- **Before starting:** M3. [NumPy for this track](build-by-hand/m0-numpy.md),
  build 2 (masks).
- **The builds:**
  1. Surprise
  2. Entropy: average surprise
  3. Cross-entropy: average surprise with the wrong beliefs
  4. Score two forecasters
  5. The loss used everywhere
- **Check it:** the program's full output, then one deliberate bug
  (`bad = np.array([0.1, 0.1, 0.8])` becomes
  `bad = np.array([0.0, 0.2, 0.8])`) with the output it really produces.
- **Take it further:** 3 exercises.

### In code

`m4_entropy.py` prints the numbers quoted above. Note the last two lines: the
loss at `p = 0.60` is 0.511 and at `p = 0.05` is 2.996.

### Where it shows up

- **The training loss** of classifiers and language models is cross-entropy.
- **Perplexity**, the standard language-model score, is `exp(cross-entropy)`
  (page T1).
- **Compression:** a good predictor is a good compressor, because predictable
  symbols need few bits. zip, PNG and video codecs rely on this.
- **Decision trees** choose splits that reduce entropy or its cousin, Gini
  impurity (page L5).

### Limits

- Cross-entropy punishes confident mistakes without limit: one prediction of
  `p = 0` for something that happens gives infinite loss. Implementations
  clip.
- A low loss says the probabilities are good on average. It does not say the
  top answer is right, and it does not say the model is useful.

### Check yourself

- *A model assigns the correct next word a probability of 1.0. What is the
  loss?* Zero. No surprise.
- *Why can cross-entropy never be lower than the entropy of the truth?* The
  truth's own distribution is the best possible forecast; any other forecast
  adds surprise. The floor is the data's built-in randomness.
- *Two models both pick the right class. One gave it 0.51, the other 0.99.
  Which has the lower loss, and is that reasonable?* The 0.99 model. It was
  right and knew it; the loss rewards justified confidence.

---

## M5. Gradient descent

| Field | Value |
| --- | --- |
| URL | `/ai/math/gradient-descent/` |
| Level, time | Beginner, 15 min |
| Builds on | M2 |
| Leads to | L2, N2 |
| Program | `code/m5_gradient_descent.py` |
| Visual | `gradient-descent` (tier 1) |
| Description | The one optimisation algorithm you need: measure the slope, take a small step downhill, repeat. See what the step size does, and why a noisy estimate of the slope is good enough. |

### The problem

Page M2 ended with a gauge reading "error" and a gradient saying which way
each dial raises it. Now turn the dials. The plan is as simple as it sounds:
you are on a foggy hillside and want the valley. Feel the slope under your
feet, step downhill, repeat. Everything interesting is in the size of the
step.

### Building the idea

**Step 1: the update rule.** `new = old − learning_rate × gradient`. The
gradient points uphill, so subtract it. The **learning rate** is how far you
step for a given slope.

**Step 2: too small a step is slow.** With a learning rate of 0.01 the program
has barely left the start after 25 steps: loss 3.5, down from 11.

**Step 3: a good step converges.** At 0.1 the loss is 0.0001 after 25 steps.

**Step 4: too large a step overshoots, then explodes.** The bowl is steeper
along `b` than along `w`. At 0.55, each step along `b` lands further up the
opposite wall than where it started: the loss reaches 18,000 while `w` has
already converged. One learning rate has to suit the steepest direction, which
makes it too timid for the shallow ones. That mismatch is the core difficulty
of optimisation.

**Step 5: momentum and Adam, in one paragraph.** Two fixes are in universal
use. **Momentum** keeps a running average of recent gradients, like a heavy
ball: it speeds up along a consistent slope and damps zig-zagging. **Adam**
also tracks how large each parameter's gradients usually are and scales each
parameter's step accordingly, so steep and shallow directions each get a
sensible step. Adam with a learning rate near 0.001 is the default for neural
networks; the tiny GPT on page T6 uses it. That is as deep as this track goes
on optimisers.

**Step 6: stochastic gradient descent.** The true gradient averages over every
training example, which is far too slow for a billion examples. Instead,
estimate it from a random handful (a **mini-batch**) and step. The estimate is
noisy but points roughly downhill, and you get thousands of steps in the time
one exact step would take. The noise even helps: it shakes the search out of
poor spots.

**Step 7: what "converged" means.** Not "found the best possible answer". The
loss surface of a neural network has many valleys. In practice most of the
ones gradient descent finds are about equally good, which is one of the
pleasant surprises of deep learning.

### Pseudocode

```text
gradient_descent(params, learning_rate, steps):
    repeat steps times:
        batch = a random handful of training examples
        grad  = gradient of the loss on batch, with respect to params
        params = params - learning_rate * grad
    return params
```

### Try it yourself: `gradient-descent`

Stage 680×380. Left: a contour plot (`plot` + `path` contours) of a chosen
landscape with the path of steps drawn as a polyline and the current point
amber. Right: loss-versus-step curve.

- Fields: landscape (Bowl, Ravine, Two valleys), learning rate (`range`,
  log-scaled 0.001 to 1.2), optimiser (Plain, Momentum, Adam), start point
  (click on the contour plot, or two sliders).
- Frames: one per step, caption explains the step: "Slope along b is steep
  (−12), so this step jumps across the valley."
- Presets as buttons: "Too small", "About right", "Too large".
- Ravine + Plain shows zig-zag; switching to Momentum straightens it. Two
  valleys shows that the start point decides which minimum you reach.
- Panels: step count, loss, learning rate.

Things to try: find the largest learning rate that still converges on the
bowl; on the ravine, compare steps-to-converge for Plain and Momentum; start
on the ridge between the two valleys and move the start by a hair.

### Build it by hand

The full section is written out in
[build-by-hand/m5-gradient-descent.md](build-by-hand/m5-gradient-descent.md)
and goes on the page as it stands, between "Try it yourself" and "In code".
Every code fragment in it is cut from this page's program.

- **The reader ends with:** the training loop behind every model in this
  track, in six lines, and a feel for the one setting that makes or breaks it.
- **Before starting:** M2.
- **The builds:**
  1. A loss and its gradient
  2. Walk downhill
  3. Try four step sizes
- **Check it:** the program's full output, then one deliberate bug
  (`w, b = w - lr * gw, b - lr * gb` becomes
  `w, b = w + lr * gw, b + lr * gb`) with the output it really produces.
- **Take it further:** 3 exercises.

### In code

`m5_gradient_descent.py` runs 25 steps at four learning rates. The 0.55 row is
the one to discuss: `w` is exactly 3.000 and `b` is −96.4.

### Where it shows up

- **All of deep learning.** Every network on this track from page N2 onward is
  trained by a variant of this loop.
- **Linear and logistic regression** at scale (pages L2, L3).
- **Fine-tuning** is the same loop, started from trained weights instead of
  random ones, with a smaller learning rate (page G3).

### Limits

- Needs a slope: discrete choices (which tool to call, which word to emit)
  cannot be optimised this way directly.
- The learning rate must be chosen, and a bad choice fails silently (slow) or
  loudly (NaN).
- It finds *a* low point, not *the* lowest. For neural networks this matters
  less than you would expect; for small non-convex problems it can matter a
  lot.

### Check yourself

- *Your training loss is rising and then becomes NaN. What is the first thing
  to try?* Lower the learning rate. The steps are overshooting.
- *Why is a noisy gradient from 32 examples acceptable when the dataset has a
  million?* It points roughly the right way on average, and you can take about
  30,000 such steps for the cost of one exact one.
- *In the program, why does `w` converge at learning rate 0.55 while `b`
  diverges?* The loss is twice as curved along `b`, so the same learning rate
  is a twice-as-aggressive step there, past the point of stability.
- *What does momentum buy you in a long narrow valley?* The side-to-side
  components of successive gradients cancel in the running average, while the
  along-the-valley components add up.
