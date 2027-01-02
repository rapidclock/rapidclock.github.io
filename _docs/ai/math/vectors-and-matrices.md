---
title: "Matrices"
description: "One grid of numbers, three ways to see it: a table of dot products, a blend of columns, and a machine that moves points. Together they are what a neural network layer does."
level: Beginner
time: 20 min
math: true
prereqs:
  - /ai/math/vectors/
next:
  - /ai/math/derivatives/
  - /ai/math/rank-and-svd/
  - /ai/transformers/attention/
---

## The problem

[Vectors](/ai/math/vectors/) scored one film for one viewer with one dot product. A layer inside GPT-2 takes 768 numbers for each token, computes 3,072 different dot products with them, and does it for every token in the text.

You could write three nested loops. They would be slow, and worse, you could not *think* with them. Asking what happens when one layer feeds another would mean reasoning about six loops at once.

A matrix packs all of those dot products into one object with one operation, `@`. The operation can be read in several ways, and each makes something obvious that the others hide. This page is about being able to switch between them: what does `@` actually do to a vector?

## Building the idea

### Step 1: A matrix is vectors, stacked

Put the three film vectors on top of each other:

$$F = \begin{bmatrix} 0.9 & 0.1 & 0.1 \\ 1.0 & 0.1 & 0.0 \\ 0.0 & 0.9 & 0.7 \end{bmatrix}$$

That grid is a **matrix**. Its **shape** is (rows, columns), rows always first. One entry is written $$F_{ij}$$, row i and column j: $$F_{12}$$ is *Mad Max*'s romance score, 0.1.

### Step 2: First view: a dot product per row

Multiply the matrix by your taste vector, `[0.8, 0.0, 0.3]`, and you get one number per row: your dot product with *Mad Max*, with *John Wick*, with *Notting Hill*.

```text
scores for you, row by row: [0.75, 0.8, 0.21]
the same, films @ you:      [0.75 0.8  0.21]
```

That is all a matrix times a vector is. A graphics processor is fast at AI because these dot products do not depend on each other, so it can do thousands at once.

### Step 3: Second view: a blend of the columns

Here is the same product, computed another way. Take the *columns* of the matrix. The first says how much action each film has. Multiply it by your taste for action, 0.8. Multiply the second column by your 0.0, and the third by your 0.3. Add the three columns up.

The answer is identical. **A matrix times a vector is a mixture of the matrix's columns, and the vector is the recipe.**

This view explains things the first one hides. The output can only ever be something the columns can make. And if the vector is all zeros except for a single 1, a **one-hot** vector, the product simply picks out one column. From the other side, a one-hot vector times the matrix picks out one row:

```text
one-hot @ films picks a row: [1.  0.1 0. ]
```

That is an embedding lookup. "Multiply by a matrix" and "fetch row 1 of a table" are the same operation, which is why a model's first layer can be a plain table and still be trained like any other layer.

### Step 4: Third view: a machine that moves points

A matrix takes a vector in and gives a vector out, so it is a function. Feed it every point in the plane and the whole plane moves: it turns, stretches or slants. Straight lines stay straight, and the centre stays put.

To see what a 2 × 2 matrix does, watch two points. By the second view, `[1, 0]` lands on the first column and `[0, 1]` lands on the second. Everything else follows from those two.

So you can *design* a matrix by saying where those two points should go. To turn the plane by an angle $$\theta$$, `[1, 0]` must go to the arrow at that angle, which is $$[\cos\theta, \sin\theta]$$ from the last page. `[0, 1]` stays a quarter turn ahead of it. So it lands as far to the left as the first arrow is high, and as high as the first is far to the right: $$[-\sin\theta, \cos\theta]$$. Written as columns, the two give the **rotation matrix**:

$$R = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$$

A quarter turn sends east to north, `[1, 0]` to `[0, 1]`.

One fact about turning is worth keeping. Turn two arrows by *different* amounts, and their dot product depends only on the difference:

```text
q turned by 5, k turned by 3: dot product -4.4310
q turned by 105, k turned by 103: dot product -4.4310
```

Both lines have a gap of 2, so both give the same number. Modern language models encode word order with exactly this trick, so that "two words back" means the same thing everywhere in a text ([The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/)).

### Step 5: Matrix times matrix: a table of dot products

Now two viewers, you and a friend. Put both taste vectors side by side as the *columns* of a second matrix. The product scores every film for every person at once:

| | You | Friend |
| --- | --- | --- |
| *Mad Max* | 0.75 | 0.24 |
| *John Wick* | 0.80 | 0.19 |
| *Notting Hill* | 0.21 | 1.23 |

Each entry is **a row of the first dotted with a column of the second**. As a formula, for $$C = AB$$:

$$C_{ij} = \sum_k A_{ik} B_{kj}$$

Read it with the habits from the notation page: to get row i, column j, loop over k, multiply the pairs, add.

The shapes follow. A row of the first and a column of the second must have the same length, so the inner sizes must match, and they vanish:

```text
(rows, k) @ (k, cols)  ->  (rows, cols)
(3, 3)    @ (3, 2)     ->  (3, 2)
```

### Step 6: Transpose: rows become columns

In the program each person is a *row* of the `people` table, because that is how data is stored: one row per thing. To use them as columns, flip the table over its diagonal. That is the **transpose**, written $$A^\top$$ or `A.T`: row i becomes column i, and shape (2, 3) becomes (3, 2).

So `films @ people.T` means: *every film against every person*. Remember the pattern `A @ B.T`. It is how you compare every row of one table with every row of another, and it is the heart of attention: `Q @ K.T` is every query against every key.

The other order, `A.T @ B`, compares every *column* of one with every column of the other. That one is the heart of training, and [The Gradient of a Layer](/ai/math/gradient-of-a-layer/) shows why.

### Step 7: Two machines in a row are one machine

Stretch the plane, then turn it. That is two matrices, applied one after the other. Multiply the matrices together first and you get a single one that does both:

```text
stretch, then turn: [-1.  2.] | one matrix: [-1.  2.]
turn, then stretch: [-2.  1.]
```

Read a product of matrices from right to left: in `turn @ stretch @ p`, the stretch touches `p` first. **Order matters.** Turning first and stretching second sends the same point somewhere else.

This has a consequence that shaped the whole field. Stack a hundred layers that only multiply by a matrix, and they collapse into *one* matrix. Depth buys nothing. That is why networks put a bend, such as `max(0, x)`, between their layers ([From Perceptron to Neural Network](/ai/neural-networks/perceptron-to-mlp/)).

### Step 8: Doing nothing, and undoing

The **identity matrix** $$I$$ has ones on the diagonal and zeros elsewhere. It sends every point to itself: the "multiply by 1" of matrices.

The **inverse** of a matrix, $$A^{-1}$$, is the machine that undoes it: $$A^{-1}A = I$$. A stretch by 2 is undone by a squeeze to a half.

Not every machine can be undone. The matrix of all ones sends both (2, 0) and (0, 2) to (2, 2). Given (2, 2), nobody can say where it came from. The plane has been flattened onto a line and information is gone. How much a matrix flattens is the subject of [Rank and the SVD](/ai/math/rank-and-svd/).

### Step 9: Shapes are the type system, and rows are examples

Most bugs in machine-learning code are shape bugs. Read shapes aloud: "5 tokens of 768 numbers, times 768 by 3,072, gives 5 by 3,072." When the inner numbers do not match, you have found the bug without running anything.

One convention to be ready for. Textbooks write $$Wx$$, with the vector as a column on the right. Code usually stores a **batch**, many examples at once, with one example per *row*, and writes `X @ W`. The two are transposes of each other and mean the same layer. When a paper's formula and the code seem to disagree about the order, this is why.

## What people get wrong

- **"Matrix multiplication multiplies matching entries."** That is `*`. The operation `@` takes rows against columns.
- **"A × B is the same as B × A."** Usually not, and often one of them is not even allowed. Turning then stretching differs from stretching then turning.
- **"`turn @ stretch` turns first."** The one nearest the vector acts first. Read from the right.
- **"Multiplying by a bigger matrix adds information."** The output is a mixture, chosen by the input. A 768-number vector times a (768, 3072) matrix gives a mixture of the matrix's 768 rows. That is 3,072 numbers, and they still carry only what the 768 held.
- **"Every matrix has an inverse."** Only square ones that do not flatten anything. And in practice you rarely compute one: it is slow and magnifies rounding errors.
- **"Transposing is only bookkeeping."** `A @ B.T` and `A.T @ B` answer different questions: rows against rows, or columns against columns.

## Try it yourself

{% include viz.html type="matrix-multiply" %}

This is Step 5, one entry at a time. Press Play, and before each step work out which row and which column will light up.

1. In **Films @ people**, find the entry where your friend beats you by the most. Which quality does it come from?
2. Choose **Pick the shapes**. Set A to (2, 3) and B to (3, 2), then swap them. Same numbers of cells in, very different shapes out.
3. Now set A to (3, 2) and B to (3, 3). Read the message.

{% include viz.html type="vector-playground" mode="matrix" title="A matrix as a machine" %}

This is Step 4. Press Play to send every point through the matrix. The picture calls the arrow `[1, 0]` x̂ and the arrow `[0, 1]` ŷ. This hat marks an arrow of length 1. It has nothing to do with a guess.

1. Try **Rotate**, then **Shear**. In each case, check that the two arrows land on the matrix's two columns.
2. Find the four numbers that undo the shear. To check them, multiply your matrix with the shear on paper, as in Step 5. The product must be the identity.
3. Try **Squash to a line**. Afterwards, could you tell which dot started where?

## Build it by hand

**What you will have at the end.** The same product computed three ways, a table of scores for every film and person, a rotation you designed yourself, and a layer the size of GPT-2's.

**Before you start.** [Vectors](/ai/math/vectors/). [NumPy for this track](/ai/math/numpy/), builds 5 and 6.

### Build 1: Two tables

One row per thing, one column per feature, for both.

```python
# One film per row, one quality per column: [action, romance, comedy].
films = np.array([[0.9, 0.1, 0.1],      # Mad Max
                  [1.0, 0.1, 0.0],      # John Wick
                  [0.0, 0.9, 0.7]])     # Notting Hill
people = np.array([[0.8, 0.0, 0.3],     # you
                   [0.1, 0.9, 0.6]])    # your friend
```

### Build 2: Row by row

```python
print("scores for you, row by row:", [round(float(row @ people[0]), 2) for row in films])
print("the same, films @ you:     ", np.round(films @ people[0], 2))
```

`for row in films` walks down the rows. `films @ people[0]` does the same three dot products in one operation.

### Build 3: Column by column

```python
you = people[0]
blend = you[0] * films[:, 0] + you[1] * films[:, 1] + you[2] * films[:, 2]
print("the same, blending columns:", np.round(blend, 2))
one_hot = np.array([0.0, 1.0, 0.0])
print("one-hot @ films picks a row:", one_hot @ films)
```

`films[:, 0]` is the action column. The three columns, weighted by your three tastes, add up to the same scores. The one-hot vector then picks out *John Wick*'s row untouched.

### Build 4: Every film against every person

```python
scores = films @ people.T
print("films @ people.T:", scores.shape, np.round(scores, 2).tolist())
```

`people.T` turns each person into a column. The first column of the result is your three scores again, and the second is your friend's.

### Build 5: Design a rotation

The two columns say where `[1, 0]` and `[0, 1]` go.

```python
def turn(angle: float) -> np.ndarray:
    """The matrix that rotates the plane by an angle, in radians."""
    c, s = math.cos(angle), math.sin(angle)
    return np.array([[c, -s], [s, c]])
```

```python
east = np.array([1.0, 0.0])
print("a quarter turn sends east to", np.round(turn(math.pi / 2) @ east, 2))
q, k = np.array([1.0, 2.0]), np.array([2.0, 0.5])
for a, b in [(5, 3), (105, 103)]:
    print(f"q turned by {a}, k turned by {b}: dot product {(turn(a) @ q) @ (turn(b) @ k):.4f}")
```

The loop turns two different arrows by different angles, first with a gap of 2, then with a gap of 2 again but a hundred further round. The dot products agree in every digit shown.

### Build 6: Compose and undo

```python
stretch = np.array([[2.0, 0.0], [0.0, 1.0]])
quarter = np.round(turn(math.pi / 2), 9)
p = np.array([1.0, 1.0])
print("stretch, then turn:", quarter @ (stretch @ p), "| one matrix:", (quarter @ stretch) @ p)
print("turn, then stretch:", stretch @ (quarter @ p))
```

`quarter @ stretch` is computed before it ever meets a point, and it does the work of both.

```python
undo = np.linalg.inv(stretch)
print("undo @ stretch:", (undo @ stretch).tolist())
flatten = np.array([[1.0, 1.0], [1.0, 1.0]])
print("flatten sends (2, 0) and (0, 2) to", flatten @ np.array([2.0, 0.0]), "and", flatten @ np.array([0.0, 2.0]))
```

`np.linalg.inv` finds the inverse. Try it on `flatten` and NumPy raises `Singular matrix`, its name for a matrix that cannot be undone.

### Build 7: A real layer's shapes

```python
rng = np.random.default_rng(0)
batch, W = rng.normal(0, 1, (5, 768)), rng.normal(0, 1, (768, 3072))
print("5 tokens through a layer:", batch.shape, "@", W.shape, "->", (batch @ W).shape)
```

Five tokens, 768 numbers each, through 2.4 million weights, in one expression.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
scores for you, row by row: [0.75, 0.8, 0.21]
the same, films @ you:      [0.75 0.8  0.21]
the same, blending columns: [0.75 0.8  0.21]
one-hot @ films picks a row: [1.  0.1 0. ]
films @ people.T: (3, 2) [[0.75, 0.24], [0.8, 0.19], [0.21, 1.23]]
a quarter turn sends east to [0. 1.]
q turned by 5, k turned by 3: dot product -4.4310
q turned by 105, k turned by 103: dot product -4.4310
stretch, then turn: [-1.  2.] | one matrix: [-1.  2.]
turn, then stretch: [-2.  1.]
undo @ stretch: [[1.0, 0.0], [0.0, 1.0]]
flatten sends (2, 0) and (0, 2) to [2. 2.] and [2. 2.]
5 tokens through a layer: (5, 768) @ (768, 3072) -> (5, 3072)
```

The first three lines must hold the same three numbers, because they are three views of one operation.

**Break it on purpose.** Change `films @ people.T` to `films @ people` and run it again. The program stops with:

```text
ValueError: matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,k),(k,m?)->(n?,m?) (size 2 is different from 3)
```

The message names the two sizes that met in the middle, 2 and 3. Rows of films have three numbers, and columns of `people` have two. A missing `.T` is the most common matrix bug there is.

### Take it further

- Write `matmul(A, B)` with three nested loops and check it against `@`.
- Check on two random matrices that `(A @ B).T` equals `B.T @ A.T`. Then explain it using "row against column".
- Compute `films @ films.T`. What does each entry mean, and why is the table symmetric? What is on the diagonal?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
matrix_times_vector(M, v), by rows:
    return [dot(row, v) for each row of M]

matrix_times_vector(M, v), by columns:
    result = zeros
    for each column j: result = result + v[j] * column j of M
    return result

matmul(A, B):
    for each row i of A:
        for each column j of B:
            C[i][j] = dot(row i of A, column j of B)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Matrices: a table of dot products, a blend of columns, and a machine that moves points."""
import math
import numpy as np

# One film per row, one quality per column: [action, romance, comedy].
films = np.array([[0.9, 0.1, 0.1],      # Mad Max
                  [1.0, 0.1, 0.0],      # John Wick
                  [0.0, 0.9, 0.7]])     # Notting Hill
people = np.array([[0.8, 0.0, 0.3],     # you
                   [0.1, 0.9, 0.6]])    # your friend

def turn(angle: float) -> np.ndarray:
    """The matrix that rotates the plane by an angle, in radians."""
    c, s = math.cos(angle), math.sin(angle)
    return np.array([[c, -s], [s, c]])

def main() -> None:
    print("scores for you, row by row:", [round(float(row @ people[0]), 2) for row in films])
    print("the same, films @ you:     ", np.round(films @ people[0], 2))

    you = people[0]
    blend = you[0] * films[:, 0] + you[1] * films[:, 1] + you[2] * films[:, 2]
    print("the same, blending columns:", np.round(blend, 2))
    one_hot = np.array([0.0, 1.0, 0.0])
    print("one-hot @ films picks a row:", one_hot @ films)

    scores = films @ people.T
    print("films @ people.T:", scores.shape, np.round(scores, 2).tolist())

    east = np.array([1.0, 0.0])
    print("a quarter turn sends east to", np.round(turn(math.pi / 2) @ east, 2))
    q, k = np.array([1.0, 2.0]), np.array([2.0, 0.5])
    for a, b in [(5, 3), (105, 103)]:
        print(f"q turned by {a}, k turned by {b}: dot product {(turn(a) @ q) @ (turn(b) @ k):.4f}")

    stretch = np.array([[2.0, 0.0], [0.0, 1.0]])
    quarter = np.round(turn(math.pi / 2), 9)
    p = np.array([1.0, 1.0])
    print("stretch, then turn:", quarter @ (stretch @ p), "| one matrix:", (quarter @ stretch) @ p)
    print("turn, then stretch:", stretch @ (quarter @ p))

    undo = np.linalg.inv(stretch)
    print("undo @ stretch:", (undo @ stretch).tolist())
    flatten = np.array([[1.0, 1.0], [1.0, 1.0]])
    print("flatten sends (2, 0) and (0, 2) to", flatten @ np.array([2.0, 0.0]), "and", flatten @ np.array([0.0, 2.0]))

    rng = np.random.default_rng(0)
    batch, W = rng.normal(0, 1, (5, 768)), rng.normal(0, 1, (768, 3072))
    print("5 tokens through a layer:", batch.shape, "@", W.shape, "->", (batch @ W).shape)

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
scores for you, row by row: [0.75, 0.8, 0.21]
the same, films @ you:      [0.75 0.8  0.21]
the same, blending columns: [0.75 0.8  0.21]
one-hot @ films picks a row: [1.  0.1 0. ]
films @ people.T: (3, 2) [[0.75, 0.24], [0.8, 0.19], [0.21, 1.23]]
a quarter turn sends east to [0. 1.]
q turned by 5, k turned by 3: dot product -4.4310
q turned by 105, k turned by 103: dot product -4.4310
stretch, then turn: [-1.  2.] | one matrix: [-1.  2.]
turn, then stretch: [-2.  1.]
undo @ stretch: [[1.0, 0.0], [0.0, 1.0]]
flatten sends (2, 0) and (0, 2) to [2. 2.] and [2. 2.]
5 tokens through a layer: (5, 768) @ (768, 3072) -> (5, 3072)
```

Three lines give the same scores by three routes. The rotation lines show that only the *difference* in angle matters. Stretch-then-turn and turn-then-stretch send the same point to different places. The flattening matrix sends two different points to one, so nothing can undo it.

## Where it shows up

- **The standard neural network layer** is `bend(X @ W + b)`.
- **Attention** is `Q @ K.T`, every token against every other, followed by one more product ([Attention](/ai/transformers/attention/)).
- **Embedding tables** are the one-hot product of Step 3 ([Embeddings](/ai/neural-networks/embeddings/)).
- **Rotary positions** are Step 4's rotation, applied to pairs of numbers ([The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/)).
- **Graphics processors** are, above all, machines for doing `@` quickly.

## Limits

- A matrix can only do straight things: turn, stretch, slant, flatten. It cannot bend, however large it is.
- Cost grows quickly. Multiplying two n × n matrices the ordinary way takes n × n × n multiplications, so doubling the size costs eight times as much.
- Shapes that match can still be wrong. A square matrix used the wrong way round raises no error at all.

## Check yourself

<details class="check">
<summary>A layer has a weight matrix of shape (768, 3072). What goes in and what comes out?</summary>
<p>Used as <code>x @ W</code>, a vector of 768 numbers goes in and one of 3,072 comes out. The inner sizes, 768 and 768, must match.</p>
</details>

<details class="check">
<summary>A 2 × 2 matrix has columns (0, 1) and (1, 0). What does it do to the plane?</summary>
<p>It sends (1, 0) to (0, 1) and (0, 1) to (1, 0), so it swaps the two coordinates. That is a flip across the diagonal line.</p>
</details>

<details class="check">
<summary><code>A</code> holds 100 questions and <code>B</code> holds 5,000 documents, one per row, each as 384 numbers. How do you score every question against every document, and what shape is the answer?</summary>
<p><code>A @ B.T</code>: (100, 384) @ (384, 5000) gives (100, 5000), one row of scores per question.</p>
</details>

<details class="check">
<summary>Why does squashing the plane onto a line lose information?</summary>
<p>Many different points land on the same spot, so afterwards there is no way to tell where each came from. No matrix can undo it.</p>
</details>

<details class="check">
<summary>A colleague stacks ten layers of the form <code>x @ W</code> with nothing between them. What have they built?</summary>
<p>One layer. The product of the ten matrices is a single matrix that gives the same output for every input.</p>
</details>
