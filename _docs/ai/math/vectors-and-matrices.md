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

A streaming service has to answer a question several billion times a day: which film is most like the ones this person enjoys?

A computer cannot answer it as asked. A film is not a number, and "like" is not an operation a processor has. You could write rules: if they watched one action film, suggest another. But "action" is a crude box. *Mad Max* and a slapstick spy comedy are both in it.

Machine learning's first move solves both halves at once. Describe each thing as a list of numbers. Then "how similar are these two?" becomes arithmetic, and arithmetic is something a computer can do a billion times a second.

Everything on this track rests on that move. Words, images, users and the internal state of a language model are all lists of numbers, compared and transformed by the three operations on this page.

## Building the idea

### Step 1: A vector is a thing described by numbers

Score every film on three scales from 0 to 1: how much action, how much romance, how much comedy.

| Film | Action | Romance | Comedy |
| --- | --- | --- | --- |
| *Mad Max* | 0.9 | 0.1 | 0.1 |
| *John Wick* | 1.0 | 0.1 | 0.0 |
| *Notting Hill* | 0.0 | 0.9 | 0.7 |

Each row is a **vector**: an ordered list of numbers. Describe a viewer the same way, by how much they enjoy each quality, and the viewer is a vector too. Say you are `[0.8, 0.0, 0.3]`: you love action, have no time for romance, and like a little comedy.

With two numbers you can draw a vector as an arrow on paper. With three, as an arrow in a room. With 768, as a real language model uses, you cannot draw it at all, and every rule stays exactly the same. The count of numbers is the vector's **dimension**.

### Step 2: The dot product measures agreement

How well does a film suit you? Multiply your score for each quality by the film's score for it, and add up the results. For *Mad Max*:

```text
action    0.8 × 0.9 = 0.72
romance   0.0 × 0.1 = 0.00
comedy    0.3 × 0.1 = 0.03
                      ----
                      0.75
```

That sum is the **dot product**. Look at what each line does. You like action and the film has it, so the first line contributes a lot. You do not care about romance, so the film's romance score is multiplied by zero and counts for nothing. A term is large only when *both* numbers are large.

For *Notting Hill* the same sum is 0.21: almost all of its strength is in a quality you score at zero.

One number comes out. It is large when two vectors are strong in the same places, zero when they have nothing in common, and negative when one is strongly positive where the other is strongly negative. This one operation is a neuron, an attention score and a search over a million documents.

### Step 3: Cosine similarity ignores length

There is a flaw. *John Wick* scores 0.80 against your taste, beating *Mad Max*. But part of that is simply that its action score is a full 1.0. A film scored `[5, 5, 5]` would beat everything, without matching anyone's taste in particular. The dot product rewards size as well as agreement.

To compare *direction* only, divide the dot product by the lengths of both vectors. What is left is the **cosine similarity**: 1 if they point exactly the same way, 0 if they have nothing in common, −1 if they are opposite.

```text
Mad Max       dot=0.75  cosine=0.96
John Wick     dot=0.80  cosine=0.93
Notting Hill  dot=0.21  cosine=0.22
```

The order of the top two flips. *John Wick* is the "bigger" film, all action. *Mad Max*, with its trace of comedy, has more nearly the *shape* of your taste.

Neither measure is the right one. Use the dot product when size carries meaning, and cosine when only the mix does.

### Step 4: A matrix does many dot products at once

Stack the three film vectors on top of each other and you have a grid of numbers, three rows by three columns: a **matrix**.

Multiply that matrix by your taste vector and you get three numbers out: your dot product with each row.

```text
scores: [0.75 0.8  0.21]
```

The same three scores as before, from one operation. That is all a matrix-times-vector product is: one dot product per row.

It is also the reason graphics processors matter so much to AI. A matrix product is thousands or millions of independent dot products, and a GPU does them all at the same time.

### Step 5: A matrix is also a machine that moves points

There is a second way to see the same operation. A matrix takes a vector in and gives a vector out. So it is a function: it *moves* points.

Multiply every point in the plane by the same 2 × 2 matrix and the whole plane rotates, or stretches, or slants, depending on the four numbers. Straight lines stay straight, and the centre stays where it is. The program rotates the point `[1, 0]` a quarter turn to `[0, 1]` with one such matrix.

A neural network layer is exactly this: multiply by a matrix to move every point, then apply a bend ([From Perceptron to Neural Network](/ai/neural-networks/perceptron-to-mlp/)). "Learning" means finding the numbers in the matrix that move the points somewhere useful.

### Step 6: Shapes are the type system

A matrix with 2 rows and 3 columns has **shape** `(2, 3)`. Shapes decide what can be multiplied:

```text
(rows, k) @ (k, cols)  ->  (rows, cols)
```

The two inner numbers must match, and they disappear. The reason is Step 4: each row of the first is dotted with each column of the second, and a dot product needs two lists of equal length.

Most bugs in machine-learning code are shape bugs. Get into the habit of reading shapes aloud as you read code: "5 tokens by 16 numbers, times 16 by 16, gives 5 by 16." When the inner numbers do not match, you have found the bug before running anything.

## What people get wrong

- **"A vector is an arrow."** An arrow is one way to picture a vector with two or three numbers. A vector is the list, and most useful ones have hundreds of entries.
- **"A bigger dot product means more similar."** It means more similar *or* simply bigger. If length should not count, use cosine.
- **"Cosine similarity is the correct measure."** It deliberately throws length away. Sometimes length is the information: how strongly, how confident, how popular.
- **"Matrix multiplication is a special, mysterious operation."** It is dot products, arranged in a grid.
- **"A × B is the same as B × A."** Usually not, and often one of them is not even allowed. Rotating then stretching is different from stretching then rotating.
- **"What works in two dimensions works in a thousand."** The rules carry over. Intuitions do not: in a thousand dimensions, almost any two random vectors are nearly at right angles.

## Try it yourself

{% include viz.html type="vector-playground" %}

Drag the sliders to move the two arrows. The panel shows the dot product, the cosine and the angle as you drag.

1. Make the dot product exactly 0. What is the angle between the arrows?
2. Double the length of `b` (double both of its numbers). The dot product doubles. What happens to the cosine?
3. Switch to **Matrix as a machine** and press Play with the Shear preset. Then find the matrix that undoes the shear.
4. Try **Squash to a line**. Afterwards, could you tell which dot started where?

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

*John Wick* wins on the dot product, 0.80 to 0.75, because its numbers are bigger. *Mad Max* wins on cosine, 0.96 to 0.93, because its shape, mostly action with a little comedy, is closer to yours. The `scores` line is the same three dot products from a single matrix product, `M @ you`, with no loop. `@` is Python's matrix-multiply operator. Rotating `[1, 0]` by 90° gives `[0, 1]`, and a `(2, 3)` by `(3, 4)` product has shape `(2, 4)`: the inner 3s match and disappear.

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
<summary>Your taste is <code>[0.8, 0.0, 0.3]</code>. A film is <code>[0.5, 1.0, 1.0]</code>. What is the dot product, and which quality contributed nothing?</summary>
<p><code>0.8 × 0.5 + 0.0 × 1.0 + 0.3 × 1.0 = 0.70</code>. Romance contributed nothing: the film is full of it, and you score it zero.</p>
</details>

<details class="check">
<summary>Two vectors have a dot product of 0. What does that say about them?</summary>
<p>They share nothing: wherever one is non-zero, the other is zero, or their agreements and disagreements cancel exactly. Drawn as arrows, they are at right angles.</p>
</details>

<details class="check">
<summary>You double every number in a film's vector. What happens to its dot product with your taste, and to its cosine?</summary>
<p>The dot product doubles. The cosine does not change, because the direction is the same and cosine divides the length out.</p>
</details>

<details class="check">
<summary>A layer has a weight matrix of shape (768, 3072). What goes in and what comes out?</summary>
<p>Used as <code>x @ W</code>, a vector of 768 numbers goes in and one of 3,072 comes out. The inner sizes, 768 and 768, must match.</p>
</details>

<details class="check">
<summary>Why does squashing the plane onto a line lose information?</summary>
<p>Many different points land on the same spot, so afterwards there is no way to tell where each came from. No matrix can undo it.</p>
</details>
