---
title: "Tensors"
description: "A tensor is a NumPy array with a passport: a shape, a type and a place. Learn to read the three labels, make the handful of moves every model needs, and catch the one mistake that raises no error."
level: Beginner
time: 20 min
kind: guide
requires:
  python: [torch, numpy]
prereqs:
  - /ai/math/numpy/
next:
  - /ai/pytorch/gradients/
---

## Why it matters

A network takes a block of numbers and gives back a block of numbers. In PyTorch that block is a **tensor**. If you have used NumPy arrays, most of it is familiar: slicing, `@`, broadcasting and masks all work the same way. (Only a slice can't run backwards. `x.flip(0)` does what `x[::-1]` does in NumPy.)

This page is about the rest. It shows where a tensor behaves differently, and the few moves that turn up in every model. They deserve half an hour, because most of the errors in your first month will be about a tensor with the wrong shape, of the wrong type, or in the wrong place.

## The mental model

### Step 1: Numbers with three labels

Every tensor carries three labels.

| Label | The question it answers | A typical value |
| --- | --- | --- |
| `shape` | How many numbers, in which directions? | `(32, 3, 224, 224)` |
| `dtype` | What kind of number? | `torch.float32` |
| `device` | Whose memory are they in? | `cpu`, `cuda`, `mps` |

Two tensors can work together only if their labels fit. When something breaks, print all three before you think about anything else.

```python
"""Numbers with three labels: a shape, a type and a place."""
import numpy as np
import torch
from torch import nn

if __name__ == "__main__":
    readings = torch.tensor([[21.0, 0.40], [19.5, 0.55], [23.1, 0.35]])
    print(readings.shape, readings.dtype, readings.device)

    print("whole numbers become", torch.tensor([3, 1, 2]).dtype)
    print("NumPy numbers stay  ", torch.tensor(np.array([21.0, 0.40])).dtype)

    layer = nn.Linear(2, 1)
    print("3 rows in, 3 answers out:", layer(readings).shape)
    try:
        layer(torch.tensor(np.array([[21.0, 0.40]])))
    except RuntimeError as err:
        print("RuntimeError:", err)
    print("after .float():", layer(torch.tensor(np.array([[21.0, 0.40]])).float()).shape)
```

```text
torch.Size([3, 2]) torch.float32 cpu
whole numbers become torch.int64
NumPy numbers stay   torch.float64
3 rows in, 3 answers out: torch.Size([3, 1])
RuntimeError: mat1 and mat2 must have the same dtype, but got Double and Float
after .float(): torch.Size([1, 1])
```

The line about NumPy is the one to remember. NumPy makes 64-bit numbers. The weights in a layer have 32 bits, because half the size means half the memory and about twice the speed. A layer, and `@`, will not mix the two. Plain arithmetic does, without a word: 32 bits plus 64 bits gives 64 bits. So write `.float()` once, where the data comes in.

### Step 2: The first direction is the batch

A layer is made for a stack of examples, not for a single one. The stack is the first number in the shape. (Some layers for sequences, such as `nn.GRU`, want it second unless you write `batch_first=True`. [Their page](/ai/pytorch/sequences/) comes back to that.) That is why three rows went into `nn.Linear(2, 1)` above and three answers came out. The layer knows about 2 and 1. It doesn't care about the 3.

Read a shape aloud, in words:

| Shape | Say it like this |
| --- | --- |
| `(64, 10)` | 64 rows, 10 columns each |
| `(32, 3, 224, 224)` | 32 pictures, 3 colours, 224 high, 224 wide |
| `(16, 50, 256)` | 16 sentences, 50 words each, 256 numbers for each word |

If you can't say what each number means, that is where your bug is.

### Step 3: A shape is a way of reading

In memory there are no rows and columns. There is one long strip of numbers. The shape says how to read it, and the **strides** say how far to jump: so many places along the strip for one step down, so many for one step to the right.

This is why some operations cost nothing. `.T` moves no numbers at all. It swaps the two jumps.

```python
"""Several tensors can read the same numbers in memory."""
import torch

if __name__ == "__main__":
    grid = torch.arange(6).view(2, 3)
    turned = grid.T
    print("grid  ", grid.tolist(), "steps", grid.stride())
    print("turned", turned.tolist(), "steps", turned.stride())

    turned[0, 1] = 99
    print("write in one, read in the other:", grid.tolist())

    try:
        turned.view(6)
    except RuntimeError as err:
        print("RuntimeError:", str(err).split(" (")[0])
    print("reshape copies if it must:", turned.reshape(6).tolist())
```

```text
grid   [[0, 1, 2], [3, 4, 5]] steps (3, 1)
turned [[0, 3], [1, 4], [2, 5]] steps (1, 3)
write in one, read in the other: [[0, 1, 2], [99, 4, 5]]
RuntimeError: view size is not compatible with input tensor's size and stride
reshape copies if it must: [0, 99, 1, 4, 2, 5]
```

Two tensors, one strip. Write into one, and the other changes. The error message says it in PyTorch's own words: `view` promises never to copy, and for the turned grid no single jump size reads the strip in the right order. `reshape` makes no such promise. It copies when it has to.

## Try it yourself

The strip on top is the memory. Below it is the tensor you see. Step through, and watch where each number is fetched from.

{% include viz.html type="tensor-strip" %}

1. Start with **x**. The jumps are 4 and 1, and the reading runs straight along the strip.
2. Choose **x.T**. The strip is the same. Only the jumps have changed places, and the reading hops about.
3. Choose **x.reshape(4, 3)**. Compare it with **x.T**. The shape is the same, and the letter is ruined.
4. Choose **x[:, 1:3]**. A slice is also only a way of reading. It starts at place 1 and skips what it doesn't need.
5. Choose **x.T.view(12)**. Look for one jump size that would work.

## Moving axes is not re-reading

The third choice in the visual, `reshape`, is a mistake that people really make. The shapes match, no error appears, and the network trains on noise. Here it is with a picture you can recognise:

```python
"""Moving axes and re-reading numbers are different things."""
import torch


def show(picture: torch.Tensor) -> str:
    return "\n".join("".join("#" if dot else "." for dot in row) for row in picture)


if __name__ == "__main__":
    letter = torch.tensor([[1, 0, 0],
                           [1, 0, 0],
                           [1, 0, 0],
                           [1, 1, 1]])
    print("the letter, 4 x 3", show(letter), sep="\n")
    print("letter.T, 3 x 4", show(letter.T), sep="\n")
    print("letter.reshape(3, 4)", show(letter.reshape(3, 4)), sep="\n")
```

```text
the letter, 4 x 3
#..
#..
#..
###
letter.T, 3 x 4
####
...#
...#
letter.reshape(3, 4)
#..#
..#.
.###
```

The rule: **use `permute`, `transpose` or `.T` to change the order of the directions. Use `reshape` or `flatten` only to merge neighbours or split them apart.** (`.T` is for two directions only. On a batch of pictures it turns all four round, and PyTorch warns that this will be an error one day.) After any of them, look at one example.

## Three photos become one batch

Image libraries put the colour last and use whole numbers from 0 to 255. PyTorch layers want the colour in front of height and width, and small decimal numbers. Five moves get you there, and you will use them all your life:

```python
"""Turn three photos, as an image library loads them, into one batch for a network."""
import numpy as np
import torch

if __name__ == "__main__":
    # Height, width, colour. One byte for each value. Pillow gives you this. (OpenCV too, but with blue first.)
    photos = [np.full((4, 6, 3), shade, dtype=np.uint8) for shade in (0, 128, 255)]

    batch = torch.stack([torch.from_numpy(p) for p in photos])
    print("stack     ", tuple(batch.shape), batch.dtype)
    batch = batch.permute(0, 3, 1, 2)
    print("permute   ", tuple(batch.shape), "colour moves in front of height and width")
    batch = batch.float() / 255
    print("scale     ", tuple(batch.shape), batch.dtype, "largest", batch.max().item())

    mean = torch.tensor([0.485, 0.456, 0.406]).view(1, 3, 1, 1)
    print("subtract  ", tuple((batch - mean).shape), "one mean for each colour")

    print("flatten(1)", tuple(batch.flatten(1).shape), "one long row for each photo")
    print("one photo ", tuple(batch[0].shape), "then unsqueeze(0):", tuple(batch[0].unsqueeze(0).shape))
    print("cat       ", tuple(torch.cat([batch, batch]).shape), "a longer batch, no new dimension")
```

```text
stack      (3, 4, 6, 3) torch.uint8
permute    (3, 3, 4, 6) colour moves in front of height and width
scale      (3, 3, 4, 6) torch.float32 largest 1.0
subtract   (3, 3, 4, 6) one mean for each colour
flatten(1) (3, 72) one long row for each photo
one photo  (3, 4, 6) then unsqueeze(0): (1, 3, 4, 6)
cat        (6, 3, 4, 6) a longer batch, no new dimension
```

Look at the pair `stack` and `cat`. Both join tensors. `stack` makes a new direction, so three photos become a batch. `cat` makes an existing one longer, so two batches become a bigger batch.

`view(1, 3, 1, 1)` is there so that broadcasting lines the three means up with the three colours. A size of 1 means "the same for all of these".

## Pick one number from each row

A classifier says for every class how sure it is. Its loss needs one number from each row: how sure it was of the right class. The rows you want are 0, 1, 2, 3. The columns are the labels. Hand both lists over at once.

```python
"""Pick one number from each row, keep some rows, find the best few."""
import torch

if __name__ == "__main__":
    # One row for each email, one column for each folder: how sure a model is.
    folders = ["work", "family", "spam"]
    sure = torch.tensor([[0.70, 0.20, 0.10],
                         [0.10, 0.30, 0.60],
                         [0.45, 0.40, 0.15],
                         [0.05, 0.90, 0.05]])
    truth = torch.tensor([0, 2, 1, 1])

    guess = sure.argmax(dim=1)
    print("guess:   ", [folders[i] for i in guess])
    print("correct: ", (guess == truth).float().mean().item())

    rows = torch.arange(len(truth))
    print("given to the true folder:", sure[rows, truth])
    print("the same with gather:    ", sure.gather(1, truth[:, None]).squeeze(1))

    unsure = sure.max(dim=1).values < 0.5
    print("ask a person about email:", unsure.nonzero().flatten().tolist())
    best = sure.topk(2, dim=1)
    print("best two folders of email 2:", [folders[i] for i in best.indices[2]])
```

```text
guess:    ['work', 'spam', 'work', 'family']
correct:  0.75
given to the true folder: tensor([0.7000, 0.6000, 0.4000, 0.9000])
the same with gather:     tensor([0.7000, 0.6000, 0.4000, 0.9000])
ask a person about email: [2]
best two folders of email 2: ['work', 'family']
```

`sure[rows, truth]` reads as "row 0 at column 0, row 1 at column 2, ...". `gather` says the same thing in the older style. You will see it in other people's code, so it helps to have met it.

## Everything meets everything

One matrix product, `a @ b.T`, compares every row of `a` with every row of `b`. It is behind recommendations, search, and the attention in every language model. Here people meet films:

```python
"""One matrix product: every person meets every film."""
import torch

if __name__ == "__main__":
    # The three numbers: how much action, how much romance, how much space.
    people = {"Ana": [0.9, 0.1, 0.8], "Ben": [0.1, 0.9, 0.0], "Chi": [0.0, 0.5, 1.0]}
    films = {"Star Chase": [0.8, 0.1, 0.9], "Paris in May": [0.0, 1.0, 0.0],
             "Moon Garden": [0.1, 0.4, 0.9], "Fast Lane": [1.0, 0.1, 0.0]}
    taste = torch.tensor(list(people.values()))
    content = torch.tensor(list(films.values()))

    match = taste @ content.T
    print(tuple(taste.shape), "@", tuple(content.T.shape), "=", tuple(match.shape))
    for name, film in zip(people, match.argmax(dim=1)):
        print(f"{name}: {list(films)[film]}")

    by_name = torch.einsum("pt,ft->pf", taste, content)     # p person, f film, t topic
    print("einsum agrees:", torch.allclose(match, by_name))
```

```text
(3, 3) @ (3, 4) = (3, 4)
Ana: Star Chase
Ben: Paris in May
Chi: Moon Garden
einsum agrees: True
```

(3 people, 3 topics) times (3 topics, 4 films) gives (3 people, 4 films). The size in the middle has to match, and it disappears. With more than two directions it gets hard to see which one is in the middle. Then `einsum` pays off, because you name them. The letter that is missing after the arrow is the one that gets summed.

## Mistakes that bite

**A column against a row.** This is the worst one, because nothing complains. A layer with one output returns shape `(3, 1)`. Your labels have shape `(3,)`. Subtract them:

```python
"""The mistake that raises no error: a column against a row."""
import torch

if __name__ == "__main__":
    predicted = torch.tensor([[2.0], [4.0], [6.0]])   # what a layer with one output returns
    truth = torch.tensor([2.0, 4.0, 6.0])             # what a file gives you

    gap = predicted - truth
    print("shape of the difference:", tuple(gap.shape))
    print("mean squared error:", round((gap ** 2).mean().item(), 2), "for perfect predictions")
    print("after squeeze(1):  ", ((predicted.squeeze(1) - truth) ** 2).mean().item())
```

```text
shape of the difference: (3, 3)
mean squared error: 5.33 for perfect predictions
after squeeze(1):   0.0
```

Broadcasting stretched both into a 3 × 3 table, and every prediction was compared with every label. A model trained on this loss learns to predict the average for everyone. Before a loss that subtracts, the two shapes must be **equal**. (The loss for classes, `cross_entropy`, is different: it wants a row of scores and one number for each example. [Training](/ai/pytorch/training/) has the list.)

- **`squeeze()` without a number.** It removes every direction of size 1. On the day your last batch holds one example, it removes the batch as well. Write `squeeze(1)`.
- **`torch.Tensor(3)`** with a capital T gives you three uninitialised numbers, not the number 3. Write `torch.tensor(3)`.
- **An underscore at the end changes the tensor itself.** `x.add_(1)` writes into `x`, and so into every view of it. `x.add(1)` returns a new one.
- **`torch.from_numpy(a)` shares memory with `a`.** Change one, and the other changes. `torch.tensor(a)` copies.
- **The number of a class is an index, so it must be a whole number.** `torch.int64` for the number of a class or a word, `float32` for everything you do arithmetic on. A price belongs to the second kind, and so do yes and no, as 1.0 and 0.0.

## Your turn

You have `prices` of shape `(5, 12)`: five shops, twelve months. Write one line for each. The answers are underneath.

1. The most expensive month of each shop, as five month numbers.
2. All prices with each shop's own mean subtracted.
3. The price of shop 0 in month 3, shop 1 in month 0, shop 2 in month 11, and nothing else.
4. A table of shape `(5, 4)` with the mean of each quarter.

<details class="check" markdown="1">
<summary>One line each</summary>

```python
import torch

if __name__ == "__main__":
    prices = torch.arange(60.0).reshape(5, 12)
    print(prices.argmax(dim=1).tolist())
    print((prices - prices.mean(dim=1, keepdim=True)).sum(dim=1).tolist())
    print(prices[[0, 1, 2], [3, 0, 11]].tolist())
    print(prices.reshape(5, 4, 3).mean(dim=2).shape)
```

```text
[11, 11, 11, 11, 11]
[0.0, 0.0, 0.0, 0.0, 0.0]
[3.0, 12.0, 35.0]
torch.Size([5, 4])
```

The last one splits twelve months into four neighbouring groups of three. That is exactly what `reshape` is safe for.

</details>

## Check yourself

<details class="check">
<summary>x has shape (32, 3, 64, 64). What are the shapes of x[0], x[:, 0] and x.flatten(1)?</summary>
<p>(3, 64, 64) is the first picture. (32, 64, 64) is the first colour of every picture. (32, 12288) is one long row for each picture, because 3 × 64 × 64 = 12,288.</p>
</details>

<details class="check">
<summary>You need (32, 64, 64, 3) for a plotting library. Is it x.reshape(32, 64, 64, 3) or x.permute(0, 2, 3, 1)?</summary>
<p><code>permute</code>. The directions change places. <code>reshape</code> would give the same shape and coloured noise.</p>
</details>

<details class="check">
<summary>Your loss falls quickly at first and then stops, and the model predicts nearly the same value for every flat. Which two shapes do you print?</summary>
<p>The prediction and the target. If one is (n, 1) and the other (n,), every prediction is compared with every price, and the best it can do is the mean.</p>
</details>

<details class="check">
<summary>Why does x.T take no time, even for a tensor with a billion numbers?</summary>
<p>No number moves. The new tensor reads the same strip of memory with the two jump sizes swapped.</p>
</details>
