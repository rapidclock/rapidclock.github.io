---
title: "Backpropagation Workshop"
description: "Practice until it is yours: endless hand drills that tell you what went wrong, code with holes to fill, seven broken backward passes to diagnose, and a test for the one you write from a blank page."
level: Intermediate
time: 90 min
kind: list
prereqs:
  - /ai/neural-networks/backpropagation/
  - /ai/neural-networks/backpropagation-in-numpy/
next:
  - /ai/neural-networks/training-in-practice/
  - /ai/neural-networks/convolutional-networks/
---

You understand backpropagation when you can do three things without help: work it out on paper, write it from an empty file, and find the mistake when it is wrong. Reading gives you none of them. This page is for practice, and it isn't meant to be done in one go. Take one station a day.

The whole method fits on a card. Copy it out by hand before you start:

```text
1. Through the bend.    blame on the sum   = blame on the output × slope of the bend
2. Blame the weights.   blame on a weight  = what it carried × blame where it led
3. Hand it back.        blame on an input  = weight × blame where it led, added over all routes
```

## Station 1: By hand, until it is boring

A new network with small whole numbers each time. Work out each value on paper and type it in. If you make one of the usual mistakes, the reply will name it.

{% include viz.html type="backprop-drill" %}

- **Goal:** three networks in a row with no mistakes, then two with a silent neuron.
- Can't get started? Choose "Forward and backward" and do the easy half first.
- When it gets dull, you are finished here. That is the point.

## Station 2: Six problems on paper

These have different shapes, so the card has to be *used* and not just followed. The bend is ReLU unless something else is mentioned, and the loss is the square of the difference.

**1.** One neuron: x = 2, w = −1, b = 5, truth 1. Find the blame on h, z, w and b.

<details class="check">
<summary>Solution</summary>
<p>z = 3, h = 3, loss 4. Blame on h: 2 × (3 − 1) = 4. The neuron is on, so z also gets 4. w gets 2 × 4 = 8, b gets 4.</p>
</details>

**2.** Two neurons in a row. The first has w = 1.5 and b = −2 and reads x = 2. The second has weight 3, bias −1 and no bend. The truth is 4.

<details class="check">
<summary>Solution</summary>
<p>Forward: z = 1, h = 1, y = 3 − 1 = 2, loss 4. Backward: y gets 2 × (2 − 4) = −4. The second weight gets h × −4 = −4, and its bias −4. h gets 3 × −4 = −12, and so does z. Then w gets 2 × −12 = −24 and b gets −12.</p>
</details>

**3.** The network from [Backpropagation](/ai/neural-networks/backpropagation/), on the evening with rain 2, head start 0 and truth 2. All nine slopes.

<details class="check">
<summary>Solution</summary>
<p>h1 = 0.5, h2 = 0 (its sum is −2), y = 1.5. Blame on y: −1. Output layer: −0.5, 0, and −1 for the bias. Handed back: h1 gets −1, h2 gets 2. h1 was on: its weights get 2 × −1 = −2 and 0 × −1 = 0, its bias −1. h2 was off, so all three of its slopes are 0, although blame did reach its output.</p>
</details>

**4.** A shortcut. h = w × x, and then y = h + x. So x is used twice. x = 1, w = 2, truth 1. Find the blame on w and on x.

<details class="check">
<summary>Solution</summary>
<p>h = 2, y = 3, blame on y = 4. An addition passes blame on as it is, so h gets 4, and x gets 4 along the shortcut. w gets x × 4 = 4. Through h, x gets another w × 4 = 8. In total x gets 12. This shortcut is the residual connection that makes very deep networks trainable: whatever happens in w, the 4 comes through.</p>
</details>

**5.** The same weight, used twice. h1 = w × 1, then h2 = w × h1, no bends. w = 2, truth 3. Find the blame on w.

<details class="check">
<summary>Solution</summary>
<p>h1 = 2, h2 = 4, blame on h2 = 2. In the second step w carried h1 = 2, which gives 2 × 2 = 4. h1 gets w × 2 = 4. In the first step w carried 1, which gives 1 × 4 = 4. Together 8. You have just done backpropagation through time. A <a href="/ai/neural-networks/recurrent-networks/">recurrent network</a> does this with a matrix and hundreds of steps.</p>
</details>

**6.** Ten sigmoid neurons in a row, all with weight 1. A sigmoid's slope is 0.25 at the most. How much of the blame at the end can reach the start, at best? What if every weight were 4?

<details class="check">
<summary>Solution</summary>
<p>At best 0.25¹⁰, about one millionth. With weights of 4 each link would give 4 × 0.25 = 1, and at best everything would arrive, but only if every neuron stayed exactly where its slope is largest. The balance is fragile, and that is why starting weights are chosen with care.</p>
</details>

## Station 3: Fill the holes

Cover the answers. Each hole is one expression. Say *which move it is* before you write it.

**A. One neuron with a tanh bend.** Its slope is `1 - h * h`.

```python
z = w * x + b
h = math.tanh(z)
loss = (h - t) ** 2

d_h = ____
d_z = ____
d_w = ____
d_b = ____
```

<details class="check" markdown="1">
<summary>Answers</summary>

```python
d_h = 2 * (h - t)             # slope of the loss
d_z = d_h * (1 - h * h)       # move 1
d_w = d_z * x                 # move 2
d_b = d_z                     # move 2, and the bias carried a 1
```

</details>

**B. A hidden layer, with arrays.** X is (n, 4), and there are 6 hidden neurons and 3 outputs.

```python
Z1 = X @ W1 + b1
H = np.maximum(0, Z1)
Y = H @ W2 + b2

d_Y = 2 * (Y - T) / n
d_W2 = ____                   # shape (6, 3)
d_b2 = ____                   # shape (3,)
d_H = ____                    # shape (n, 6)
d_Z1 = ____                   # shape (n, 6)
d_W1 = ____                   # shape (4, 6)
d_b1 = ____                   # shape (6,)
```

<details class="check" markdown="1">
<summary>Answers</summary>

```python
d_W2 = H.T @ d_Y              # move 2
d_b2 = d_Y.sum(axis=0)
d_H = d_Y @ W2.T              # move 3
d_Z1 = d_H * (Z1 > 0)         # move 1
d_W1 = X.T @ d_Z1             # move 2
d_b1 = d_Z1.sum(axis=0)
```

</details>

**C. Any number of layers.** `acts[k]` is what goes into layer k, and `sums[k]` is what comes out before the bend.

```python
blame = d_Y
for k in reversed(range(len(W))):
    d_W[k] = ____
    d_b[k] = ____
    blame = ____              # on what went into layer k
    if k > 0:
        blame = ____          # through the bend of the layer below
```

<details class="check" markdown="1">
<summary>Answers</summary>

```python
    d_W[k] = acts[k].T @ blame
    d_b[k] = blame.sum(axis=0)
    blame = blame @ W[k].T
    if k > 0:
        blame = blame * (sums[k - 1] > 0)
```

The order of the moves is 2, 3, 1 here and not 1, 2, 3, because the loop begins after the last bend. It is the same circle, entered at another point.

</details>

## Station 4: Operations you haven't seen

New layers appear every year. They are built from operations like these, and each has a backward line that you can find yourself. Cover the right-hand column. For each row ask: *if I nudge one input entry, which output entries move, and by how much?* Write `d` for the blame on the output.

| Forward | Backward | In words |
| --- | --- | --- |
| `a + b` | `d_a = d`, `d_b = d` | passes it on |
| `a - b` | `d_a = d`, `d_b = -d` | flips the sign for b |
| `a * b` | `d_a = d * b`, `d_b = d * a` | swaps the partners |
| `a / b` | `d_a = d / b`, `d_b = -d * a / b**2` | |
| `x ** 2` | `d * 2 * x` | |
| `np.exp(x)` | `d * np.exp(x)` | times its own output |
| `np.log(x)` | `d / x` | |
| `np.maximum(a, b)` | `d_a = d * (a > b)`, `d_b = d * (b >= a)` | only the winner is blamed |
| `x.sum(axis=0)` | copy `d` into every row | everyone took part equally |
| `x.max(axis=1)` | `d` at the largest entry, 0 elsewhere | only the winner is blamed |
| `X + v`, one row `v` for all | `d_X = d`, `d_v = d.sum(axis=0)` | used many times, so add |
| `X @ W` | `d_X = d @ W.T`, `d_W = X.T @ d` | moves 3 and 2 |
| `x.T` | `d.T` | turn it back |
| `np.hstack([a, b])` | cut `d` at the same place | |
| `x + f(x)` | `d` + the blame that comes back through f | the shortcut |

Two patterns explain most of the table. **What was copied forward is added backward, and what was added forward is copied backward.** And what was selected forward gets all the blame, and the rest gets none.

<details class="check" markdown="1">
<summary>The program that checks every row with a nudge</summary>

```python
"""Every backward line in the table, checked by nudging."""
import numpy as np

# name, inputs, forward line, backward lines (given the inputs and d_out)
rng = np.random.default_rng(0)
A, B, V = rng.normal(size=(3, 4)), rng.normal(size=(3, 4)) + 3, rng.normal(size=4)
M, X = rng.normal(size=(4, 2)), rng.normal(size=(3, 4))
RULES = {
    "a + b": ([A, B], lambda a, b: a + b, lambda a, b, d: (d, d)),
    "a - b": ([A, B], lambda a, b: a - b, lambda a, b, d: (d, -d)),
    "a * b": ([A, B], lambda a, b: a * b, lambda a, b, d: (d * b, d * a)),
    "a / b": ([A, B], lambda a, b: a / b, lambda a, b, d: (d / b, -d * a / b ** 2)),
    "x ** 2": ([A], lambda x: x ** 2, lambda x, d: (d * 2 * x,)),
    "exp(x)": ([A], np.exp, lambda x, d: (d * np.exp(x),)),
    "log(x)": ([B], np.log, lambda x, d: (d / x,)),
    "maximum(a, b)": ([A, B - 3], np.maximum, lambda a, b, d: (d * (a > b), d * (b >= a))),
    "x.sum(axis=0)": ([A], lambda x: x.sum(axis=0), lambda x, d: (np.broadcast_to(d, x.shape),)),
    "x.max(axis=1)": ([A], lambda x: x.max(axis=1), lambda x, d: (d[:, None] * (x == x.max(axis=1, keepdims=True)),)),
    "X + v": ([X, V], lambda x, v: x + v, lambda x, v, d: (d, d.sum(axis=0))),
    "X @ W": ([X, M], lambda x, w: x @ w, lambda x, w, d: (d @ w.T, x.T @ d)),
    "x.T": ([A], lambda x: x.T, lambda x, d: (d.T,)),
    "hstack([a, b])": ([A, B], lambda a, b: np.hstack([a, b]), lambda a, b, d: (d[:, :4], d[:, 4:])),
    "x + f(x), f = x ** 2": ([A], lambda x: x + x ** 2, lambda x, d: (d + d * 2 * x,)),
}

def check(inputs: list[np.ndarray], forward, backward, h: float = 1e-6) -> float:
    """Make a loss by weighting the output at random, so that d_out is known."""
    inputs = [x.copy() for x in inputs]
    d_out = np.random.default_rng(1).normal(size=forward(*inputs).shape)
    worst = 0.0
    for x, claimed in zip(inputs, backward(*inputs, d_out)):
        assert np.shape(claimed) == x.shape, "a gradient has the shape of the thing itself"
        for i in np.ndindex(x.shape):
            keep = x[i]
            x[i] = keep + h
            up = (forward(*inputs) * d_out).sum()
            x[i] = keep - h
            down = (forward(*inputs) * d_out).sum()
            x[i] = keep
            worst = max(worst, abs((up - down) / (2 * h) - claimed[i]))
    return worst

def main() -> None:
    for name, (inputs, forward, backward) in RULES.items():
        print(f"{name:22} {'correct' if check(inputs, forward, backward) < 1e-6 else 'WRONG'}")

if __name__ == "__main__":
    main()
```

It prints `correct` for all fifteen rows. Add an operation of your own to `RULES` and see if you got it right.

</details>

## Station 5: The clinic

Here are eight versions of the same backward pass, for a network with one hidden layer and a tanh bend. One is healthy. The others have one mistake each.

The first four columns show the nudge test: the largest relative difference in each group of weights. A healthy value is tiny. (Its digits are rounding noise and may differ on your machine.) The last two are the loss before training and after 2,000 steps.

```text
          gap in W1      b1      W2      b2 | loss: start    end
healthy   4.1e-11 2.4e-11 2.2e-11 6.8e-12 |        0.916   0.0017
patient A 2.0e+00 2.0e+00 2.0e+00 2.0e+00 |        0.916      nan
patient B 4.1e-11 2.4e-11 2.2e-11 1.0e+00 |        0.916   0.0012
patient C 2.0e-02 2.4e-02 2.2e-11 6.8e-12 |        0.916   0.0017
patient D 3.4e-01 3.1e-01 2.2e-11 6.8e-12 |        0.916   0.3438
patient E 3.7e+00 3.5e+00 2.2e-11 6.8e-12 |        0.916      nan
patient F 1.5e+01 1.5e+01 1.5e+01 1.5e+01 |        0.916      nan
patient G 4.1e-11 2.4e-11 2.2e-11 6.8e-12 |        0.916   0.2214
```

Diagnose each patient *before* you open the answers. Ask where the trouble begins. An error shows up in the group where it was made and in everything the blame reaches after that.

Choose from: the bend was left out of the backward pass · the slope of the bend was calculated from `Z1` and not from `H` · the sign of the first blame is wrong · the gradients are never cleared between steps · a bias took the blame of one example only · `W2` was already updated when the blame was passed back through it · the average over the examples was forgotten.

<details class="check" markdown="1">
<summary>Diagnoses</summary>

- **A: the sign.** All four groups are off by a factor of 2 relative to their size, which is the distance from +1 to −1. The training climbs uphill and explodes.
- **B: the bias took the blame of one example.** Only `b2` is wrong. The rest of the backward pass doesn't depend on it.
- **C: `W2` was updated too early.** The output layer is exact, and the hidden layer is off by a few percent. The error is about as large as one update.
- **D: the bend was left out.** The output layer is right, and the trouble begins at the hidden layer. Training still works a little and gets stuck.
- **E: the slope was calculated from the wrong value.** The same pattern as D, only worse, since `1 - Z1**2` can be strongly negative. That turns the blame around and training explodes.
- **F: the average was forgotten.** All groups are wrong by the same factor, 16 − 1 = 15 in relative terms, and there are 16 examples. A factor that is the same everywhere always comes from the start of the backward pass, or its end.
- **G: the gradients are never cleared.** The nudge test passes, because the backward pass is right. The mistake is in the training loop.

Now look at B and C again. **They end with a loss as good as the healthy one.** If you only watch the loss you will never find them. They will cost you a little on every network you build.

</details>

<details class="check" markdown="1">
<summary>The program, with all seven mistakes in it</summary>

```python
"""Eight versions of one backward pass. One is right. What do the numbers say about the others?"""
import numpy as np

def forward(X, W1, b1, W2, b2):
    Z1 = X @ W1 + b1
    H = np.tanh(Z1)
    return Z1, H, H @ W2 + b2

def gradients(X, T, P, bug=""):
    W1, b1, W2, b2 = P
    Z1, H, Y = forward(X, *P)
    n = len(X)
    d_Y = 2 * (T - Y) / n if bug == "A" else 2 * (Y - T) / n
    d_W2 = H.T @ d_Y
    d_b2 = d_Y[0] if bug == "B" else d_Y.sum(axis=0)
    back = W2 - 0.05 * d_W2 if bug == "C" else W2      # C: W2 was updated too early
    d_H = d_Y @ back.T
    slope = {"D": 1.0, "E": 1 - Z1 ** 2}.get(bug, 1 - H ** 2)
    d_Z1 = d_H * slope
    d_W1 = X.T @ d_Z1
    d_b1 = d_Z1.sum(axis=0)
    if bug == "F":
        return [g * n for g in (d_W1, d_b1, d_W2, d_b2)]
    return [d_W1, d_b1, d_W2, d_b2]

def loss_of(X, T, P):
    return float(np.mean((forward(X, *P)[2] - T) ** 2))

def gap(X, T, P, k, claimed, h=1e-5):
    """Largest relative difference between a claimed gradient and a nudge."""
    A, worst = P[k], 0.0
    measured = np.zeros_like(A)
    for i in np.ndindex(A.shape):
        keep = A[i]
        A[i] = keep + h
        up = loss_of(X, T, P)
        A[i] = keep - h
        down = loss_of(X, T, P)
        A[i] = keep
        measured[i] = (up - down) / (2 * h)
    return np.abs(measured - claimed).max() / np.abs(measured).max()

def start():
    rng = np.random.default_rng(3)
    return [rng.normal(0, 0.7, (2, 8)), np.zeros(8), rng.normal(0, 0.35, (8, 1)), np.zeros(1)]

def main() -> None:
    np.seterr(all="ignore")
    X = np.array([[r, s] for r in range(4) for s in range(4)], float) - 1.5
    T = np.maximum(0, X[:, :1] - X[:, 1:])
    print("          gap in W1      b1      W2      b2 | loss: start    end")
    for bug in ("", "A", "B", "C", "D", "E", "F", "G"):
        P = start()
        gaps = [gap(X, T, P, k, g) for k, g in enumerate(gradients(X, T, P, bug))]
        first, total = loss_of(X, T, P), [np.zeros_like(A) for A in P]
        for _ in range(2000):
            grads = gradients(X, T, P, bug)
            total = [t + g for t, g in zip(total, grads)] if bug == "G" else grads   # G: never cleared
            for A, g in zip(P, total):
                A -= 0.05 * g
        cells = " ".join(f"{g:7.1e}" for g in gaps)
        print(f"{'patient ' + bug if bug else 'healthy':9} {cells} |      {first:7.3f} {loss_of(X, T, P):8.4f}")

if __name__ == "__main__":
    main()
```

</details>

The clinic gives you an order for your own work:

1. Run the nudge test on a tiny network with sizes that are all different, and with biases that are not 0. (An input of zeros and a bias of 0 put a ReLU exactly on its corner. There a nudge measures half a slope, and the test reports a mistake where there is none.)
2. Find the wrong group that is *closest to the loss*. The mistake is there, or in the step that brought the blame there.
3. If everything passes and the training is still poor, look at the loop: the sign of the step, clearing, the learning rate, the data.

## Station 6: The blank page

This is the exam. Write the backward pass of a network with one hidden layer (ReLU) and a softmax loss, in an empty file, with nothing open.

```python
def gradients(X, labels, W1, b1, W2, b2):
    ...
    return loss, d_W1, d_b1, d_W2, d_b2
```

`X` is (examples, inputs) and `labels` holds the number of the right class for each example. The loss is the average surprise at the right answers.

If you get stuck, do the following, in this order. Write the forward pass with one operation per line. Write a `d_` line under each. Check its shape. Open the solution only after that.

To test it, copy the program below and put your function where the marked part is. A solution stands there, so open the box only when your own version is written. It has to print `True` seven times.

<details class="check" markdown="1">
<summary>The test, with a solution in the marked part</summary>

```python
"""The blank page test: write gradients() yourself, then run this file."""
import numpy as np

# ---- your code starts here ----
def gradients(X, labels, W1, b1, W2, b2):
    # forward
    Z1 = X @ W1 + b1
    H = np.maximum(0, Z1)
    Z2 = H @ W2 + b2
    e = np.exp(Z2 - Z2.max(axis=1, keepdims=True))
    P = e / e.sum(axis=1, keepdims=True)
    rows = np.arange(len(labels))
    loss = -np.log(P[rows, labels]).mean()
    # backward
    d_Z2 = P.copy()
    d_Z2[rows, labels] -= 1
    d_Z2 /= len(labels)
    d_W2 = H.T @ d_Z2
    d_b2 = d_Z2.sum(axis=0)
    d_H = d_Z2 @ W2.T
    d_Z1 = d_H * (Z1 > 0)
    d_W1 = X.T @ d_Z1
    d_b1 = d_Z1.sum(axis=0)
    return loss, d_W1, d_b1, d_W2, d_b2
# ---- your code ends here ----

def main() -> None:
    rng = np.random.default_rng(0)
    X, labels = rng.normal(size=(6, 4)), rng.integers(0, 3, 6)
    P = [rng.normal(size=(4, 5)), rng.normal(size=5), rng.normal(size=(5, 3)), rng.normal(size=3)]

    first = gradients(X, labels, np.zeros((4, 5)), np.zeros(5), np.zeros((5, 3)), np.zeros(3))[0]
    print("1. loss of a blind guess is ln 3:", abs(first - np.log(3)) < 1e-9)
    grads = gradients(X, labels, *P)[1:]
    print("2. every gradient has the shape of its weights:", all(g.shape == A.shape for g, A in zip(grads, P)))
    for name, A, g in zip(("W1", "b1", "W2", "b2"), P, grads):
        worst = 0.0
        for i in np.ndindex(A.shape):
            keep = A[i]
            A[i] = keep + 1e-5
            up = gradients(X, labels, *P)[0]
            A[i] = keep - 1e-5
            down = gradients(X, labels, *P)[0]
            A[i] = keep
            worst = max(worst, abs((up - down) / 2e-5 - g[i]))
        print(f"3. {name} agrees with a nudge:", worst < 1e-7)
    for _ in range(2000):
        for A, g in zip(P, gradients(X, labels, *P)[1:]):
            A -= 0.2 * g
    print("4. it can learn six examples by heart:", gradients(X, labels, *P)[0] < 0.01)

if __name__ == "__main__":
    main()
```

```text
1. loss of a blind guess is ln 3: True
2. every gradient has the shape of its weights: True
3. W1 agrees with a nudge: True
3. b1 agrees with a nudge: True
3. W2 agrees with a nudge: True
3. b2 agrees with a nudge: True
4. it can learn six examples by heart: True
```

</details>

**Do it again tomorrow, and once more next week.** The first time you put it together from its parts. By the third time you simply know it.

## Station 7: Say it

Explain each of these aloud, in your own words, as you would to a colleague. Then compare.

<details class="check">
<summary>What does "blame" mean, exactly?</summary>
<p>How much the loss would change, for each unit that this number goes up, with everything else as it is tonight. Positive: raising it makes things worse.</p>
</details>

<details class="check">
<summary>How can a hidden neuron learn when nobody knows what it should have said?</summary>
<p>We never need to know that. It is enough to know in which direction its output should have moved, and that comes from the neurons that used it: their blame, times the weight in between, added up.</p>
</details>

<details class="check">
<summary>Why is a weight blamed for what it carried, and a neuron for the weight in front of it?</summary>
<p>Forward, the two are multiplied. If you nudge one factor, the product moves by the size of the other. So each is blamed with its partner.</p>
</details>

<details class="check">
<summary>Why do we go backwards?</summary>
<p>There is one loss and there are many weights. From the loss, everything on the way is shared: each number's blame is worked out once and used by everyone behind it. If you start from the weights, you repeat that work for each one.</p>
</details>

<details class="check">
<summary>Your loss falls nicely. Is your backward pass right?</summary>
<p>You can't tell. Patients B and C trained as well as the healthy one. Only a comparison with a nudge can tell you.</p>
</details>

## Are you ready to go on?

- I can find all nine slopes of a 2-2-1 network on paper, and say what each one means.
- I can write the backward line for an operation I have never seen.
- I can rebuild `X.T @ d_Z` and `d_Z @ W.T` from the shapes.
- I can write a hidden layer's backward pass in an empty file, and my nudge test passes.
- If someone shows me a table like the clinic's, I know where to look first.

If one of these is still shaky, go back to its station. If they are all solid, you have done what most people who use these networks never do. Next comes the craft of making them train well: [Training in Practice](/ai/neural-networks/training-in-practice/).
