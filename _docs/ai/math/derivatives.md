---
title: "Derivatives"
description: "How fast does the output move when you nudge the input? Measure it, work out where the rules come from with school algebra, and collect the handful of slopes that all of deep learning uses."
level: Beginner
time: 20 min
math: true
prereqs:
  - /ai/math/functions-and-notation/
  - /ai/math/exponentials-and-logarithms/
next:
  - /ai/math/derivatives-and-gradients/
---

## The problem

You are tuning one dial on a machine, and a gauge shows the error. The dial is at 3 and the error reads 9. Should you turn it up or down, and is it worth bothering?

You could turn it a long way and see what happens, but that tells you about somewhere else. You want to know about *here*: if I turn the dial a hair, how does the gauge respond?

For a straight line you already know the answer. It is the slope, and it is the same everywhere ([Functions and Notation](/ai/math/functions-and-notation/)). But the error of a real model is a curve: steep in some places, flat in others. What is the slope of something that keeps changing its slope?

## Building the idea

### Step 1: Measure it with a nudge

Take $$f(x) = x^2$$ and stand at x = 3, where f is 9. Nudge x upwards and see how far f moves, *per unit of nudge*:

```text
x^2 at 3, nudge 1.0  : up by 7.000000, ratio 7.000
x^2 at 3, nudge 0.1  : up by 0.610000, ratio 6.100
x^2 at 3, nudge 0.01 : up by 0.060100, ratio 6.010
x^2 at 3, nudge 0.001: up by 0.006001, ratio 6.001
```

The ratio depends on the size of the nudge, because the curve bends away as you move. But look where the ratios are going: 7, 6.1, 6.01, 6.001. As the nudge shrinks they settle on **6**.

That number is the **derivative** of f at 3. It is the slope of the curve at that one point: the slope of the line you would see if you zoomed in until the curve looked straight.

In symbols, with h for the nudge:

$$f'(x) = \frac{f(x + h) - f(x)}{h} \quad \text{as } h \text{ shrinks towards } 0$$

$$f'(x)$$ is read "f prime of x". The same thing is also written $$\frac{df}{dx}$$, "d f d x", which is a picture of the definition: a small change in f over the small change in x that caused it.

Hold on to the nudging version. Whenever a derivative comes from a formula, you can check it with a nudge, and you should.

### Step 2: Read the sign and the size

- **Slope +6**: turning the dial up raises the error, steeply. Turn it down.
- **Slope −0.1**: turning it up lowers the error, gently. Turn it up, and expect little.
- **Slope 0**: a small nudge changes nothing. The ground is flat here, which may be the bottom of a valley.

So the derivative answers both questions from the start: which way, and whether it is worth bothering.

### Step 3: Why 6? The algebra, once

Measuring is slow, and a formula would save the work. For $$x^2$$ you can find it with school algebra. Nudge x by h and expand the bracket:

$$(x + h)^2 = x^2 + 2xh + h^2$$

Take away the starting value $$x^2$$ and the change is $$2xh + h^2$$. Divide by the nudge h and you have $$2x + h$$. Now let h shrink to nothing. What is left is

$$2x$$

At x = 3 that is 6. Compare it with the table: at a nudge of 0.1 the ratio was 6.1, exactly $$2x + h$$.

Notice what happened. The derivative came out as a *function*, $$2x$$. It gives the slope at every point at once: 6 at 3, 20 at 10, −4 at −2, and 0 at the bottom of the curve.

### Step 4: The short list

The same reasoning, done once for each basic function by somebody else, gives a table. This is nearly all of it that the track needs. (The next page borrows one more: the slope of $$\sin x$$ is $$\cos x$$.)

| Function | Slope | Why it makes sense |
| --- | --- | --- |
| a constant, such as 5 | 0 | It never moves |
| $$3x + 1$$ | 3 | A line has one slope. The + 1 lifts it without tilting it |
| $$x^2$$ | $$2x$$ | Step 3 |
| $$x^n$$ | $$n\,x^{n-1}$$ | n copies of x each take their turn at being nudged |
| $$e^x$$ | $$e^x$$ | The property that makes e special: its steepness equals its height |
| $$\ln x$$ | $$1/x$$ | The curve flattens: going from 1 to 2 is a doubling, from 100 to 101 is 1% |
| $$\max(0, x)$$ | 0 below zero, 1 above | Flat on the left, a 45-degree line on the right |

The slope of $$\ln x$$ deserves a second look, because the loss of most classifiers is a log. When a probability is 0.01 the slope of its log is 100. When it is 0.99 the slope is about 1. So the loss pushes hard when the model gave the right answer almost no chance, and gently when it is nearly there. The learning signal is built into the shape of the logarithm.

### Step 5: Combine them

Three rules turn the short list into a slope for almost anything.

**Multiples and sums go straight through.** The slope of $$3x^2$$ is 3 times the slope of $$x^2$$. The slope of a sum is the sum of the slopes. So the slope of an average loss is the average of the slopes, which is why you can compute gradients one example at a time and average them.

**Products take turns.** Picture a rectangle with sides u and v. Its area is u × v. Make u slightly longer and you gain a strip as tall as v. Make v slightly longer and you gain a strip as wide as u. If both depend on x, both strips count:

$$(uv)' = u'v + uv'$$

**Pipelines multiply.** This is the important one, and it gets its own step.

### Step 6: The chain rule

What is the slope of $$(3x + 1)^2$$? It is a pipeline of two machines. The first computes $$u = 3x + 1$$. The second computes $$u^2$$.

Nudge x by a hair. The first machine has slope 3, so u moves *three times* as far. The second has slope 2u, so the output moves 2u times as far as u did. Overall, the two factors multiply:

$$\frac{dy}{dx} = \frac{dy}{du} \times \frac{du}{dx} = 2(3x + 1) \times 3$$

At x = 2, u is 7 and the slope is 14 × 3 = 42.

This is the **chain rule**: the slope of a pipeline is the product of the slopes of its stages. Think of gears. If the first turns the second three times as fast, and the second turns the third fourteen times as fast, the ratios multiply. A neural network is a very long pipeline, and training one is this rule applied over and over.

### Step 7: Use it: the slope of the sigmoid

The sigmoid function turns any number into one between 0 and 1. [Logistic Regression](/ai/ml/logistic-regression/) uses it to turn a score into a probability:

$$s(x) = \frac{1}{1 + e^{-x}}$$

It is a pipeline: x goes to $$u = 1 + e^{-x}$$, then to $$1/u$$. The first stage has slope $$-e^{-x}$$ (the minus comes from the −x). The second, $$u^{-1}$$, has slope $$-u^{-2}$$ by the power rule. Multiply them, and the two minus signs cancel:

$$s'(x) = \frac{e^{-x}}{(1 + e^{-x})^2} = s(x)\,(1 - s(x))$$

For the second step, write $$1 - s(x)$$ as one fraction: $$1 - \frac{1}{1 + e^{-x}} = \frac{e^{-x}}{1 + e^{-x}}$$. Times $$s(x)$$, that is the form in the middle. The last form is the one to remember. Once you have the output s, the slope costs one multiplication.

It also contains a warning:

```text
slope of the sigmoid: at 0: 0.2500, at 2: 0.1050, at 5: 0.0066, at 10: 0.0000
```

The slope is never more than a quarter, and far from the middle it is almost nothing. Put ten sigmoids in a row and, by the chain rule, the slope of the whole pipeline is at most $$0.25^{10}$$, about one millionth. No learning signal survives that. It is why modern networks use $$\max(0, x)$$, whose slope is exactly 1 wherever it is switched on, or a smooth relative of it.

### Step 8: Flat spots are where the answers are

At the bottom of a valley the ground is level. So **at a minimum the slope is zero.** For $$(x - 3)^2 + 2$$:

```text
slope of (x - 3)^2 + 2: at 1: -4.0, at 2: -2.0, at 3: +0.0, at 4: +2.0
```

Negative before 3, so go right. Positive after 3, so go left. Zero at 3, so stop.

For a simple function you can use this to jump straight to the answer: write down the slope, set it to zero, solve. $$2(x - 3) = 0$$ gives x = 3. For a network with millions of dials the equation cannot be solved, and you have to walk downhill instead ([Gradient Descent](/ai/math/gradient-descent/)).

A zero slope does not *guarantee* a minimum. The top of a hill is flat too, and so is a plateau.

## What people get wrong

- **"You need a calculus course to understand this."** You need "nudge the input, watch the output". The rules are shortcuts for that, and this track uses about seven of them.
- **"The derivative is a number."** At one point it is. Over the whole curve it is another function, which gives the slope wherever you stand.
- **"A large slope means a large error."** It means the error is *sensitive* here. The error can be huge on a flat plateau and small on a steep slope.
- **"A zero slope means you have found the answer."** It means the ground is flat here. That could be a minimum, a maximum or a plateau.
- **"A smaller nudge is always more accurate."** Down to a point. Shrink it to 10⁻¹³ or so and the computer's rounding swamps the tiny difference you are trying to measure.
- **"The slope of a product is the product of the slopes."** No, products take turns. It is *pipelines* whose slopes multiply.

## Try it yourself

{% include viz.html type="slope-explorer" title="The slope of a curve" %}

The green line is the true slope at the point. The dashed line is the estimate from a nudge.

1. On x², set x to 1.5 and shrink the nudge. Watch the dashed line close in on the green one.
2. Switch to eˣ and move x about. Compare the slope with the height of the curve.
3. On the sigmoid, find where the slope is largest. Then go to the far right and read the slope there. (The curve drawn is sigmoid(2x). By the chain rule the 2 doubles every slope, so the largest is 0.5 and not 0.25.)
4. On max(0, x), what is the slope just left and just right of 0? What would you say it is *at* 0?

## Build it by hand

**What you will have at the end.** A function that measures the slope of anything you can run, and a table that uses it to check every rule on this page.

**Before you start.** [Exponentials and Logarithms](/ai/math/exponentials-and-logarithms/). Python only, no libraries.

### Build 1: The slope function

```python
def slope(f, x: float, h: float = 1e-6) -> float:
    """Nudge x a little each way and see how much f moves, per unit of nudge."""
    return (f(x + h) - f(x - h)) / (2 * h)
```

This nudges x both ways and divides by the distance between the two points. Using both sides, the **central difference**, is far more accurate than nudging one way, because the curve's bend affects both sides equally and cancels. This small function is the referee for every slope you will derive in this track.

### Build 2: Watch the ratio settle

```python
for h in (1.0, 0.1, 0.01, 0.001):
    print(f"x^2 at 3, nudge {h:<5}: up by {(3 + h) ** 2 - 9:.6f}, ratio {((3 + h) ** 2 - 9) / h:.3f}")
```

`9` is the value at the starting point. The last column is the ratio from Step 1.

### Build 3: Two functions of our own

```python
def relu(x: float) -> float:
    return max(0.0, x)

def sigmoid(x: float) -> float:
    return 1 / (1 + math.exp(-x))
```

The rest come from Python's `math` module. One of them is new: `tanh` is the sigmoid stretched to run from −1 to 1, $$\tanh(x) = 2\,s(2x) - 1$$. The recurrent networks of this track use it.

### Build 4: Write the rules down

Each row has a name, the function itself, and the slope that the rule gives for it.

```python
# name, the function, and the slope that the rule gives for it.
RULES = [
    ("5", lambda x: 5.0, lambda x: 0.0),
    ("3x + 1", lambda x: 3 * x + 1, lambda x: 3.0),
    ("x^2", lambda x: x ** 2, lambda x: 2 * x),
    ("x^3", lambda x: x ** 3, lambda x: 3 * x ** 2),
    ("e^x", math.exp, math.exp),
    ("ln x", math.log, lambda x: 1 / x),
    ("max(0, x)", relu, lambda x: 1.0 if x > 0 else 0.0),
    ("sigmoid(x)", sigmoid, lambda x: sigmoid(x) * (1 - sigmoid(x))),
    ("tanh(x)", math.tanh, lambda x: 1 - math.tanh(x) ** 2),
    ("x^2 * e^x", lambda x: x ** 2 * math.exp(x), lambda x: 2 * x * math.exp(x) + x ** 2 * math.exp(x)),
    ("(3x + 1)^2", lambda x: (3 * x + 1) ** 2, lambda x: 2 * (3 * x + 1) * 3),
]
```

The last two rows use the combining rules: the product rule for `x^2 * e^x` and the chain rule for `(3x + 1)^2`.

### Build 5: Check every one

```python
x = 2.0
print(f"{'at x = 2':12s} {'rule':>9s} {'nudge':>9s}")
for name, f, rule in RULES:
    print(f"{name:12s} {rule(x):9.4f} {slope(f, x):9.4f}")
```

One column comes from algebra and the other from nudging. If you typed a rule wrongly, its row will disagree.

### Build 6: Flat regions and flat bottoms

```python
print("slope of the sigmoid:", ", ".join(f"at {x}: {slope(sigmoid, x):.4f}" for x in (0, 2, 5, 10)))
```

```python
f = lambda x: (x - 3) ** 2 + 2
print("slope of (x - 3)^2 + 2:", ", ".join(f"at {x}: {slope(f, x):+.1f}" for x in (1, 2, 3, 4)))
```

The first shows the learning signal of a sigmoid dying away. The second shows the slope changing sign as you cross a minimum.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
x^2 at 3, nudge 1.0  : up by 7.000000, ratio 7.000
x^2 at 3, nudge 0.1  : up by 0.610000, ratio 6.100
x^2 at 3, nudge 0.01 : up by 0.060100, ratio 6.010
x^2 at 3, nudge 0.001: up by 0.006001, ratio 6.001
at x = 2          rule     nudge
5               0.0000    0.0000
3x + 1          3.0000    3.0000
x^2             4.0000    4.0000
x^3            12.0000   12.0000
e^x             7.3891    7.3891
ln x            0.5000    0.5000
max(0, x)       1.0000    1.0000
sigmoid(x)      0.1050    0.1050
tanh(x)         0.0707    0.0707
x^2 * e^x      59.1124   59.1124
(3x + 1)^2     42.0000   42.0000
slope of the sigmoid: at 0: 0.2500, at 2: 0.1050, at 5: 0.0066, at 10: 0.0000
slope of (x - 3)^2 + 2: at 1: -4.0, at 2: -2.0, at 3: +0.0, at 4: +2.0
```

The two columns must match in all eleven rows.

**Break it on purpose.** In the `sigmoid(x)` row, change the rule to `sigmoid(x)`, dropping the `(1 - sigmoid(x))`, and run it again. One line changes:

```text
sigmoid(x)      0.8808    0.1050
```

The rule says 0.88 and the nudge says 0.105. A network trained with that wrong slope would still run and might even learn a little, so you would never see an error message. This comparison is how you find out.

### Take it further

- Add `1 / x` to the table. Use the power rule with n = −1.
- Derive the slope of `x^3` as in Step 3, by expanding $$(x + h)^3$$.
- Call `slope(math.exp, 1.0, h)` with h from 1e-1 down to 1e-15 and print the error each time. It falls and then rises again. Why?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
slope(f, x):
    h = a very small number
    return (f(x + h) - f(x - h)) / (2 * h)

slope of a sum u + v:         u' + v'
slope of a product u * v:     u' * v + u * v'
slope of a pipeline g(f(x)):  g'(f(x)) * f'(x)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Derivatives of one input: measure a slope, then check every rule against the measurement."""
import math

def slope(f, x: float, h: float = 1e-6) -> float:
    """Nudge x a little each way and see how much f moves, per unit of nudge."""
    return (f(x + h) - f(x - h)) / (2 * h)

def relu(x: float) -> float:
    return max(0.0, x)

def sigmoid(x: float) -> float:
    return 1 / (1 + math.exp(-x))

# name, the function, and the slope that the rule gives for it.
RULES = [
    ("5", lambda x: 5.0, lambda x: 0.0),
    ("3x + 1", lambda x: 3 * x + 1, lambda x: 3.0),
    ("x^2", lambda x: x ** 2, lambda x: 2 * x),
    ("x^3", lambda x: x ** 3, lambda x: 3 * x ** 2),
    ("e^x", math.exp, math.exp),
    ("ln x", math.log, lambda x: 1 / x),
    ("max(0, x)", relu, lambda x: 1.0 if x > 0 else 0.0),
    ("sigmoid(x)", sigmoid, lambda x: sigmoid(x) * (1 - sigmoid(x))),
    ("tanh(x)", math.tanh, lambda x: 1 - math.tanh(x) ** 2),
    ("x^2 * e^x", lambda x: x ** 2 * math.exp(x), lambda x: 2 * x * math.exp(x) + x ** 2 * math.exp(x)),
    ("(3x + 1)^2", lambda x: (3 * x + 1) ** 2, lambda x: 2 * (3 * x + 1) * 3),
]

def main() -> None:
    for h in (1.0, 0.1, 0.01, 0.001):
        print(f"x^2 at 3, nudge {h:<5}: up by {(3 + h) ** 2 - 9:.6f}, ratio {((3 + h) ** 2 - 9) / h:.3f}")

    x = 2.0
    print(f"{'at x = 2':12s} {'rule':>9s} {'nudge':>9s}")
    for name, f, rule in RULES:
        print(f"{name:12s} {rule(x):9.4f} {slope(f, x):9.4f}")

    print("slope of the sigmoid:", ", ".join(f"at {x}: {slope(sigmoid, x):.4f}" for x in (0, 2, 5, 10)))

    f = lambda x: (x - 3) ** 2 + 2
    print("slope of (x - 3)^2 + 2:", ", ".join(f"at {x}: {slope(f, x):+.1f}" for x in (1, 2, 3, 4)))

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
x^2 at 3, nudge 1.0  : up by 7.000000, ratio 7.000
x^2 at 3, nudge 0.1  : up by 0.610000, ratio 6.100
x^2 at 3, nudge 0.01 : up by 0.060100, ratio 6.010
x^2 at 3, nudge 0.001: up by 0.006001, ratio 6.001
at x = 2          rule     nudge
5               0.0000    0.0000
3x + 1          3.0000    3.0000
x^2             4.0000    4.0000
x^3            12.0000   12.0000
e^x             7.3891    7.3891
ln x            0.5000    0.5000
max(0, x)       1.0000    1.0000
sigmoid(x)      0.1050    0.1050
tanh(x)         0.0707    0.0707
x^2 * e^x      59.1124   59.1124
(3x + 1)^2     42.0000   42.0000
slope of the sigmoid: at 0: 0.2500, at 2: 0.1050, at 5: 0.0066, at 10: 0.0000
slope of (x - 3)^2 + 2: at 1: -4.0, at 2: -2.0, at 3: +0.0, at 4: +2.0
```

The first block shows the ratio settling on 6. The table confirms eleven slope rules against direct measurement. The last two lines show the sigmoid going flat and the sign of a slope flipping at a minimum.

## Where it shows up

- **Nearly every learning algorithm** on this track after [Linear Regression](/ai/ml/linear-regression/) follows slopes. Decision trees and k-means do without.
- **Automatic differentiation** in PyTorch and JAX is a table like Build 4 plus the chain rule ([Build an Autograd Engine](/ai/neural-networks/autograd/) makes a small one).
- **The choice of activation function** is a choice of slope: the sigmoid's fades, ReLU's does not ([From Perceptron to Neural Network](/ai/neural-networks/perceptron-to-mlp/)).
- **Gradient checking** is how anyone who writes a backward pass by hand knows it is right ([LSTM and GRU](/ai/neural-networks/lstm-and-gru/)).

## Limits

- A slope is local. It describes the ground under your feet and says nothing about the next valley.
- Jumps have no useful slope. A rule such as "output 1 if x is positive, otherwise 0" is flat everywhere except at the jump, so it gives no hint which way to go. That is why neural networks avoid it.
- At a corner, such as max(0, x) at exactly 0, there are two candidate slopes. Software picks one, usually 0, and it makes no difference in practice.

## Check yourself

<details class="check">
<summary>The slope of the loss for a weight is −2. Should you increase or decrease the weight?</summary>
<p>Increase it. A negative slope means the loss falls as the weight rises.</p>
</details>

<details class="check">
<summary>What is the slope of <code>5x² + 3x + 7</code> at x = 2?</summary>
<p>Term by term, the slope is <code>10x + 3 + 0</code>. At 2 that is 23.</p>
</details>

<details class="check">
<summary>What is the slope of <code>e^(4x)</code>?</summary>
<p>A pipeline: 4x has slope 4, and the exponential's slope is itself. So the slope is <code>4 e^(4x)</code>.</p>
</details>

<details class="check">
<summary>A loss is <code>−ln p</code>. What is its slope at p = 0.5 and at p = 0.01, and what does the difference do for learning?</summary>
<p>The slope is −1/p: −2 at 0.5 and −100 at 0.01. The worse the model did, the harder it is pushed to raise p.</p>
</details>

<details class="check">
<summary>Three stages in a row each have slope 0.5. What is the slope end to end, and what would fifty such stages give?</summary>
<p>0.125 for three. For fifty, 0.5⁵⁰, about 10⁻¹⁵: a nudge at the start has no measurable effect at the end. This is the vanishing gradient.</p>
</details>
