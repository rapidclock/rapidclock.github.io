---
title: "Rank and the SVD"
description: "Most big tables are secretly simple. Learn to split any matrix into layers ordered by importance, keep the few that matter, and see why that one trick is behind PCA, embeddings and LoRA."
level: Intermediate
time: 20 min
math: true
prereqs:
  - /ai/math/vectors-and-matrices/
  - /ai/math/spread-and-estimates/
next:
  - /ai/ml/clustering-and-pca/
  - /ai/neural-networks/embeddings/
  - /ai/llms/fine-tuning-and-lora/
---

## The problem

You want to adapt a language model to your company's documents. Its weights fill many gigabytes, and storing a changed copy for every customer would cost a fortune.

Then you learn that people do it with a file less than 1% of that size, and get nearly the same result. How can a change to billions of numbers be written down in a few million?

It can because the change is not billions of *unrelated* numbers. It has a pattern, and a pattern is cheaper to store than a list. This page is about finding the pattern in any table, measuring how strong it is, and throwing away the rest.

## Building the idea

### Step 1: The simplest table there is

Think of a multiplication table. Its hundred numbers come from just two lists, one down the side and one along the top. Every row is a multiple of the same row.

A matrix like that is an **outer product**, one column times one row: the number in row i and column j is the i-th number of the column times the j-th number of the row. We will call it one **layer**. It holds m × n numbers but needs only m + n to write down.

### Step 2: Real tables are a few layers added up

Four people rate five films. Suppose only two things matter: how much you like action, and how much you like romance. The table is then

```text
(who likes action) × (which films have action)  +  (who likes romance) × (which films have romance)
```

```text
ratings:
   [5.0, 4.5, 0.0, 0.5, 2.5]
   [4.0, 3.7, 1.0, 1.3, 2.5]
   [1.0, 1.3, 4.0, 3.7, 2.5]
   [0.0, 0.5, 5.0, 4.5, 2.5]
rank: 2 | numbers in the table: 20 | in the two layers: 18
```

Twenty numbers that are really two layers. The smallest number of layers that adds up to the table exactly is its **rank**. This one has rank 2.

Rank answers the question "how many independent things are going on in here?" Two equivalent ways to see it: every row is a mix of just 2 basic rows, and as a transformation the matrix squashes whatever you feed it onto a flat sheet of 2 dimensions.

Eighteen numbers instead of twenty is no great saving. But the table costs m × n and the layers cost r × (m + n), and that gap explodes with size. For a 4096 × 4096 matrix, 16.8 million numbers become 131,072 at rank 16. That is 0.8%.

### Step 3: Find the layers in any matrix

Here we built the table from known layers. Usually you have only the table. The **singular value decomposition**, or **SVD**, takes any matrix and returns its layers:

$$M = s_1 u_1 v_1^\top + s_2 u_2 v_2^\top + s_3 u_3 v_3^\top + \dots$$

Each term is a column pattern u times a row pattern v, both of length 1, times a strength s, the **singular value**. Two promises come with it:

- the layers arrive **strongest first**;
- the patterns are **at right angles** to one another, so no layer repeats what another has said.

You may see it packed into one line as $$M = U S V^\top$$. It is the same sum. For the ratings:

```text
strengths: [11.18  7.47  0.    0.  ]
directions at right angles: True
```

Two layers with real strength and two with none. The SVD has counted for us: rank 2.

You do not need to know how a computer finds it. The idea is to look for the single layer closest to the whole table, subtract it, and repeat on what is left.

### Step 4: Real data is never exactly simple

People are not formulas. Add a little random mood to every rating. Now no row is an exact mix of the others, and strictly the rank jumps to 4, the maximum for this table. The strengths tell the true story:

```text
strengths with noise: [11.03  7.48  0.28  0.26]
```

Two big, two tiny. The big ones are taste, and the tiny ones are mood. Keep only the strongest k and see how much of the table is lost:

```text
keep 1: 56.2% of the table is lost
keep 2: 2.9% of the table is lost
keep 3: 1.9% of the table is lost
keep 4: 0.0% of the table is lost
```

Two layers hold all but 2.9% of it. The third and fourth improve the copy by reproducing noise. ("Lost" compares lengths here. Lay the table out as one long vector, and after one layer the missing part is 56.2% as long as the whole. Step 6 compares squares. By that measure one layer loses only 32%.)

This is the theorem that makes the SVD so useful: **the first k layers are the best possible copy that k layers can make.** No cleverer choice exists.

### Step 5: It works only if there is structure

Try it at scale: two matrices of 200 × 200, each cut down to 4 layers, 4% of the numbers.

```text
structured 200 x 200, keep 4 layers (1,600 of 40,000 numbers): 5% lost
random     200 x 200, keep 4 layers (1,600 of 40,000 numbers): 96% lost
```

The one with structure survives almost untouched. The random one is destroyed. Random numbers have no pattern to exploit, so the strengths fall away slowly, no layer stands out, and none can be spared cheaply.

So compressing by rank is a bet that the matrix has few things going on. LoRA makes exactly this bet, about the *change* to a model's weights during fine-tuning ([Fine-tuning and LoRA](/ai/llms/fine-tuning-and-lora/)). It writes the change as B × A with a rank such as 16, and trains only A and B. The bet usually pays, because adapting a model to one task is a much simpler thing than building it.

### Step 6: PCA is the SVD of centred data

Take a table with one row per person and columns for height and weight. Subtract each column's average, then take the SVD. The first row pattern $$v_1$$ is now the direction in which people differ the most:

```text
first direction: 0.65 height, 0.76 weight, holding 96% of the variance
```

That is a mix of height and weight, which you might call "size". (It depends on the units. With height in metres the same people give 0.01 height and 1.00 weight, because the numbers in kilograms then vary far more. So divide each column by its spread first if the units have nothing to do with each other.) One number per person along that direction keeps 96% of the variance. This is **principal component analysis**, or **PCA**, and it is how people squeeze 768-dimensional embeddings onto a two-dimensional plot ([Clustering and PCA](/ai/ml/clustering-and-pca/)).

The variance along each direction is proportional to its strength *squared*. That is why the program squares `s` before taking shares.

One term you will meet elsewhere: these directions are the **eigenvectors** of the covariance matrix, meaning directions which that matrix stretches without turning. You will not need more than that here.

## What people get wrong

- **"Rank is the size of the matrix."** It is at most the smaller side, and it can be far less. A 1000 × 1000 multiplication table has rank 1.
- **"Real data has low rank."** Strictly, almost never, because noise fills in every direction. It is *close to* a low-rank matrix. Look at the strengths, not at the exact rank.
- **"LoRA assumes the model's weights are low rank."** Only the change to them. The weights themselves stay as they are, at full rank.
- **"The layers mean something, like action and romance."** The SVD returns the best patterns at right angles, not the most meaningful. They are usually mixtures, and their signs are arbitrary.
- **"Skipping the centring makes little difference to PCA."** Without it the first direction simply points at the average, which you knew already.

## Try it yourself

{% include viz.html type="rank-layers" %}

1. With the plus sign, keep 1 layer. What does a single column-times-row look like? How many do you need for an exact copy?
2. Slide back to 0 layers, choose the checked cloth and predict its rank. Then slide.
3. Now the diagonal line. It looks as simple as the others. How many layers does it need, and why?
4. Compare the strengths of the disc with those of pure noise. Which one could you compress? (The first bar of the noise is tall too. It holds only the average grey. Look at what comes after it.)

## Build it by hand

**What you will have at the end.** A function that rebuilds any matrix from its strongest layers, a test of when that works and when it fails, and PCA in three lines.

**Before you start.** [Matrices](/ai/math/vectors-and-matrices/) for the matrix product, and [Averages, Spread and Estimates](/ai/math/spread-and-estimates/) for variance.

### Build 1: Make a table out of two layers

```python
# Four people, five films: two action films, two romances, one that is both.
likes_action, likes_romance = np.array([5.0, 4.0, 1.0, 0.0]), np.array([0.0, 1.0, 4.0, 5.0])
is_action, is_romance = np.array([1.0, 0.9, 0.0, 0.1, 0.5]), np.array([0.0, 0.1, 1.0, 0.9, 0.5])
ratings = np.outer(likes_action, is_action) + np.outer(likes_romance, is_romance)
print("ratings:")
for row in np.round(ratings, 1).tolist():
    print("  ", row)
print("rank:", np.linalg.matrix_rank(ratings), "| numbers in the table:", ratings.size, "| in the two layers:", 2 * (4 + 5))
```

Each `np.outer` is one layer. `matrix_rank` counts how many layers have a strength above rounding error.

### Build 2: Take it apart again

```python
U, s, Vt = np.linalg.svd(ratings, full_matrices=False)
print("strengths:", np.round(np.abs(s), 2))
print("directions at right angles:", bool(np.allclose(Vt[:2] @ Vt[:2].T, np.eye(2))))
```

`np.linalg.svd` returns the column patterns, the strengths and the row patterns. `full_matrices=False` leaves out patterns that have no strength to go with them. If the row patterns are at right angles and of length 1, multiplying them by their own transpose gives the identity.

### Build 3: Rebuild from the top k

```python
def keep_top(M: np.ndarray, k: int) -> np.ndarray:
    """Rebuild M from its k strongest layers."""
    U, s, Vt = np.linalg.svd(M, full_matrices=False)
    return sum(s[i] * np.outer(U[:, i], Vt[i]) for i in range(k))
```

Each term is one layer: strength × column × row. This is the formula from Step 3, stopped early.

### Build 4: Add noise, then cut

```python
rng = np.random.default_rng(0)
noisy = ratings + rng.normal(0, 0.2, ratings.shape)
print("strengths with noise:", np.round(np.linalg.svd(noisy)[1], 2))
for k in (1, 2, 3, 4):
    gap = np.linalg.norm(keep_top(noisy, k) - noisy) / np.linalg.norm(noisy)
    print(f"keep {k}: {gap:.1%} of the table is lost")
```

`np.linalg.norm` of a matrix is the square root of the sum of its squared entries, its length if you laid it out as one long vector. `gap` is the length of what is missing, as a share of the whole.

### Build 5: Structure against noise

```python
# A 200 x 200 matrix: a few layers of structure, or pure noise.
structured = rng.normal(0, 1, (200, 4)) @ rng.normal(0, 1, (4, 200)) + rng.normal(0, 0.1, (200, 200))
random = rng.normal(0, 1, (200, 200))
for name, M in (("structured", structured), ("random", random)):
    gap = np.linalg.norm(keep_top(M, 4) - M) / np.linalg.norm(M)
    print(f"{name:10s} 200 x 200, keep 4 layers (1,600 of 40,000 numbers): {gap:.0%} lost")
```

A (200, 4) matrix times a (4, 200) matrix has rank 4 at most, because everything has to squeeze through the 4 in the middle. This is precisely the shape of a LoRA adapter.

### Build 6: PCA

```python
# PCA is the SVD of centred data: height (cm) and weight (kg) of 500 people.
size = rng.normal(0, 1, 500)
people = np.column_stack([170 + 8 * size + rng.normal(0, 2, 500), 70 + 9 * size + rng.normal(0, 3, 500)])
centred = people - people.mean(axis=0)
_, s, Vt = np.linalg.svd(centred, full_matrices=False)
first = Vt[0] if Vt[0, 0] >= 0 else -Vt[0]
print(f"first direction: {first[0]:.2f} height, {first[1]:.2f} weight, holding {s[0] ** 2 / (s ** 2).sum():.0%} of the variance")
```

The line before the last flips the direction if it happens to come out pointing backwards. The SVD does not care which way round it is.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
ratings:
   [5.0, 4.5, 0.0, 0.5, 2.5]
   [4.0, 3.7, 1.0, 1.3, 2.5]
   [1.0, 1.3, 4.0, 3.7, 2.5]
   [0.0, 0.5, 5.0, 4.5, 2.5]
rank: 2 | numbers in the table: 20 | in the two layers: 18
strengths: [11.18  7.47  0.    0.  ]
directions at right angles: True
strengths with noise: [11.03  7.48  0.28  0.26]
keep 1: 56.2% of the table is lost
keep 2: 2.9% of the table is lost
keep 3: 1.9% of the table is lost
keep 4: 0.0% of the table is lost
structured 200 x 200, keep 4 layers (1,600 of 40,000 numbers): 5% lost
random     200 x 200, keep 4 layers (1,600 of 40,000 numbers): 96% lost
first direction: 0.65 height, 0.76 weight, holding 96% of the variance
```

**Break it on purpose.** Skip the centring: change `centred = people - people.mean(axis=0)` to `centred = people`. The last line changes:

```text
first direction: 0.92 height, 0.38 weight, holding 100% of the variance
```

It now claims a perfect 100%, which looks like better news. But the direction, 0.92 and 0.38, is just the arrow from zero to the average person, 170 cm and 70 kg. It says nothing about how people *differ*.

### Take it further

- Load a photo as a matrix of grey values and rebuild it from 5, 20 and 50 layers. At what point would you accept the copy? (After `pip install pillow`, `from PIL import Image` and `np.asarray(Image.open("photo.jpg").convert("L"), dtype=float)` give you the matrix.)
- Hide one rating in the noisy table by replacing it with the average of the other four in its row, then rebuild with k = 2. How close does the guess come? Now put the guess into the empty place, rebuild again, and repeat that 50 times. (The first rating is 5.0. The average of its row is 1.9, one rebuild gives 2.9, and 50 give 4.9.) This is the idea behind early film recommenders.
- Find the strongest layer yourself: start with a random `v`, and repeat `u = M @ v`, `v = M.T @ u`, dividing `v` by its length each time. Compare the result with the first row of `Vt`.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
keep_top(M, k):
    U, s, V = svd(M)                     # layers, strongest first
    copy = zeros the shape of M
    repeat for i from 0 to k - 1:
        copy = copy + s[i] * outer(column i of U, row i of V)
    return copy

pca(data):
    centred = data - average of each column
    U, s, V = svd(centred)
    return rows of V as directions, s*s / sum(s*s) as shares of variance
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Rank and the SVD: how many simple layers a matrix is really made of."""
import numpy as np

def keep_top(M: np.ndarray, k: int) -> np.ndarray:
    """Rebuild M from its k strongest layers."""
    U, s, Vt = np.linalg.svd(M, full_matrices=False)
    return sum(s[i] * np.outer(U[:, i], Vt[i]) for i in range(k))

def main() -> None:
    # Four people, five films: two action films, two romances, one that is both.
    likes_action, likes_romance = np.array([5.0, 4.0, 1.0, 0.0]), np.array([0.0, 1.0, 4.0, 5.0])
    is_action, is_romance = np.array([1.0, 0.9, 0.0, 0.1, 0.5]), np.array([0.0, 0.1, 1.0, 0.9, 0.5])
    ratings = np.outer(likes_action, is_action) + np.outer(likes_romance, is_romance)
    print("ratings:")
    for row in np.round(ratings, 1).tolist():
        print("  ", row)
    print("rank:", np.linalg.matrix_rank(ratings), "| numbers in the table:", ratings.size, "| in the two layers:", 2 * (4 + 5))

    U, s, Vt = np.linalg.svd(ratings, full_matrices=False)
    print("strengths:", np.round(np.abs(s), 2))
    print("directions at right angles:", bool(np.allclose(Vt[:2] @ Vt[:2].T, np.eye(2))))

    rng = np.random.default_rng(0)
    noisy = ratings + rng.normal(0, 0.2, ratings.shape)
    print("strengths with noise:", np.round(np.linalg.svd(noisy)[1], 2))
    for k in (1, 2, 3, 4):
        gap = np.linalg.norm(keep_top(noisy, k) - noisy) / np.linalg.norm(noisy)
        print(f"keep {k}: {gap:.1%} of the table is lost")

    # A 200 x 200 matrix: a few layers of structure, or pure noise.
    structured = rng.normal(0, 1, (200, 4)) @ rng.normal(0, 1, (4, 200)) + rng.normal(0, 0.1, (200, 200))
    random = rng.normal(0, 1, (200, 200))
    for name, M in (("structured", structured), ("random", random)):
        gap = np.linalg.norm(keep_top(M, 4) - M) / np.linalg.norm(M)
        print(f"{name:10s} 200 x 200, keep 4 layers (1,600 of 40,000 numbers): {gap:.0%} lost")

    # PCA is the SVD of centred data: height (cm) and weight (kg) of 500 people.
    size = rng.normal(0, 1, 500)
    people = np.column_stack([170 + 8 * size + rng.normal(0, 2, 500), 70 + 9 * size + rng.normal(0, 3, 500)])
    centred = people - people.mean(axis=0)
    _, s, Vt = np.linalg.svd(centred, full_matrices=False)
    first = Vt[0] if Vt[0, 0] >= 0 else -Vt[0]
    print(f"first direction: {first[0]:.2f} height, {first[1]:.2f} weight, holding {s[0] ** 2 / (s ** 2).sum():.0%} of the variance")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
ratings:
   [5.0, 4.5, 0.0, 0.5, 2.5]
   [4.0, 3.7, 1.0, 1.3, 2.5]
   [1.0, 1.3, 4.0, 3.7, 2.5]
   [0.0, 0.5, 5.0, 4.5, 2.5]
rank: 2 | numbers in the table: 20 | in the two layers: 18
strengths: [11.18  7.47  0.    0.  ]
directions at right angles: True
strengths with noise: [11.03  7.48  0.28  0.26]
keep 1: 56.2% of the table is lost
keep 2: 2.9% of the table is lost
keep 3: 1.9% of the table is lost
keep 4: 0.0% of the table is lost
structured 200 x 200, keep 4 layers (1,600 of 40,000 numbers): 5% lost
random     200 x 200, keep 4 layers (1,600 of 40,000 numbers): 96% lost
first direction: 0.65 height, 0.76 weight, holding 96% of the variance
```

The ratings table is exactly two layers. With noise it is nearly two. A large structured matrix loses only 5% when it is cut down to 4% of the numbers, and a random one loses almost everything.

## Where it shows up

- **LoRA** stores a fine-tuned model's changes as two thin matrices ([Fine-tuning and LoRA](/ai/llms/fine-tuning-and-lora/)).
- **PCA** finds the main directions in data, for plotting, compressing and cleaning ([Clustering and PCA](/ai/ml/clustering-and-pca/)).
- **Word vectors** can be made by taking the SVD of a table of which words occur together ([Embeddings](/ai/neural-networks/embeddings/)).
- **Recommenders** fill in the ratings you never gave by assuming that the full table of tastes has low rank.

## Limits

- Computing a full SVD of a very large matrix is slow. In practice one computes only the top few layers.
- "Best copy" means the smallest total squared error. A small error on a rare but vital entry does not count for more.
- The patterns are straight-line mixtures. Data that lies on a curve needs other tools.

## Check yourself

<details class="check">
<summary>What is the rank of <code>[[1, 2, 3], [2, 4, 6], [3, 6, 9]]</code>?</summary>
<p>1. Every row is a multiple of [1, 2, 3], so one column times one row makes the whole table.</p>
</details>

<details class="check">
<summary>A 1000 × 1000 matrix is stored at rank 8. How many numbers is that, and what share of the original?</summary>
<p>8 × (1000 + 1000) = 16,000, which is 1.6% of a million.</p>
</details>

<details class="check">
<summary>The strengths of a matrix are 50, 30, 0.4, 0.3, 0.3. How many layers would you keep?</summary>
<p>Two. The sharp drop after the second says that the rest is most likely noise.</p>
</details>

<details class="check">
<summary>Why is a diagonal line hard to build from column-times-row layers, even though it looks simple?</summary>
<p>No row is a multiple of any other: each has its single 1 in a different place. There are as many independent rows as there are rows, so the rank is full.</p>
</details>

<details class="check">
<summary>A (4096, 16) matrix is multiplied by a (16, 4096) matrix. What is the highest rank the result can have?</summary>
<p>16. Everything passes through the 16 numbers in the middle, so at most 16 independent things can come out.</p>
</details>
