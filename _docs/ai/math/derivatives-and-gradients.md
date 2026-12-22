---
title: "Derivatives and Gradients"
description: "A derivative answers \"if I nudge this input, how much does the output move?\" A gradient asks that for every input at once, and the chain rule carries the answer through a pipeline."
level: Beginner
time: 15 min
prereqs:
  - /ai/math/numpy/
next:
  - /ai/math/gradient-descent/
  - /ai/neural-networks/backpropagation/
---

## The problem

Picture a machine with a million dials and one gauge. The gauge reads "error", and you want it lower.

You could try each dial in turn: nudge it, look at the gauge, and keep the nudge if the error fell. That is a million experiments to make one round of improvements, and a model needs many thousands of rounds. It would never finish.

What you want is something much stronger. For every dial *at once*: which way should it turn, and how much does it matter? With that, you can adjust all million dials together, in one go.

That list of answers is called a gradient. Training every model on this track comes down to computing one and following it. This page is about what it is and why it can be computed.

## Building the idea

### Step 1: A derivative is a slope you can measure by nudging

Start with one dial. Take the function `f(x) = x²`, and stand at `x = 3`, where `f` is 9.

Nudge `x` up by a tiny amount, to 3.001. Now `f` is 9.006. The input moved by 0.001 and the output moved by 0.006: six times as far. That ratio, 6, is the **derivative** of `f` at 3. It is the slope of the curve at that point.

You needed no formula. "Change in output divided by change in input, for a tiny change" is the whole definition, and you can measure it for any function you can run. Calculus is a set of shortcuts that give the answer without nudging. For `x²` the shortcut is `2x`, which at 3 gives 6.

Hold on to the nudging version. Throughout this track, whenever a derivative comes from a formula, you can check it with a nudge, and you should.

### Step 2: The sign says which way, the size says how much

A derivative carries two pieces of information.

- **Slope +6**: raising `x` raises `f`, steeply. To lower `f`, turn `x` down.
- **Slope −0.1**: raising `x` lowers `f`, gently. Turn `x` up, and expect little.
- **Slope 0**: a nudge either way changes nothing. You are on a flat spot, which may be the bottom of a valley.

That is exactly what the dial problem asked for: which way, and how much it matters.

### Step 3: With many inputs, take one slope per input

Now two dials. Suppose the error depends on `w` and `b`:

```text
loss = (w − 3)² + 2 × (b + 1)²
```

Stand at `w = 0`, `b = 0`, where the loss is 11. Nudge `w` alone, holding `b` still, and measure the slope: −6. Nudge `b` alone: +4.

The list of slopes, `(−6, 4)`, is the **gradient**. Read it dial by dial. Raising `w` lowers the loss, strongly. Raising `b` raises it. So to reduce the loss, turn `w` up and `b` down, and `w` matters somewhat more.

The gradient is a vector, and it has a geometric meaning: it points in the direction in which the loss rises fastest. Walk the opposite way and you go downhill as steeply as possible. Doing that repeatedly is [Gradient Descent](/ai/math/gradient-descent/).

With a million dials the gradient has a million entries, and the reading is the same: one slope per dial, each saying which way and how much.

### Step 4: The chain rule: slopes multiply through a pipeline

Real models are pipelines. An input goes through one function, whose output goes through another, and another. How does a nudge at the start affect the end?

Take two stages. `f` triples its input and adds one: its slope is 3. Its output feeds `g`, a sine, whose slope at that point happens to be −0.80. Nudge the input by a tiny amount. The middle value moves three times as far. The output then moves −0.80 times as far as *that*. Overall, `3 × −0.80 = −2.40`.

```text
chain rule: -2.4034  nudge: -2.4034
```

This is the **chain rule**: the slope of a pipeline is the product of the slopes of its stages. Think of a train of gears. If the first turns the second three times as fast, and the second turns the third at 0.8 of its own speed in reverse, the ratios multiply.

A neural network is a very long pipeline. [Backpropagation](/ai/neural-networks/backpropagation/) is this rule, applied once per gear, in an order that gets every dial's slope in a single pass. That is what makes the million-dial problem solvable.

One consequence to remember. Multiply many slopes smaller than 1 and the product becomes tiny: fifty stages of 0.5 give about 10⁻¹⁵. A nudge at the start then has no measurable effect on the end. That fact shapes the design of every deep network.

### Step 5: You never do this by hand

Nobody differentiates a neural network on paper. Software does it automatically, exactly, for any computation you write.

What you need is the picture: every number inside a model has a slope attached to it, which says how the error would change if that number moved a little. Training is the business of reading those slopes and moving the numbers accordingly.

## What people get wrong

- **"You need calculus to understand this."** You need "nudge the input, watch the output". The formulas are shortcuts for that.
- **"The gradient points to the lowest point."** It points *uphill*, in the locally steepest direction. Its opposite points downhill from where you stand, which need not be towards the bottom.
- **"A zero gradient means you have found the answer."** It means the ground is flat here. That could be a minimum, a maximum, or a plateau far from any answer.
- **"A large gradient means a large error."** It means the error is *sensitive* here. The error can be huge on a flat plateau and small on a steep slope.
- **"The gradient tells you how far to move."** It tells you the direction and the local steepness. How far to step is a separate decision.
- **"The formula is always right."** The formula is whatever you typed. A nudge is how you find out whether you typed it correctly.

## Try it yourself

{% include viz.html type="slope-explorer" %}

**Curve** mode draws a function, a point on it, its tangent (green) and a nudge estimate of the slope (dashed). **Two dials** is a contour map of the bowl from the program below: each ring joins points with the same loss. **Pipeline** runs the chain rule through two boxes.

1. On each curve, find a point where the slope is zero. What is special about those points?
2. Shrink the nudge size and watch the dashed line close in on the tangent.
3. On the contour map, click a few points. The arrow always crosses the contour line at a right angle. Why must it?
4. In the pipeline, change `x` and predict the final slope before you step backward.

## Build it by hand

**What you will have at the end.** A function that measures any slope by nudging, and a hand-computed gradient and chain rule that it confirms.

### Build 1: Measure a slope by nudging

A **derivative** answers one question: if I increase the input a tiny bit, how much does the output change, per unit of input? You can measure that without any calculus.

```python
def slope(f, x: float, h: float = 1e-6) -> float:
    """Nudge x a little each way and see how much f moves."""
    return (f(x + h) - f(x - h)) / (2 * h)
```

Move `x` a hair to the right and a hair to the left, and divide the change in output by the distance between the two points. Using both sides (the **central difference**) is more accurate than nudging one way. This six-line function is the referee for every gradient you will derive by hand in this track.

### Build 2: A loss with two inputs

Models have many adjustable numbers, not one. Here is a bowl-shaped function of two inputs, and its slope in each direction worked out by hand.

```python
def loss(w: float, b: float) -> float:
    """A bowl with its lowest point at w=3, b=-1."""
    return (w - 3) ** 2 + 2 * (b + 1) ** 2

def gradient(w: float, b: float) -> tuple[float, float]:
    """One slope per input: how the loss changes if only that input moves."""
    return 2 * (w - 3), 4 * (b + 1)
```

A **gradient** is the list of slopes, one per input, each measured while holding the others still. For `(w - 3) ** 2` the slope in `w` is `2 * (w - 3)`; the `b` term does not involve `w`, so it contributes nothing. The gradient points in the direction in which the loss rises fastest.

### Build 3: Check the hand-derived gradient

Never trust a derivative you worked out on paper until the nudge test agrees.

```python
# 1. A derivative is a slope. x**2 has slope 2x.
print(f"slope of x^2 at 3: {slope(lambda x: x * x, 3.0):.3f}")   # 6.000

# 2. A gradient is one slope per input. It points uphill.
gw, gb = gradient(0.0, 0.0)
print(f"gradient at (0, 0): ({gw:.1f}, {gb:.1f})")              # (-6.0, 4.0)
nw = slope(lambda w: loss(w, 0.0), 0.0)
nb = slope(lambda b: loss(0.0, b), 0.0)
print(f"by nudging:         ({nw:.1f}, {nb:.1f})")
```

At (0, 0) the formula says (-6, 4): raising `w` lowers the loss, raising `b` raises it. Nudging one input at a time gives the same pair. Deriving a formula and confirming it numerically is called a **gradient check**.

### Build 4: The chain rule

Real models are pipelines: the output of one function feeds the next. The **chain rule** says the slope of the whole pipeline is the product of the slopes of its stages.

```python
# 3. Chain rule: slopes multiply through a pipeline y = g(f(x)).
f = lambda x: 3 * x + 1          # slope 3
g = lambda u: math.sin(u)        # slope cos(u)
x = 0.5
by_rule = math.cos(f(x)) * 3
by_nudge = slope(lambda t: g(f(t)), x)
print(f"chain rule: {by_rule:.4f}  nudge: {by_nudge:.4f}")
```

`f` triples its input, so its slope is 3. `g` is a sine, whose slope at `u` is `cos(u)`. The pipeline's slope is `cos(f(x)) * 3`: the outer slope, evaluated at what the inner function produced, times the inner slope. Backpropagation ([Backpropagation](/ai/neural-networks/backpropagation/)) is this rule applied thousands of times.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
slope of x^2 at 3: 6.000
gradient at (0, 0): (-6.0, 4.0)
by nudging:         (-6.0, 4.0)
chain rule: -2.4034  nudge: -2.4034
```

The pairs must match: `gradient at (0, 0)` against `by nudging`, and `chain rule` against `nudge`.

**Break it on purpose.** Change `return 2 * (w - 3), 4 * (b + 1)` to `return 2 * (w - 3), 2 * (b + 1)` and run it again. These lines change:

```text
gradient at (0, 0): (-6.0, 2.0)
```

The "by nudging" line still says 4.0 for `b` and the formula now says 2.0. That disagreement is how you catch a wrong derivative, here a forgotten factor of 2 from the `2 * (b + 1) ** 2` term.

### Take it further

- Add a third input to `loss`, derive its slope, and check it by nudging.
- Make `h` in `slope` much larger (0.5) and much smaller (1e-13) and watch the answer degrade both ways. Why does a tiny `h` hurt?
- Write `numeric_gradient(f, point)` that takes a function of a list of inputs and returns all the slopes. You will reuse it to check backpropagation.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
slope(f, x):
    h = a very small number
    return (f(x + h) - f(x - h)) / (2 * h)

gradient(f, inputs):
    for each input i:
        g[i] = slope of f when only input i is nudged
    return g

chain_rule(slope_of_outer, slope_of_inner):
    return slope_of_outer * slope_of_inner
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Derivatives, gradients and the chain rule, checked by nudging inputs."""
import math

def slope(f, x: float, h: float = 1e-6) -> float:
    """Nudge x a little each way and see how much f moves."""
    return (f(x + h) - f(x - h)) / (2 * h)

def loss(w: float, b: float) -> float:
    """A bowl with its lowest point at w=3, b=-1."""
    return (w - 3) ** 2 + 2 * (b + 1) ** 2

def gradient(w: float, b: float) -> tuple[float, float]:
    """One slope per input: how the loss changes if only that input moves."""
    return 2 * (w - 3), 4 * (b + 1)

def main() -> None:
    # 1. A derivative is a slope. x**2 has slope 2x.
    print(f"slope of x^2 at 3: {slope(lambda x: x * x, 3.0):.3f}")   # 6.000

    # 2. A gradient is one slope per input. It points uphill.
    gw, gb = gradient(0.0, 0.0)
    print(f"gradient at (0, 0): ({gw:.1f}, {gb:.1f})")              # (-6.0, 4.0)
    nw = slope(lambda w: loss(w, 0.0), 0.0)
    nb = slope(lambda b: loss(0.0, b), 0.0)
    print(f"by nudging:         ({nw:.1f}, {nb:.1f})")

    # 3. Chain rule: slopes multiply through a pipeline y = g(f(x)).
    f = lambda x: 3 * x + 1          # slope 3
    g = lambda u: math.sin(u)        # slope cos(u)
    x = 0.5
    by_rule = math.cos(f(x)) * 3
    by_nudge = slope(lambda t: g(f(t)), x)
    print(f"chain rule: {by_rule:.4f}  nudge: {by_nudge:.4f}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
slope of x^2 at 3: 6.000
gradient at (0, 0): (-6.0, 4.0)
by nudging:         (-6.0, 4.0)
chain rule: -2.4034  nudge: -2.4034
```

Each line checks a fact from above by nudging. The slope of `x²` at 3 is 6. The gradient of the bowl at `(0, 0)` is `(-6, 4)`, worked out by hand and confirmed by nudging each input alone. And the chain-rule answer for `sin(3x + 1)` at 0.5 matches a direct nudge to four decimal places. When you write a gradient by hand later in the track, this nudge test is how you will know it is right.

## Where it shows up

- **Training anything.** Every learning algorithm on this track after [Linear Regression](/ai/ml/linear-regression/) computes a gradient and steps against it.
- **Automatic differentiation** in PyTorch, JAX and TensorFlow is the chain rule run by the framework ([Backpropagation](/ai/neural-networks/backpropagation/) builds a tiny one).
- **Sensitivity analysis and saliency maps:** "which input pixels would change the output most?" is a gradient with respect to the input.

## Limits

- A gradient is local. It tells you about the slope under your feet, not about the valley on the other side of the hill.
- Flat regions give gradients near zero, so learning stalls even when the answer is still wrong. This is the vanishing-gradient problem of [Recurrent Networks](/ai/neural-networks/recurrent-networks/).
- Functions with jumps (a step function) have no useful slope. [From Perceptron to Neural Network](/ai/neural-networks/perceptron-to-mlp/) shows why this forced neural networks to switch to smooth activations.

## Check yourself

<details class="check">
<summary>The slope of the loss with respect to a weight is −2. Should you increase or decrease the weight?</summary>
<p>Increase it. A negative slope means the loss falls as the weight rises.</p>
</details>

<details class="check">
<summary>For <code>loss = (w − 3)² + 2 × (b + 1)²</code>, what is the gradient at <code>w = 3, b = −1</code>, and what does that tell you?</summary>
<p><code>(0, 0)</code>. Both slopes vanish, and since both squared terms are zero there, the loss is 0: this is the bottom of the bowl.</p>
</details>

<details class="check">
<summary>A pipeline has three stages with slopes 0.5, 0.5 and 0.5. What is the slope end to end, and what happens with 50 such stages?</summary>
<p>0.125 for three. For fifty, 0.5⁵⁰, about 10⁻¹⁵: a nudge at the start has no measurable effect at the end. This is the vanishing gradient.</p>
</details>

<details class="check">
<summary>Why estimate a slope by nudging when you have a formula?</summary>
<p>To check the formula. If the two disagree, the derivative was worked out or typed wrongly, and a wrong gradient often still half-works, which makes it very hard to spot otherwise.</p>
</details>

<details class="check">
<summary>The gradient at your position is <code>(0.001, −50)</code>. Which dial matters right now?</summary>
<p>The second. A small change to it moves the loss fifty thousand times as much as the same change to the first. Raise it to lower the loss.</p>
</details>
