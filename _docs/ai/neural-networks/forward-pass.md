---
title: "A Whole Network, Forward"
description: "Run a small network from its inputs to its loss with nothing but a pencil, then climb from nine named numbers to two lines of NumPy that work for a network of any size."
level: Beginner
time: 22 min
prereqs:
  - /ai/neural-networks/perceptron-to-mlp/
  - /ai/math/vectors-and-matrices/
next:
  - /ai/neural-networks/how-a-neuron-learns/
  - /ai/neural-networks/backpropagation/
---

## The problem

Open any real network and you find this:

```text
H = relu(X @ W1 + b1)
Y = H @ W2 + b2
```

You know what one neuron does. But where are the neurons in those two lines? Which number in `W1` belongs to which connection? If the output is wrong, where would you look?

People who skip that question can copy a network and cannot write one. They get stuck again at backpropagation, which walks the same calculation in reverse. If you can't see the numbers going forward, you have no chance of following them back.

So this page takes one tiny network and works out every number in it. Keep the network in mind, because **the next three pages use it too.**

## Building the idea

### Step 1: The network

The buses again. Two inputs, `x1` for the rain and `x2` for the head start. This time we want more than a yes or no: how late will the bus be, in tens of minutes?

Two hidden neurons read both inputs, and one output neuron reads the two hidden ones.

```text
x1 ──┬──▶ h1 ──┐
     │         ├──▶ y ──▶ compare with the truth
x2 ──┴──▶ h2 ──┘
```

Every arrow has a weight and every neuron has a bias. With two inputs feeding two neurons there are 4 weights and 2 biases, and the output neuron has 2 weights and 1 bias. That makes nine numbers:

| Neuron | Weight on the first input | Weight on the second input | Bias |
| --- | --- | --- | --- |
| h1 | 0.5 | 0.5 | −0.5 |
| h2 | −0.5 | 1 | −1 |
| y | 1 | −2 | 1 |

Nobody has trained this network. The numbers are arbitrary, as they are at the start of any training run. The hidden neurons bend with ReLU. The output neuron has no bend, because a delay can be any number.

### Step 2: The hidden neurons

Tonight it rains a little and the bus had a good head start: `x1 = 1`, `x2 = 2`. Take one neuron at a time, exactly as before.

```text
h1:   z1 =  0.5 × 1 + 0.5 × 2 − 0.5 = 1.0     bend: 1.0
h2:   z2 = −0.5 × 1 + 1.0 × 2 − 1.0 = 0.5     bend: 0.5
```

Both read the *same* inputs. They give different answers because they have different weights.

### Step 3: The output neuron

It is also just a neuron. The only news is what it reads: not the rain and the head start, but what the hidden neurons made of them.

```text
y = 1 × 1.0 − 2 × 0.5 + 1 = 1.0
```

The network predicts a delay of 1, which is ten minutes. Going from the inputs to the prediction like this is the **forward pass**.

### Step 4: How wrong was it?

Tonight the bus was on time: the truth is 0. The network said 1, so it is wrong by 1. To turn that into one number that is never negative, square it:

```text
loss = (1.0 − 0)² = 1.0
```

This is the squared error from [Linear Regression](/ai/ml/linear-regression/), and it closes the chain. The nine numbers and one evening go in, and a single number comes out that says how bad the answer was. Everything about learning is about making it smaller.

### Step 5: Another evening, and a silent neuron

Rain 2, no head start:

```text
z1 =  0.5 × 2 + 0.5 × 0 − 0.5 =  0.5     h1 = 0.5
z2 = −0.5 × 2 + 1.0 × 0 − 1.0 = −2.0     h2 = 0
y  =  1 × 0.5 − 2 × 0 + 1     =  1.5
```

The second neuron's sum is negative, so ReLU makes it 0, and tonight it has no say at all. Different inputs switch different neurons on. That is how one set of weights can behave differently in different situations. Remember the silent neuron. When we go backwards it will matter.

### Step 6: A layer is the same calculation, repeated

Look at Step 2 again. The two lines have the same form with different weights. So write the weights of the whole hidden layer in one table, one *column* per neuron:

```text
            to h1   to h2
from x1  [  0.5    −0.5  ]
from x2  [  0.5     1.0  ]        biases [ −0.5  −1.0 ]
```

This table is `W1`. The entry `W1[i, j]` belongs to the arrow **from input i to neuron j**. Cover the right column and you see neuron h1.

"Take each column, multiply it in pairs with the inputs, and add up" is what a vector times a matrix does ([Matrices](/ai/math/vectors-and-matrices/)). So the layer is `x @ W1 + b1`, followed by the bend. The output layer has a table of its own, with one column because there is one output neuron.

That is where the neurons are in the two lines we started with: **each column of W is one neuron.**

### Step 7: Many evenings at once

Put three evenings into a matrix `X`, one per row, and nothing else changes. Each row goes through on its own:

```text
X  (3, 2)  @  W1 (2, 2)  →  H (3, 2)     3 evenings, 2 hidden neurons
H  (3, 2)  @  W2 (2, 1)  →  Y (3, 1)     3 evenings, 1 prediction
```

Read any shape as (examples, neurons). The inner sizes must match, because the neurons of one layer are the inputs of the next.

## What people get wrong

- **"The hidden neurons get different inputs."** They all read the same ones. Only their weights differ.
- **"The output neuron sees the raw inputs."** It sees what the hidden layer passes on, and nothing else. If the hidden layer drops some information, it is gone.
- **"A matrix is a new kind of network."** It is a table that holds the weights of many ordinary neurons.
- **"A silent ReLU neuron is broken."** It is silent for *this* input. For another evening it may be the one that matters.
- **"X @ W1 or W1 @ X, what is the difference?"** On this site an example is a row, so it is `X @ W1`, and neurons are columns. Some books turn everything on its side. Check the shapes and you will know which one you are reading.

## Try it yourself

{% include viz.html type="tiny-net" mode="forward" title="Forward, one number at a time" %}

1. Press Next through the first evening, and say each number *before* it appears.
2. Choose the second evening. Which neuron goes silent, and in which step could you tell?
3. Do the third evening on paper first, all six lines. Then use the visual to check.
4. Choose Your own, type an input and press Start again. Find an input for which *both* hidden neurons are silent. What does the network predict then, and where does that number come from?

## Build it by hand

**What you will have at the end.** This network written with names, then loops, then arrays, with all three versions agreeing.

**Before you start.** [One Neuron, Piece by Piece](/ai/neural-networks/one-neuron/) for the ladder (numbers, names, loops, arrays). You did the first rung with a pencil in Steps 2 to 4.

### Build 1: Names

One line for each calculation, with the names from the drawing.

**Write it yourself first.** You need five lines, for `z1`, `h1`, `z2`, `h2` and `y`. For the inputs 1 and 2 they must come out as 1.0, 1.0, 0.5, 0.5 and 1.0.

```python
def relu(z: float) -> float:
    return max(0.0, z)
```

<details class="check" markdown="1">
<summary>Compare with this</summary>

```python
def forward_names(x1: float, x2: float) -> dict[str, float]:
    """Every number in the network has a name, and every calculation has a line."""
    z1 = 0.5 * x1 + 0.5 * x2 - 0.5                # hidden neuron 1
    h1 = relu(z1)
    z2 = -0.5 * x1 + 1.0 * x2 - 1.0               # hidden neuron 2
    h2 = relu(z2)
    y = 1.0 * h1 - 2.0 * h2 + 1.0                 # output neuron
    return {"z1": z1, "h1": h1, "z2": z2, "h2": h2, "y": y}
```

</details>

```python
print("names: ", forward_names(1, 2))
```

Keep this version. It looks childish, and on the page about backpropagation you will turn it into a complete backward pass by reading it from bottom to top.

### Build 2: A layer, with loops

`z1` and `z2` are the same line with a different column of weights. The two terms inside each are the same product with a different input. Two kinds of repetition make two loops:

- *for every neuron j*: start at its bias, and produce one output;
- *for every input i*: add `xs[i]` times the weight from i to j.

The outer loop makes results and the inner loop makes a sum. This is the index rule from the last ladder: j is not under the Σ, i is.

$$z_j = b_j + \sum_i x_i W_{ij}$$

```python
def layer(xs: list[float], W: list[list[float]], b: list[float], bend) -> list[float]:
    """W[i][j] is the weight from input i to neuron j."""
    out = []
    for j in range(len(b)):                       # one turn per neuron
        z = b[j]
        for i in range(len(xs)):                  # one turn per input
            z += xs[i] * W[i][j]
        out.append(bend(z))
    return out
```

### Build 3: A network, with one more loop

What leaves one layer enters the next. That sentence is the code:

```python
def forward_loops(xs: list[float], layers: list[tuple]) -> list[float]:
    for W, b, bend in layers:                     # what leaves one layer enters the next
        xs = layer(xs, W, b, bend)
    return xs
```

`xs` is overwritten on every turn. It starts as the inputs, becomes the hidden values, and ends as the prediction.

```python
W1 = [[0.5, -0.5],                            # from x1: to neuron 1, to neuron 2
      [0.5, 1.0]]                             # from x2: to neuron 1, to neuron 2
b1 = [-0.5, -1.0]
W2 = [[1.0],                                  # from h1 to the output
      [-2.0]]                                 # from h2 to the output
b2 = [1.0]
```

```python
layers = [(W1, b1, relu), (W2, b2, lambda z: z)]
print("loops: ", forward_loops([1, 2], layers))
```

Writing the comments next to the weights takes ten seconds and saves an hour of confusion.

### Build 4: Arrays

Now replace the two inner loops with `@`. Put the shapes in comments. It is the best habit you can pick up from this page.

```python
def forward_arrays(X: np.ndarray, W1: np.ndarray, b1: np.ndarray, W2: np.ndarray, b2: np.ndarray) -> np.ndarray:
    H = np.maximum(0, X @ W1 + b1)                # (n, 2) @ (2, 2) + (2,) -> (n, 2)
    return H @ W2 + b2                            # (n, 2) @ (2, 1) + (1,) -> (n, 1)
```

```python
X = np.array([[1, 2], [2, 0], [3, 1]])        # three evenings, one per row
A1, a1, A2, a2 = (np.array(m) for m in (W1, b1, W2, b2))
print("arrays:", forward_arrays(X, A1, a1, A2, a2).tolist())
print("loops, one evening at a time:", [forward_loops(list(x), layers) for x in X.tolist()])
```

`np.maximum(0, ...)` is ReLU for a whole array. The last line runs the loop version one evening at a time. The numbers match, so the array version has earned your trust.

### Build 5: The loss

```python
truth = np.array([[0], [2], [2]])             # tens of minutes late
wrong_by = forward_arrays(X, A1, a1, A2, a2) - truth
print("wrong by:", wrong_by[:, 0].tolist(), "| mean squared error:", round(float(np.mean(wrong_by ** 2)), 4))
```

With several examples the loss is the average of the squared errors: (1 + 0.25 + 0.25) / 3 = 0.5. `truth` has the shape (3, 1), the same as the predictions. If you gave it the shape (3,), NumPy would subtract every truth from every prediction, and you would get a (3, 3) table and no error message.

### Build 6: Any size

```python
# Nothing about the code depends on the size.
rng = np.random.default_rng(0)
big = forward_arrays(rng.normal(size=(64, 784)), rng.normal(size=(784, 300)), np.zeros(300),
                     rng.normal(size=(300, 10)), np.zeros(10))
print("64 images of 784 pixels, 300 hidden neurons, 10 outputs:", big.shape)
```

The two lines of `forward_arrays` have run a network with more than 238,000 weights and biases on 64 images. You wrote them for nine.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
names:  {'z1': 1.0, 'h1': 1.0, 'z2': 0.5, 'h2': 0.5, 'y': 1.0}
loops:  [1.0]
arrays: [[1.0], [1.5], [2.5]]
loops, one evening at a time: [[1.0], [1.5], [2.5]]
wrong by: [1.0, -0.5, 0.5] | mean squared error: 0.5
64 images of 784 pixels, 300 hidden neurons, 10 outputs: (64, 10)
```

**Break it on purpose.** In `forward_names`, let the output neuron read `x1` and `x2` in place of `h1` and `h2`. The names version now gives −2.0 and the other two still give 1.0. The hidden layer is still computed, and nobody uses it. With single numbers such a mistake never raises an error. With arrays it does, but only if the sizes of the layers differ. So compare two versions whenever you can.

### Take it further

1. **From an empty file, write `layer` and `forward_loops`,** and get 1.0 for this network. Then write the array version without looking.
2. Add a third hidden neuron with the weights (1, −1) and the bias 0, and give it the output weight 0.5. Work out the first evening on paper, then change `W1`, `b1` and `W2`. No function should change. (The new neuron is silent on the first evening, so the prediction stays 1.0. The other two evenings show whether it is connected: 2.5 and 3.5, where it was 1.5 and 2.5.)
3. Add a second output: how full the bus is. Which arrays get a new column? (`W2`, and the truth. `b2` gets a second number. `W1` and `b1` stay as they are.)
4. Write `forward_any(X, layers)` for a list of layers of any length, using arrays. It takes about four lines. (It must give 1.0, 1.5 and 2.5. The `relu` of Build 1 takes one number at a time. For an array write `np.maximum(0, Z)`.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
layer(inputs, W, b, bend):
    for each neuron j:
        z = b[j]
        for each input i:
            z = z + inputs[i] × W[i, j]
        output[j] = bend(z)

network(inputs):
    for each layer:
        inputs = layer(inputs)
    return inputs
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""A whole network forward: nine named numbers, then loops, then two lines of arrays."""
import numpy as np

def relu(z: float) -> float:
    return max(0.0, z)

def forward_names(x1: float, x2: float) -> dict[str, float]:
    """Every number in the network has a name, and every calculation has a line."""
    z1 = 0.5 * x1 + 0.5 * x2 - 0.5                # hidden neuron 1
    h1 = relu(z1)
    z2 = -0.5 * x1 + 1.0 * x2 - 1.0               # hidden neuron 2
    h2 = relu(z2)
    y = 1.0 * h1 - 2.0 * h2 + 1.0                 # output neuron
    return {"z1": z1, "h1": h1, "z2": z2, "h2": h2, "y": y}

def layer(xs: list[float], W: list[list[float]], b: list[float], bend) -> list[float]:
    """W[i][j] is the weight from input i to neuron j."""
    out = []
    for j in range(len(b)):                       # one turn per neuron
        z = b[j]
        for i in range(len(xs)):                  # one turn per input
            z += xs[i] * W[i][j]
        out.append(bend(z))
    return out

def forward_loops(xs: list[float], layers: list[tuple]) -> list[float]:
    for W, b, bend in layers:                     # what leaves one layer enters the next
        xs = layer(xs, W, b, bend)
    return xs

def forward_arrays(X: np.ndarray, W1: np.ndarray, b1: np.ndarray, W2: np.ndarray, b2: np.ndarray) -> np.ndarray:
    H = np.maximum(0, X @ W1 + b1)                # (n, 2) @ (2, 2) + (2,) -> (n, 2)
    return H @ W2 + b2                            # (n, 2) @ (2, 1) + (1,) -> (n, 1)

def main() -> None:
    print("names: ", forward_names(1, 2))
    W1 = [[0.5, -0.5],                            # from x1: to neuron 1, to neuron 2
          [0.5, 1.0]]                             # from x2: to neuron 1, to neuron 2
    b1 = [-0.5, -1.0]
    W2 = [[1.0],                                  # from h1 to the output
          [-2.0]]                                 # from h2 to the output
    b2 = [1.0]
    layers = [(W1, b1, relu), (W2, b2, lambda z: z)]
    print("loops: ", forward_loops([1, 2], layers))
    X = np.array([[1, 2], [2, 0], [3, 1]])        # three evenings, one per row
    A1, a1, A2, a2 = (np.array(m) for m in (W1, b1, W2, b2))
    print("arrays:", forward_arrays(X, A1, a1, A2, a2).tolist())
    print("loops, one evening at a time:", [forward_loops(list(x), layers) for x in X.tolist()])
    truth = np.array([[0], [2], [2]])             # tens of minutes late
    wrong_by = forward_arrays(X, A1, a1, A2, a2) - truth
    print("wrong by:", wrong_by[:, 0].tolist(), "| mean squared error:", round(float(np.mean(wrong_by ** 2)), 4))
    # Nothing about the code depends on the size.
    rng = np.random.default_rng(0)
    big = forward_arrays(rng.normal(size=(64, 784)), rng.normal(size=(784, 300)), np.zeros(300),
                         rng.normal(size=(300, 10)), np.zeros(10))
    print("64 images of 784 pixels, 300 hidden neurons, 10 outputs:", big.shape)

if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Using any trained network is a forward pass.** When a chatbot answers you, this is what runs, once per token.
- **`torch.nn.Linear(2, 2)`** in PyTorch is `X @ W + b`. It stores W on its side, as (outputs, inputs), which surprises everyone once.
- **The feed-forward block of a transformer** is these two lines with a different bend ([The Transformer](/ai/transformers/transformer-architecture/)).

## Limits

- The nine numbers are arbitrary, so the predictions are poor. We have a way to say *how* poor, and none yet to do anything about it.
- A forward pass tells you that the answer is off by 1. It doesn't tell you which of the nine numbers is to blame.

## Check yourself

<details class="check">
<summary>A layer has 10 inputs and 4 neurons. How many weights and biases does it have, and what are the shapes of W and b?</summary>
<p>40 weights and 4 biases. W is (10, 4), with one column per neuron, and b is (4,).</p>
</details>

<details class="check">
<summary>What does the entry <code>W1[1, 0]</code> of this network connect?</summary>
<p>It goes from input 1, the head start, to hidden neuron 0, which we call h1. Its value is 0.5.</p>
</details>

<details class="check">
<summary>For rain 3 and head start 1, what are z1, z2 and the prediction?</summary>
<p>z1 = 1.5 + 0.5 − 0.5 = 1.5. z2 = −1.5 + 1 − 1 = −1.5, so h2 is 0. The prediction is 1.5 + 0 + 1 = 2.5.</p>
</details>

<details class="check">
<summary>Two hidden neurons happen to have exactly the same weights and bias. What has the network lost?</summary>
<p>They always give the same output, so together they do the work of one neuron. A hidden layer is only useful if its neurons differ.</p>
</details>

<details class="check">
<summary>In <code>layer</code>, why is <code>out.append</code> inside the j loop, and <code>z +=</code> inside the i loop?</summary>
<p>There is one output for each neuron, so results are produced per j. Within a neuron the inputs are added up, so i is the index that gets summed away.</p>
</details>
