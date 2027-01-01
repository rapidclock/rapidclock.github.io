---
title: "Build an Autograd Engine"
description: "You have written every backward pass by hand, always by the same recipe. Now make the program follow the recipe itself: first as a list of backward lines, then as numbers that remember how they were made."
level: Intermediate
time: 22 min
prereqs:
  - /ai/neural-networks/backpropagation/
next:
  - /ai/neural-networks/backpropagation-workshop/
  - /ai/neural-networks/training-in-practice/
  - /ai/transformers/build-a-gpt/
---

## The problem

You can write a backward pass for any calculation. You also know what it feels like by now: every forward line gets its mirror image, in reverse order, with no thinking left in it.

A transformer has dozens of forward lines. Change one of them and you have to change the backward pass too, in the right place, or the network quietly trains worse. And you change the forward pass every time you have an idea.

Work with a fixed recipe is work for a program. What would it take for the computer to write the backward lines itself, while the forward lines run?

The answer is about 60 lines long. `loss.backward()` in PyTorch does the same thing, and after this page it will hold no secrets for you.

## Building the idea

The example is as small as possible. `a`, `b` and `c` are the dials and `L` is the loss:

```text
L = (a × b + c)²        with a = 2, b = −3, c = 10
```

### Step 1: Write it one operation per line

Follow the mirror method from [How One Neuron Learns](/ai/neural-networks/how-a-neuron-learns/). Forward from top to bottom, backward from bottom to top:

| Forward | Value | Backward | Blame |
| --- | --- | --- | --- |
| `p = a * b` | −6 | `d_a = d_p * b`, `d_b = d_p * a` | −24 and 16 |
| `s = p + c` | 4 | `d_p = d_s`, `d_c = d_s` | 8 and 8 |
| `L = s * s` | 16 | `d_s = d_L * 2 * s` | 8 |
| | | `d_L = 1` | 1 |

The bottom line is new. If you ask how much `L` moves when `L` moves, the answer is 1. Start with that and the last operation needs no special treatment.

### Step 2: Notice that only the kind of operation matters

The backward line for `p = a * b` says: each input gets the blame of the result times *the other input*. That holds for every multiplication in the world. The line for `s = p + c` says: each input gets the blame of the result as it is. That holds for every addition.

So there is no need to write backward lines for a *network*. Write them once for multiply, once for add, once for each bend. Any calculation built from those can then be reversed.

### Step 3: Write the backward lines down while you go forward

When the program computes `p = a * b`, it knows everything about that line: the operation, the inputs, the result. That is the best moment to write its backward line on a list, *without running it yet*:

```text
going forward            the list
p = a * b                1. pass p's blame to a and b
s = p + c                2. pass s's blame to p and c
L = s * s                3. pass L's blame to s and s
```

After the forward pass, set L's blame to 1 and run the list **from the last entry to the first**. Every line then finds the blame of its result ready and waiting, because everything that used the result came later in the list and has already run.

This list is called a **tape**. That is a complete autograd engine.

### Step 4: Always add, never overwrite

`L = s * s` uses `s` twice. Its backward line sends blame to `s` two times, 4 and 4. If the second overwrote the first, `s` would get 4 in place of 8.

You know this rule. *Multiply along a route, add over the routes.* In code the difference is one character: `+=` and never `=`. It has a price: the blame has to be set back to 0 before the next backward pass, or the old one is still in there.

### Step 5: Hide it inside the numbers

The tape works, but `mul(add(mul(a, b), c), ...)` is unpleasant to read. In Python an object can decide for itself what `*` and `+` mean. So we make a class for numbers that remember how they were made. Each keeps

- its value and its blame,
- its **parents**, the numbers it was computed from,
- its own backward line.

Now `s = a * b + c` and `L = s * s` are ordinary Python, and while they run, the numbers link themselves into a network of operations. That is a **computation graph**:

```text
a ─┐
   × ─ p ─┐
b ─┘      + ─ s ─ square ─ L
      c ──┘
```

### Step 6: Find the order again

There is no tape any more, so in what order should the backward lines run? A number may pass its blame on only when it has received *all* of it, from everyone who used it.

Start at L and list every number *after* its parents. This is called a **topological order**, and getting dressed is an example: socks before shoes. Go through this list backwards and nobody passes on blame too early.

### Step 7: Train without writing a backward pass

A network is a long calculation made of multiplications, additions and bends. Write its forward pass with these numbers, call `backward()` on the loss, and every weight knows its blame. Change the network and there is nothing else to change.

The program checks this on the network from the last pages and gets the same nine numbers as your pencil. Then it learns XOR, for which we had to choose the hidden weights [by hand](/ai/neural-networks/perceptron-to-mlp/).

## What people get wrong

- **"Autograd works out a formula for the derivative."** It never sees a formula. It passes numbers through the operations that really happened.
- **"It nudges very cleverly."** It doesn't nudge at all. It is exact, and it does what you did with the pencil.
- **"The graph is the network."** It is a record of *one* forward pass. The next pass makes a new one. That is why your forward code may contain `if` and loops.
- **"Autograd means I don't need to understand backpropagation."** It won't tell you that the blame is 0 because your neurons are off, that you forgot to clear it, or that memory is full of saved values. You will need to know where to look.
- **"`backward()` changes the weights."** It fills in `grad`. The step is a separate line, and you write it.

## Try it yourself

{% include viz.html type="backprop-graph" %}

Each circle is one operation and each box an input. The forward pass fills in the values from left to right. Then the blame, called gradient here as in most libraries, comes back from right to left. Between two circles, the edge shows its value above and its gradient below. An edge that leaves a box shows only the gradient, because the value stands in the box.

1. Before each backward step, predict the gradient that will appear, then step and check.
2. In "A small expression", set `b` to 0 and run again. Why does `a` get a gradient of exactly 0?
3. In "A value used three times", see how the contributions add up. Check the final gradient of `a` against the formula `2a + 1`.

## Build it by hand

**What you will have at the end.** A tape in 30 lines, a `Value` class in 60, and a network that learns XOR without a single hand-written backward pass.

**Before you start.** You should have written at least one backward pass yourself ([Backpropagation](/ai/neural-networks/backpropagation/)). In Python you need one thing that may be new: a function defined inside another function remembers the variables around it, even after the outer one has finished. This is called a closure.

### Build 1: A number with a blame, and an empty tape

The bend and the random starting weights need two modules. These lines go to the top of the file:

```python
import math
import random
```

```python
class Num:
    """A number and its blame."""

    def __init__(self, data: float) -> None:
        self.data = data
        self.grad = 0.0

tape = []                                         # backward lines, in the order they were written
```

### Build 2: Operations that write their own backward line

Look at the first line in `mul`, and at the two lines inside `backward_line`. They are the first row of the table in Step 1.

```python
def mul(a: Num, b: Num) -> Num:
    out = Num(a.data * b.data)                    # the forward line

    def backward_line() -> None:                  # its two backward lines, for later
        a.grad += out.grad * b.data
        b.grad += out.grad * a.data
    tape.append(backward_line)
    return out

def add(a: Num, b: Num) -> Num:
    out = Num(a.data + b.data)

    def backward_line() -> None:
        a.grad += out.grad
        b.grad += out.grad
    tape.append(backward_line)
    return out
```

`backward_line` is *defined* here and not called. It goes on the tape and keeps hold of `a`, `b` and `out` until it is needed.

### Build 3: Run the tape backwards

```python
# 1. The tape: L = (a * b + c) ** 2, with the square written as s * s.
a, b, c = Num(2.0), Num(-3.0), Num(10.0)
p = mul(a, b)
s = add(p, c)
L = mul(s, s)
L.grad = 1.0
for line in reversed(tape):
    line()
print(f"tape:  L={L.data} dL/da={a.grad} dL/db={b.grad} dL/dc={c.grad}")
```

−24, 16 and 8, as in the table. Take a moment here. You have a working autograd engine, and the only new idea in it was to write the lines down for later.

### Build 4: A number that remembers where it came from

Now the version with ordinary arithmetic. In place of one shared tape, every number carries its own backward line:

```python
class Value:
    """A number that records its inputs, so the chain rule can run backwards."""

    def __init__(self, data: float, parents: tuple["Value", ...] = ()) -> None:
        self.data = data
        self.grad = 0.0                           # d(final output) / d(this value)
        self._parents = parents
        self._backward = lambda: None             # pushes this node's grad to its parents
```

`_parents` are the numbers it was computed from. `_backward` does nothing until an operation puts something there.

### Build 5: Teach it + and ×

**Write it yourself first.** `__mul__` is your `mul` with three changes: `self` in place of `a`, `other` in place of `b`, and the backward line goes to `out._backward` in place of the tape. The result must also be told who its parents are.

<details class="check" markdown="1">
<summary>Add and multiply</summary>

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

The first line of each lets you write `value + 2` as well as `value + value`.

</details>

### Build 6: A bend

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

`tanh` squashes any number into −1 to 1, and its slope is `1 − tanh²`. The last two lines make `2 + value` and `2 * value` work.

### Build 7: Find the order and go back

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

`visit` goes to a number's parents before it adds the number itself. That one habit produces the topological order.

```python
# 2. The same with Values. Ordinary arithmetic builds the graph.
a, b, c = Value(2.0), Value(-3.0), Value(10.0)
s = a * b + c
L = s * s
L.backward()
print(f"graph: L={L.data} dL/da={a.grad} dL/db={b.grad} dL/dc={c.grad}")
```

### Build 8: Your pencil against the engine

```python
# 3. The network of the last three pages, one example, no backward pass written.
relu = lambda v: v * (1.0 if v.data > 0 else 0.0)
W = [[Value(0.5), Value(-0.5)], [Value(0.5), Value(1.0)]]
B = [Value(-0.5), Value(-1.0)]
V, C = [Value(1.0), Value(-2.0)], Value(1.0)
h = [relu(W[0][j] * 1.0 + W[1][j] * 2.0 + B[j]) for j in range(2)]
y = V[0] * h[0] + V[1] * h[1] + C
(y * y).backward()                            # the truth is 0, so the loss is y squared
print("hidden:", [[w.grad for w in row] for row in W], [v.grad for v in B])
print("output:", [v.grad for v in V], C.grad)
```

The network of the last three pages, forward only. ReLU is written here as "times 1 if it is on, times 0 if it is off". The program prints the nine slopes that you worked out by hand.

### Build 9: Train a network

```python
# 4. The engine trains a 2-4-1 network on XOR.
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

Two inputs, four hidden neurons, one output. All 17 weights and biases are `Value`s. The targets are −1 and +1, because tanh gives numbers in that range.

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

Four steps, the same as ever: forward, clear the old blame, backward, step.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
tape:  L=16.0 dL/da=-24.0 dL/db=16.0 dL/dc=8.0
graph: L=16.0 dL/da=-24.0 dL/db=16.0 dL/dc=8.0
hidden: [[2.0, -4.0], [4.0, -8.0]] [2.0, -4.0]
output: [2.0, 1.0] 2.0
epoch   1 loss=4.3716
epoch 100 loss=0.0555
epoch 500 loss=0.0058
predictions: [-0.96, 0.97, 0.96, -0.96]
```

**Break it on purpose.** In `__mul__`, change `self.grad += other.data * out.grad` to `self.grad += self.data * out.grad`. These lines change:

```text
graph: L=16.0 dL/da=16.0 dL/db=16.0 dL/dc=8.0
hidden: [[1.0, 1.0], [1.0, -2.0]] [2.0, -2.0]
output: [2.0, -4.0] 2.0
epoch 100 loss=3.7062
epoch 500 loss=3.6914
predictions: [-0.17, 0.22, -0.13, 0.06]
```

A factor is blamed with its own value and not with its partner's. The network learns nothing, and you could search for the reason for days. The small example with a known answer shows it at once.

One honest remark: not every start works. Of the seeds 0 to 9, nine learn XOR. With `random.seed(4)` the same code gets stuck at a loss of 4.0 with one corner wrong. [Training in Practice](/ai/neural-networks/training-in-practice/) begins there.

### Take it further

- **Write the tape version from an empty file.** It is short enough to know by heart, and it contains the whole idea.
- Add subtraction, division, `relu` and `exp` to `Value`, each with its backward line. Check them with a nudge, and check `2 - v` and `2 / v` as well. (For plus and times the order does not matter. For minus and divide it does, so `__rsub__ = __sub__` would work out `v - 2`.)
- Delete the lines that clear the gradients. With seed 1 training still works. Each step now uses the sum of all slopes so far. That is the momentum of [Gradient Descent](/ai/math/gradient-descent/) with 1.0 in place of 0.9, a ball without friction. Then try the seeds 2, 5 and 7. (With clearing all three learn XOR. Without it they end at losses of 2.2, 4.0 and 8.0.)
- Let a `Value` hold a NumPy array in place of a number. Which operations need move 2 and move 3? (Only `@`. But look at `+` too: a bias that was added to every example must get the sum of their blames, or `grad` ends up with the wrong shape.) [Build a GPT from Scratch](/ai/transformers/build-a-gpt/) does this and trains a transformer with it.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
for each kind of operation, once:
    forward:  compute the result
              remember its inputs
              remember how to pass its blame to them (always adding)

backward(loss):
    list every number after the numbers it was made from
    loss.blame = 1
    go through the list from the end:
        let the number pass its blame to its inputs

train:
    repeat: forward; set all blames to 0; backward(loss); step
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Autograd: first a list of backward lines, then numbers that remember how they were made."""
import math
import random

class Num:
    """A number and its blame."""

    def __init__(self, data: float) -> None:
        self.data = data
        self.grad = 0.0

tape = []                                         # backward lines, in the order they were written

def mul(a: Num, b: Num) -> Num:
    out = Num(a.data * b.data)                    # the forward line

    def backward_line() -> None:                  # its two backward lines, for later
        a.grad += out.grad * b.data
        b.grad += out.grad * a.data
    tape.append(backward_line)
    return out

def add(a: Num, b: Num) -> Num:
    out = Num(a.data + b.data)

    def backward_line() -> None:
        a.grad += out.grad
        b.grad += out.grad
    tape.append(backward_line)
    return out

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
    # 1. The tape: L = (a * b + c) ** 2, with the square written as s * s.
    a, b, c = Num(2.0), Num(-3.0), Num(10.0)
    p = mul(a, b)
    s = add(p, c)
    L = mul(s, s)
    L.grad = 1.0
    for line in reversed(tape):
        line()
    print(f"tape:  L={L.data} dL/da={a.grad} dL/db={b.grad} dL/dc={c.grad}")
    # 2. The same with Values. Ordinary arithmetic builds the graph.
    a, b, c = Value(2.0), Value(-3.0), Value(10.0)
    s = a * b + c
    L = s * s
    L.backward()
    print(f"graph: L={L.data} dL/da={a.grad} dL/db={b.grad} dL/dc={c.grad}")
    # 3. The network of the last three pages, one example, no backward pass written.
    relu = lambda v: v * (1.0 if v.data > 0 else 0.0)
    W = [[Value(0.5), Value(-0.5)], [Value(0.5), Value(1.0)]]
    B = [Value(-0.5), Value(-1.0)]
    V, C = [Value(1.0), Value(-2.0)], Value(1.0)
    h = [relu(W[0][j] * 1.0 + W[1][j] * 2.0 + B[j]) for j in range(2)]
    y = V[0] * h[0] + V[1] * h[1] + C
    (y * y).backward()                            # the truth is 0, so the loss is y squared
    print("hidden:", [[w.grad for w in row] for row in W], [v.grad for v in B])
    print("output:", [v.grad for v in V], C.grad)
    # 4. The engine trains a 2-4-1 network on XOR.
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

## Where it shows up

- **PyTorch** records this graph while your forward code runs. Every tensor that was computed from the weights has a `grad_fn`, which is its `_backward`. TensorFlow calls its version `GradientTape`, after Step 3 ([PyTorch](/ai/images/pytorch/)).
- **JAX** turns a Python function into another function that computes its gradient, using the same per-operation rules.
- **[Build a GPT from Scratch](/ai/transformers/build-a-gpt/)** uses this class with arrays inside.

## Limits

- **It is slow.** One Python object per number is fine for learning. Real engines have one object per *array*.
- **It remembers everything** until the backward pass is over. Memory grows with the length of the calculation.
- **Every operation needs a slope.** You can't pass blame through "pick one at random".
- `visit` calls itself, and Python stops at a depth of about 1,000. A long chain of additions reaches that quickly. Real engines use a loop there.

## Check yourself

<details class="check">
<summary>In <code>L = (a × b + c)²</code> with a = 2, b = −3, c = 10, why is the gradient of <code>a</code> negative?</summary>
<p>Raising <code>a</code> multiplies a negative <code>b</code>, so the product falls. The sum falls with it, from 4 towards 0, and so does its square. The numbers: −3 times the 8 that arrives is −24.</p>
</details>

<details class="check">
<summary>What is the gradient of <code>c</code> if <code>c</code> is changed to 6?</summary>
<p>Then s = −6 + 6 = 0, and the slope of the square is 2s = 0. Everything before it gets 0. At the bottom of the bowl a small nudge changes nothing.</p>
</details>

<details class="check">
<summary>Why is the backward line stored during the forward pass and not run right away?</summary>
<p>Because it needs the blame of its result, which depends on everything that happens to the result later. That isn't known until the forward pass has reached the loss.</p>
</details>

<details class="check">
<summary>Someone writes <code>=</code> in place of <code>+=</code> in every backward line of <code>Value</code>. Which calculations still come out right, and which don't?</summary>
<p>Those in which every value is used once are right. As soon as a value is used twice, only one of its routes counts. In a network each weight is used for every example, and each hidden neuron by every neuron of the next layer, so nearly everything is wrong.</p>
</details>

<details class="check">
<summary>The tape needed no search for an order, and the graph does. Why?</summary>
<p>The tape is in the order in which things were computed, and nothing can be computed before its inputs. The graph only knows who is whose parent, so the order has to be worked out.</p>
</details>
