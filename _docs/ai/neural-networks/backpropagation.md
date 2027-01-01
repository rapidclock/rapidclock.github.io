---
title: "Backpropagation"
description: "The hidden neurons are never told what they did wrong. Work out, with a pencil, how the blame reaches them, one connection at a time. Then write it as code: nine named lines first, and from those a network of any depth."
level: Intermediate
time: 30 min
prereqs:
  - /ai/neural-networks/how-a-neuron-learns/
  - /ai/neural-networks/forward-pass/
next:
  - /ai/neural-networks/backpropagation-in-numpy/
  - /ai/neural-networks/backpropagation-workshop/
  - /ai/neural-networks/training-in-practice/
papers:
  - rumelhart-1986
---

## The problem

You can train one neuron. You compare its answer with the truth and turn its dials against the blame.

Now put that neuron in the middle of a network. It put out 0.5. Was that good? Nobody knows. The data says how late the bus was. It says nothing about what hidden neuron 2 should have said, and there is no right answer to compare with. This problem held up the whole field for more than ten years.

There is an honest way around it. Nudge one weight, run the network again, and see how the loss moved. That gives you the slope for one weight, at the price of one run. A small modern network has a million weights, so *one* step of training costs a million runs. At a millisecond per run that is over a quarter of an hour per step, and training takes tens of thousands of steps.

We want the slope of every weight, in every layer, for about the price of *one* run. The method that does this is called backpropagation, and without it there would be no deep learning.

## Building the idea

We use the network from [A Whole Network, Forward](/ai/neural-networks/forward-pass/), on the evening with rain 1 and head start 2. The forward pass gave

```text
z1 = 1.0   h1 = 1.0
z2 = 0.5   h2 = 0.5        y = 1·h1 − 2·h2 + 1 = 1.0      truth 0, loss 1.0
```

Take a pencil. There are nine slopes to find, and each one takes a single multiplication.

### Step 1: The output neuron is easy

The output neuron can be compared with the truth, so it is the neuron from the last page. The blame on its answer is the slope of the square:

```text
blame on y = 2 × (1.0 − 0) = 2
```

Its weights follow the rule you know, *what the weight carried, times the blame where it led*:

```text
weight from h1:   1.0 × 2 = 2
weight from h2:   0.5 × 2 = 1
bias:                       2
```

Three of nine are done.

### Step 2: The hidden neurons get their blame from the output neuron

Here is the step that looked impossible. How much is `h1` to blame?

Ask the usual question: if h1 went up a little, how much would the loss move? h1 has exactly one way to affect the loss. It goes into `y`, multiplied by its weight, which is 1. And we know how much `y` moves the loss: 2 per unit. So

```text
blame on h1 =  1 × 2 =  2
blame on h2 = −2 × 2 = −4
```

That is all. **The blame goes back through the same weights that the signal came forward through.**

Read the signs. The prediction was too high. h1 pushes it up, so h1 should be lower. h2 has a *negative* weight and pushes the prediction down, so h2 should have been *higher*. And h2 has twice the influence, so it gets twice the blame.

It works like a team in which the boss was wrong. The boss passes the criticism on to each adviser in proportion to how much they listened to them. If the boss always does the opposite of what one adviser says, then that adviser should have spoken up more.

Now each hidden neuron has a number that says which way it should have gone. That number plays the part of the right answer nobody could give.

### Step 3: Through the bend

`h1` came from `z1` through ReLU. Both neurons were on, so the bend passed their sums through unchanged, with slope 1:

```text
blame on z1 =  2 × 1 =  2
blame on z2 = −4 × 1 = −4
```

If a neuron had been off, its slope would be 0, and its blame would end right here, because a small nudge to its sum changes nothing. That has a price. A neuron that stayed silent when it should have spoken gets no blame either, and learns nothing from this evening.

### Step 4: The hidden weights follow the rule you already have

From here on nothing is new. Each hidden neuron knows the blame on its sum. Each of its weights gets *what it carried times the blame where it led*:

| Weight | Carried | Blame where it led | Its blame |
| --- | --- | --- | --- |
| rain to h1 | 1 | 2 | **2** |
| head start to h1 | 2 | 2 | **4** |
| bias of h1 | | 2 | **2** |
| rain to h2 | 1 | −4 | **−4** |
| head start to h2 | 2 | −4 | **−8** |
| bias of h2 | | −4 | **−4** |

All nine are done. Backpropagation is no more than this.

### Step 5: Three moves, for any network

Go through what you did and you will find only three moves:

1. **Through the bend.** Blame on the sum = blame on the output × slope of the bend.
2. **Blame the weights.** Blame on a weight = what it carried × blame on the sum it led to.
3. **Hand it back.** Blame on an input = its weight × blame on the sum it led to.

Move 3 gives you the blame on the outputs of the layer *below*. Then you begin again with move 1. A network with a hundred layers does these three moves a hundred times.

Compare moves 2 and 3. A connection multiplies a value by a weight, and each of the two is blamed with **the other one**. That is the one place where nearly everybody slips.

### Step 6: When a value goes to several places, add

In our network h1 feeds one neuron. In a real one it feeds the whole next layer. Suppose there is a second output, `f`, which says how full the bus is. It also reads h1 and h2, each with weight 0.5, and the truth is 0.25:

```text
f = 0.5 × 1.0 + 0.5 × 0.5 = 0.75        blame on f = 2 × (0.75 − 0.25) = 1
```

Now h1 affects the loss along two routes: 2 through the delay, and 0.5 × 1 through `f`. If you nudge it, both things happen, so the effects add up:

```text
blame on h1 =  1 × 2 + 0.5 × 1 =  2.5
blame on h2 = −2 × 2 + 0.5 × 1 = −3.5
```

**Multiply along a route, and add over the routes.** A hidden neuron collects its blame from everyone who listened to it.

### Step 7: Why go backwards?

Look at how many times you used the number 2, the blame on `y`. It gave you three slopes in the output layer and the blame on both hidden neurons, and from there all the rest. You worked it out once.

If you go the other way and ask for each weight "what does this one do to the loss?", you follow its path to the end every time and work out the same last part again and again. Start at the end, and that shared part is already done.

So a full backward pass does about as much arithmetic as a forward pass, or two at the most. It does not matter whether there are nine weights or nine billion. You get a million slopes for the price of two or three runs, not a million.

### Step 8: Take the step

Move all nine numbers against their blame, with a learning rate of 0.01. The weight from the head start to h2 goes from 1 to 1.08, the weight from h1 to the output from 1 to 0.98, and so on. Run forward again. The prediction falls from 1.0 to 0.36 and the loss from 1.0 to 0.13. The visual below does it for you.

The hidden neurons have moved in a useful direction, and nobody ever told them what to say.

## What people get wrong

- **"The error is sent backwards."** What goes back is *blame*: how much the loss would change for each unit of change in this number. It starts as twice the error, and each link rescales it.
- **"A weight's blame is its own value times something."** The weight's value goes into the blame of the *neuron* behind it. The weight itself is blamed for what it carried.
- **"Backpropagation is how a network learns."** It finds the slopes. Gradient descent uses them to change the weights.
- **"It is an approximation."** It is exact, apart from rounding. Nudging is the approximation.
- **"A blame of zero means that the weight is right."** It means that a small nudge changes nothing tonight. The neuron may have been off, or the input was 0.
- **"First update the last layer, then go on backwards."** The weights that hand the blame back must be the ones that made the mistake. Find *all* the slopes first and update afterwards.
- **"The brain learns this way."** Nobody has shown that. In 2026 a study of mice found teaching signals made for single neurons, but not how the brain works them out. Backpropagation is engineering.

## Try it yourself

{% include viz.html type="tiny-net" mode="backward" title="Forward, then the blame comes back" %}

In the code panel, `w12` is the weight from input 1 to hidden neuron 2. `v1` and `v2` are the weights into the output neuron, and `c` is its bias. The blame on each has the same name with a `d_` in front.

1. Drag to the point where the forward pass ends. Then stop before each step and say the next number first.
2. Press Step all nine and run again, a few times. The blame gets smaller each time. Why?
3. Choose the second evening, where h2 is silent. Which of the nine slopes are 0? Say why for each one.
4. Start again, set the learning rate to 0.05 and take one step on the first evening. The loss jumps from 1 to nearly 5, although all nine slopes are right. What went wrong?
5. Now do the third evening on paper, all nine slopes, and check yourself with the visual. When that works, the [Workshop](/ai/neural-networks/backpropagation-workshop/) has as many more as you like.

## Build it by hand

**What you will have at the end.** The backward pass of this network in named lines, the same thing as three short loops that work for any depth, a test that proves it right, and a network that learns from sixteen evenings how late the bus will be.

**Before you start.** The mirror method from [How One Neuron Learns](/ai/neural-networks/how-a-neuron-learns/), and the ladder. You have just done the first rung, the numbers, with a pencil.

### Build 1: Names, forward

```python
def relu(z: float) -> float:
    return max(0.0, z)
```

```python
# Forward: one line per calculation, for the network you know.
x1, x2, t = 1.0, 2.0, 0.0
z1 = 0.5 * x1 + 0.5 * x2 - 0.5
h1 = relu(z1)
z2 = -0.5 * x1 + 1.0 * x2 - 1.0
h2 = relu(z2)
y = 1.0 * h1 - 2.0 * h2 + 1.0
loss = (y - t) ** 2
print("h1", h1, "h2", h2, "y", y, "loss", loss)
```

These are the lines you wrote two pages ago. One small operation per line, so that each can be mirrored.

### Build 2: Names, backward

Now go from the bottom line to the top one. For every number a line *reads*, write one backward line.

| Forward line, last first | It read | Backward lines |
| --- | --- | --- |
| `loss = (y - t) ** 2` | y | `d_y = 2 * (y - t)` |
| `y = v1*h1 + v2*h2 + c` | v1, v2, c | `d_v1 = d_y * h1`, `d_v2 = d_y * h2`, `d_c = d_y` |
| | h1, h2 | `d_h1 = d_y * v1`, `d_h2 = d_y * v2` |
| `h2 = relu(z2)` | z2 | `d_z2 = d_h2 * (1 if z2 > 0 else 0)` |
| `z2 = w12*x1 + w22*x2 + b2` | w12, w22, b2 | ? |
| `h1 = relu(z1)` | z1 | ? |
| `z1 = w11*x1 + w21*x2 + b1` | w11, w21, b1 | ? |

**Write it yourself first.** Fill in the three question marks. Then write the whole backward pass, using the actual weights 1 and −2 for v1 and v2. You need the nine slopes from Steps 1 to 4: 2, 1, 2, then 2, 4, 2, then −4, −8, −4.

<details class="check" markdown="1">
<summary>The output neuron, and the blame it hands back</summary>

```python
# Backward: the same lines, bottom to top.
d_y = 2 * (y - t)
d_v1, d_v2, d_c = d_y * h1, d_y * h2, d_y     # the output neuron's own dials
d_h1, d_h2 = d_y * 1.0, d_y * -2.0            # blame handed to the hidden neurons
```

</details>

<details class="check" markdown="1">
<summary>The hidden neurons</summary>

```python
d_z1 = d_h1 * (1.0 if z1 > 0 else 0.0)        # through the bend
d_z2 = d_h2 * (1.0 if z2 > 0 else 0.0)
d_w11, d_w21, d_b1 = d_z1 * x1, d_z1 * x2, d_z1
d_w12, d_w22, d_b2 = d_z2 * x1, d_z2 * x2, d_z2
print("output layer:", d_v1, d_v2, d_c)
print("blame on h1, h2:", d_h1, d_h2)
print("hidden 1:", d_w11, d_w21, d_b1, "| hidden 2:", d_w12, d_w22, d_b2)
```

</details>

If you got this far on your own, you have written backpropagation. The rest is only about making it shorter.

### Build 3: Forward for any network, and keep what you need

The backward lines used `h1`, `x1` and `z1`, which are leftovers from the forward pass. So the forward pass has to save them. For each layer keep what came in (`xs`) and the sums before the bend (`zs`):

```python
def forward(xs: list[float], layers: list[dict]) -> list[dict]:
    """Run the network and keep, for every layer, what came in and the sums before the bend."""
    memory = []
    for L in layers:
        zs = [L["b"][j] + sum(xs[i] * L["W"][i][j] for i in range(len(xs))) for j in range(len(L["b"]))]
        memory.append({"xs": xs, "zs": zs})
        xs = [relu(z) for z in zs] if L["bend"] else zs
    memory.append({"xs": xs})                     # what left the last layer: the prediction
    return memory
```

A layer is a small dictionary: its weights `W[i][j]`, its biases, and whether it bends.

### Build 4: Backward for any network

In the named version some lines are the same except for their index. Translate the three moves of Step 5 one by one, and ask each time: *for which index do I produce results, and over which one do I add?*

| Move | One result for each | Add over | In code |
| --- | --- | --- | --- |
| 1. Through the bend | neuron j | nothing | `d_out[j] * slope[j]` |
| 2. Blame the weights | input i **and** neuron j | nothing | `xs[i] * d_z[j]` |
| 3. Hand it back | input i | neurons j, the routes | `sum(d_z[j] * W[i][j] for j)` |

**Write it yourself first.** Start with `d_out = [2 * (y - t)]`. Then walk through the layers in reverse, and do the three moves in each.

<details class="check" markdown="1">
<summary>The whole backward pass</summary>

```python
def backward(memory: list[dict], layers: list[dict], ts: list[float]) -> list[dict]:
    """Blame for every weight and bias, in the same shapes as the weights and biases."""
    d_out = [2 * (y - t) for y, t in zip(memory[-1]["xs"], ts)]   # blame on each prediction
    grads = []
    for L, m in zip(reversed(layers), reversed(memory[:-1])):
        xs, zs = m["xs"], m["zs"]
        # Move 1: through the bend.
        d_z = [d * (1.0 if z > 0 or not L["bend"] else 0.0) for d, z in zip(d_out, zs)]
        # Move 2: blame each weight: what it carried, times the blame where it led.
        d_W = [[x * d for d in d_z] for x in xs]
        grads.insert(0, {"W": d_W, "b": d_z})
        # Move 3: hand the blame back. Each input collects from every neuron it fed.
        d_out = [sum(d_z[j] * L["W"][i][j] for j in range(len(d_z))) for i in range(len(xs))]
    return grads
```

</details>

The last line overwrites `d_out`. It was the blame on what left this layer, and becomes the blame on what *entered* it. That is also what left the layer below, so the loop can go round again. It is the mirror image of `xs = ...` in the forward pass.

```python
small = [{"W": [[0.5, -0.5], [0.5, 1.0]], "b": [-0.5, -1.0], "bend": True},
         {"W": [[1.0], [-2.0]], "b": [1.0], "bend": False}]
grads = backward(forward([1.0, 2.0], small), small, [0.0])
print("loops, hidden layer W:", grads[0]["W"], "b:", grads[0]["b"])
print("loops, output layer W:", grads[1]["W"], "b:", grads[1]["b"])
```

These are the same nine numbers. The loops produce them without knowing how many layers there are.

### Build 5: Two routes

```python
# A second output, how full the bus is, also reads h1 and h2. Truth: 0.25.
forked = [small[0], {"W": [[1.0, 0.5], [-2.0, 0.5]], "b": [1.0, 0.0], "bend": False}]
grads = backward(forward([1.0, 2.0], forked), forked, [0.0, 0.25])
print("two outputs, blame on h1, h2:", grads[0]["b"])
```

The example from Step 6, with a second column in the output layer. The `sum` in move 3 adds the routes. Nothing in the code had to change.

### Build 6: Prove it

```python
def loss_of(xs: list[float], layers: list[dict], ts: list[float]) -> float:
    return sum((y - t) ** 2 for y, t in zip(forward(xs, layers)[-1]["xs"], ts))

def nudge(xs: list[float], layers: list[dict], ts: list[float], row: list[float], i: int, h: float = 1e-5) -> float:
    """Measure the slope for row[i], a weight or a bias somewhere inside layers."""
    keep = row[i]
    row[i] = keep + h
    up = loss_of(xs, layers, ts)
    row[i] = keep - h
    down = loss_of(xs, layers, ts)
    row[i] = keep
    return (up - down) / (2 * h)

def worst_gap(xs: list[float], layers: list[dict], ts: list[float]) -> float:
    """The largest difference between backward() and a nudge, over every weight and bias."""
    grads, worst = backward(forward(xs, layers), layers, ts), 0.0
    for L, g in zip(layers, grads):
        for row, d_row in zip(L["W"] + [L["b"]], g["W"] + [g["b"]]):
            for i in range(len(row)):
                worst = max(worst, abs(nudge(xs, layers, ts, row, i) - d_row[i]))
    return worst
```

`row` is one list of weights inside the network, and `i` is a position in it. So `nudge` can turn any dial, wherever it is.

The starting weights are random. This line goes to the top of the file:

```python
import random
```

```python
def make_network(sizes: list[int]) -> list[dict]:
    layers = []
    for n, m in zip(sizes, sizes[1:]):
        W = [[random.gauss(0, (2 / n) ** 0.5) for _ in range(m)] for _ in range(n)]
        layers.append({"W": W, "b": [0.1] * m, "bend": True})
    layers[-1]["bend"] = False                    # the last layer gives its sum as it is
    return layers
```

```python
random.seed(0)
deep = make_network([3, 5, 4, 1])
print("largest gap to a nudge: small network", f"{worst_gap([1.0, 2.0], small, [0.0]):.0e},",
      "random 3-5-4-1 network", f"{worst_gap([0.3, -1.2, 0.8], deep, [0.5]):.0e}")
```

The second network has three inputs and two hidden layers, with random weights. If there were a mistake in the loops that our small, neat numbers happen to hide, this would find it.

### Build 7: Train

```python
def train(layers: list[dict], data: list[tuple], rate: float, passes: int) -> None:
    for p in range(passes + 1):
        total = 0.0
        for xs, ts in data:
            memory = forward(xs, layers)          # 1. forward
            total += (memory[-1]["xs"][0] - ts[0]) ** 2
            grads = backward(memory, layers, ts)  # 2. backward
            for L, g in zip(layers, grads):       # 3. step every weight and bias
                for row, d_row in zip(L["W"] + [L["b"]], g["W"] + [g["b"]]):
                    for i in range(len(row)):
                        row[i] -= rate * d_row[i]
        if p in (0, 10, 100, 1000):
            print(f"pass {p:4d}: mean loss {total / len(data):.4f}")
```

Forward, backward, step. Note the order: all the slopes are found before any weight moves.

```python
# Sixteen evenings: ten minutes late per unit of rain, saved by the head start, never early.
evenings = [([float(r), float(s)], [float(max(0, r - s))]) for r in range(4) for s in range(4)]
random.seed(1)
network = make_network([2, 4, 1])
train(network, evenings, rate=0.01, passes=1000)
for xs in ([3.0, 1.0], [1.0, 2.0], [2.0, 0.0]):
    print(f"rain {xs[0]:.0f}, head start {xs[1]:.0f}: predicted {forward(xs, network)[-1]['xs'][0]:.2f}, true {max(0, xs[0] - xs[1]):.0f}")
```

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
h1 1.0 h2 0.5 y 1.0 loss 1.0
output layer: 2.0 1.0 2.0
blame on h1, h2: 2.0 -4.0
hidden 1: 2.0 4.0 2.0 | hidden 2: -4.0 -8.0 -4.0
loops, hidden layer W: [[2.0, -4.0], [4.0, -8.0]] b: [2.0, -4.0]
loops, output layer W: [[2.0], [1.0]] b: [2.0]
two outputs, blame on h1, h2: [2.5, -3.5]
largest gap to a nudge: small network 3e-11, random 3-5-4-1 network 4e-11
pass    0: mean loss 0.4005
pass   10: mean loss 0.0084
pass  100: mean loss 0.0004
pass 1000: mean loss 0.0000
rain 3, head start 1: predicted 2.00, true 2
rain 1, head start 2: predicted -0.00, true 0
rain 2, head start 0: predicted 2.00, true 2
```

The sixteen evenings follow a rule that the network was never told: ten minutes late per unit of rain, minus the head start, and never early. "Never early" puts a corner in it. The best that any straight line can do on these evenings is a mean loss of 0.234. The network gets to 0.0000, because its hidden neurons have learned to put a bend in the right place.

**Break it on purpose.** Do each of these alone, and guess the effect before you run it.

- In move 1, forget the bend: `d_z = d_out`. For the small network the gap stays at 3e-11, because both its neurons are on. The random network shows a gap of 4. *One example is not a test.*
- In move 3, forget to add: use `d_z[0] * L["W"][i][0]` in place of the sum. The small network still passes, since it has only one output. The two-output line and the deep network both give the mistake away. Training looks perfect, because this network has only one output too.
- In move 2, use the wrong partner: `L["W"][i][j] * d_z[j]` in place of `xs[i] * d_z[j]`. Now even the first line of slopes is wrong.

### Take it further

1. **Write it from an empty file.** First the named version for this network, then the loops. Allow yourself one look at the list of three moves. Then do it tomorrow without the list.
2. Replace ReLU with tanh, whose slope is `1 - h * h`. Exactly one forward line and one backward line change. Run the nudge test. (The gap of the small network is now about 2e-09 and not 3e-11. Nothing is wrong: tanh is curved, so the nudge itself is a little off.)
3. Count the multiplications in `forward` and `backward` for a 100-100-100-1 network. Are they about the same? (No. 20,100 forward and 40,402 backward, twice as many: moves 2 and 3 each use every weight once.)
4. One hidden neuron is enough for this rule. Yet if you train a 2-1-1 network with the seeds 0 to 9, only one of the ten finds it, and with four hidden neurons eight of ten do. Print the hidden neurons' sums for the failed runs and explain why. (In four of the nine failed runs the one neuron ends up off on all sixteen evenings. It gets no blame any more, and the network always answers 0.66. In the other five it is on for fifteen of the sixteen, so the network is hardly more than a straight line.) [Training in Practice](/ai/neural-networks/training-in-practice/) takes it from there.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
forward:
    for each layer, first to last:
        remember what came in
        sums = inputs × weights + biases      (remember these too)
        what goes out = bend(sums)

backward:
    blame = slope of the loss for each output
    for each layer, last to first:
        blame on each sum    = blame × slope of the bend there        (move 1)
        blame on each weight = what it carried × blame on its sum     (move 2)
        blame on each bias   = blame on its sum
        blame = for each input: add up weight × blame on the sum      (move 3)

train:
    repeat: forward; backward; every weight −= learning rate × its blame
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Backpropagation through a hidden layer: nine named slopes, then loops for any network."""
import random

def relu(z: float) -> float:
    return max(0.0, z)

def forward(xs: list[float], layers: list[dict]) -> list[dict]:
    """Run the network and keep, for every layer, what came in and the sums before the bend."""
    memory = []
    for L in layers:
        zs = [L["b"][j] + sum(xs[i] * L["W"][i][j] for i in range(len(xs))) for j in range(len(L["b"]))]
        memory.append({"xs": xs, "zs": zs})
        xs = [relu(z) for z in zs] if L["bend"] else zs
    memory.append({"xs": xs})                     # what left the last layer: the prediction
    return memory

def backward(memory: list[dict], layers: list[dict], ts: list[float]) -> list[dict]:
    """Blame for every weight and bias, in the same shapes as the weights and biases."""
    d_out = [2 * (y - t) for y, t in zip(memory[-1]["xs"], ts)]   # blame on each prediction
    grads = []
    for L, m in zip(reversed(layers), reversed(memory[:-1])):
        xs, zs = m["xs"], m["zs"]
        # Move 1: through the bend.
        d_z = [d * (1.0 if z > 0 or not L["bend"] else 0.0) for d, z in zip(d_out, zs)]
        # Move 2: blame each weight: what it carried, times the blame where it led.
        d_W = [[x * d for d in d_z] for x in xs]
        grads.insert(0, {"W": d_W, "b": d_z})
        # Move 3: hand the blame back. Each input collects from every neuron it fed.
        d_out = [sum(d_z[j] * L["W"][i][j] for j in range(len(d_z))) for i in range(len(xs))]
    return grads

def loss_of(xs: list[float], layers: list[dict], ts: list[float]) -> float:
    return sum((y - t) ** 2 for y, t in zip(forward(xs, layers)[-1]["xs"], ts))

def nudge(xs: list[float], layers: list[dict], ts: list[float], row: list[float], i: int, h: float = 1e-5) -> float:
    """Measure the slope for row[i], a weight or a bias somewhere inside layers."""
    keep = row[i]
    row[i] = keep + h
    up = loss_of(xs, layers, ts)
    row[i] = keep - h
    down = loss_of(xs, layers, ts)
    row[i] = keep
    return (up - down) / (2 * h)

def worst_gap(xs: list[float], layers: list[dict], ts: list[float]) -> float:
    """The largest difference between backward() and a nudge, over every weight and bias."""
    grads, worst = backward(forward(xs, layers), layers, ts), 0.0
    for L, g in zip(layers, grads):
        for row, d_row in zip(L["W"] + [L["b"]], g["W"] + [g["b"]]):
            for i in range(len(row)):
                worst = max(worst, abs(nudge(xs, layers, ts, row, i) - d_row[i]))
    return worst

def make_network(sizes: list[int]) -> list[dict]:
    layers = []
    for n, m in zip(sizes, sizes[1:]):
        W = [[random.gauss(0, (2 / n) ** 0.5) for _ in range(m)] for _ in range(n)]
        layers.append({"W": W, "b": [0.1] * m, "bend": True})
    layers[-1]["bend"] = False                    # the last layer gives its sum as it is
    return layers

def train(layers: list[dict], data: list[tuple], rate: float, passes: int) -> None:
    for p in range(passes + 1):
        total = 0.0
        for xs, ts in data:
            memory = forward(xs, layers)          # 1. forward
            total += (memory[-1]["xs"][0] - ts[0]) ** 2
            grads = backward(memory, layers, ts)  # 2. backward
            for L, g in zip(layers, grads):       # 3. step every weight and bias
                for row, d_row in zip(L["W"] + [L["b"]], g["W"] + [g["b"]]):
                    for i in range(len(row)):
                        row[i] -= rate * d_row[i]
        if p in (0, 10, 100, 1000):
            print(f"pass {p:4d}: mean loss {total / len(data):.4f}")

def main() -> None:
    # Forward: one line per calculation, for the network you know.
    x1, x2, t = 1.0, 2.0, 0.0
    z1 = 0.5 * x1 + 0.5 * x2 - 0.5
    h1 = relu(z1)
    z2 = -0.5 * x1 + 1.0 * x2 - 1.0
    h2 = relu(z2)
    y = 1.0 * h1 - 2.0 * h2 + 1.0
    loss = (y - t) ** 2
    print("h1", h1, "h2", h2, "y", y, "loss", loss)
    # Backward: the same lines, bottom to top.
    d_y = 2 * (y - t)
    d_v1, d_v2, d_c = d_y * h1, d_y * h2, d_y     # the output neuron's own dials
    d_h1, d_h2 = d_y * 1.0, d_y * -2.0            # blame handed to the hidden neurons
    d_z1 = d_h1 * (1.0 if z1 > 0 else 0.0)        # through the bend
    d_z2 = d_h2 * (1.0 if z2 > 0 else 0.0)
    d_w11, d_w21, d_b1 = d_z1 * x1, d_z1 * x2, d_z1
    d_w12, d_w22, d_b2 = d_z2 * x1, d_z2 * x2, d_z2
    print("output layer:", d_v1, d_v2, d_c)
    print("blame on h1, h2:", d_h1, d_h2)
    print("hidden 1:", d_w11, d_w21, d_b1, "| hidden 2:", d_w12, d_w22, d_b2)
    small = [{"W": [[0.5, -0.5], [0.5, 1.0]], "b": [-0.5, -1.0], "bend": True},
             {"W": [[1.0], [-2.0]], "b": [1.0], "bend": False}]
    grads = backward(forward([1.0, 2.0], small), small, [0.0])
    print("loops, hidden layer W:", grads[0]["W"], "b:", grads[0]["b"])
    print("loops, output layer W:", grads[1]["W"], "b:", grads[1]["b"])
    # A second output, how full the bus is, also reads h1 and h2. Truth: 0.25.
    forked = [small[0], {"W": [[1.0, 0.5], [-2.0, 0.5]], "b": [1.0, 0.0], "bend": False}]
    grads = backward(forward([1.0, 2.0], forked), forked, [0.0, 0.25])
    print("two outputs, blame on h1, h2:", grads[0]["b"])
    random.seed(0)
    deep = make_network([3, 5, 4, 1])
    print("largest gap to a nudge: small network", f"{worst_gap([1.0, 2.0], small, [0.0]):.0e},",
          "random 3-5-4-1 network", f"{worst_gap([0.3, -1.2, 0.8], deep, [0.5]):.0e}")
    # Sixteen evenings: ten minutes late per unit of rain, saved by the head start, never early.
    evenings = [([float(r), float(s)], [float(max(0, r - s))]) for r in range(4) for s in range(4)]
    random.seed(1)
    network = make_network([2, 4, 1])
    train(network, evenings, rate=0.01, passes=1000)
    for xs in ([3.0, 1.0], [1.0, 2.0], [2.0, 0.0]):
        print(f"rain {xs[0]:.0f}, head start {xs[1]:.0f}: predicted {forward(xs, network)[-1]['xs'][0]:.2f}, true {max(0, xs[0] - xs[1]):.0f}")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Every trained network**, from a digit reader to the largest language model. `loss.backward()` in PyTorch is this page.
- **Outside of AI**, under the name reverse-mode differentiation: tuning weather models, designing wings and lenses, rendering.

## The paper

{% include paper.html id="rumelhart-1986" %}

## Limits

- **Everything needs a slope.** You can't send blame through "pick the likeliest word" or "call this tool". Those need other methods.
- **It needs memory.** Every layer's inputs and sums are kept until the backward pass has used them. On top of that comes one slope for every weight, and an optimiser such as Adam keeps two more numbers for each ([Training in Practice](/ai/neural-networks/training-in-practice/)). Together that is why training takes far more memory than using a model.
- **Blame can fade or explode.** It is multiplied at every layer. Many factors below 1 leave nothing, and many above 1 leave garbage ([Recurrent Networks](/ai/neural-networks/recurrent-networks/)).
- **This version is slow.** It visits every weight in a Python loop. The next page does the same three moves with arrays.

## Check yourself

<details class="check">
<summary>Explain to a friend how a hidden neuron finds out what it did wrong.</summary>
<p>It hears from the neurons it feeds. Each of them knows how much the loss depends on its own sum, and passes that on, multiplied by the weight between them. The hidden neuron adds up what it hears. The result says whether it should have been higher or lower, and how much that matters.</p>
</details>

<details class="check">
<summary>A connection has weight 3 and carried the value 0. The blame on the sum it led to is 5. What is the blame on the weight, and what is handed back to the neuron behind it?</summary>
<p>The weight gets 0 × 5 = 0, because it had no effect. The neuron behind it gets 3 × 5 = 15. It put out 0, and a higher output would have raised the loss a lot.</p>
</details>

<details class="check">
<summary>The output weights of a network are all 0 at the start. What do the hidden weights learn in the first step?</summary>
<p>Nothing. The blame goes back through the output weights, and 0 times anything is 0. The output weights do get blamed themselves, so from the second step on the hidden layer learns as well.</p>
</details>

<details class="check">
<summary>Why must the forward pass save <code>zs</code> as well as <code>xs</code>?</summary>
<p>Move 1 needs the slope of the bend, and that depends on where the sum was. For ReLU: was it above 0?</p>
</details>

<details class="check">
<summary>Why would it be wrong to update the output weights before you hand the blame back through them?</summary>
<p>The hidden neurons would be blamed through weights that didn't make this prediction. With small steps the difference is slight, so training still works and you may never notice. The nudge test does.</p>
</details>

<details class="check">
<summary>Your network has 50 layers with one neuron each. Every bend has a slope of 0.25 and every weight is 1. How much of the blame reaches the first layer?</summary>
<p>0.25 to the power of 50, about 10⁻³⁰. The first layer learns nothing. This is the vanishing gradient, and it is why the choice of the bend and of the starting weights matters.</p>
</details>
