# Build it by hand: N2. Backpropagation

Program: `code/n2_backprop.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A sixty-line engine that computes the gradient of any expression built from add, multiply and tanh, and a neural network that learns XOR with it.

**Before you start.** M2 (the chain rule) and M5.

## Build 1: A number that remembers where it came from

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

## Build 2: Teach each operation its own derivative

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

## Build 3: Run the chain rule backwards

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

## Build 4: Check it by hand

```python
# 1. One tiny expression, checked by hand: L = (a * b + c) ** 2 written as u * u.
a, b, c = Value(2.0), Value(-3.0), Value(10.0)
u = a * b + c
loss = u * u
loss.backward()
print(f"L={loss.data} dL/da={a.grad} dL/db={b.grad} dL/dc={c.grad}")   # 16, -24, 16, 8
```

With `a=2, b=-3, c=10`: `u = 4`, `L = 16`. By the chain rule, `dL/du = 2u = 8`; then `dL/dc = 8`, `dL/da = 8 * b = -24`, `dL/db = 8 * a = 16`.

## Build 5: Build a network out of Values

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

## Build 6: Train it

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

## Check it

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

## Take it further

- Add subtraction, division and a ReLU (`max(0, x)`) to `Value`, each with its backward rule.
- Check `backward()` against the `slope` function from M2 on an expression of your own.
- Delete the line that clears the gradients before each backward pass. On this tiny problem training still works, because the accumulated gradient behaves like a step size that keeps growing. Work out why, and why every framework still makes you clear them.
- Change the seed. Some starts get stuck at a high loss: the network found a poor arrangement and the gradient there is nearly flat. N3 deals with that.
- Rewrite the engine so that a `Value` holds a NumPy array instead of one number. That is the step from this page to the `Tensor` class in the tiny GPT (T6).
