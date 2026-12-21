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
