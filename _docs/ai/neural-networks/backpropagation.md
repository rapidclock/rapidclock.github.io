---
title: "Backpropagation"
description: "The algorithm that makes deep learning possible: compute, for every weight in a network, how the error would change if that weight changed, in one backward sweep. Build a working version in 60 lines."
level: Intermediate
time: 25 min
prereqs:
  - /ai/neural-networks/perceptron-to-mlp/
  - /ai/math/derivatives-and-gradients/
  - /ai/math/gradient-descent/
next:
  - /ai/neural-networks/training-in-practice/
  - /ai/neural-networks/recurrent-networks/
  - /ai/transformers/transformer-architecture/
  - /ai/transformers/build-a-gpt/
papers:
  - rumelhart-1986
---

## The problem

A network has a million weights and one loss. Gradient descent needs the slope of the loss with respect to each weight. Estimating each by nudging costs one full run of the network per weight: a million runs per step. You need all million slopes for roughly the price of one run.

## Building the idea

### Step 1: A network is a pipeline of tiny operations

Break any computation into additions, multiplications and simple functions. Draw each as a node, with arrows from inputs to outputs. This is a **computation graph**. Example: `L = (a × b + c)²` is a multiply, an add, a square.

### Step 2: Forward pass

Push numbers left to right. With `a = 2, b = −3, c = 10`: `a × b = −6`, plus `c` is 4, squared is 16.

### Step 3: Every operation knows its local slope

For an add, nudging either input nudges the output equally: slope 1 each. For a multiply `a × b`, nudging `a` moves the output by `b`, and nudging `b` moves it by `a`. For a square of `u`, the slope is `2u`. These are small facts about single operations, nothing about the network.

### Step 4: Backward pass

Start at the output: the slope of `L` with respect to itself is 1. Walk the graph right to left. At each node, multiply the slope arriving from the right by the node's local slope and hand the result to each input. That is the chain rule from [Derivatives and Gradients](/ai/math/derivatives-and-gradients/), applied one gear at a time. Result: `dL/dc = 8`, `dL/da = −24`, `dL/db = 16`. Each number says how `L` moves per unit of that input.

### Step 5: When a value is used twice, add

If a number feeds two different operations, it receives a slope from each and they sum. That is the only other rule.

### Step 6: Why it is fast

One backward sweep visits each node once and reuses the slopes already computed downstream. The cost is about the same as the forward pass, whether the network has ten weights or ten billion.

### Step 7: The engine

Make each number an object that remembers which numbers produced it and how to pass a slope back to them. Build the computation with ordinary arithmetic; call `backward()` on the result. The program's `Value` class does this in 60 lines, and PyTorch's autograd is the same idea with arrays in place of single numbers.

### Step 8: Learning

Forward pass to get the loss; backward pass to get every weight's slope; step each weight against its slope ([Gradient Descent](/ai/math/gradient-descent/)); repeat. The program trains a 2-4-1 network on XOR this way: the loss falls from 4.4 to 0.006 in 500 passes, with no weights set by hand.

## The paper

{% include paper.html id="rumelhart-1986" %}

**The problem they had.** Everyone knew hidden layers were needed (previous page) and nobody had a practical, convincing way to train them.

**The idea.** Apply the chain rule backwards through the layers to get each hidden weight's share of the blame. They then showed the hidden units discovering useful features on their own, for example learning family relationships from examples.

**What to read.** All of it: four pages in *Nature*, clear and short.

**What it changed.** It ended the first neural-network winter. The method had been derived earlier (Linnainmaa 1970, Werbos 1974); this paper made the field believe it. Every network on this track is trained with it.

## Try it yourself

TODO-TRY backprop-graph

<!--SPEC
Stage 720×380. A computation graph laid out left to right: input nodes
(rectangles), operation nodes (circles labelled `×`, `+`, `²`, `tanh`), edges
carrying two numbers each, the value above (forward) and the gradient below
(backward).

- Scenarios: "A small expression" (`L = (a × b + c)²`), "One neuron" (`tanh(w1·x1 + w2·x2 + b)` with a squared-error loss), "A value used twice" (`L = a × a + a`).
- Fields: the input values, editable.
- Frames, forward: nodes light amber one at a time and values appear. Frames, backward: starting from the output, each node lights rose; the caption spells out the multiplication: "The add passes its gradient through unchanged, so `a × b` receives 8." Gradients appear under edges.
- Final frames in "One neuron": apply one gradient-descent step and re-run the forward pass to show the loss dropped.
- Panel: loss; in the last scenario, the two contributions to `a`'s gradient shown separately then summed.

Things to try: predict each gradient before stepping; set `b = 0` in the first scenario and explain why `dL/da` becomes 0; in "A value used twice", check the answer against the formula `2a + 1`. SPEC-->

## Build it by hand

**What you will have at the end.** A sixty-line engine that computes the gradient of any expression built from add, multiply and tanh, and a neural network that learns XOR with it.

**Before you start.** [Derivatives and Gradients](/ai/math/derivatives-and-gradients/) (the chain rule) and [Gradient Descent](/ai/math/gradient-descent/).

### Build 1: A number that remembers where it came from

To assign blame backwards through a calculation, each intermediate result has to remember which values produced it.

```python
class Value:
    """A number that records its inputs, so the chain rule can run backwards."""

    def __init__(self, data: float, parents: tuple["Value", ...] = ()) -> None:
        self.data = data
        self.grad = 0.0                           # d(final output) / d(this value)
        self._parents = parents
        self._backward = lambda: None             # pushes this node's grad to its parents
```

A `Value` wraps one number. `grad` will hold the answer to "if this value went up a little, how much would the final output change?". `_parents` are the inputs it was computed from, and `_backward` is a small function, filled in by each operation, that passes this node's gradient on to its parents.

### Build 2: Teach each operation its own derivative

Each arithmetic operation creates a new `Value` and records the local rule for sending gradient back.

```python
    def __add__(self, other: "Value | float") -> "Value":
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data + other.data, (self, other))

        def backward() -> None:                   # a sum passes the gradient straight through
            self.grad += out.grad
            other.grad += out.grad
        out._backward = backward
        return out

    def __mul__(self, other: "Value | float") -> "Value":
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data * other.data, (self, other))

        def backward() -> None:                   # each side gets the other side's value
            self.grad += other.data * out.grad
            other.grad += self.data * out.grad
        out._backward = backward
        return out
```

For a sum, a nudge to either input moves the output by the same amount, so the gradient passes through unchanged. For a product, a nudge to one side moves the output by the other side's value. Both use `+=`: a value used in two places receives blame from both, and the contributions add.

```python
    def tanh(self) -> "Value":
        t = math.tanh(self.data)
        out = Value(t, (self,))

        def backward() -> None:
            self.grad += (1 - t * t) * out.grad
        out._backward = backward
        return out

    __radd__ = __add__
    __rmul__ = __mul__
```

`tanh` squashes any number into the range -1 to 1; its slope is `1 - tanh²`. The last two lines let Python evaluate `2 + value` and `2 * value` as well as `value + 2`.

### Build 3: Run the chain rule backwards

```python
    def backward(self) -> None:
        order: list[Value] = []
        seen: set[int] = set()

        def visit(v: "Value") -> None:            # list every node after its inputs
            if id(v) not in seen:
                seen.add(id(v))
                for p in v._parents:
                    visit(p)
                order.append(v)
        visit(self)
        self.grad = 1.0
        for v in reversed(order):                 # walk from the output back to the inputs
            v._backward()
```

`visit` lists every node after all of its inputs, which is called a **topological order**. Walking that list in reverse guarantees that when a node passes blame to its parents, it has already received all of its own. The output's gradient with respect to itself is 1; everything else follows. This is **backpropagation**: one forward pass to compute the values, one backward pass to compute every gradient.

### Build 4: Check it by hand

```python
# 1. One tiny expression, checked by hand: L = (a * b + c) ** 2 written as u * u.
a, b, c = Value(2.0), Value(-3.0), Value(10.0)
u = a * b + c
loss = u * u
loss.backward()
print(f"L={loss.data} dL/da={a.grad} dL/db={b.grad} dL/dc={c.grad}")   # 16, -24, 16, 8
```

With `a=2, b=-3, c=10`: `u = 4`, `L = 16`. By the chain rule, `dL/du = 2u = 8`; then `dL/dc = 8`, `dL/da = 8 * b = -24`, `dL/db = 8 * a = 16`.

### Build 5: Build a network out of Values

```python
# 2. The same engine trains a 2-4-1 network on XOR.
random.seed(1)
rnd = lambda: Value(random.uniform(-1, 1))
W1 = [[rnd(), rnd()] for _ in range(4)]
b1 = [rnd() for _ in range(4)]
W2, b2 = [rnd() for _ in range(4)], rnd()
params = [p for row in W1 for p in row] + b1 + W2 + [b2]
data = [((0, 0), -1), ((0, 1), 1), ((1, 0), 1), ((1, 1), -1)]

def net(x: tuple[int, int]) -> Value:
    hidden = [(w[0] * x[0] + w[1] * x[1] + bias).tanh() for w, bias in zip(W1, b1)]
    return (sum((w * h for w, h in zip(W2, hidden)), b2)).tanh()
```

A 2-4-1 network: four hidden neurons, each a weighted sum of the two inputs passed through tanh, then one output neuron. Every weight is a `Value`, so the whole network is one large expression. The targets are -1 and +1 because tanh outputs lie in that range.

### Build 6: Train it

```python
for epoch in range(1, 501):
    loss = sum(((net(x) + -t) * (net(x) + -t) for x, t in data), Value(0.0))
    for p in params:
        p.grad = 0.0                          # gradients add up, so clear them first
    loss.backward()
    for p in params:
        p.data -= 0.1 * p.grad                # gradient descent
    if epoch in (1, 100, 500):
        print(f"epoch {epoch:3d} loss={loss.data:.4f}")
print("predictions:", [round(net(x).data, 2) for x, _ in data])
```

The four steps of every training loop: compute the loss, clear the old gradients, call `backward()`, move each weight against its gradient. Nobody wrote a derivative for this network; the engine assembled it from the three local rules.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
L=16.0 dL/da=-24.0 dL/db=16.0 dL/dc=8.0
epoch   1 loss=4.3716
epoch 100 loss=0.0555
epoch 500 loss=0.0058
predictions: [-0.96, 0.97, 0.96, -0.96]
```

The first line must read `L=16.0 dL/da=-24.0 dL/db=16.0 dL/dc=8.0`. The loss should fall below 0.01 and the predictions land near `[-1, 1, 1, -1]`.

**Break it on purpose.** Change `self.grad += other.data * out.grad` to `self.grad += self.data * out.grad` and run it again. These lines change:

```text
L=16.0 dL/da=16.0 dL/db=16.0 dL/dc=8.0
epoch 100 loss=3.7062
epoch 500 loss=3.6914
predictions: [-0.17, 0.22, -0.13, 0.06]
```

One wrong variable in the product rule: a factor is credited with its own value instead of its partner's. The hand-checked line now shows `dL/da=16.0` where it should be -24.0, and the network no longer learns. The small example with a known answer exists to catch exactly this before you waste time on a training run.

### Take it further

- Add subtraction, division and a ReLU (`max(0, x)`) to `Value`, each with its backward rule.
- Check `backward()` against the `slope` function from [Derivatives and Gradients](/ai/math/derivatives-and-gradients/) on an expression of your own.
- Delete the line that clears the gradients before each backward pass. On this tiny problem training still works, because the accumulated gradient behaves like a step size that keeps growing. Work out why, and why every framework still makes you clear them.
- Change the seed. Some starts get stuck at a high loss: the network found a poor arrangement and the gradient there is nearly flat. [Training in Practice](/ai/neural-networks/training-in-practice/) deals with that.
- Rewrite the engine so that a `Value` holds a NumPy array instead of one number. That is the step from this page to the `Tensor` class in the tiny GPT ([Build a GPT from Scratch](/ai/transformers/build-a-gpt/)).

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
forward:
    for each node in order from inputs to output:
        node.value = apply node's operation to its inputs' values

backward:
    output.grad = 1
    for each node in reverse order:
        for each input of node:
            input.grad += node.grad * (local slope of node with respect to input)

train:
    repeat:
        forward; backward
        for each weight: weight.value -= learning_rate * weight.grad
        reset all grads to 0
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Backpropagation in 60 lines: every number remembers how it was made."""
import math
import random

class Value:
    """A number that records its inputs, so the chain rule can run backwards."""

    def __init__(self, data: float, parents: tuple["Value", ...] = ()) -> None:
        self.data = data
        self.grad = 0.0                           # d(final output) / d(this value)
        self._parents = parents
        self._backward = lambda: None             # pushes this node's grad to its parents

    def __add__(self, other: "Value | float") -> "Value":
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data + other.data, (self, other))

        def backward() -> None:                   # a sum passes the gradient straight through
            self.grad += out.grad
            other.grad += out.grad
        out._backward = backward
        return out

    def __mul__(self, other: "Value | float") -> "Value":
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data * other.data, (self, other))

        def backward() -> None:                   # each side gets the other side's value
            self.grad += other.data * out.grad
            other.grad += self.data * out.grad
        out._backward = backward
        return out

    def tanh(self) -> "Value":
        t = math.tanh(self.data)
        out = Value(t, (self,))

        def backward() -> None:
            self.grad += (1 - t * t) * out.grad
        out._backward = backward
        return out

    __radd__ = __add__
    __rmul__ = __mul__

    def backward(self) -> None:
        order: list[Value] = []
        seen: set[int] = set()

        def visit(v: "Value") -> None:            # list every node after its inputs
            if id(v) not in seen:
                seen.add(id(v))
                for p in v._parents:
                    visit(p)
                order.append(v)
        visit(self)
        self.grad = 1.0
        for v in reversed(order):                 # walk from the output back to the inputs
            v._backward()

def main() -> None:
    # 1. One tiny expression, checked by hand: L = (a * b + c) ** 2 written as u * u.
    a, b, c = Value(2.0), Value(-3.0), Value(10.0)
    u = a * b + c
    loss = u * u
    loss.backward()
    print(f"L={loss.data} dL/da={a.grad} dL/db={b.grad} dL/dc={c.grad}")   # 16, -24, 16, 8

    # 2. The same engine trains a 2-4-1 network on XOR.
    random.seed(1)
    rnd = lambda: Value(random.uniform(-1, 1))
    W1 = [[rnd(), rnd()] for _ in range(4)]
    b1 = [rnd() for _ in range(4)]
    W2, b2 = [rnd() for _ in range(4)], rnd()
    params = [p for row in W1 for p in row] + b1 + W2 + [b2]
    data = [((0, 0), -1), ((0, 1), 1), ((1, 0), 1), ((1, 1), -1)]

    def net(x: tuple[int, int]) -> Value:
        hidden = [(w[0] * x[0] + w[1] * x[1] + bias).tanh() for w, bias in zip(W1, b1)]
        return (sum((w * h for w, h in zip(W2, hidden)), b2)).tanh()

    for epoch in range(1, 501):
        loss = sum(((net(x) + -t) * (net(x) + -t) for x, t in data), Value(0.0))
        for p in params:
            p.grad = 0.0                          # gradients add up, so clear them first
        loss.backward()
        for p in params:
            p.data -= 0.1 * p.grad                # gradient descent
        if epoch in (1, 100, 500):
            print(f"epoch {epoch:3d} loss={loss.data:.4f}")
    print("predictions:", [round(net(x).data, 2) for x, _ in data])

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
L=16.0 dL/da=-24.0 dL/db=16.0 dL/dc=8.0
epoch   1 loss=4.3716
epoch 100 loss=0.0555
epoch 500 loss=0.0058
predictions: [-0.96, 0.97, 0.96, -0.96]
```

TODO-INCODE

<!--INCODE
`n2_backprop.py`: first the hand-checkable expression (16, −24, 16, 8), then
XOR training. Mention the honest caveat in the text: with a different random
start (seed 4) the same code gets stuck at a loss of 4.0 with one corner
wrong. Initialisation matters, which is where the next page begins.
INCODE-->

## Where it shows up

- **Every deep-learning framework.** `loss.backward()` in PyTorch is this algorithm.
- **Beyond neural networks:** differentiable physics simulators, rendering, and probabilistic programming all use reverse-mode automatic differentiation.

## Limits

- Needs every operation to have a slope. Sampling a token or calling a tool does not, which is why reinforcement learning uses other estimators.
- Stores every intermediate value until the backward pass: memory grows with depth and sequence length.
- Long chains of multiplications shrink or blow up gradients ([Recurrent Networks](/ai/neural-networks/recurrent-networks/)).
- Nothing like it has been found in the brain; it is engineering, not neuroscience.

## Check yourself

<details class="check">
<summary>In <code>L = (a × b + c)²</code> with <code>a = 2, b = −3, c = 10</code>, why is <code>dL/da</code> negative?</summary>
<p>Raising <code>a</code> makes <code>a × b</code> more negative (because <code>b</code> is negative), which lowers the sum and so lowers its square.</p>
</details>

<details class="check">
<summary>A weight's value feeds three different neurons. How is its gradient computed?</summary>
<p>Each of the three paths sends back a gradient; they are added.</p>
</details>

<details class="check">
<summary>Why does the backward pass cost about as much as the forward pass?</summary>
<p>It visits each operation once and does a constant amount of work there.</p>
</details>

<details class="check">
<summary>Why must gradients be reset to zero before each backward pass?</summary>
<p>They accumulate by addition; without a reset, this step's slopes would be mixed with the previous step's.</p>
</details>
