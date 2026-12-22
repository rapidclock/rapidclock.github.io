---
title: "Backpropagation"
description: "The algorithm that makes deep learning possible: compute, for every weight in a network, how the error would change if that weight changed, in one backward sweep. Build a working version in 60 lines."
level: Intermediate
time: 25 min
prereqs:
  - /ai/neural-networks/perceptron-to-mlp/
  - /ai/math/gradient-of-a-layer/
next:
  - /ai/neural-networks/training-in-practice/
  - /ai/neural-networks/recurrent-networks/
  - /ai/transformers/transformer-architecture/
  - /ai/transformers/build-a-gpt/
papers:
  - rumelhart-1986
---

## The problem

The last page ended with a gap. A hidden layer makes hard problems solvable, but only if you can find its weights, and for XOR we set them by hand.

Gradient descent would find them, if it had the slope of the loss with respect to every weight ([Gradient Descent](/ai/math/gradient-descent/)). The obvious way to get one slope: nudge that weight a little, run the network again, and see how much the loss moved.

Now count. A small modern network has a million weights. One slope costs one run of the network. One step of gradient descent needs all million slopes, so a million runs. Training takes tens of thousands of steps. At a millisecond per run, that is over a quarter of an hour per step, and more than a year for a training run. For a model with a billion weights, forget it.

What is needed is every slope, for roughly the cost of *one* run. That algorithm exists. It is called backpropagation, and without it there is no deep learning.

## Building the idea

### Step 1: A network is a pipeline of tiny operations

However large, a network's computation breaks down into additions, multiplications and a few simple functions. Draw each operation as a node, with arrows from its inputs to its output. This is a **computation graph**.

One small example will carry the whole page:

```text
L = (a × b + c)²
```

Three operations in a row: a multiply, an add, a square. Think of `a`, `b`, `c` as weights and `L` as the loss.

### Step 2: The forward pass

Push numbers through from left to right. With `a = 2`, `b = −3`, `c = 10`:

| Operation | Result |
| --- | --- |
| `p = a × b` | −6 |
| `s = p + c` | 4 |
| `L = s²` | 16 |

Keep the intermediate values `p` and `s`. The backward pass will need them.

### Step 3: Each operation knows one small fact

Take each operation alone and ask: if I nudge an input, how much does *my output* move?

- **Add.** Nudge either input by a little and the sum moves by the same amount. Slope 1 for each input.
- **Multiply.** In `a × b`, nudging `a` moves the product by `b` times as much. So the slope for `a` is `b`, and the slope for `b` is `a`. Each input's slope is the *other* one's value.
- **Square.** For `s²` the slope is `2s`.

These are local facts. Each one is about a single operation and knows nothing of the network around it.

### Step 4: The backward pass

Now the question we actually care about: if I nudge an input, how much does *the loss* move? Answer it from the end backwards.

| Value | Its effect on `L` | Because |
| --- | --- | --- |
| `L` | 1 | `L` moves one for one with itself |
| `s` | 2 × 4 = **8** | square: local slope `2s`, times the 1 arriving |
| `p` | 1 × 8 = **8** | add: local slope 1, times the 8 arriving |
| `c` | 1 × 8 = **8** | add: the other input, same |
| `a` | −3 × 8 = **−24** | multiply: local slope is `b`, times the 8 arriving |
| `b` | 2 × 8 = **16** | multiply: local slope is `a`, times the 8 arriving |

The rule at every node is the same: take the slope arriving from the right, multiply by your local slope, hand the result to each input. That is the chain rule from [Gradients and the Chain Rule](/ai/math/derivatives-and-gradients/). Slopes along a chain multiply.

Check one by nudging. Raise `a` from 2 to 2.001. Then `p = −6.003`, `s = 3.997`, `L = 15.976`. The loss fell by 0.024 for a nudge of 0.001: a slope of −24.

It is negative because `b` is negative. Raising `a` lowers the product, which lowers the sum, which lowers the loss.

### Step 5: When a value is used twice, add

There is exactly one more rule. If a number feeds two different operations, it affects the loss along two routes. It receives a slope back along each, and the total is their sum.

In a real network this happens constantly: one neuron's output feeds every neuron in the next layer.

### Step 6: Why it is fast

Look again at the table. To get the slope for `a` we did not start from scratch. We reused the 8 already computed for `p`. So did `b`. Every value's slope is computed once and then shared by everything upstream of it.

One backward sweep visits each operation once and does about as much arithmetic there as the forward pass did. So all the slopes together cost about the same as running the network once, whether it has ten weights or ten billion. That is the million-fold saving the problem asked for.

### Step 7: An engine that does it for you

Nobody works out those tables by hand. Make each number an object that remembers two things: which numbers it was computed from, and how to pass a slope back to them. Then write the computation with ordinary arithmetic, and call `backward()` on the final result. The objects walk the graph in reverse on their own.

The program's `Value` class does this in about 60 lines. PyTorch's autograd is the same idea, with whole arrays in place of single numbers. The rule for a whole matrix of weights at once is in [The Gradient of a Layer](/ai/math/gradient-of-a-layer/).

### Step 8: Learning

Put it together and you have the training loop used for every network on this track:

1. Forward pass: compute the loss.
2. Backward pass: get every weight's slope.
3. Step each weight a little against its slope.
4. Repeat.

The program trains a network with two inputs, four hidden neurons and one output on XOR this way. The loss falls from 4.4 to 0.006 in 500 passes. No weight was set by hand. The hidden layer that the last page had to design, the network now finds for itself.

## What people get wrong

- **"Backpropagation is the learning algorithm."** It computes slopes. Gradient descent, or one of its variants, uses them to learn.
- **"It is an approximation."** It is exact, to the precision of the arithmetic. Nudging is the approximation.
- **"It sends the error backwards."** It sends *sensitivities* backwards: how much the loss would change per unit change in each value.
- **"You need calculus to use it."** You need the slope of each basic operation, once. The engine does the rest, which is why you can write `loss.backward()` and never differentiate anything.
- **"A zero gradient means the weight is perfect."** It means that nudging the weight changes nothing right now. In the example, set `b = 0` and `a` gets a gradient of exactly zero, however wrong it is.
- **"The brain learns this way."** Nothing like it has been found there. It is engineering.

## Try it yourself

{% include viz.html type="backprop-graph" %}

Each circle is one operation and each box an input. Press Play: the forward pass fills in values from left to right, then the backward pass carries gradients from right to left. Every edge shows its value above and its gradient below.

1. Before each backward step, predict the gradient that will appear, then step and check.
2. In "A small expression", set `b` to 0 and run again. Why does `a` get a gradient of exactly 0?
3. In "A value used twice", check the final gradient of `a` against the formula `2a + 1`.

## Build it by hand

**What you will have at the end.** A sixty-line engine that computes the gradient of any expression built from add, multiply and tanh, and a neural network that learns XOR with it.

**Before you start.** [Gradients and the Chain Rule](/ai/math/derivatives-and-gradients/) and [Gradient Descent](/ai/math/gradient-descent/).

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
- Check `backward()` against the `slope` function from [Derivatives](/ai/math/derivatives/) on an expression of your own.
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

The first line is the expression from Build 4, and it matches the hand calculation: 16, −24, 16 and 8. The next lines train a two-input network on XOR using nothing but `Value`. The loss falls from 4.37 to 0.0058 and the predictions land near −1 and +1 in the XOR pattern (this network uses tanh, which outputs between −1 and 1, so −1 plays the role of 0).

One honest caveat: this run starts from a lucky draw. With `random.seed(4)` instead, the same code gets stuck at a loss of 4.0 with one corner wrong: it settles into an arrangement where the loss surface is nearly flat, so the gradient gives almost no direction to move in. How you initialise the weights matters, and that is where [Training in Practice](/ai/neural-networks/training-in-practice/) begins.

## Where it shows up

- **Every deep-learning framework.** `loss.backward()` in PyTorch is this algorithm.
- **Beyond neural networks:** differentiable physics simulators, rendering, and probabilistic programming all use reverse-mode automatic differentiation.

## The paper

{% include paper.html id="rumelhart-1986" %}

## Limits

- Needs every operation to have a slope. Sampling a token or calling a tool does not, which is why reinforcement learning uses other estimators.
- Stores every intermediate value until the backward pass: memory grows with depth and sequence length.
- Long chains of multiplications shrink or blow up gradients ([Recurrent Networks](/ai/neural-networks/recurrent-networks/)).
- Nothing like it has been found in the brain; it is engineering, not neuroscience.

## Check yourself

<details class="check">
<summary>In <code>L = (a × b + c)²</code> with <code>a = 2, b = −3, c = 10</code>, why is <code>dL/da</code> negative?</summary>
<p>Raising <code>a</code> multiplies a negative <code>b</code>, so the product falls. The sum falls with it, from 4 towards 0, and so does its square. The numbers: local slope −3, times the 8 arriving from downstream, is −24.</p>
</details>

<details class="check">
<summary>With the same numbers, what is <code>dL/dc</code> if <code>c</code> is changed to 6?</summary>
<p>Then <code>s = −6 + 6 = 0</code>, and the slope of the square is <code>2s = 0</code>. Everything upstream gets zero. At the bottom of the bowl, no nudge changes the loss to first order.</p>
</details>

<details class="check">
<summary>A weight's value feeds three different neurons. How is its gradient computed?</summary>
<p>Each of the three sends back a slope, and the weight's gradient is their sum: its effect on the loss is the total over every route.</p>
</details>

<details class="check">
<summary>Why does the backward pass cost about as much as the forward pass?</summary>
<p>It visits each operation once, does a constant amount of arithmetic there, and reuses the slopes already computed downstream.</p>
</details>

<details class="check">
<summary>Why must gradients be reset to zero before each backward pass?</summary>
<p>Because slopes are <em>added</em> into each value, to handle values used more than once. Without a reset, the slopes from the previous step would still be there and each step would use a running total.</p>
</details>

<details class="check">
<summary>Why does training a network need the forward pass's intermediate values kept in memory?</summary>
<p>The local slopes depend on them: a multiply needs its inputs' values, a square needs its input. So memory use grows with the size of the computation.</p>
</details>
