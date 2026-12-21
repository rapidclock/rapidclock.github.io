---
title: "From Perceptron to Neural Network"
description: "One artificial neuron draws one straight line. Watch it learn AND, fail at XOR, and then see how a second layer of neurons fixes the problem and what that buys in general."
level: Beginner
time: 20 min
prereqs:
  - /ai/ml/logistic-regression/
next:
  - /ai/neural-networks/backpropagation/
  - /ai/neural-networks/embeddings/
papers:
  - minsky-1969
  - rosenblatt-1958
---

## The problem

Logistic regression draws a single straight boundary. Many patterns are not separable by one line. The smallest example: XOR, "one or the other but not both". Plot its four cases on a square and the two "yes" corners sit diagonally opposite. No single line puts them on one side. This tiny problem stalled neural-network research for over a decade.

## Building the idea

### Step 1: The neuron

Inputs, each multiplied by a weight, summed with a bias, then passed through an **activation function**. With a hard threshold ("fire if the sum is positive") it is the 1958 **perceptron**. With a sigmoid it is logistic regression. Loosely inspired by biological neurons; do not lean on the analogy.

### Step 2: The perceptron learning rule

Show an example. If the output is right, do nothing. If it should have fired and did not, add the input to the weights; if it fired and should not have, subtract it. In the program this learns AND and OR in a handful of passes, and Rosenblatt proved it always succeeds when a separating line exists.

### Step 3: XOR

Run the same rule on XOR and it never settles: two mistakes remain however long you train. Minsky and Papert's 1969 book proved such limits rigorously. Funding and interest collapsed, the first "AI winter" for neural networks.

### Step 4: Two lines solve it

XOR is "at least one input is on" AND NOT "both inputs are on". Each of those is a single line. So use two neurons to compute them, and a third neuron to combine their outputs. The two middle neurons form a **hidden layer**. In the program, with weights set by hand, the hidden layer maps the four corners to `[0,0], [1,0], [1,0], [1,1]`, and in that new space one line does separate the classes.

### Step 5: What a hidden layer does in general

It re-describes the input in new coordinates, features the network invents for itself, in which the problem is easier. Stack layers and each re-describes the previous one's output. On images, early layers find edges, later ones textures, then parts, then objects. This is the "deep" in deep learning, and it is what removed the need for the hand-made features of section 3.

### Step 6: The activation must bend

Stack two layers with no activation in between and you get a matrix times a matrix, which is just another matrix: one straight line again. The non-linear step between layers is what makes depth matter. Modern networks use **ReLU**, `max(0, x)`: zero for negative inputs, unchanged for positive. It is cheap and its slope does not vanish for positive inputs.

### Step 7: Anything can be approximated, in principle

A network with one hidden layer and enough neurons can approximate any continuous function (the universal approximation theorem). That says a solution exists. It says nothing about how to find the weights. For XOR we set them by hand; for a million weights you need the next page.

## The papers

{% include paper.html id="rosenblatt-1958" %}

**The idea.** A machine that learns to classify by adjusting connection strengths from examples, instead of being programmed. He built it in hardware (the Mark I Perceptron) to recognise simple shapes.

**What to read.** The introduction; the rest is in the vocabulary of 1950s psychology. Read it for the ambition.

**What it changed.** It started the field, and the press coverage ("the embryo of an electronic computer that will be able to walk, talk, see") set the pattern for AI hype cycles.

{% include paper.html id="minsky-1969" %}

**The idea.** A rigorous analysis of what single-layer perceptrons can and cannot compute. XOR and connectedness cannot be done.

**What it changed.** It was read as "neural networks are a dead end". The authors knew multi-layer networks escaped the limits; what was missing was a way to train them. That arrived in 1986 (next page).

## Try it yourself

TODO-TRY neuron-playground

<!--SPEC
Stage 680×380. Left: the unit square with four corner points labelled by a
target function. Right: a diagram of the network with weights on the edges.

- **One neuron mode.** Sliders for `w1`, `w2`, `b` (live); the decision line is a `path`, the positive side shaded. Presets AND, OR, NAND, XOR. "Train" plays the perceptron rule: each frame shows one example, the error, and the line jumping. On XOR the line keeps jumping; a panel counts mistakes and never reaches zero, and after 30 steps the caption explains why.
- **Hidden layer mode.** Two hidden neurons, each drawing its own line on the left (amber and rose). A second small plot shows the four points in hidden-layer coordinates, where the output neuron's single line (teal) separates them. Sliders for all nine parameters; a "Solve XOR" preset sets them to the program's values.
- Panel: mistakes out of 4.

Things to try: solve AND by hand with three sliders; convince yourself XOR cannot be done with one neuron; in hidden mode, move one hidden line and watch the points move in the right-hand plot. SPEC-->

## Build it by hand

**What you will have at the end.** A single artificial neuron that learns AND and OR from its mistakes, fails on XOR, and a two-layer network, wired by hand, that solves it.

**Before you start.** [Logistic Regression](/ai/ml/logistic-regression/). [NumPy for this track](/ai/math/numpy/), builds 3 and 6.

### Build 1: A neuron that fires or does not

The 1958 **perceptron** is a weighted sum followed by a hard yes/no.

```python
INPUTS = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])

def step(z: np.ndarray) -> np.ndarray:
    return (z > 0).astype(int)                    # fire or don't
```

`INPUTS` lists the four combinations of two on/off inputs. `step` outputs 1 where the sum is positive and 0 elsewhere. The function applied after the weighted sum is called the **activation function**.

### Build 2: Learn from mistakes

The learning rule needs no calculus. If the neuron was right, do nothing. If it said 0 and should have said 1, add the input to the weights. If it said 1 and should have said 0, subtract it.

```python
def train_perceptron(targets: np.ndarray, epochs: int = 25) -> tuple[np.ndarray, float, int]:
    w, b = np.zeros(2), 0.0
    for _ in range(epochs):
        for x, t in zip(INPUTS, targets):
            error = t - step(x @ w + b)           # -1, 0 or +1
            w += error * x                        # Rosenblatt's rule: nudge toward the answer
            b += error
    wrong = int(np.sum(step(INPUTS @ w + b) != targets))
    return w, b, wrong
```

`error` is -1, 0 or +1, so `w += error * x` does all three cases. One pass over all the examples is called an **epoch**.

### Build 3: Three problems

```python
for name, targets in (("AND", [0, 0, 0, 1]), ("OR", [0, 1, 1, 1]), ("XOR", [0, 1, 1, 0])):
    w, b, wrong = train_perceptron(np.array(targets))
    print(f"{name:3s} w={w} b={b:+.0f} mistakes={wrong}")
```

AND and OR are learned with zero mistakes. XOR ("one or the other, not both") never is, however long you train.

### Build 4: Why XOR fails, and the fix

A single neuron draws one straight line and puts 1s on one side. For XOR the 1s are at opposite corners of a square, and no single line separates them from the 0s. Two lines do. So use two neurons to draw the lines and a third to combine them.

```python
# XOR needs two lines. A hidden layer provides them:
# h1 fires for "at least one input", h2 fires for "both inputs".
W1 = np.array([[1, 1], [1, 1]])               # each column feeds one hidden neuron
b1 = np.array([-0.5, -1.5])
hidden = step(INPUTS @ W1 + b1)
out = step(hidden @ np.array([1, -1]) - 0.5)  # "at least one" AND NOT "both"
print("hidden:", hidden.tolist())
print("XOR with a hidden layer:", out.tolist())
```

The first hidden neuron fires when at least one input is on; the second only when both are. The output neuron computes "the first and not the second". The middle neurons form a **hidden layer**: their values are neither inputs nor outputs. A network with at least one hidden layer is a **multilayer perceptron** (MLP). These weights were chosen by hand; the perceptron rule cannot find them, because there is no way to tell which hidden neuron to blame for a wrong answer. The next page solves that.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
AND w=[2. 1.] b=-2 mistakes=0
OR  w=[1. 1.] b=+0 mistakes=0
XOR w=[-1.  0.] b=+1 mistakes=2
hidden: [[0, 0], [1, 0], [1, 0], [1, 1]]
XOR with a hidden layer: [0, 1, 1, 0]
```

`mistakes=0` for AND and OR, a non-zero count for XOR, and `[0, 1, 1, 0]` from the hand-wired network.

**Break it on purpose.** Change `w += error * x` to `w -= error * x` and run it again. These lines change:

```text
AND w=[-25. -25.] b=+1 mistakes=2
OR  w=[-25. -50.] b=+26 mistakes=3
XOR w=[  0. -25.] b=+1 mistakes=2
```

The update now pushes the weights away from the right answer every time the neuron is wrong. AND and OR are no longer learned. Same family of bug as the flipped sign in gradient descent.

### Take it further

- Print the weights after every update while learning AND and draw the line they describe. Watch it swing into place.
- Find hand-chosen hidden weights for a different decomposition of XOR (for example NAND and OR).
- Replace `step` with the sigmoid from [Logistic Regression](/ai/ml/logistic-regression/) in both layers. The network still works with suitable weights, and now every part of it has a slope, which is what backpropagation needs.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
neuron(x, w, b):
    return activation(dot(w, x) + b)

perceptron_update(x, target, w, b):
    error = target - neuron(x, w, b)        # -1, 0 or +1
    w = w + error * x
    b = b + error

network(x):
    hidden = [neuron(x, w, b) for each hidden neuron]
    return neuron(hidden, w_out, b_out)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""A perceptron learns AND, fails on XOR, and one hidden layer fixes it."""
import numpy as np

INPUTS = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])

def step(z: np.ndarray) -> np.ndarray:
    return (z > 0).astype(int)                    # fire or don't

def train_perceptron(targets: np.ndarray, epochs: int = 25) -> tuple[np.ndarray, float, int]:
    w, b = np.zeros(2), 0.0
    for _ in range(epochs):
        for x, t in zip(INPUTS, targets):
            error = t - step(x @ w + b)           # -1, 0 or +1
            w += error * x                        # Rosenblatt's rule: nudge toward the answer
            b += error
    wrong = int(np.sum(step(INPUTS @ w + b) != targets))
    return w, b, wrong

def main() -> None:
    for name, targets in (("AND", [0, 0, 0, 1]), ("OR", [0, 1, 1, 1]), ("XOR", [0, 1, 1, 0])):
        w, b, wrong = train_perceptron(np.array(targets))
        print(f"{name:3s} w={w} b={b:+.0f} mistakes={wrong}")

    # XOR needs two lines. A hidden layer provides them:
    # h1 fires for "at least one input", h2 fires for "both inputs".
    W1 = np.array([[1, 1], [1, 1]])               # each column feeds one hidden neuron
    b1 = np.array([-0.5, -1.5])
    hidden = step(INPUTS @ W1 + b1)
    out = step(hidden @ np.array([1, -1]) - 0.5)  # "at least one" AND NOT "both"
    print("hidden:", hidden.tolist())
    print("XOR with a hidden layer:", out.tolist())

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
AND w=[2. 1.] b=-2 mistakes=0
OR  w=[1. 1.] b=+0 mistakes=0
XOR w=[-1.  0.] b=+1 mistakes=2
hidden: [[0, 0], [1, 0], [1, 0], [1, 1]]
XOR with a hidden layer: [0, 1, 1, 0]
```

TODO-INCODE

<!--INCODE
`n1_perceptron_mlp.py`: AND and OR learned with zero mistakes, XOR stuck at
two; then the hand-wired hidden layer producing `[0, 1, 1, 0]`.
INCODE-->

## Where it shows up

- **Every neural network** is layers of this unit. A transformer's feed-forward block is a two-layer network of exactly this kind.
- **The perceptron update** survives as online learning in large-scale linear classifiers.

## Limits

- A hidden layer makes the problem solvable; it does not say how to learn the weights. The perceptron rule only works for the last layer.
- A hard threshold has slope zero almost everywhere, so gradient descent has nothing to follow. Smooth activations fix that.

## Check yourself

<details class="check">
<summary>Why can a single neuron not compute XOR?</summary>
<p>Its decision boundary is one straight line, and no line separates diagonally opposite corners.</p>
</details>

<details class="check">
<summary>What would happen to a ten-layer network if you removed every activation function?</summary>
<p>It would collapse to a single linear layer: the product of ten matrices is one matrix.</p>
</details>

<details class="check">
<summary>In the XOR solution, what does each hidden neuron detect?</summary>
<p>One detects "at least one input is on", the other "both are on". The output fires for the first and not the second.</p>
</details>
