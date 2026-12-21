# Build it by hand: M1. Vectors and matrices

Program: `code/m1_vectors.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A film recommender in thirty lines that scores films against your taste with a dot product, then the same scores from one matrix product.

**Before you start.** [NumPy for this track](m0-numpy.md), builds 1 and 6.

## Build 1: Describe things as vectors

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

## Build 2: Measure agreement with a dot product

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

## Build 3: Stack the vectors into a matrix

Three dot products in a loop are fine. Three million are not. Stack the film vectors as the rows of a grid, a **matrix**, and one operation computes every dot product.

```python
# 2. A matrix is a stack of vectors. Matrix @ vector = all dot products at once.
M = np.stack(list(films.values()))          # shape (3 films, 3 features)
print("scores:", np.round(M @ you, 2))      # same three numbers as above
```

`M @ you` takes the dot product of each row of `M` with `you`. The output has one number per row. A neural network layer is exactly this line with a learned `M`.

## Build 4: A matrix is also a function

The same operation has a second reading. A matrix takes a vector in and gives a vector out, so it is a function that moves points around.

```python
# 3. A matrix is also a function that moves points: rotate by 90 degrees.
rotate = np.array([[0.0, -1.0], [1.0, 0.0]])
print("rotated:", rotate @ np.array([1.0, 0.0]))
```

The point (1, 0), pointing east, comes out as (0, 1), pointing north. Each column of the matrix says where one axis ends up.

## Build 5: Make the shapes line up

Most bugs in machine learning code are shape bugs. The rule for `@` is that the inner sizes must match.

```python
# 4. Shapes must line up: (rows, k) @ (k, cols) -> (rows, cols).
A, B = np.ones((2, 3)), np.ones((3, 4))
print("shape:", (A @ B).shape)
```

`(2, 3) @ (3, 4)` gives `(2, 4)`. The two 3s meet in the middle and vanish.

## Check it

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

## Take it further

- Add a fourth feature (say, "scary") to every film and to `you`. Nothing else in the program should need to change. Why not?
- Rank ten films of your own by cosine similarity using `np.argsort`.
- Write the dot product and the matrix-vector product as plain Python loops and check them against `@`.
- Real recommenders learn the film vectors from viewing data instead of typing them in. The embeddings page (N5) builds vectors that way.
