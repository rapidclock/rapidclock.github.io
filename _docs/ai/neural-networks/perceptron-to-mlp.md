---
title: "From Perceptron to Neural Network"
description: "One artificial neuron draws one straight line. Watch it learn AND, fail at XOR, and then see how a second layer of neurons fixes the problem and what that buys in general."
level: Beginner
time: 22 min
prereqs:
  - /ai/ml/logistic-regression/
  - /ai/neural-networks/one-neuron/
next:
  - /ai/neural-networks/forward-pass/
  - /ai/neural-networks/embeddings/
papers:
  - minsky-1969
  - rosenblatt-1958
---

## The problem

One neuron weighs its inputs up and draws one straight boundary ([One Neuron, Piece by Piece](/ai/neural-networks/one-neuron/)). That is enough for a surprising number of problems, and hopeless for others.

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

### Step 1: A neuron that says yes or no

Take the neuron from the last page, with its weights, its bias and its **activation function**, and give it the bluntest bend there is: output 1 if the sum is positive, otherwise 0. This is the **perceptron** of 1958.

Geometrically, the weights and the bias define a straight line (in more dimensions, a flat plane). The neuron answers one question: which side of the line is this input on?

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

Each mistake moves the line a little towards putting that example on the correct side. In the fifth pass over the four examples the program makes its last mistake, and it settles on weights (2, 1) and bias −2. Check it: only (1, 1) gives a positive sum, 2 + 1 − 2 = 1.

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

The bend between layers is what makes depth count. The usual one is **ReLU**, `max(0, x)`, or a smoother relative of it. Negative sums become zero, positive sums pass through. It is about the simplest bend there is, it is cheap, and its slope does not fade away for large inputs, which will matter when we train.

### Step 7: See what the bends buy you

You can watch bends add up with a pencil. Take one input, `x`, and three ReLU neurons. Each stays at 0 for a while and then rises in a straight line. The bias decides *where* it starts:

```text
h1 = relu(x)          starts rising at 0
h2 = relu(x − 1)      starts rising at 1
h3 = relu(x − 2)      starts rising at 2
```

Now let an output neuron combine them with the weights 1, −2 and 1:

| x | h1 | h2 | h3 | h1 − 2·h2 + h3 |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 |
| 0.5 | 0.5 | 0 | 0 | 0.5 |
| 1 | 1 | 0 | 0 | 1 |
| 1.5 | 1.5 | 0.5 | 0 | 0.5 |
| 2 | 2 | 1 | 0 | 0 |
| 3 | 3 | 2 | 1 | 0 |

It goes up to 1, down again, and then stays flat. Three straight pieces have made a bump, and no single line can do that.

So **each hidden neuron adds one corner to the curve. Its bias places the corner, and its output weight says how sharply to turn there.** Give the network a hundred hidden neurons and it has a hundred corners, enough to follow almost any curve. That is all there is to "a network can learn complicated shapes".

### Step 8: What is promised, and what is not

A network with one hidden layer and enough neurons can approximate any continuous function as closely as you like, as long as the inputs stay within fixed limits. This is the **universal approximation theorem**.

Read it carefully. It says good weights *exist*. It does not say how to find them. For XOR we chose them by hand, because we understood the problem. For a network with a million weights and a problem nobody understands, you need a way to learn the hidden layer's weights from data. Rosenblatt's rule cannot: it only knows how to correct the neuron whose output it can compare with the right answer.

Finding them takes three pages. First you will run a whole network [forward](/ai/neural-networks/forward-pass/), then see [how one neuron learns](/ai/neural-networks/how-a-neuron-learns/), and then join the two in [Backpropagation](/ai/neural-networks/backpropagation/).

## What people get wrong

- **"A neuron is a model of a brain cell."** It is a weighted sum followed by a bend. The biology was the inspiration and is no guide to how these systems behave.
- **"More training would have solved XOR."** No setting of one neuron's weights computes XOR. The limit is the shape of the model, not the effort.
- **"The hidden layer stores the answer."** It changes the representation so that the last layer's job becomes easy.
- **"More layers are automatically more powerful."** Without a non-linear activation between them, any number of layers collapses into one.
- **"Universal approximation means a network can learn anything."** It means suitable weights exist. Finding them, from limited data, is a separate matter.
- **"The 1969 result showed neural networks could not work."** It showed what a single layer cannot compute. Networks with a hidden layer escape those limits, and the authors knew it. What was missing was a widely known way to train them.

## Try it yourself

{% include viz.html type="neuron-playground" %}

The left square holds the four possible inputs; circles should output 1 and crosses 0. The shading shows what the network actually outputs at every spot: teal for 1, rose for 0. In One neuron mode the middle shows the neuron and the right its truth table.

1. With the target on AND, find three slider values that get all four points right. Then try OR and NAND.
2. Choose XOR and try by hand, then press Train. The line keeps jumping and never gets all four.
3. Switch to Hidden layer and choose the Solve XOR weights. Now move one hidden line and watch the points move in the small plot on the right, where the output neuron needs only one straight line.

## Build it by hand

**What you will have at the end.** A neuron that learns AND and OR from its mistakes and fails on XOR, a three-neuron network that solves it, and the bump from Step 7.

**Before you start.** `neuron` from [One Neuron, Piece by Piece](/ai/neural-networks/one-neuron/). Everything here is plain Python lists and loops, so you can see every single number. Arrays come on the next page.

### Build 1: A neuron that fires or does not

```python
CORNERS = [(0, 0), (0, 1), (1, 0), (1, 1)]

def step(z: float) -> int:
    return 1 if z > 0 else 0                      # fire or don't

def neuron(xs: tuple, ws: list[float], b: float) -> int:
    z = b
    for x, w in zip(xs, ws):
        z += w * x
    return step(z)
```

This is your loop from the last page with the bend fixed to `step`. `CORNERS` lists the four combinations of two on/off inputs.

### Build 2: Learn from mistakes

Before you read the code, say the rule from Step 2 in one sentence: *move the weights by the input, in the direction of the mistake.* All three cases fit into one number, wanted minus given:

| Wanted | Given | `error` | What the rule says |
| --- | --- | --- | --- |
| 1 | 1 | 0 | change nothing |
| 1 | 0 | +1 | add the input |
| 0 | 1 | −1 | subtract the input |

So there is no `if` in the code. Finding one expression that covers every case is a useful trick when you turn a rule into a program.

```python
def train_perceptron(targets: list[int], epochs: int = 25) -> tuple[list[float], float]:
    ws, b = [0, 0], 0
    for _ in range(epochs):
        for xs, target in zip(CORNERS, targets):
            error = target - neuron(xs, ws, b)    # -1, 0 or +1
            for i in range(2):
                ws[i] += error * xs[i]            # Rosenblatt's rule: nudge toward the answer
            b += error
    return ws, b
```

One pass over all the examples is called an **epoch**.

### Build 3: Three problems

```python
for name, targets in (("AND", [0, 0, 0, 1]), ("OR", [0, 1, 1, 1]), ("XOR", [0, 1, 1, 0])):
    ws, b = train_perceptron(targets)
    wrong = sum(neuron(xs, ws, b) != t for xs, t in zip(CORNERS, targets))
    print(f"{name:3s} weights={ws} bias={b:+d} mistakes={wrong}")
```

AND and OR are learned with no mistakes. XOR never is, however long you train.

### Build 4: The hidden layer

Step 4 said it in words: *at least one, and not both*. Each half is one neuron, and a third neuron combines them.

**Write it yourself first.** You need three calls to `neuron`. The first two read `xs`. The third reads *the outputs of the first two*. Choose the weights and biases by thinking about where each sum has to turn positive.

<details class="check" markdown="1">
<summary>One solution</summary>

```python
def xor_net(xs: tuple) -> tuple[int, int, int]:
    h1 = neuron(xs, [1, 1], -0.5)                 # at least one input is on
    h2 = neuron(xs, [1, 1], -1.5)                 # both inputs are on
    out = neuron((h1, h2), [1, -1], -0.5)         # h1 and not h2
    return h1, h2, out
```

</details>

```python
print("inputs   h1 h2  out")
for xs in CORNERS:
    h1, h2, out = xor_net(xs)
    print(f"{xs}    {h1}  {h2}    {out}")
```

Look at how the pieces connect, because this is all that a network is: **the outputs of some neurons are the inputs of the next one.** In code you pass `(h1, h2)` where `xs` used to be. The middle neurons form a **hidden layer**, and a network with at least one of them is a **multilayer perceptron** (MLP).

### Build 5: The bump

```python
def relu(z: float) -> float:
    return max(0.0, z)

def bump(x: float) -> float:
    """Three neurons read the same x. Each one adds a bend at a different place."""
    h1 = relu(1 * x + 0)                          # starts rising at x = 0
    h2 = relu(1 * x - 1)                          # starts rising at x = 1
    h3 = relu(1 * x - 2)                          # starts rising at x = 2
    return 1 * h1 - 2 * h2 + 1 * h3
```

```python
print("bump:", [bump(x / 2) for x in range(-1, 7)])
```

The program evaluates it at x = −0.5, 0, 0.5 and so on, and you can check the values against the table in Step 7.

These weights were chosen by hand. The rule from Build 2 cannot find them, because there is no "wanted" value for a hidden neuron, and so no `error`. The next pages solve that.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
AND weights=[2, 1] bias=-2 mistakes=0
OR  weights=[1, 1] bias=+0 mistakes=0
XOR weights=[-1, 0] bias=+1 mistakes=2
inputs   h1 h2  out
(0, 0)    0  0    0
(0, 1)    1  0    1
(1, 0)    1  0    1
(1, 1)    1  1    0
bump: [0.0, 0.0, 0.5, 1.0, 0.5, 0.0, 0.0, 0.0]
```

**Break it on purpose.** In `xor_net`, change the output neuron's second weight from `-1` to `0`, so that it ignores h2. The last column becomes 0, 1, 1, 1: without "and not both", the network computes OR. Each hidden neuron does one job, and you can see which one by cutting its wire.

### Take it further

- **Close the page and write `xor_net` again with a different idea**, for example "NAND and OR". Any three neurons that get all four rows right will do. (NAND has the weights −1 and −1 and the bias 1.5, and OR is h1. The third neuron reads both with the weights 1 and 1 and the bias −1.5.)
- Print the weights after every mistake while learning AND, and draw the line they describe each time. Watch it swing into place. (There are ten mistakes, the last in the fifth pass. Where the second weight is 0 the line stands upright: with (1, 0) and the bias −1 it is x1 = 1.)
- Add a fourth ReLU neuron and choose new output weights, so that the bump becomes a table top: up from 0 to 1, flat from 1 to 2, down from 2 to 3. (The fourth neuron has the bias −3. The output weights are 1, −1, −1 and 1.)
- Replace `step` with the sigmoid in all three XOR neurons. With larger weights the network still works, and now every part of it has a slope, which is what learning needs. (With the weights and biases as they are, all four answers stay below 0.5. Ten times as large, they give 0.01, 0.99, 0.99 and 0.01.)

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

CORNERS = [(0, 0), (0, 1), (1, 0), (1, 1)]

def step(z: float) -> int:
    return 1 if z > 0 else 0                      # fire or don't

def neuron(xs: tuple, ws: list[float], b: float) -> int:
    z = b
    for x, w in zip(xs, ws):
        z += w * x
    return step(z)

def train_perceptron(targets: list[int], epochs: int = 25) -> tuple[list[float], float]:
    ws, b = [0, 0], 0
    for _ in range(epochs):
        for xs, target in zip(CORNERS, targets):
            error = target - neuron(xs, ws, b)    # -1, 0 or +1
            for i in range(2):
                ws[i] += error * xs[i]            # Rosenblatt's rule: nudge toward the answer
            b += error
    return ws, b

def xor_net(xs: tuple) -> tuple[int, int, int]:
    h1 = neuron(xs, [1, 1], -0.5)                 # at least one input is on
    h2 = neuron(xs, [1, 1], -1.5)                 # both inputs are on
    out = neuron((h1, h2), [1, -1], -0.5)         # h1 and not h2
    return h1, h2, out

def relu(z: float) -> float:
    return max(0.0, z)

def bump(x: float) -> float:
    """Three neurons read the same x. Each one adds a bend at a different place."""
    h1 = relu(1 * x + 0)                          # starts rising at x = 0
    h2 = relu(1 * x - 1)                          # starts rising at x = 1
    h3 = relu(1 * x - 2)                          # starts rising at x = 2
    return 1 * h1 - 2 * h2 + 1 * h3

def main() -> None:
    for name, targets in (("AND", [0, 0, 0, 1]), ("OR", [0, 1, 1, 1]), ("XOR", [0, 1, 1, 0])):
        ws, b = train_perceptron(targets)
        wrong = sum(neuron(xs, ws, b) != t for xs, t in zip(CORNERS, targets))
        print(f"{name:3s} weights={ws} bias={b:+d} mistakes={wrong}")
    print("inputs   h1 h2  out")
    for xs in CORNERS:
        h1, h2, out = xor_net(xs)
        print(f"{xs}    {h1}  {h2}    {out}")
    print("bump:", [bump(x / 2) for x in range(-1, 7)])

if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Neural networks** are built from this unit. A transformer's feed-forward block is a two-layer network of this kind. Today's language models give it a smoother bend and a third matrix ([Choosing a Network's Layers](/ai/neural-networks/choosing-layers/)).
- **The perceptron update** survives as online learning in large-scale linear classifiers.

## The papers

{% include paper.html id="rosenblatt-1958" %}

{% include paper.html id="minsky-1969" %}

## Limits

- A hidden layer makes the problem solvable. It does not say how to learn the weights, and the perceptron rule only works for the last layer.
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

<details class="check">
<summary>You want a curve that is flat until x = 4 and then falls steeply. How many ReLU neurons do you need, and what are their settings?</summary>
<p>One. A hidden neuron with weight 1 and bias −4 starts rising at 4, and a negative output weight turns that into a fall. The larger that weight, the steeper the fall.</p>
</details>
