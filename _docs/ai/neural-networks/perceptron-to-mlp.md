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

Logistic regression draws one straight boundary ([Logistic Regression](/ai/ml/logistic-regression/)). That is enough for a surprising number of problems, and hopeless for others.

The smallest hopeless one has four data points. **XOR**, "one or the other but not both":

| Input A | Input B | XOR |
| --- | --- | --- |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Plot the four cases on the corners of a square. The two "yes" corners sit diagonally opposite each other. Try to put a ruler down so that both are on one side and both "no" corners are on the other. You cannot.

This four-row table stalled neural-network research for more than a decade. The way out of it is the idea the rest of this track is built on.

## Building the idea

### Step 1: The neuron

An artificial **neuron** does three things. It multiplies each input by a **weight**. It adds the results together with one more number, the **bias**. It passes the sum through an **activation function** to produce its output.

With the activation "output 1 if the sum is positive, otherwise 0", this is the **perceptron** of 1958. With a sigmoid it is exactly logistic regression. The name comes from a loose analogy with brain cells. Do not lean on it: this is arithmetic.

Geometrically, the weights and bias define a straight line (in more dimensions, a flat plane). The neuron answers one question: which side of the line is this input on?

### Step 2: Learn from mistakes

How do you find the weights? Rosenblatt's rule is as simple as learning gets. Show the neuron an example.

- Right answer: change nothing.
- It should have fired and did not: add the input to the weights, and 1 to the bias.
- It fired and should not have: subtract the input from the weights, and 1 from the bias.

Watch it learn AND, starting from all zeros. The first three examples are answered correctly (output 0). Then:

| Example | Sum | Output | Wanted | Change | Weights, bias after |
| --- | --- | --- | --- | --- | --- |
| (1, 1) | 0 | 0 | 1 | add | (1, 1), +1 |
| (0, 0) | 1 | 1 | 0 | subtract | (1, 1), 0 |
| (0, 1) | 1 | 1 | 0 | subtract | (1, 0), −1 |

Each mistake moves the line a little towards putting that example on the correct side. After six passes over the four examples the program settles on weights (2, 1) and bias −2. Check it: only (1, 1) gives a positive sum, 2 + 1 − 2 = 1.

A theorem proved a few years later guarantees this always works *if* some line separates the two classes.

### Step 3: XOR breaks it

Run the same rule on XOR and it never settles. After 25 passes it still gets two of the four wrong, and it would after a million.

You can see why with four inequalities. Call the weights `w1`, `w2` and the bias `b`.

- (0, 0) must not fire: `b ≤ 0`.
- (1, 0) must fire: `w1 + b > 0`.
- (0, 1) must fire: `w2 + b > 0`.
- (1, 1) must not fire: `w1 + w2 + b ≤ 0`.

Add the middle two: `w1 + w2 + 2b > 0`, so `w1 + w2 + b > −b`. Since `b ≤ 0`, the right side is zero or more. So `w1 + w2 + b` is positive, and the fourth line says it is not. No weights exist. The rule is not failing to find the answer. There is no answer to find.

In 1969 Minsky and Papert proved limits of this kind rigorously, and interest in neural networks collapsed.

### Step 4: Two lines solve it

Say XOR in words: "at least one input is on, **and not** both inputs are on".

Each half is a question one neuron *can* answer. "At least one" is OR. "Both" is AND. So use two neurons to compute those, and a third to combine their answers. The two in the middle form a **hidden layer**: hidden because their outputs are neither the input nor the final answer.

Here is what the hidden layer does to the four corners:

| Input | h1: at least one? | h2: both? | Output: h1 and not h2 |
| --- | --- | --- | --- |
| (0, 0) | 0 | 0 | 0 |
| (0, 1) | 1 | 0 | 1 |
| (1, 0) | 1 | 0 | 1 |
| (1, 1) | 1 | 1 | 0 |

Look at the middle columns as new coordinates. The two "yes" cases have landed on the same point, (1, 0). The "no" cases are at (0, 0) and (1, 1). In *this* space a single line separates them, and the output neuron draws it.

The hidden layer did not solve the problem. It moved the points to where the problem is easy.

### Step 5: What a hidden layer does in general

That is the general idea. A hidden layer re-describes the input in new coordinates, called **features**, in which the task is simpler. Stack several layers and each re-describes the output of the one before.

On images, the first layers of a trained network respond to edges, later ones to textures, then to parts such as eyes and wheels, then to whole objects. Nobody programs those features. The network finds them, because they make the final decision easy. This is the "deep" in deep learning, and it is what replaced the hand-made features of the previous section.

### Step 6: The activation must bend

Why not skip the activation and just stack layers of weighted sums?

Because a weighted sum of weighted sums is a weighted sum. Two layers with nothing between them compute matrix × matrix × input, and matrix × matrix is one matrix. A hundred such layers are exactly as powerful as one, which is to say one straight line.

The bend between layers is what makes depth count. Modern networks use **ReLU**: `max(0, x)`. Negative sums become zero, positive sums pass through. It is about the simplest bend there is, it is cheap, and its slope does not fade away for large inputs, which will matter when we train.

### Step 7: What is promised, and what is not

A network with one hidden layer and enough neurons can approximate any continuous function as closely as you like. This is the **universal approximation theorem**.

Read it carefully. It says good weights *exist*. It does not say how to find them. For XOR we chose them by hand, because we understood the problem. For a network with a million weights and a problem nobody understands, you need a way to learn the hidden layer's weights from data. Rosenblatt's rule cannot: it only knows how to correct the neuron whose output it can compare with the right answer.

That missing piece is the next page.

## What people get wrong

- **"A neuron is a model of a brain cell."** It is a weighted sum followed by a bend. The biology was the inspiration and is no guide to how these systems behave.
- **"More training would have solved XOR."** No setting of one neuron's weights computes XOR. The limit is the shape of the model, not the effort.
- **"The hidden layer stores the answer."** It changes the representation so that the last layer's job becomes easy.
- **"More layers are automatically more powerful."** Without a non-linear activation between them, any number of layers collapses into one.
- **"Universal approximation means a network can learn anything."** It means suitable weights exist. Finding them, from limited data, is a separate matter.
- **"The 1969 result showed neural networks could not work."** It showed single-layer networks could not. Multi-layer ones escape, and everyone knew it. What nobody had was a way to train them.

## Try it yourself

{% include viz.html type="neuron-playground" %}

The left square holds the four possible inputs; circles should output 1 and crosses 0. The shading shows what the network actually outputs at every spot: teal for 1, rose for 0. In One neuron mode the middle shows the neuron and the right its truth table.

1. With the target on AND, find three slider values that get all four points right. Then try OR and NAND.
2. Choose XOR and try by hand, then press Train. The line keeps jumping and never gets all four.
3. Switch to Hidden layer and choose the Solve XOR weights. Now move one hidden line and watch the points move in the small plot on the right, where the output neuron needs only one straight line.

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

AND and OR are learned with no mistakes, each with its own line. XOR ends with two mistakes after 25 passes, and more passes would not help: the weights just keep cycling. The last two lines are the hand-wired network. The hidden layer turns the four inputs into `[0, 0]`, `[1, 0]`, `[1, 0]` and `[1, 1]`: "neither", "at least one" twice, and "both". In those coordinates the two XOR-true inputs sit on the same point, and one more neuron reading "at least one and not both" gives `[0, 1, 1, 0]`.

## Where it shows up

- **Every neural network** is layers of this unit. A transformer's feed-forward block is a two-layer network of exactly this kind.
- **The perceptron update** survives as online learning in large-scale linear classifiers.

## The papers

{% include paper.html id="rosenblatt-1958" %}

{% include paper.html id="minsky-1969" %}

## Limits

- A hidden layer makes the problem solvable; it does not say how to learn the weights. The perceptron rule only works for the last layer.
- A hard threshold has slope zero almost everywhere, so gradient descent has nothing to follow. Smooth activations fix that.
- Nothing here says how many layers or neurons to use, or which activation. [Choosing a Network's Layers](/ai/neural-networks/choosing-layers/) does, once you can train one.

## Check yourself

<details class="check">
<summary>Why can a single neuron not compute XOR?</summary>
<p>A neuron splits its inputs with one straight line. XOR's two "yes" corners are diagonally opposite, and no line has both on one side with both "no" corners on the other. The four inequalities in Step 3 contradict each other.</p>
</details>

<details class="check">
<summary>A perceptron has weights (2, 1) and bias −2. What does it output for (1, 0), and which logic function is it?</summary>
<p>The sum is 2 − 2 = 0, which is not positive, so it outputs 0. It fires only for (1, 1), where the sum is 1. It computes AND.</p>
</details>

<details class="check">
<summary>What would happen to a ten-layer network if you removed every activation function?</summary>
<p>It would collapse to a single linear layer. Ten matrices multiplied together are one matrix, so it could only draw one straight boundary.</p>
</details>

<details class="check">
<summary>In the XOR solution, what does each hidden neuron detect, and what does the output neuron do with them?</summary>
<p>One detects "at least one input is on", the other "both are on". The output neuron fires when the first is on and the second is off.</p>
</details>

<details class="check">
<summary>The universal approximation theorem says one hidden layer is enough. Why does anyone use more?</summary>
<p>"Enough" may mean an impractically wide layer, and the theorem says nothing about finding the weights. Deep networks build features out of simpler features, and in practice that is far more efficient to learn.</p>
</details>
