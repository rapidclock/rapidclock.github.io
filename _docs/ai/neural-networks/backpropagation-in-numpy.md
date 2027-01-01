---
title: "Backpropagation for Whole Layers"
description: "Turn the three moves of backpropagation into three short array expressions, find them from the shapes when you forget them, pack them into layers that snap together, and train a network that reads noisy digits."
level: Intermediate
time: 25 min
prereqs:
  - /ai/neural-networks/backpropagation/
  - /ai/math/gradient-of-a-layer/
next:
  - /ai/neural-networks/autograd/
  - /ai/neural-networks/backpropagation-workshop/
  - /ai/neural-networks/training-in-practice/
---

## The problem

Your backward pass works, and it visits every weight in a Python loop. A network that reads small pictures has tens of thousands of weights and learns from thousands of examples. With loops you would wait for hours.

NumPy does the same arithmetic far faster, if you can say it in whole arrays. Every real implementation therefore looks like this:

```text
d_W2 = H.T @ d_Z2
d_Z1 = (d_Z2 @ W2.T) * (Z1 > 0)
d_W1 = X.T @ d_Z1
```

If you see that for the first time in a finished program, it looks like something you have to memorise. You don't. Each expression is one of your three moves, and this page shows how to get from one to the other, so that you can do it again for a layer you have never seen.

## Building the idea

Same network, same evening: X is (1, 2), blame on the hidden sums is 2 and −4.

### Step 1: Move 2 is a table of products

Blame on a weight = what it carried × blame on the sum it led to. Do that for every input and every neuron:

```text
                d_z1 = 2    d_z2 = −4
x1 = 1             2           −4
x2 = 2             4           −8
```

One row per input and one column per neuron, so the table has the same shape as `W1`. With one example that is `X.T @ d_Z`: (2, 1) @ (1, 2) = (2, 2).

**And with many examples?** Each evening has its own table, and the opinions are added up. A matrix product adds over its inner index, and here the inner index is the example: (2, **n**) @ (**n**, 2). So the same expression adds up all the evenings on its own. [The Gradient of a Layer](/ai/math/gradient-of-a-layer/) goes through that sum number by number.

### Step 2: Move 3 is the layer in reverse

Blame on an input = the sum, over the neurons it fed, of weight × blame. Forward, neuron j adds over the inputs, down a *column* of W. Backward, input i adds over the neurons, along a *row* of W. Rows and columns swap roles, and that is what the transpose is for:

```text
forward:   Z   = X   @ W      each neuron collects from the inputs
backward:  d_X = d_Z @ W.T    each input collects from the neurons
```

For our output layer: 2 × [1, −2] = [2, −4].

### Step 3: Move 1 needs no matrix

The bend acts on each number alone, so the blame passes each one alone. That is an ordinary `*`, entry by entry:

```text
d_Z = d_H * slope         for ReLU the slope is (Z > 0)
```

Here is a rule for telling them apart. **If numbers were mixed on the way forward, they are mixed on the way back (`@`). If each stayed on its own, it stays on its own (`*`).**

### Step 4: Let the shapes remember it for you

You will forget where the `.T` goes. Everyone does. So don't memorise it. Rebuild it from one fact: **the blame of an array has the same shape as the array.**

Say X is (5, 4), W is (4, 6) and d_Z is (5, 6). What is `d_W`? It must be (4, 6). Your ingredients are X and d_Z, because move 2 says "what it carried × blame". The only way to get (4, 6) from a (5, 4) and a (5, 6) is (4, **5**) @ (**5**, 6). That is `X.T @ d_Z`.

This works because the size that disappears is the one you want to add over. In `d_W` the 5 examples disappear. In `d_X = d_Z @ W.T` the 6 neurons disappear, and those are the routes.

### Step 5: Give each layer both directions

Look at what a layer needs. Going forward: its input. Going backward: the blame on its output, and what it saw on the way forward. It does not need to know anything about its neighbours.

So make each kind of layer an object with two functions. `forward` takes an input, remembers what it needs, and returns the output. `backward` takes the blame on the output, stores the blame on its own weights, and returns the blame on its input.

```text
X ─▶ [Dense] ─▶ [ReLU] ─▶ [Dense] ─▶ loss
  ◀─         ◀─        ◀─         ◀─
```

A network is then a list. Forward goes through the list from left to right, backward from right to left. If you want another kind of layer, you write its two functions and put it in the list. Early deep learning libraries such as Caffe were organised this way. Today's give the two functions to every single operation, and a layer needs only its `forward`.

### Step 6: The last piece, a loss for choosing between classes

To read digits the network has to choose one of ten classes. It gives ten scores, softmax turns them into probabilities, and the loss is the surprise at the right answer ([Softmax and Likelihood](/ai/math/softmax-and-likelihood/)). You only need one fact from there, and it is a pleasant one:

```text
blame on the scores = prediction − truth
```

Divide by the number of examples, because the loss is an average. From there on the three moves take over, and they don't care where the first blame came from.

## What people get wrong

- **"The transposes come from advanced matrix calculus."** They come from which index you add over. You found them with loops.
- **"If the shapes fit, it is right."** Shapes catch a wrong transpose only when the sizes differ. Test with sizes that are all different, such as 5, 4, 6 and 3, and never with a square matrix.
- **"The bias needs no blame with a batch."** The one bias was used for every example, so its blame is the *sum* over them: `d_Z.sum(axis=0)`.
- **"`*` and `@` are both multiplication."** `@` mixes and adds. `*` keeps every number apart. If you swap them, NumPy complains only when the sizes differ. With equal sizes you get numbers of the right shape, and they are wrong.
- **"The layer has to know the loss."** It only needs the blame on its own output.

## Try it yourself

{% include viz.html type="array-flow" %}

Each block is an array. The height is its number of rows and the width its number of columns.

1. Step through it. Before each backward product, say which two arrays you need and which of them has to be turned on its side.
2. Set the number of examples to 1, then to 8. Which arrays change their size? Which never do?
3. Set all four sliders to the same value. Now try to find a wrong transpose by looking at the shapes. Why would this be a bad test?

## Build it by hand

**What you will have at the end.** Three small classes that snap together, a check that proves every gradient right, and a network that reads digits that you can hardly read yourself.

**Before you start.** [Backpropagation](/ai/neural-networks/backpropagation/), with the three moves in your head. [NumPy for this track](/ai/math/numpy/), builds 4 and 6.

### Build 1: The dense layer

Translate the loops one at a time. On the left is what you wrote on the last page:

| Loops | Arrays |
| --- | --- |
| `z[j] = b[j] + sum(xs[i] * W[i][j] for i)` | `X @ W + b` |
| `d_W[i][j] = xs[i] * d_z[j]`, added up over examples | `X.T @ d_Z` |
| `d_b[j] = d_z[j]`, added up over examples | `d_Z.sum(axis=0)` |
| `d_out[i] = sum(d_z[j] * W[i][j] for j)` | `d_Z @ W.T` |

**Write it yourself first**, as a class with `forward(X)` and `backward(d_Z)`. `backward` stores `d_W` and `d_b` on the object and returns the blame on X.

<details class="check" markdown="1">
<summary>The dense layer</summary>

```python
class Dense:
    """Every input feeds every neuron: Z = X @ W + b."""

    def __init__(self, inputs: int, neurons: int, rng: np.random.Generator) -> None:
        self.W = rng.normal(0, np.sqrt(2 / inputs), (inputs, neurons))
        self.b = np.zeros(neurons)

    def forward(self, X: np.ndarray) -> np.ndarray:
        self.X = X                                # backward will need it
        return X @ self.W + self.b

    def backward(self, d_Z: np.ndarray) -> np.ndarray:
        self.d_W = self.X.T @ d_Z                 # what came in, times the blame where it led
        self.d_b = d_Z.sum(axis=0)
        return d_Z @ self.W.T                     # blame on what came in
```

</details>

The starting weights are random, and their size depends on the number of inputs. [Training in Practice](/ai/neural-networks/training-in-practice/) explains why.

### Build 2: The bend

```python
class Relu:
    def forward(self, Z: np.ndarray) -> np.ndarray:
        self.on = Z > 0
        return Z * self.on

    def backward(self, d_H: np.ndarray) -> np.ndarray:
        return d_H * self.on                      # slope 1 where it was on, 0 where it was off
```

It has no weights, so there is nothing to store except which numbers were on.

### Build 3: Test the parts on the network you know

Always try a new version on the example you have done by hand.

```python
# The network of the last two pages, now as layers, on its one example.
rng = np.random.default_rng(0)
first, bend, last = Dense(2, 2, rng), Relu(), Dense(2, 1, rng)
first.W, first.b = np.array([[0.5, -0.5], [0.5, 1.0]]), np.array([-0.5, -1.0])
last.W, last.b = np.array([[1.0], [-2.0]]), np.array([1.0])
Y = last.forward(bend.forward(first.forward(np.array([[1.0, 2.0]]))))
first.backward(bend.backward(last.backward(2 * (Y - 0.0))))
print("hidden layer:", first.d_W.tolist(), first.d_b.tolist())
print("output layer:", last.d_W.tolist(), last.d_b.tolist())
```

2, −4, 4, −8, then 2, −4, then 2, 1 and 2. You have these nine numbers on paper.

### Build 4: The loss

```python
def softmax_loss(Z: np.ndarray, labels: np.ndarray) -> tuple[float, np.ndarray]:
    """Average surprise at the right answers, and the blame on every score."""
    e = np.exp(Z - Z.max(axis=1, keepdims=True))
    P = e / e.sum(axis=1, keepdims=True)
    rows = np.arange(len(labels))
    loss = float(-np.log(P[rows, labels]).mean())
    d_Z = P.copy()
    d_Z[rows, labels] -= 1                        # prediction minus truth
    return loss, d_Z / len(labels)
```

`P[rows, labels]` picks one number from each row, the probability given to the right answer. Subtracting 1 at the same places is "prediction minus truth", because the truth is 1 there and 0 elsewhere.

### Build 5: The network is a list

```python
class Network:
    def __init__(self, sizes: list[int], rng: np.random.Generator) -> None:
        self.layers = []
        for inputs, neurons in zip(sizes, sizes[1:]):
            self.layers += [Dense(inputs, neurons, rng), Relu()]
        self.layers.pop()                         # no bend after the last layer

    def forward(self, X: np.ndarray) -> np.ndarray:
        for layer in self.layers:
            X = layer.forward(X)
        return X

    def backward(self, blame: np.ndarray) -> None:
        for layer in reversed(self.layers):
            blame = layer.backward(blame)

    def step(self, rate: float) -> None:
        for layer in self.layers:
            if isinstance(layer, Dense):
                layer.W -= rate * layer.d_W
                layer.b -= rate * layer.d_b
```

`forward` and `backward` are the same loop in opposite directions, and `blame` is passed along just as `X` was.

### Build 6: Check every weight

```python
def largest_gap(net: Network, X: np.ndarray, labels: np.ndarray, h: float = 1e-5) -> float:
    """Compare backward() with a nudge, for every weight and bias."""
    net.backward(softmax_loss(net.forward(X), labels)[1])
    worst = 0.0
    for layer in net.layers:
        if not isinstance(layer, Dense):
            continue
        for A, d_A in ((layer.W, layer.d_W), (layer.b, layer.d_b)):
            for i in np.ndindex(A.shape):
                keep = A[i]
                A[i] = keep + h
                up = softmax_loss(net.forward(X), labels)[0]
                A[i] = keep - h
                down = softmax_loss(net.forward(X), labels)[0]
                A[i] = keep
                worst = max(worst, abs((up - down) / (2 * h) - d_A[i]))
    return worst
```

The same nudge as before. Write it once, keep it, and run it on every new layer you invent. It is slow, so use a small network and a handful of examples.

### Build 7: Digits to read

```python
FONT = """
.###. ..#.. .###. ####. ...#. ##### .###. ##### .###. .###.
#...# .##.. #...# ....# ..##. #.... #.... ....# #...# #...#
#..## ..#.. ....# ....# .#.#. ####. #.... ...#. #...# #...#
#.#.# ..#.. ...#. .###. #..#. ....# ####. ..#.. .###. .####
##..# ..#.. ..#.. ....# ##### ....# #...# .#... #...# ....#
#...# ..#.. .#... ....# ...#. #...# #...# .#... #...# ....#
.###. .###. ##### ####. ...#. .###. .###. .#... .###. .###.
""".split()
CLEAN = np.array([[[c == "#" for c in FONT[row * 10 + d]] for row in range(7)] for d in range(10)], float)

def digits(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Noisy 7 by 5 pictures of digits. Half of them are negatives: light on dark."""
    labels = rng.integers(0, 10, n)
    X = CLEAN[labels].reshape(n, 35) * 2 - 1      # ink is +1, paper is -1
    X = X * rng.choice([-1, 1], (n, 1))           # swap ink and paper in half of them
    return X + rng.normal(0, 0.6, X.shape), labels
```

Each picture is 7 by 5 pixels, 35 numbers. There is strong noise on every pixel, and half of the pictures are negatives, with ink and paper swapped. That makes it a job for a hidden layer. A single layer gives each pixel one weight, "ink here speaks for a 7", and in a negative the same pixel speaks against it.

### Build 8: Train

```python
def train(sizes: list[int], X: np.ndarray, labels: np.ndarray, X_test: np.ndarray, labels_test: np.ndarray) -> Network:
    rng = np.random.default_rng(0)
    net = Network(sizes, rng)
    for step in range(3001):
        batch = rng.integers(0, len(X), 32)
        loss, blame = softmax_loss(net.forward(X[batch]), labels[batch])
        net.backward(blame)
        net.step(rate=0.1)
        if step in (0, 300, 3000):
            right = (net.forward(X_test).argmax(axis=1) == labels_test).mean()
            print(f"{str(sizes):13} step {step:4d}: loss {loss:.3f}, new pictures read correctly {right:.0%}")
    return net
```

Each step uses 32 pictures chosen at random. The two lists of sizes in the program below are a network without a hidden layer, and one with 32 hidden neurons.

```python
X, labels = digits(2000, rng)
X_test, labels_test = digits(1000, rng)
gap = largest_gap(Network([35, 8, 6, 10], rng), X[:5], labels[:5])
print(f"largest gap between backward and a nudge, 412 weights and biases: {gap:.0e}")
```

```python
train([35, 10], X, labels, X_test, labels_test)
net = train([35, 32, 10], X, labels, X_test, labels_test)
```

```python
guess = net.forward(X_test).argmax(axis=1)
for r in range(7):
    print("   ".join("".join("#" if v > 0 else "." for v in X_test[i, r * 5:r * 5 + 5]) for i in range(6)))
print("       ".join(str(g) for g in guess[:6]), " <- what the network read")
```

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
hidden layer: [[2.0, -4.0], [4.0, -8.0]] [2.0, -4.0]
output layer: [[2.0], [1.0]] [2.0]
largest gap between backward and a nudge, 412 weights and biases: 1e-10
[35, 10]      step    0: loss 3.480, new pictures read correctly 5%
[35, 10]      step  300: loss 2.380, new pictures read correctly 28%
[35, 10]      step 3000: loss 2.504, new pictures read correctly 22%
[35, 32, 10]  step    0: loss 3.629, new pictures read correctly 10%
[35, 32, 10]  step  300: loss 0.058, new pictures read correctly 99%
[35, 32, 10]  step 3000: loss 0.002, new pictures read correctly 100%
.###.   ##.##   #....   ..#..   #...#   ##.##
#...#   ....#   .####   .##..   .###.   #..##
#..##   .#.#.   #####   .##..   ##.#.   ##.##
#...#   ..#.#   ###.#   ..#..   ###.#   #####
#####   .#...   ##..#   ..#..   ##.##   ##.##
#...#   .#...   #.###   .##..   #.###   #..##
.##..   .#..#   .....   .###.   .....   #...#
0       7       2       1       2       1  <- what the network read
```

Without a hidden layer the network never gets past a quarter or so, however long it trains. With 32 hidden neurons it reads practically every new picture, negatives included. Try to read the six at the bottom yourself before you look at the answers.

You wrote every line of this. There is no library underneath except for the array arithmetic.

**Break it on purpose.**

- In `Dense.backward`, leave out the transpose in `d_Z @ self.W.T`. You get a shape error at once. That is the good kind of bug.
- In `Relu.backward`, return `d_H` without the slope. No error, all shapes are fine, and the gap jumps from 1e-10 to 1. The network still learns something, and gets stuck reading 75% of the pictures. Without the check you would blame the data or the learning rate.
- In `softmax_loss`, return `d_Z` without dividing by the number of labels. Every step is now 32 times as long. The loss becomes `inf` and then `nan`, and the network ends up guessing.

### Take it further

1. **Empty file, again:** write `Dense`, `Relu` and `softmax_loss` from memory, with only the shape rule to help you. The [Workshop](/ai/neural-networks/backpropagation-workshop/) has a test that you can run on your version.
2. Add a `Tanh` layer. Which value does `forward` have to remember? (Its output `H`, because the slope is `1 - H * H`.)
3. Give the network two hidden layers: `[35, 32, 32, 10]`. How many lines do you have to change? (One, the list of sizes. It reads 99% of the new pictures after 300 steps and 100% at the end.)
4. Write a `Scale` layer with one weight per input: `Z = X * s`. Find `backward` with the mirror method, and check it with a nudge. Careful with the blame on `s`: it was used for every example. And `largest_gap` and `step` look only at `Dense` layers, so teach both of them about `s`. Otherwise a wrong blame passes the test, and `s` never moves. (`d_s = (X * d_Z).sum(axis=0)`, and the blame on X is `d_Z * s`.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
dense layer:
    forward(X):   remember X;  return X @ W + b
    backward(D):  blame on W = transpose(X) @ D
                  blame on b = sum of D over the examples
                  return D @ transpose(W)

relu layer:
    forward(Z):   remember where Z > 0;  return Z there, 0 elsewhere
    backward(D):  return D there, 0 elsewhere

training step:
    X = batch;     for each layer, first to last:  X = layer.forward(X)
    D = (softmax(X) − truth) / batch size
                   for each layer, last to first:  D = layer.backward(D)
    every weight −= learning rate × its blame
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Layers that know how to go forward and backward, checked by nudging, then trained to read digits."""
import numpy as np

class Dense:
    """Every input feeds every neuron: Z = X @ W + b."""

    def __init__(self, inputs: int, neurons: int, rng: np.random.Generator) -> None:
        self.W = rng.normal(0, np.sqrt(2 / inputs), (inputs, neurons))
        self.b = np.zeros(neurons)

    def forward(self, X: np.ndarray) -> np.ndarray:
        self.X = X                                # backward will need it
        return X @ self.W + self.b

    def backward(self, d_Z: np.ndarray) -> np.ndarray:
        self.d_W = self.X.T @ d_Z                 # what came in, times the blame where it led
        self.d_b = d_Z.sum(axis=0)
        return d_Z @ self.W.T                     # blame on what came in

class Relu:
    def forward(self, Z: np.ndarray) -> np.ndarray:
        self.on = Z > 0
        return Z * self.on

    def backward(self, d_H: np.ndarray) -> np.ndarray:
        return d_H * self.on                      # slope 1 where it was on, 0 where it was off

def softmax_loss(Z: np.ndarray, labels: np.ndarray) -> tuple[float, np.ndarray]:
    """Average surprise at the right answers, and the blame on every score."""
    e = np.exp(Z - Z.max(axis=1, keepdims=True))
    P = e / e.sum(axis=1, keepdims=True)
    rows = np.arange(len(labels))
    loss = float(-np.log(P[rows, labels]).mean())
    d_Z = P.copy()
    d_Z[rows, labels] -= 1                        # prediction minus truth
    return loss, d_Z / len(labels)

class Network:
    def __init__(self, sizes: list[int], rng: np.random.Generator) -> None:
        self.layers = []
        for inputs, neurons in zip(sizes, sizes[1:]):
            self.layers += [Dense(inputs, neurons, rng), Relu()]
        self.layers.pop()                         # no bend after the last layer

    def forward(self, X: np.ndarray) -> np.ndarray:
        for layer in self.layers:
            X = layer.forward(X)
        return X

    def backward(self, blame: np.ndarray) -> None:
        for layer in reversed(self.layers):
            blame = layer.backward(blame)

    def step(self, rate: float) -> None:
        for layer in self.layers:
            if isinstance(layer, Dense):
                layer.W -= rate * layer.d_W
                layer.b -= rate * layer.d_b

def largest_gap(net: Network, X: np.ndarray, labels: np.ndarray, h: float = 1e-5) -> float:
    """Compare backward() with a nudge, for every weight and bias."""
    net.backward(softmax_loss(net.forward(X), labels)[1])
    worst = 0.0
    for layer in net.layers:
        if not isinstance(layer, Dense):
            continue
        for A, d_A in ((layer.W, layer.d_W), (layer.b, layer.d_b)):
            for i in np.ndindex(A.shape):
                keep = A[i]
                A[i] = keep + h
                up = softmax_loss(net.forward(X), labels)[0]
                A[i] = keep - h
                down = softmax_loss(net.forward(X), labels)[0]
                A[i] = keep
                worst = max(worst, abs((up - down) / (2 * h) - d_A[i]))
    return worst

FONT = """
.###. ..#.. .###. ####. ...#. ##### .###. ##### .###. .###.
#...# .##.. #...# ....# ..##. #.... #.... ....# #...# #...#
#..## ..#.. ....# ....# .#.#. ####. #.... ...#. #...# #...#
#.#.# ..#.. ...#. .###. #..#. ....# ####. ..#.. .###. .####
##..# ..#.. ..#.. ....# ##### ....# #...# .#... #...# ....#
#...# ..#.. .#... ....# ...#. #...# #...# .#... #...# ....#
.###. .###. ##### ####. ...#. .###. .###. .#... .###. .###.
""".split()
CLEAN = np.array([[[c == "#" for c in FONT[row * 10 + d]] for row in range(7)] for d in range(10)], float)

def digits(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Noisy 7 by 5 pictures of digits. Half of them are negatives: light on dark."""
    labels = rng.integers(0, 10, n)
    X = CLEAN[labels].reshape(n, 35) * 2 - 1      # ink is +1, paper is -1
    X = X * rng.choice([-1, 1], (n, 1))           # swap ink and paper in half of them
    return X + rng.normal(0, 0.6, X.shape), labels

def train(sizes: list[int], X: np.ndarray, labels: np.ndarray, X_test: np.ndarray, labels_test: np.ndarray) -> Network:
    rng = np.random.default_rng(0)
    net = Network(sizes, rng)
    for step in range(3001):
        batch = rng.integers(0, len(X), 32)
        loss, blame = softmax_loss(net.forward(X[batch]), labels[batch])
        net.backward(blame)
        net.step(rate=0.1)
        if step in (0, 300, 3000):
            right = (net.forward(X_test).argmax(axis=1) == labels_test).mean()
            print(f"{str(sizes):13} step {step:4d}: loss {loss:.3f}, new pictures read correctly {right:.0%}")
    return net

def main() -> None:
    # The network of the last two pages, now as layers, on its one example.
    rng = np.random.default_rng(0)
    first, bend, last = Dense(2, 2, rng), Relu(), Dense(2, 1, rng)
    first.W, first.b = np.array([[0.5, -0.5], [0.5, 1.0]]), np.array([-0.5, -1.0])
    last.W, last.b = np.array([[1.0], [-2.0]]), np.array([1.0])
    Y = last.forward(bend.forward(first.forward(np.array([[1.0, 2.0]]))))
    first.backward(bend.backward(last.backward(2 * (Y - 0.0))))
    print("hidden layer:", first.d_W.tolist(), first.d_b.tolist())
    print("output layer:", last.d_W.tolist(), last.d_b.tolist())
    X, labels = digits(2000, rng)
    X_test, labels_test = digits(1000, rng)
    gap = largest_gap(Network([35, 8, 6, 10], rng), X[:5], labels[:5])
    print(f"largest gap between backward and a nudge, 412 weights and biases: {gap:.0e}")
    train([35, 10], X, labels, X_test, labels_test)
    net = train([35, 32, 10], X, labels, X_test, labels_test)
    guess = net.forward(X_test).argmax(axis=1)
    for r in range(7):
        print("   ".join("".join("#" if v > 0 else "." for v in X_test[i, r * 5:r * 5 + 5]) for i in range(6)))
    print("       ".join(str(g) for g in guess[:6]), " <- what the network read")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Every operation in PyTorch** has these two functions. You can write your own as a `torch.autograd.Function` with a `forward` and a `backward`.
- **The later pages of this track** use the same expressions: `acts[i].T @ delta` in [Training in Practice](/ai/neural-networks/training-in-practice/), `np.outer(da, h)` in [Recurrent Networks](/ai/neural-networks/recurrent-networks/), `z.T @ da` in [LSTM and GRU](/ai/neural-networks/lstm-and-gru/). It is always move 2. (In the recurrent network W stands on its side, `W @ h`, so there the blame comes first.)

## Limits

- You still write each `backward` by hand, and each is a chance for a mistake. The [next page](/ai/neural-networks/autograd/) lets the program do it.
- The layers must form a single line. If a value is used in two places, a plain list can't express it.
- Noisy copies of ten drawings are easy. Real handwriting varies in shape as well, and there [convolutions](/ai/neural-networks/convolutional-networks/) help.

## Check yourself

<details class="check">
<summary>X is (32, 100), W is (100, 20) and the blame on the output is (32, 20). Rebuild <code>d_W</code> and <code>d_X</code> from the shapes.</summary>
<p><code>d_W</code> must be (100, 20), so it is <code>X.T @ d_Z</code>: (100, 32) @ (32, 20). <code>d_X</code> must be (32, 100), so it is <code>d_Z @ W.T</code>: (32, 20) @ (20, 100).</p>
</details>

<details class="check">
<summary>Why does ReLU use <code>*</code> on the way back, and the dense layer <code>@</code>?</summary>
<p>ReLU treats each number alone, so each blame has one route. In a dense layer every input feeds every neuron, so the blame has to be collected over all of them, and <code>@</code> does the adding.</p>
</details>

<details class="check">
<summary>Your gradients for W are right, but those for b have the shape (32, 20) and not (20,). What did you forget?</summary>
<p>The sum over the examples. All 32 examples used the same bias, so their blame has to be added up.</p>
</details>

<details class="check">
<summary>Where is the hidden layer's blame stored while the backward pass runs through <code>Network.backward</code>?</summary>
<p>In the variable <code>blame</code>, which is overwritten by each layer. Only the blame on the weights is kept, because only the weights will be changed.</p>
</details>

<details class="check">
<summary>What is the smallest change that turns this program into one that predicts numbers, such as the delay of a bus?</summary>
<p>Replace the loss. Return the mean squared error and the blame <code>2 * (Y - T) / n</code>. The layers and the network stay as they are.</p>
</details>
