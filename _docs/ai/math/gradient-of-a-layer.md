---
title: "The Gradient of a Layer"
description: "Work out the slope for every weight in a layer by hand, watch the pieces stack into one matrix product, and train a classifier with it. This is the calculation inside every neural network."
level: Beginner
time: 20 min
math: true
prereqs:
  - /ai/math/vectors-and-matrices/
  - /ai/math/derivatives-and-gradients/
  - /ai/math/gradient-descent/
  - /ai/math/softmax-and-likelihood/
next:
  - /ai/ml/linear-regression/
  - /ai/neural-networks/perceptron-to-mlp/
  - /ai/neural-networks/backpropagation-in-numpy/
---

## The problem

You can turn one dial by its slope. A single layer of GPT-2 has 768 × 3072 = 2.36 million dials, all in one matrix, and it trains on thousands of tokens at once.

Finding each slope by nudging would mean running the network twice per weight, millions of times per step. Writing out 2.36 million chain rules by hand is no better.

Real code does it in one line:

```text
slope of W = X.T @ E
```

Most courses hand you that line and move on. It looks like magic, and later pages are full of it. This page builds it from one weight and one example, using only the chain rule, so that you never have to take it on trust.

## Building the idea

### Step 1: A layer small enough to see

Two input features go in, three class scores come out. So there are six weights, `W[j, k]`, each carrying feature j to score k, plus one bias per class. There are four training examples:

| Example | Feature 0 | Feature 1 | Right class |
| --- | --- | --- | --- |
| 0 | 1 | 2 | 0 |
| 1 | 2 | 0 | 1 |
| 2 | −1 | 1 | 0 |
| 3 | 0 | −2 | 2 |

Stack the inputs into a matrix X of shape (4, 2). The scores are `Z = X @ W + b`, shape (4, 3), and softmax along each row gives the probabilities P. The right answers are stacked the same way as one-hot rows, Y.

Start with every weight at 0. All scores are 0, so every class gets one third:

```text
first prediction: [0.333 0.333 0.333] | loss: 1.0986
```

The loss is ln 3 = 1.0986, the surprise of a pure guess among three. Whenever you train a classifier, check that the first loss is close to ln(number of classes). If it is not, something is already broken.

### Step 2: Blame the scores first

[Softmax and Likelihood](/ai/math/softmax-and-likelihood/) gave us the slope for each *score*: prediction minus truth. For example 0, whose right class is 0:

```text
prediction  [ 0.333  0.333  0.333]
truth       [ 1      0      0    ]
difference  [-0.667  0.333  0.333]
```

The loss is an average over four examples, so each example counts for a quarter. Do it for every row and you have a matrix the same shape as the scores:

$$E = (P - Y) / n$$

Call E the **blame**. `E[i, k]` says: on example i, raising score k by a little would change the loss by this much per unit.

### Step 3: One weight, one example

Take one weight, `W[1, 0]`, which carries feature 1 to score 0. In example 0, feature 1 has the value 2. Nudge the weight by 0.01, and score 0 moves by 0.02. The input is the multiplier.

So by the chain rule:

```text
slope for W[1,0] = (how much score 0 moves the loss)
                 × (how much W[1,0] moves score 0)
                 = E[0,0]  × X[0,1]
                 = −0.1667 × 2  =  −0.333
```

In words: **the slope of a weight is the input it carried times the blame on the score it fed.** Both parts make sense. If the input was 0, the weight did nothing on this example and cannot be at fault. If the score carried no blame, there is nothing to fix.

For one example, all six slopes at once are "every input times every blame": a table with one row for each input and one column for each score. For example 0, with the inputs `[1, 2]` and the blame `[−0.167, 0.083, 0.083]`, it is `[[−0.167, 0.083, 0.083], [−0.333, 0.167, 0.167]]`. Such a table is called the **outer product** of the two lists, and `np.outer` makes it.

### Step 4: All the examples

The weight was used in all four examples, so its slope is the sum of four such products. When a dial affects the loss by several routes, the effects add up:

```text
example 0:   2 × (−0.167) = −0.333
example 1:   0 ×   0.083  =  0.000
example 2:   1 × (−0.167) = −0.167
example 3:  −2 ×   0.083  = −0.167
                            ------
                            −0.667
```

Look at what was just calculated. The left numbers are *column 1 of X*. The right numbers are *column 0 of E*. Multiply in pairs and add: a dot product. So

```text
slope of W[j, k] = (column j of X) · (column k of E)
```

A table holding every such dot product is exactly what a matrix product is. The only catch is that matrix multiplication takes *rows* from the left-hand matrix, and we want columns. Transposing X fixes that:

$$\nabla_W L = X^\top E$$

There is the line of magic. The program does it three ways, one weight at a time, by summing outer products and as `X.T @ E`, and gets the same answer:

```text
slope for W[1, 0], one example at a time: -0.6667
all of them, summing outer products: [[0.167, -0.333, 0.167], [-0.667, 0.083, 0.583]]
the same as X.T @ E:                 [[0.167, -0.333, 0.167], [-0.667, 0.083, 0.583]]
```

Read it as advice. The most negative entry is `W[1, 0]`: raise it. That is right, since class 0 goes with a large feature 1 in the table.

### Step 5: Shapes tell you the answer

You will forget whether it was `X.T @ E` or `E @ X.T`. You can always rebuild it, because **the slope of anything has the same shape as the thing itself**, one slope per entry.

W is (2, 3). You have X, which is (4, 2), and E, which is (4, 3). There is only one way to multiply those into a (2, 3): (2, 4) @ (4, 3). It must be `X.T @ E`.

This trick is not a proof, but it catches most mistakes. Practitioners use it every day.

### Step 6: The bias, and passing blame back

**The bias.** It is added straight to the score, so its multiplier is 1. Its slope is the blame summed over the examples: `E.sum(axis=0)`.

**The inputs.** Suppose X is not raw data but the output of an *earlier* layer. That layer needs to know how much blame its outputs carry. Input j feeds every score k through `W[j, k]`, so collect the blame from each score, weighted by the connection: $$\sum_k E_{ik} W_{jk}$$. For all of them at once, that is

$$\nabla_X L = E\,W^\top$$

Same reasoning, other direction. Shape check: (4, 3) @ (3, 2) = (4, 2), the shape of X.

That is the whole of backpropagation in miniature. Each layer receives the blame on its outputs, uses it to find the slopes for its own weights, and hands the blame on its inputs to the layer below. If an activation such as ReLU sits in between, multiply the blame by that function's slope on the way through: 1 where the input was positive, 0 where it was not. [Backpropagation](/ai/neural-networks/backpropagation/) stacks this up to any depth, and [Backpropagation for Whole Layers](/ai/neural-networks/backpropagation-in-numpy/) turns it into code.

### Step 7: Put it to work

Repeat: predict, compute the blame, find the slopes, step downhill.

```text
step   0: loss=1.0986 accuracy=0.50
step 100: loss=0.0166 accuracy=1.00
step 200: loss=0.0084 accuracy=1.00
step 300: loss=0.0057 accuracy=1.00
```

From a blind guess to 100% correct, and nothing in the loop is new to you. (Why does a blind guess among three get 0.50? All three probabilities are equal, and `argmax` then takes the first, class 0. That is right for two of the four examples.)

## What people get wrong

- **"The gradient is the error."** The *blame on the scores* is the error. The gradient of a weight is that error times the input the weight carried.
- **"Backpropagation is a different way to learn."** It only computes slopes. Gradient descent is what uses them.
- **"If the shapes fit, the gradient is right."** Shapes catch a wrong transpose. They do not catch a missing minus sign, a missing average, or two dimensions that happen to be the same size.
- **"Starting all weights at zero is fine."** Here it is, because there is only one layer. With a hidden layer every neuron would start the same, get the same blame and stay the same for ever ([Training in Practice](/ai/neural-networks/training-in-practice/)).
- **"Each example needs its own backward pass."** Matrix multiplication does the whole batch at once and adds it up on the way.

## Try it yourself

{% include viz.html type="layer-gradient" %}

1. Press Play and stop at `W[1, 0]`. Check the sum at the bottom against Step 4.
2. The columns light up together with the answer. So before you go on to the next entry, work out which two columns it will use, and predict its *sign* from them.
3. Feature 0 is 0 in the last example. Which of the slopes does that example not affect?
4. Switch to **Partly trained** and compare the blame, row by row. Which example has the least left, and why?

## Build it by hand

**What you will have at the end.** A classifier whose gradients you derived yourself, a tool that checks any gradient by measuring it, and a training loop that reaches 100%.

**Before you start.** [Gradients and the Chain Rule](/ai/math/derivatives-and-gradients/), [Matrices](/ai/math/vectors-and-matrices/) and [Softmax and Likelihood](/ai/math/softmax-and-likelihood/).

### Build 1: Forward

```python
def forward(X: np.ndarray, W: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Scores, then softmax along each row. (n, 2) @ (2, 3) + (3,) -> (n, 3)."""
    Z = X @ W + b
    e = np.exp(Z - Z.max(axis=1, keepdims=True))
    return e / e.sum(axis=1, keepdims=True)
```

`axis=1, keepdims=True` takes the maximum and the total along each row, and keeps them as a column, so that each row is divided by its own total.

### Build 2: The loss

```python
def loss(X: np.ndarray, Y: np.ndarray, W: np.ndarray, b: np.ndarray) -> float:
    """Average of -log(probability of the right class). Y is one-hot, (n, 3)."""
    return float(-np.log((Y * forward(X, W, b)).sum(axis=1)).mean())
```

Y is 1 only at the right class, so `(Y * ...).sum(axis=1)` picks one probability out of each row, and `.mean()` averages their logs. Pick first, then take the log. In the other order, `Y * np.log(...)`, a wrong class whose probability has been rounded to 0 gives 0 times minus infinity, which is `nan`.

### Build 3: The data, and a first guess

```python
# Four examples with two features; three classes, one-hot.
X = np.array([[1.0, 2.0], [2.0, 0.0], [-1.0, 1.0], [0.0, -2.0]])
Y = np.eye(3)[[0, 1, 0, 2]]
W, b = np.zeros((2, 3)), np.zeros(3)
P = forward(X, W, b)
print("first prediction:", np.round(P[0], 3), "| loss:", round(loss(X, Y, W, b), 4))
```

`np.eye(3)` is the identity matrix, and picking its rows 0, 1, 0, 2 gives the one-hot answers.

### Build 4: One weight, then all of them

```python
E = (P - Y) / len(X)
one_weight = sum(X[i, 1] * E[i, 0] for i in range(4))
print("slope for W[1, 0], one example at a time:", round(float(one_weight), 4))
outer = sum(np.outer(X[i], E[i]) for i in range(4))
print("all of them, summing outer products:", np.round(outer, 3).tolist())
print("the same as X.T @ E:                ", np.round(X.T @ E, 3).tolist())
```

The first sum is the table in Step 4. The second adds up one outer product per example. The third is the matrix product.

### Build 5: The three gradients

```python
def gradients(X: np.ndarray, Y: np.ndarray, W: np.ndarray, b: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Slope of the loss for every weight, every bias and every input."""
    E = (forward(X, W, b) - Y) / len(X)      # blame on each score, (n, 3)
    return X.T @ E, E.sum(axis=0), E @ W.T   # (2, 3), (3,), (n, 2)
```

Three lines of reasoning, three expressions: weights, bias, inputs.

### Build 6: A gradient checker

```python
def nudge(f, A: np.ndarray, h: float = 1e-6) -> np.ndarray:
    """Measure the slope of f() for every entry of A."""
    assert A.dtype == np.float64, "whole numbers and 32-bit floats round the nudge away"
    g = np.zeros_like(A)
    for i in np.ndindex(A.shape):
        keep = A[i]
        A[i] = keep + h
        up = f()
        A[i] = keep - h
        down = f()
        A[i] = keep
        g[i] = (up - down) / (2 * h)
    return g
```

This is the central difference from [Derivatives](/ai/math/derivatives/), applied to every entry of an array. `np.ndindex` runs through every position. Each entry is nudged up, nudged down and put back.

```python
rng = np.random.default_rng(0)
W, b = rng.normal(0, 1, (2, 3)), rng.normal(0, 1, 3)
f = lambda: loss(X, Y, W, b)
for name, A, g in zip(("W", "b", "X"), (W, b, X), gradients(X, Y, W, b)):
    close = np.allclose(g, nudge(f, A), atol=1e-6)
    print(f"gradient of {name}: shape {g.shape}, same as {name}: {g.shape == A.shape}, matches the nudge: {close}")
```

It is far too slow for training and perfect for testing. Check on random weights, not zeros, because zeros can hide mistakes. Keep this function, since it works on any gradient you will ever write, as long as the numbers are stored in 64 bits. The `assert` checks that. In an array of whole numbers `keep + h` is cut back to a whole number, and in 32-bit floats, which PyTorch uses, the small difference drowns in rounding. Both would give wrong slopes without an error.

### Build 7: Train

```python
W, b = np.zeros((2, 3)), np.zeros(3)
for step in range(301):
    if step % 100 == 0:
        right = (forward(X, W, b).argmax(axis=1) == Y.argmax(axis=1)).mean()
        print(f"step {step:3d}: loss={loss(X, Y, W, b):.4f} accuracy={right:.2f}")
    gW, gb, _ = gradients(X, Y, W, b)
    W, b = W - 0.5 * gW, b - 0.5 * gb
```

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
first prediction: [0.333 0.333 0.333] | loss: 1.0986
slope for W[1, 0], one example at a time: -0.6667
all of them, summing outer products: [[0.167, -0.333, 0.167], [-0.667, 0.083, 0.583]]
the same as X.T @ E:                 [[0.167, -0.333, 0.167], [-0.667, 0.083, 0.583]]
gradient of W: shape (2, 3), same as W: True, matches the nudge: True
gradient of b: shape (3,), same as b: True, matches the nudge: True
gradient of X: shape (4, 2), same as X: True, matches the nudge: True
step   0: loss=1.0986 accuracy=0.50
step 100: loss=0.0166 accuracy=1.00
step 200: loss=0.0084 accuracy=1.00
step 300: loss=0.0057 accuracy=1.00
```

**Break it on purpose.** In `gradients`, forget the average: remove `/ len(X)`. These lines change:

```text
gradient of W: shape (2, 3), same as W: True, matches the nudge: False
gradient of b: shape (3,), same as b: True, matches the nudge: False
gradient of X: shape (4, 2), same as X: True, matches the nudge: False
step 100: loss=0.0041 accuracy=1.00
step 200: loss=0.0021 accuracy=1.00
step 300: loss=0.0014 accuracy=1.00
```

The shapes are still right. Training still works, and even looks *faster*, because every step is four times as long. Only the checker notices. With a batch of 512, the same bug would multiply your learning rate by 512 and training would explode.

### Take it further

- Break it another way: write `Y - P` in place of `P - Y`. What does the loss do now, and why?
- Add a hidden layer: `H = np.maximum(0, X @ W1)`, then scores `H @ W2`. The slope of W2 is `H.T @ E`. The blame on H is `E @ W2.T`. Multiply that by `(H > 0)`, and the slope of W1 is `X.T @` the result. Check all of it with `nudge`.
- Replace softmax with the plain scores, and the loss with half the squared error. Work out the new blame. (It is still prediction minus truth.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
one training step(X, Y, W, b):
    P = softmax of each row of (X @ W + b)     # (n, classes)
    E = (P - Y) / n                            # blame on each score

    slope_W = transpose(X) @ E                 # input carried × blame fed
    slope_b = sum of E down each column
    slope_X = E @ transpose(W)                 # only if there is a layer below

    W = W - learning_rate * slope_W
    b = b - learning_rate * slope_b
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""One layer, by hand: forward, loss, every gradient, a nudge check, and training."""
import numpy as np

def forward(X: np.ndarray, W: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Scores, then softmax along each row. (n, 2) @ (2, 3) + (3,) -> (n, 3)."""
    Z = X @ W + b
    e = np.exp(Z - Z.max(axis=1, keepdims=True))
    return e / e.sum(axis=1, keepdims=True)

def loss(X: np.ndarray, Y: np.ndarray, W: np.ndarray, b: np.ndarray) -> float:
    """Average of -log(probability of the right class). Y is one-hot, (n, 3)."""
    return float(-np.log((Y * forward(X, W, b)).sum(axis=1)).mean())

def gradients(X: np.ndarray, Y: np.ndarray, W: np.ndarray, b: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Slope of the loss for every weight, every bias and every input."""
    E = (forward(X, W, b) - Y) / len(X)      # blame on each score, (n, 3)
    return X.T @ E, E.sum(axis=0), E @ W.T   # (2, 3), (3,), (n, 2)

def nudge(f, A: np.ndarray, h: float = 1e-6) -> np.ndarray:
    """Measure the slope of f() for every entry of A."""
    assert A.dtype == np.float64, "whole numbers and 32-bit floats round the nudge away"
    g = np.zeros_like(A)
    for i in np.ndindex(A.shape):
        keep = A[i]
        A[i] = keep + h
        up = f()
        A[i] = keep - h
        down = f()
        A[i] = keep
        g[i] = (up - down) / (2 * h)
    return g

def main() -> None:
    # Four examples with two features; three classes, one-hot.
    X = np.array([[1.0, 2.0], [2.0, 0.0], [-1.0, 1.0], [0.0, -2.0]])
    Y = np.eye(3)[[0, 1, 0, 2]]
    W, b = np.zeros((2, 3)), np.zeros(3)
    P = forward(X, W, b)
    print("first prediction:", np.round(P[0], 3), "| loss:", round(loss(X, Y, W, b), 4))

    E = (P - Y) / len(X)
    one_weight = sum(X[i, 1] * E[i, 0] for i in range(4))
    print("slope for W[1, 0], one example at a time:", round(float(one_weight), 4))
    outer = sum(np.outer(X[i], E[i]) for i in range(4))
    print("all of them, summing outer products:", np.round(outer, 3).tolist())
    print("the same as X.T @ E:                ", np.round(X.T @ E, 3).tolist())

    rng = np.random.default_rng(0)
    W, b = rng.normal(0, 1, (2, 3)), rng.normal(0, 1, 3)
    f = lambda: loss(X, Y, W, b)
    for name, A, g in zip(("W", "b", "X"), (W, b, X), gradients(X, Y, W, b)):
        close = np.allclose(g, nudge(f, A), atol=1e-6)
        print(f"gradient of {name}: shape {g.shape}, same as {name}: {g.shape == A.shape}, matches the nudge: {close}")

    W, b = np.zeros((2, 3)), np.zeros(3)
    for step in range(301):
        if step % 100 == 0:
            right = (forward(X, W, b).argmax(axis=1) == Y.argmax(axis=1)).mean()
            print(f"step {step:3d}: loss={loss(X, Y, W, b):.4f} accuracy={right:.2f}")
        gW, gb, _ = gradients(X, Y, W, b)
        W, b = W - 0.5 * gW, b - 0.5 * gb

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
first prediction: [0.333 0.333 0.333] | loss: 1.0986
slope for W[1, 0], one example at a time: -0.6667
all of them, summing outer products: [[0.167, -0.333, 0.167], [-0.667, 0.083, 0.583]]
the same as X.T @ E:                 [[0.167, -0.333, 0.167], [-0.667, 0.083, 0.583]]
gradient of W: shape (2, 3), same as W: True, matches the nudge: True
gradient of b: shape (3,), same as b: True, matches the nudge: True
gradient of X: shape (4, 2), same as X: True, matches the nudge: True
step   0: loss=1.0986 accuracy=0.50
step 100: loss=0.0166 accuracy=1.00
step 200: loss=0.0084 accuracy=1.00
step 300: loss=0.0057 accuracy=1.00
```

The three ways of computing the slopes agree, the nudge test confirms every gradient, and training takes the loss from 1.0986 to 0.0057.

## Where it shows up

- **Linear regression** uses the same line with a plain error in place of softmax's: `X.T @ error` ([Linear Regression](/ai/ml/linear-regression/)).
- **Every dense layer** in a neural network has these three gradients ([Backpropagation](/ai/neural-networks/backpropagation/)), including the ones inside a Transformer that you write by hand in [Build a GPT from Scratch](/ai/transformers/build-a-gpt/).
- **PyTorch** computes them for you when you call `loss.backward()`. A gradient check like this one is how its own operations are tested.
- **Low-rank fine-tuning** writes the change to W as a sum of very few outer products, and trains only those ([Fine-tuning and LoRA](/ai/llms/fine-tuning-and-lora/)).

## Limits

- The forward pass has to keep X in memory until the backward pass needs it. That is one reason why training takes far more memory than using a model. The other is that every weight also needs room for its slope and, with Adam, for two running averages.
- Slopes are only locally true. They say which way is down from here, not how far to go.
- A single layer can only draw straight boundaries between classes. More layers with a bend between them fix that, with exactly this calculation repeated.

## Check yourself

<details class="check">
<summary>An example has inputs <code>[3, 0]</code>, and the blame on its scores is <code>[0.2, −0.2]</code>. What is the slope matrix for the weights?</summary>
<p><code>[[0.6, −0.6], [0, 0]]</code>. The second row is 0 because the second input was 0.</p>
</details>

<details class="check">
<summary>X is (32, 768) and W is (768, 3072). What are the shapes of E and of the slope of W?</summary>
<p>E has the shape of the scores, (32, 3072). The slope has the shape of W, (768, 3072), which is (768, 32) @ (32, 3072).</p>
</details>

<details class="check">
<summary>Why is the slope of the bias just the blame, with no input in it?</summary>
<p>The bias is added directly to the score, so nudging it by 0.01 moves the score by 0.01 whatever the input is. Its multiplier is 1.</p>
</details>

<details class="check">
<summary>A ten-class classifier shows a loss of 7.4 before any training. What should it be, and what does the difference suggest?</summary>
<p>About ln 10 = 2.3. A much larger value means the untrained model is confidently wrong, usually because its starting weights are too large.</p>
</details>

<details class="check">
<summary>All your gradients have the right shape but the nudge test fails by exactly a factor of 64, your batch size. Where is the bug?</summary>
<p>The loss is averaged over the batch and the gradient is not, or the other way round.</p>
</details>
