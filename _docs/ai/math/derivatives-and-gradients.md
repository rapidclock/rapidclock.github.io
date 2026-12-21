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

You have a machine with a million dials and one gauge that reads "error". You want the error lower. Trying each dial in turn, a million tries per improvement, is hopeless. You need to know, for every dial at once, which way to turn it and how much it matters. That is what a gradient gives you.

## Building the idea

### Step 1: A derivative is a slope you can measure by nudging

Take `f(x) = x²` at `x = 3`. Nudge `x` to 3.001; `f` moves from 9 to 9.006. Output moved six times as far as the input: the slope is 6. No formula needed, just "change in output divided by change in input, for a tiny change". Calculus is the shortcut that gives the answer (`2x`) without nudging.

### Step 2: The sign says which way, the size says how much

Slope +6: raising `x` raises `f`, strongly. Slope −0.1: raising `x` lowers `f`, weakly. Slope 0: you are at a flat spot, possibly the bottom.

### Step 3: With many inputs, take one slope per input

For `loss(w, b)`, nudge `w` alone and record the slope, then `b` alone. The list of slopes `(−6, 4)` is the **gradient**. It is a vector, and it points in the direction that increases the loss fastest. Walk the opposite way to go downhill. ([Gradient Descent](/ai/math/gradient-descent/) does the walking.)

### Step 4: The chain rule: slopes multiply through a pipeline

If `x` feeds `f`, and `f`'s output feeds `g`, then nudging `x` moves `f`'s output by "slope of f", and that moves `g`'s output by "slope of g". The total effect is the product. A gear train is the right picture: gear ratios multiply. A neural network is a long pipeline, and backpropagation ([Backpropagation](/ai/neural-networks/backpropagation/)) is this rule applied carefully, once per gear.

### Step 5: You never do this by hand

Software differentiates for you. What you need is the picture: every number in a model has a slope attached that says how the error would change if that number moved.

## Try it yourself

TODO-TRY slope-explorer

<!--SPEC
Stage 640×360, three modes.

- **Curve.** Plot of `f(x)` (select: `x²`, `sin x`, a bumpy curve). A `range` slider moves a point along it; the tangent line is drawn through the point and a panel shows the slope. A second slider, "nudge size", shrinks a secant triangle (rise over run) toward the tangent so the reader sees the nudge estimate converge.
- **Two dials.** A contour map of the bowl from the program (`plot` helper plus `path` contours). Click anywhere (or use two sliders): an arrow shows the gradient (uphill, rose) and its opposite (downhill, teal). Panel shows both partial slopes.
- **Pipeline.** Three boxes `x → [×3 + 1] → [sin] → y` with the value on each wire. Stepping forward fills values left to right; stepping on fills slopes right to left, each labelled with its local slope and the running product.

Things to try: find where the slope is zero on each curve; on the contour map, notice the arrow is always perpendicular to the contour line; in the pipeline, change `x` and predict the final slope before stepping. SPEC-->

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

TODO-INCODE

<!--INCODE
`m2_gradients.py` checks three facts by nudging: the slope of `x²` at 3 is 6,
the gradient of the bowl at `(0, 0)` is `(−6, 4)`, and the chain rule matches
a direct nudge to four decimal places.
INCODE-->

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
<p>Increase it: a negative slope means the loss falls as the weight rises.</p>
</details>

<details class="check">
<summary>A pipeline has three stages with slopes 0.5, 0.5 and 0.5. What is the slope end to end, and what happens with 50 such stages?</summary>
<p>0.125; with 50 stages it is about 10⁻¹⁵, effectively zero. Long chains of small slopes vanish.</p>
</details>

<details class="check">
<summary>Why estimate a slope with <code>(f(x+h) − f(x−h)) / 2h</code> instead of trusting the formula?</summary>
<p>As a test. If your hand-derived gradient disagrees with the nudge estimate, the formula is wrong. Frameworks call this a gradient check.</p>
</details>
