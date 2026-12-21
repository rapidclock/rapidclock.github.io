# Build it by hand: N1. From perceptron to network

Program: `code/n1_perceptron_mlp.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A single artificial neuron that learns AND and OR from its mistakes, fails on XOR, and a two-layer network, wired by hand, that solves it.

**Before you start.** L3. [NumPy for this track](m0-numpy.md), builds 3 and 6.

## Build 1: A neuron that fires or does not

The 1958 **perceptron** is a weighted sum followed by a hard yes/no.

```python
INPUTS = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])

def step(z: np.ndarray) -> np.ndarray:
    return (z > 0).astype(int)                    # fire or don't
```

`INPUTS` lists the four combinations of two on/off inputs. `step` outputs 1 where the sum is positive and 0 elsewhere. The function applied after the weighted sum is called the **activation function**.

## Build 2: Learn from mistakes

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

## Build 3: Three problems

```python
for name, targets in (("AND", [0, 0, 0, 1]), ("OR", [0, 1, 1, 1]), ("XOR", [0, 1, 1, 0])):
    w, b, wrong = train_perceptron(np.array(targets))
    print(f"{name:3s} w={w} b={b:+.0f} mistakes={wrong}")
```

AND and OR are learned with zero mistakes. XOR ("one or the other, not both") never is, however long you train.

## Build 4: Why XOR fails, and the fix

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

## Check it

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

## Take it further

- Print the weights after every update while learning AND and draw the line they describe. Watch it swing into place.
- Find hand-chosen hidden weights for a different decomposition of XOR (for example NAND and OR).
- Replace `step` with the sigmoid from L3 in both layers. The network still works with suitable weights, and now every part of it has a slope, which is what backpropagation needs.
