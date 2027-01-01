---
title: "How One Neuron Learns"
description: "Follow the blame for a wrong answer back through a single neuron, one link at a time. Then learn the mirror method, which turns any forward calculation into the code that finds its slopes."
level: Beginner
time: 23 min
prereqs:
  - /ai/neural-networks/forward-pass/
  - /ai/math/derivatives-and-gradients/
  - /ai/math/gradient-descent/
next:
  - /ai/neural-networks/backpropagation/
---

## The problem

A neuron says 0.5 and the right answer is 1. It has a weight and a bias, two dials. Which one should you turn, which way, and how far?

You could try things. Turn the weight up a little and look at the loss. Turn it back and try the bias. With two dials that works, and with a million it is hopeless, as you saw in [Gradients and the Chain Rule](/ai/math/derivatives-and-gradients/).

We want to *calculate* the answer from the numbers the neuron has just produced. This page does it for one neuron. It is the most important page of this section, because backpropagation through a network of any size is this page, repeated.

## Building the idea

### Step 1: The question to ask of every number

Here is one neuron with one input, and numbers chosen to be easy:

```text
input x = 2    weight w = 0.5    bias b = −1    right answer t = 1

z    = w × x + b   = 0.5 × 2 − 1  = 0
a    = sigmoid(z)                 = 0.5
loss = (a − t)²    = (0.5 − 1)²   = 0.25
```

For every number in this calculation we ask the same question:

> **If this number went up by a tiny bit, how much would the loss move, per unit?**

The answer is that number's slope. We will call it its **blame**, since it says how much this number has to do with the loss and in which direction. In code, the blame of anything is written with a `d_` in front: `d_w` is the blame of `w`.

A blame of −0.5 means that raising the number a little *lowers* the loss, by half as much as you raised it. A blame of 0 means that this number makes no difference at the moment.

### Step 2: The numbers form a chain

The weight never touches the loss directly. It moves `z`. Then `z` moves `a`, and `a` moves the loss.

```text
w ──▶ z ──▶ a ──▶ loss
```

Think of three gear wheels in a row. If the first turns the second twice as fast, and the second turns the third a quarter as fast, then the first turns the third 2 × ¼ = half as fast. **You multiply the ratios along the chain.** That is the chain rule, and there is nothing else to it.

So we need the ratio of each link. Every link is so small that we can find its ratio on its own, without knowing what comes before or after it.

### Step 3: One link at a time, starting at the loss

**From `a` to the loss.** The loss is the square of `a − t`. The slope of a square is twice the thing that was squared:

```text
2 × (a − t) = 2 × (0.5 − 1) = −1
```

This is already the blame on `a`. It is negative, because the output should have been higher.

**From `z` to `a`.** This link is the sigmoid. Its slope at any point is `a × (1 − a)` ([Derivatives](/ai/math/derivatives/) shows why):

```text
0.5 × (1 − 0.5) = 0.25
```

**From `w` to `z`.** Since z = w × x + b, raising `w` by 0.01 raises `z` by 0.01 × 2. The ratio is the input, `x = 2`.

**From `b` to `z`.** The bias is added as it is. The ratio is 1.

### Step 4: Walk back and multiply

Start at the loss and carry the blame towards the dials. At each link, multiply by that link's ratio:

| Number | Its blame | How |
| --- | --- | --- |
| `a` | **−1** | the slope of the square |
| `z` | −1 × 0.25 = **−0.25** | the blame on `a`, through the sigmoid |
| `w` | −0.25 × 2 = **−0.5** | the blame on `z`, times the input |
| `b` | −0.25 × 1 = **−0.25** | the blame on `z`, as it is |

Look at the last two rows. Both start from the −0.25 that we already had for `z`. Working backwards lets the dials share that work. With two dials it hardly matters. With a million it is the entire trick.

### Step 5: Don't trust it, measure it

Nudge `w` from 0.5 to 0.501 and run forward: z = 0.002, a = 0.5005, loss = 0.2495. The loss fell by 0.0005 for a nudge of 0.001. The slope is −0.5, as calculated.

The calculation used no trial at all. It used only numbers that were left over from the forward pass.

### Step 6: Read what it says

Both blames are negative, so turn both dials up. The weight's is twice the bias's, so it should move twice as far. Take a step against the blame, with a learning rate of 1:

```text
w = 0.5 − 1 × (−0.5)  =  1.0
b = −1  − 1 × (−0.25) = −0.75
```

Forward again: z = 1.25, a = 0.777, loss = 0.0496. One step has cut the loss from 0.25 to 0.05.

Now look at the formula for the weight's blame once more, because all of learning is in it:

```text
blame on w = 2(a − t)  ×  a(1 − a)  ×  x
             how wrong    how awake    how much it
             it was       it was       had to do with it
```

- **If the answer was right**, the first factor is 0, and nothing changes.
- **If the neuron is stuck at an extreme**, say a = 0.999, the middle factor is nearly 0. The sigmoid is flat there, and even a very wrong neuron hardly learns. This is called **saturation**, and it is why most networks use ReLU or a relative of it inside.
- **If the input was 0**, the weight had no effect tonight, so it gets no blame and stays where it is.

### Step 7: Several inputs, several examples

**Several inputs.** Each weight has its own link into the same `z`. The blame on `z` is worked out once, and each weight multiplies it by *its own* input.

**Several examples.** Each evening has its own opinion about how the dials should move. Add the opinions up, or average them, and take one step. Some of them cancel, and what is left is what most evenings agree on.

## What people get wrong

- **"The blame is the error."** The error is where it starts. By the time it reaches a weight it has been multiplied by every link on the way.
- **"The most to blame is the largest weight."** A weight is blamed for *what it carried*, not for its own size. In `d_w = d_z × x` the weight itself does not appear.
- **"A negative blame means the number is too low, so set it to zero."** It tells you a direction and a steepness, here and now. It doesn't tell you where to stop.
- **"You need the formula of the whole thing."** You need the slope of each link. The program below never differentiates the whole neuron.
- **"If the loss goes down, the slopes are right."** A slope that is twice too large, or a missing factor, still goes downhill. Only a nudge can tell.

## Try it yourself

{% include viz.html type="blame-chain" %}

1. Go through the forward half. Before each backward step, work out the next blame in your head.
2. Press Take a step several times. The blame shrinks although the learning rate stays the same. Which two factors are getting smaller?
3. Set the input to 0 and start again. Which dial can still learn?
4. Put the input back to 2, set w to 5 and the truth to 0, and start again. The neuron is as wrong as it can be. Look at the blame on the weight, and explain it.
5. Set w back to 0.5, the truth to 0.6 and the learning rate to 30. Start again and take some steps. What goes wrong, and which picture shows it? (With the truth at 0 or 1 the same learning rate does no harm. Why not?)

## Build it by hand

**What you will have at the end.** A neuron that you have trained yourself, and a method for writing the backward pass of *any* calculation.

**Before you start.** The ladder from [One Neuron, Piece by Piece](/ai/neural-networks/one-neuron/).

### Build 1: Forward, one line per link

```python
import math

def sigmoid(z: float) -> float:
    return 1 / (1 + math.exp(-z))
```

```python
x, t = 2.0, 1.0                               # one input, and the right answer
w, b = 0.5, -1.0                              # the two dials

z = w * x + b                                 # line 1
a = sigmoid(z)                                # line 2
loss = (a - t) ** 2                           # line 3
print("forward: ", {"z": z, "a": a, "loss": loss})
```

Each line does **one** thing and gives the result a name. That isn't only tidiness. In a moment every one of these lines will get a partner.

### Build 2: Backward, by the mirror method

Here is the method. It works for a neuron, for a transformer, and for anything else that is made of operations with a slope:

1. Write the forward pass with one small operation per line.
2. Start at the **last** line and go **up**.
3. For each forward line, write one backward line for every number it read:

   **blame of the input = blame of the result × the slope of that line for that input.**

   If two lines read the same number, it gets a blame from each. Add them.

4. Check the result by nudging.

Put the two side by side:

| Forward line | It read | Backward line |
| --- | --- | --- |
| `loss = (a - t) ** 2` | `a` | `d_a = 2 * (a - t)` |
| `a = sigmoid(z)` | `z` | `d_z = d_a * a * (1 - a)` |
| `z = w * x + b` | `w` | `d_w = d_z * x` |
| | `b` | `d_b = d_z * 1` |

Every backward line has the same form. The blame of the result comes first, and then the slope of that one line. You never have to think about more than one line at a time.

**Write it yourself first.** Cover the right-hand column and fill it in from the left one. For the numbers of Step 1 you must get −1, −0.25, −0.5 and −0.25.

<details class="check" markdown="1">
<summary>The backward pass</summary>

```python
d_a = 2 * (a - t)                             # from line 3
d_z = d_a * a * (1 - a)                       # from line 2
d_w = d_z * x                                 # from line 1, for w
d_b = d_z * 1                                 # from line 1, for b
print("backward:", {"d_a": d_a, "d_z": d_z, "d_w": d_w, "d_b": d_b})
```

</details>

### Build 3: Check it with a nudge

```python
def loss_of(w: float, b: float, x: float, t: float) -> float:
    return (sigmoid(w * x + b) - t) ** 2
```

```python
h = 1e-5
print("nudge w: ", round((loss_of(w + h, b, x, t) - loss_of(w - h, b, x, t)) / (2 * h), 6))
print("nudge b: ", round((loss_of(w, b + h, x, t) - loss_of(w, b - h, x, t)) / (2 * h), 6))
```

`loss_of` is the forward pass in one piece. Nudge a dial both ways, divide by the distance, and compare. You will use this test on every backward pass you ever write.

### Build 4: Take a step

```python
w -= 1.0 * d_w                                # against the slope
b -= 1.0 * d_b
print("one step:", {"w": w, "b": b, "loss": round(loss_of(w, b, x, t), 4)})
```

Minus, because the blame points uphill.

### Build 5: Any number of inputs

Climb a rung. Which lines change when there are five inputs? Forward, the sum becomes a loop. Backward, `d_z` stays a single number, and *each* weight multiplies it by its own input. So one line becomes a list:

```python
def gradients(ws: list[float], b: float, xs: list[float], t: float) -> tuple[list[float], float, float]:
    """Loss and blame for one example, with any number of inputs."""
    # forward
    z = b
    for x, w in zip(xs, ws):
        z += w * x
    a = sigmoid(z)
    loss = (a - t) ** 2
    # backward: the same lines, bottom to top
    d_a = 2 * (a - t)
    d_z = d_a * a * (1 - a)
    d_ws = [d_z * x for x in xs]
    d_b = d_z * 1
    return d_ws, d_b, loss
```

There is one line of code that people get wrong here: `d_z * x for x in xs`. If you wrote `for w in ws`, you blamed the weights for their own size.

### Build 6: Train it

```python
def train(data: list[tuple], rate: float, passes: int) -> tuple[list[float], float]:
    ws, b = [0.0, 0.0], 0.0
    for p in range(passes + 1):
        total, sum_ws, sum_b = 0.0, [0.0, 0.0], 0.0
        for xs, t in data:
            d_ws, d_b, loss = gradients(ws, b, xs, t)
            total += loss
            sum_ws = [s + d for s, d in zip(sum_ws, d_ws)]    # every example has its say
            sum_b += d_b
        if p in (0, 10, 100, 1000):
            print(f"pass {p:4d}: mean loss {total / len(data):.4f}  weights {ws[0]:+.2f} {ws[1]:+.2f}  bias {b:+.2f}")
        ws = [w - rate * s / len(data) for w, s in zip(ws, sum_ws)]
        b -= rate * sum_b / len(data)
    return ws, b
```

This is the loop behind all of deep learning: forward, backward, step, repeat. The two `sum_` lines are "add up the opinions" from Step 7.

```python
# (rain, head start) and whether the bus was late.
evenings = [((2, 1), 1), ((0, 0), 0), ((1, 3), 0), ((3, 0), 1), ((1, 0), 1), ((0, 2), 0), ((3, 2), 1), ((2, 3), 0)]
ws, b = train(evenings, rate=2.0, passes=1000)
for xs in ((3, 1), (1, 2)):
    print(f"rain {xs[0]}, head start {xs[1]}: chance of late {sigmoid(ws[0] * xs[0] + ws[1] * xs[1] + b):.2f}")
```

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
forward:  {'z': 0.0, 'a': 0.5, 'loss': 0.25}
backward: {'d_a': -1.0, 'd_z': -0.25, 'd_w': -0.5, 'd_b': -0.25}
nudge w:  -0.5
nudge b:  -0.25
one step: {'w': 1.0, 'b': -0.75, 'loss': 0.0496}
pass    0: mean loss 0.2500  weights +0.00 +0.00  bias +0.00
pass   10: mean loss 0.0535  weights +1.32 -1.14  bias -0.24
pass  100: mean loss 0.0095  weights +3.15 -2.40  bias -1.42
pass 1000: mean loss 0.0009  weights +5.56 -4.05  bias -2.72
rain 3, head start 1: chance of late 1.00
rain 1, head start 2: chance of late 0.01
```

The first line of the training part shows a mean loss of 0.25, which is what a neuron gets that always says 0.5. Then look at the weights. Nobody told the neuron that rain is bad and a head start is good. It ended with a positive weight on rain and a negative one on the head start.

**Break it on purpose.** In `gradients`, leave the bend out of the backward pass: `d_z = d_a`. The training part changes:

```text
pass   10: mean loss 0.0118  weights +3.16 -2.61  bias -0.99
pass  100: mean loss 0.0005  weights +6.24 -4.68  bias -2.93
pass 1000: mean loss 0.0000  weights +10.34 -7.52  bias -5.06
```

It still learns, and in this case it even gets there faster. That is luck: without the factor, the slopes happen to belong to another good loss, twice the cross-entropy (exercise 4 below). So a falling loss proves nothing. Run the nudge test on this version and you find that every slope is too large, by a factor of 4 or more. In a deep network the same slip is multiplied from layer to layer, and there it can ruin the training.

### Take it further

1. **From an empty file:** write the forward lines for one input, derive the four backward lines, and check them with a nudge. Do it again tomorrow. When you can do this without looking, the next page is easy.
2. Change the bend to ReLU. Which *one* line of the backward pass changes, and to what? (`d_z = d_a if z > 0 else 0.0`. To train it, start the bias at 0.5 and use the rate 0.1, and the mean loss falls to 0.06. From zeros nothing ever moves. Why not?)
3. Change the loss to the absolute error, `abs(a - t)`. Again, which one line changes? (`d_a = 1.0 if a > t else -1.0`. The mean loss falls to 0.003.)
4. Use the cross-entropy from [Logistic Regression](/ai/ml/logistic-regression/) in place of the square. Work out `d_z` on paper. Two factors cancel and only `a − t` is left. Look at Step 6 again and say why that is good news for a saturated neuron. (The mean cross-entropy starts at 0.693 and falls to 0.003.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
repeat:
    forward:
        z = sum of weight × input, plus bias
        a = bend(z)
        loss = (a − truth)²

    backward, from the last line to the first:
        blame_a = 2 × (a − truth)
        blame_z = blame_a × slope of the bend at z
        for each weight: blame_w = blame_z × its input
        blame_b = blame_z

    step:
        each dial = dial − learning_rate × its blame
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""One neuron learns: forward, backward, check, step, repeat."""
import math

def sigmoid(z: float) -> float:
    return 1 / (1 + math.exp(-z))

def loss_of(w: float, b: float, x: float, t: float) -> float:
    return (sigmoid(w * x + b) - t) ** 2

def gradients(ws: list[float], b: float, xs: list[float], t: float) -> tuple[list[float], float, float]:
    """Loss and blame for one example, with any number of inputs."""
    # forward
    z = b
    for x, w in zip(xs, ws):
        z += w * x
    a = sigmoid(z)
    loss = (a - t) ** 2
    # backward: the same lines, bottom to top
    d_a = 2 * (a - t)
    d_z = d_a * a * (1 - a)
    d_ws = [d_z * x for x in xs]
    d_b = d_z * 1
    return d_ws, d_b, loss

def train(data: list[tuple], rate: float, passes: int) -> tuple[list[float], float]:
    ws, b = [0.0, 0.0], 0.0
    for p in range(passes + 1):
        total, sum_ws, sum_b = 0.0, [0.0, 0.0], 0.0
        for xs, t in data:
            d_ws, d_b, loss = gradients(ws, b, xs, t)
            total += loss
            sum_ws = [s + d for s, d in zip(sum_ws, d_ws)]    # every example has its say
            sum_b += d_b
        if p in (0, 10, 100, 1000):
            print(f"pass {p:4d}: mean loss {total / len(data):.4f}  weights {ws[0]:+.2f} {ws[1]:+.2f}  bias {b:+.2f}")
        ws = [w - rate * s / len(data) for w, s in zip(ws, sum_ws)]
        b -= rate * sum_b / len(data)
    return ws, b

def main() -> None:
    x, t = 2.0, 1.0                               # one input, and the right answer
    w, b = 0.5, -1.0                              # the two dials

    z = w * x + b                                 # line 1
    a = sigmoid(z)                                # line 2
    loss = (a - t) ** 2                           # line 3
    print("forward: ", {"z": z, "a": a, "loss": loss})
    d_a = 2 * (a - t)                             # from line 3
    d_z = d_a * a * (1 - a)                       # from line 2
    d_w = d_z * x                                 # from line 1, for w
    d_b = d_z * 1                                 # from line 1, for b
    print("backward:", {"d_a": d_a, "d_z": d_z, "d_w": d_w, "d_b": d_b})
    h = 1e-5
    print("nudge w: ", round((loss_of(w + h, b, x, t) - loss_of(w - h, b, x, t)) / (2 * h), 6))
    print("nudge b: ", round((loss_of(w, b + h, x, t) - loss_of(w, b - h, x, t)) / (2 * h), 6))
    w -= 1.0 * d_w                                # against the slope
    b -= 1.0 * d_b
    print("one step:", {"w": w, "b": b, "loss": round(loss_of(w, b, x, t), 4)})
    # (rain, head start) and whether the bus was late.
    evenings = [((2, 1), 1), ((0, 0), 0), ((1, 3), 0), ((3, 0), 1), ((1, 0), 1), ((0, 2), 0), ((3, 2), 1), ((2, 3), 0)]
    ws, b = train(evenings, rate=2.0, passes=1000)
    for xs in ((3, 1), (1, 2)):
        print(f"rain {xs[0]}, head start {xs[1]}: chance of late {sigmoid(ws[0] * xs[0] + ws[1] * xs[1] + b):.2f}")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **The last layer of every network** learns exactly like this, since its neurons can be compared with the right answer directly.
- **Spam filters and click prediction** were for years one large neuron, trained by this loop on billions of examples.

## Limits

- It needs a right answer *for this neuron*. A neuron in a hidden layer has none. That is the problem [Backpropagation](/ai/neural-networks/backpropagation/) solves.
- The slope is only true close to where you stand, so the step has to be small enough ([Gradient Descent](/ai/math/gradient-descent/)).

## Check yourself

<details class="check">
<summary>A neuron with the ReLU bend has x = 3, w = 2, b = −4, and the truth is 1. What are the loss and the blame on w and b?</summary>
<p>z = 2, a = 2, and the loss is (2 − 1)² = 1. The blame on a is 2. ReLU was on, so its slope is 1 and the blame on z is 2. The blame on w is 2 × 3 = 6 and on b it is 2.</p>
</details>

<details class="check">
<summary>The same neuron with w = 1. What are the blames now, and what will it learn from this example?</summary>
<p>z = −1, so a = 0. The answer is wrong by 1 and the blame on a is −2. But ReLU was off, with slope 0, so z, w and b all get 0. It learns nothing from this example, however wrong it is.</p>
</details>

<details class="check">
<summary>Why is <code>x</code> part of the blame on <code>w</code>, and not part of the blame on <code>b</code>?</summary>
<p>A nudge to w reaches z multiplied by x. A nudge to b reaches z as it is.</p>
</details>

<details class="check">
<summary>Someone adds the line <code>s = 3 * a</code> between the bend and the loss, and the loss now reads <code>s</code>. What has to change in the backward pass?</summary>
<p>The last forward line now gives <code>d_s = 2 * (s - t)</code>, and one new line follows: <code>d_a = d_s * 3</code>. The lines after it stay the same.</p>
</details>

<details class="check">
<summary>Two evenings have the same weather. The bus was late on one and on time on the other. What does the neuron learn?</summary>
<p>The two pull in opposite directions. The pulls balance when the output is 0.5, so that is where it settles: an honest "I can't tell".</p>
</details>
