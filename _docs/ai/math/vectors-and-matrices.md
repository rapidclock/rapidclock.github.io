---
title: "Vectors and Matrices"
description: "Turn things into lists of numbers, measure how alike two of them are, and transform them all at once. These three moves are most of what a neural network does."
level: Beginner
time: 15 min
prereqs:
  - /ai/math/numpy/
next:
  - /ai/ml/learning-from-data/
  - /ai/neural-networks/embeddings/
  - /ai/transformers/attention/
---

## The problem

A streaming service has to answer "which film is most like the ones this person enjoys?" Films are not numbers, and "like" is not an operation a computer has. Machine learning's first trick is to make both true: describe each thing as a list of numbers, so that "similar" becomes arithmetic.

## Building the idea

### Step 1: A vector is a thing described by numbers

Score every film on three scales, action, romance and comedy, from 0 to 1. *Mad Max* is `[0.9, 0.1, 0.1]`. That list is a vector. With two numbers you can draw it as an arrow on paper; with three, an arrow in a room; with 768, you cannot draw it, but every rule stays the same. The count of numbers is the vector's **dimension**.

### Step 2: The dot product measures agreement

Multiply the matching entries of two vectors and add the results. If you like action (0.8) and the film has action (0.9), that pair contributes a lot. If you ignore romance (0.0), the film's romance score contributes nothing. One number comes out: large when the two vectors point the same way, zero when they have nothing in common, negative when they oppose. A neuron, an attention score and a search over embeddings are all dot products.

### Step 3: Cosine similarity ignores length

A film scored `[1.0, 0.1, 0.0]` wins dot products partly because its numbers are bigger. Divide the dot product by both vectors' lengths and only direction remains: 1 means the same direction, 0 unrelated, −1 opposite. In the program, *Mad Max* has the smaller dot product but the higher cosine: it matches your taste's *shape* better.

### Step 4: A matrix is a stack of vectors, and multiplying by it does many dot products at once

Stack the three films as rows. Matrix times your taste vector gives three scores in one operation. That is the whole reason GPUs matter: a matrix product is millions of dot products done in parallel.

### Step 5: A matrix is also a machine that moves points

Multiply every point in the plane by the same 2×2 matrix and the whole plane rotates, stretches or shears. A neural network layer is exactly this, followed by a bend (Step 3 of [From Perceptron to Neural Network](/ai/neural-networks/perceptron-to-mlp/)). "Learning" means finding the matrix.

### Step 6: Shapes are the type system

A `(rows, k)` matrix times a `(k, cols)` matrix gives `(rows, cols)`; the inner numbers must match. Most bugs in ML code are shape bugs. Read shapes aloud when you read code: "5 tokens by 16 numbers, times 16 by 16, gives 5 by 16."

## Try it yourself

TODO-TRY vector-playground

<!--SPEC
Stage 640×360. Left: a 2D plane with axes, two arrows `a` (amber) and `b`
(rose) from the origin. Right: a panel with `a · b`, `|a|`, `|b|`, cosine, and
the angle.

- Fields: `ax, ay, bx, by` as `range` sliders (−3 to 3, step 0.1, live), and a `mode` select: "Dot product" or "Matrix as a machine".
- Dot-product mode: as sliders move, draw the projection of `b` onto `a` as a dashed line and a shaded bar whose length is the dot product. Caption states the sign in words: "b points mostly along a, so the dot product is positive (4.2)."
- Matrix mode: a 2×2 matrix with four sliders and presets (Rotate 90°, Stretch x, Shear, Flip, Squash to a line). A faint grid of dots and a unit square are drawn; pressing Play tweens every dot from `p` to `M p`. The squash preset shows information being lost (the square becomes a line), which sets up "dimension reduction" later.
- Things to try: make the dot product exactly 0 (perpendicular); double `b` and watch the dot product double while cosine stays put; find a matrix that undoes the shear. SPEC-->

## Build it by hand

**What you will have at the end.** A film recommender in thirty lines that scores films against your taste with a dot product, then the same scores from one matrix product.

**Before you start.** [NumPy for this track](/ai/math/numpy/), builds 1 and 6.

### Build 1: Describe things as vectors

To compare films with a person's taste, both have to be written in the same terms. Give every film a score for action, romance and comedy. A list of numbers like that is a **vector**, and each position in it is a **feature**.

```python
# Each film is a vector: [action, romance, comedy], scored 0 to 1.
films = {
    "Mad Max": np.array([0.9, 0.1, 0.1]),
    "John Wick": np.array([1.0, 0.1, 0.0]),
    "Notting Hill": np.array([0.0, 0.9, 0.7]),
}
you = np.array([0.8, 0.0, 0.3])  # what you like
```

`you` uses the same three positions as every film. That shared layout is what makes the next step meaningful.

### Build 2: Measure agreement with a dot product

Multiply your action score by the film's action score, do the same for romance and comedy, and add the three results. That sum is the **dot product**. It is large when both vectors are large in the same positions.

```python
# 1. Dot product: multiply matching entries, add up. Big = "agrees".
for name, v in films.items():
    print(f"{name:13s} dot={you @ v:.2f}  cosine={cosine(you, v):.2f}")
```

`you @ v` is the dot product. One problem: a film with huge scores everywhere would win on size alone. The fix is to divide by both vectors' lengths, which leaves only the direction.

```python
def cosine(a: np.ndarray, b: np.ndarray) -> float:
    """Dot product of the two directions, ignoring length. 1 = same way."""
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))
```

This is **cosine similarity**: 1 when two vectors point the same way, 0 when they have nothing in common. `np.linalg.norm` is the length of a vector (square every entry, add, take the square root).

### Build 3: Stack the vectors into a matrix

Three dot products in a loop are fine. Three million are not. Stack the film vectors as the rows of a grid, a **matrix**, and one operation computes every dot product.

```python
# 2. A matrix is a stack of vectors. Matrix @ vector = all dot products at once.
M = np.stack(list(films.values()))          # shape (3 films, 3 features)
print("scores:", np.round(M @ you, 2))      # same three numbers as above
```

`M @ you` takes the dot product of each row of `M` with `you`. The output has one number per row. A neural network layer is exactly this line with a learned `M`.

### Build 4: A matrix is also a function

The same operation has a second reading. A matrix takes a vector in and gives a vector out, so it is a function that moves points around.

```python
# 3. A matrix is also a function that moves points: rotate by 90 degrees.
rotate = np.array([[0.0, -1.0], [1.0, 0.0]])
print("rotated:", rotate @ np.array([1.0, 0.0]))
```

The point (1, 0), pointing east, comes out as (0, 1), pointing north. Each column of the matrix says where one axis ends up.

### Build 5: Make the shapes line up

Most bugs in machine learning code are shape bugs. The rule for `@` is that the inner sizes must match.

```python
# 4. Shapes must line up: (rows, k) @ (k, cols) -> (rows, cols).
A, B = np.ones((2, 3)), np.ones((3, 4))
print("shape:", (A @ B).shape)
```

`(2, 3) @ (3, 4)` gives `(2, 4)`. The two 3s meet in the middle and vanish.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
Mad Max       dot=0.75  cosine=0.96
John Wick     dot=0.80  cosine=0.93
Notting Hill  dot=0.21  cosine=0.22
scores: [0.75 0.8  0.21]
rotated: [0. 1.]
shape: (2, 4)
```

The three numbers after `scores:` must equal the three `dot=` values above them: same arithmetic, two ways.

**Break it on purpose.** Change `A, B = np.ones((2, 3)), np.ones((3, 4))` to `A, B = np.ones((2, 3)), np.ones((4, 3))` and run it again. These lines change:

```text
ValueError: matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,k),(k,m?)->(n?,m?) (size 4 is different from 3)
```

`(2, 3) @ (4, 3)` puts a 3 against a 4 in the middle, so there is no way to pair entries up. Read the error message: it names both shapes.

### Take it further

- Add a fourth feature (say, "scary") to every film and to `you`. Nothing else in the program should need to change. Why not?
- Rank ten films of your own by cosine similarity using `np.argsort`.
- Write the dot product and the matrix-vector product as plain Python loops and check them against `@`.
- Real recommenders learn the film vectors from viewing data instead of typing them in. The embeddings page ([Embeddings](/ai/neural-networks/embeddings/)) builds vectors that way.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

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

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Vectors, dot products and matrices: the three moves behind every model."""
import numpy as np

def cosine(a: np.ndarray, b: np.ndarray) -> float:
    """Dot product of the two directions, ignoring length. 1 = same way."""
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))

def main() -> None:
    # Each film is a vector: [action, romance, comedy], scored 0 to 1.
    films = {
        "Mad Max": np.array([0.9, 0.1, 0.1]),
        "John Wick": np.array([1.0, 0.1, 0.0]),
        "Notting Hill": np.array([0.0, 0.9, 0.7]),
    }
    you = np.array([0.8, 0.0, 0.3])  # what you like

    # 1. Dot product: multiply matching entries, add up. Big = "agrees".
    for name, v in films.items():
        print(f"{name:13s} dot={you @ v:.2f}  cosine={cosine(you, v):.2f}")

    # 2. A matrix is a stack of vectors. Matrix @ vector = all dot products at once.
    M = np.stack(list(films.values()))          # shape (3 films, 3 features)
    print("scores:", np.round(M @ you, 2))      # same three numbers as above

    # 3. A matrix is also a function that moves points: rotate by 90 degrees.
    rotate = np.array([[0.0, -1.0], [1.0, 0.0]])
    print("rotated:", rotate @ np.array([1.0, 0.0]))

    # 4. Shapes must line up: (rows, k) @ (k, cols) -> (rows, cols).
    A, B = np.ones((2, 3)), np.ones((3, 4))
    print("shape:", (A @ B).shape)

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
Mad Max       dot=0.75  cosine=0.96
John Wick     dot=0.80  cosine=0.93
Notting Hill  dot=0.21  cosine=0.22
scores: [0.75 0.8  0.21]
rotated: [0. 1.]
shape: (2, 4)
```

TODO-INCODE

<!--INCODE
`m1_vectors.py` prints dot and cosine for three films, the same scores from
one matrix product, a 90° rotation of `[1, 0]`, and the shape of a `(2, 3)` by
`(3, 4)` product. Point out in the text: the matrix line `M @ you` replaces
the loop, and `@` is Python's matrix-multiply operator.
INCODE-->

## Where it shows up

- **Embeddings.** Words, images and users become vectors; "similar" is cosine ([Embeddings](/ai/neural-networks/embeddings/)). Vector databases are indexes over dot products.
- **Every neural network layer** is `output = bend(W @ input + b)`.
- **Attention** scores each pair of tokens with a dot product ([Attention](/ai/transformers/attention/)).
- **Recommenders and search** rank by dot product between a query vector and item vectors.

## Limits

- A hand-made vector is only as good as the scales you chose. The point of deep learning is that the network *learns* the scales.
- In high dimensions intuition from 2D drawings misleads: almost all random vectors are nearly perpendicular. [Interpretability and Safety](/ai/frontier/interpretability-and-safety/) uses this.
- Dot products mix direction and length; decide which you mean.

## Check yourself

<details class="check">
<summary>Two vectors have a dot product of 0. What does that say about them?</summary>
<p>They share nothing along any scale that matters to both: they are perpendicular. Knowing one tells you nothing about the other.</p>
</details>

<details class="check">
<summary>You double every number in a film's vector. What happens to its dot product with your taste, and to its cosine?</summary>
<p>The dot product doubles; the cosine does not change, because direction is unchanged.</p>
</details>

<details class="check">
<summary>A layer has a weight matrix of shape (768, 3072). What goes in and what comes out?</summary>
<p>With the row-vector convention used on this site (<code>x @ W</code>), a 768-number vector goes in and a 3072-number vector comes out.</p>
</details>

<details class="check">
<summary>Why does squashing the plane onto a line lose information?</summary>
<p>Many different points land on the same spot, so you cannot tell afterwards which one you started from.</p>
</details>
