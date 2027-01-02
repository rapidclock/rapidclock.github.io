---
title: "Gradients and the Chain Rule"
description: "With millions of dials, take one slope for each. The gradient says which way is uphill for all of them at once, and the chain rule carries it back through any pipeline, forks included."
level: Beginner
time: 20 min
math: true
prereqs:
  - /ai/math/derivatives/
  - /ai/math/vectors/
next:
  - /ai/math/gradient-descent/
  - /ai/math/gradient-of-a-layer/
  - /ai/neural-networks/how-a-neuron-learns/
---

## The problem

Picture a machine with a million dials and one gauge. The gauge reads "error", and you want it lower.

You could try each dial in turn: nudge it, look at the gauge, and keep the nudge if the error fell. That is a million experiments to make one round of improvements, and a model needs many thousands of rounds. It would never finish.

What you want is something much stronger. For every dial *at once*: which way should it turn, and how much does it matter? With that, you can adjust all million dials together, in one go.

[Derivatives](/ai/math/derivatives/) answered the question for one dial. This page answers it for all of them.

## Building the idea

### Step 1: One slope per dial

Start with two dials. Suppose the error depends on `w` and `b`:

$$L(w, b) = (w - 3)^2 + 2(b + 1)^2$$

Stand at `w = 0`, `b = 0`, where the loss is 11. Ask the one-dial question twice.

**Nudge w alone, holding b still.** As far as `w` is concerned, the second term is a constant, and constants have slope 0. What is left is $$(w - 3)^2$$, a pipeline with slope $$2(w - 3)$$. At 0 that is −6.

**Nudge b alone, holding w still.** Now the first term is the constant. The slope is $$4(b + 1)$$, which is +4.

A slope taken this way, with everything else held still, is called a **partial derivative**, and it gets its own curly d:

$$\frac{\partial L}{\partial w} = 2(w - 3) \qquad \frac{\partial L}{\partial b} = 4(b + 1)$$

Read the first as "the slope of L with respect to w". Nothing new is happening. It is Step 1 of the last page, one input at a time.

### Step 2: The gradient is the list

Put the slopes in a list, `[−6, 4]`. That vector is the **gradient**, written $$\nabla L$$.

Read it dial by dial. Raising `w` lowers the loss, strongly. Raising `b` raises it. So turn `w` up and `b` down, and `w` matters somewhat more. With a million dials the gradient has a million entries, and you read it the same way.

### Step 3: It predicts what any small step will do

You know each slope separately. What happens if you move *both* dials, `w` by 0.01 and `b` by 0.02?

Each dial contributes its slope times its own step, and the contributions add:

$$-6 \times 0.01 + 4 \times 0.02 = +0.02$$

Look at that sum. Multiply matching entries, add them up: it is a **dot product**, of the gradient and the step.

$$\text{change in } L \approx \nabla L \cdot \text{step}$$

```text
predicted change g @ step = +0.0200, real change = +0.0209
```

Close, and not exact. The prediction pretends the ground is a flat sloping sheet, and the real surface curves away slightly. The smaller the step, the better the prediction.

### Step 4: So it points straight uphill

If you may take one step of a fixed length, in which direction should you take it to climb fastest?

Step 3 says the change is a dot product with the gradient. [Vectors](/ai/math/vectors/) says when a dot product is largest: when the two arrows point the same way. So the best direction to climb *is the gradient's own direction*. The program tries eight compass directions with steps of the same length:

```text
step 0.01 at   0 degrees: loss changes by -0.0599
step 0.01 at  45 degrees: loss changes by -0.0140
step 0.01 at  90 degrees: loss changes by +0.0402
step 0.01 at 135 degrees: loss changes by +0.0709
step 0.01 at 180 degrees: loss changes by +0.0601
step 0.01 at 225 degrees: loss changes by +0.0143
step 0.01 at 270 degrees: loss changes by -0.0398
step 0.01 at 315 degrees: loss changes by -0.0706
```

The gradient `[−6, 4]` points at 146 degrees. Of the directions tried, 135 is the nearest, and it climbs most. The exact opposite, 315, descends most. Steps at right angles to the gradient would barely change the loss at all, because their dot product with it is zero.

That is the fact all of training rests on: **to lower the loss fastest, step against the gradient.** Doing it repeatedly is [Gradient Descent](/ai/math/gradient-descent/).

### Step 5: Pipelines, again

Real models are pipelines: an input goes through one function, whose output goes through another. The chain rule from the last page says the slopes multiply.

Take $$u = 3x + 1$$ and $$y = \sin u$$, at x = 0.5. The first stage has slope 3. The sine's slope is the cosine, and at u = 2.5 that is −0.80. Overall:

```text
chain rule: -2.4034, nudge: -2.4034
```

In practice you work from the end backwards. Start with "how does y respond to u?", −0.80. Then pass it back through the earlier stage by multiplying by that stage's slope. The running product is always *the slope of the final output with respect to the place you have reached*. That number is sometimes called the **blame** arriving at that point.

### Step 6: When the path forks, add

One case is left. Suppose x is used twice:

```text
u = 3x      (x goes up here)
v = x²      (and here too)
y = u × v
```

Nudge x and y moves for two reasons: because u moved and because v moved. The two effects simply add.

Take x = 2, so u = 6 and v = 4.

- **Through u.** y responds to u with slope v = 4. u responds to x with slope 3. That route gives 4 × 3 = 12.
- **Through v.** y responds to v with slope u = 6. v responds to x with slope 2x = 4. That route gives 6 × 4 = 24.

The total is 36. Check it by algebra: y is $$3x^3$$, whose slope is $$9x^2$$, which is 36 at x = 2.

So the full chain rule is one sentence. **Multiply slopes along each route, and add up the routes.** In symbols:

$$\frac{dy}{dx} = \frac{\partial y}{\partial u}\frac{du}{dx} + \frac{\partial y}{\partial v}\frac{dv}{dx}$$

Forks are not a special case. In a neural network every neuron feeds every neuron of the next layer, so every number has thousands of routes to the loss. And a sum over routes of a product of two slopes is, once more, a dot product. [The Gradient of a Layer](/ai/math/gradient-of-a-layer/) turns that into one matrix multiplication.

### Step 7: Long pipelines fade or blow up

Multiply many slopes smaller than 1 and the product becomes tiny: fifty stages of 0.5 give about 10⁻¹⁵. A nudge at the start then has no measurable effect on the end, so the early part of the network learns nothing. Slopes larger than 1 explode instead. You met this arithmetic in [Exponentials and Logarithms](/ai/math/exponentials-and-logarithms/), and it shapes the design of every deep network.

### Step 8: You never do this by hand

Nobody differentiates a neural network on paper. Software does it automatically, exactly, for any computation you write.

What you need is the picture. Every number inside a model has a slope attached to it, which says how the error would change if that number moved a little. Training is the business of reading those slopes and moving the numbers accordingly.

## What people get wrong

- **"The gradient points to the lowest point."** It points *uphill*, in the locally steepest direction. Its opposite points downhill from where you stand, which need not be towards the bottom.
- **"A partial derivative is a new kind of derivative."** It is the ordinary one, with every other input frozen.
- **"The gradient tells you how far to move."** It tells you the direction and the local steepness. How far to step is a separate decision.
- **"At a fork, multiply the routes."** Multiply *along* a route and add *across* routes. Forgetting to add is the classic bug in a hand-written backward pass.
- **"A big gradient means a big error."** It means the error is sensitive here. On a plateau the error can be huge and the gradient nearly zero.
- **"The formula is always right."** The formula is whatever you typed. A nudge is how you find out whether you typed it correctly.

## Try it yourself

{% include viz.html type="slope-explorer" mode="dials" title="Gradients and pipelines" %}

**Two dials** is a contour map of the bowl from Step 1. Each ring joins points with the same loss. **Pipeline** runs Step 5.

1. Click a few points on the map. The arrow always crosses the ring at a right angle. Why must it? (Along a ring the loss does not change. What does Step 3 say about such a step?)
2. Find a point where the downhill arrow does *not* point at the bottom. There are many.
3. Switch to **Pipeline**, change `x`, and predict the final slope before you step to it.
4. Find an `x` for which the pipeline's slope is close to 0. Which of the two stages caused it?

## Build it by hand

**What you will have at the end.** A function that measures the whole gradient of anything by nudging, and hand-derived gradients, a pipeline and a fork that it confirms.

**Before you start.** [Derivatives](/ai/math/derivatives/) and [Vectors](/ai/math/vectors/).

### Build 1: A loss with two dials

```python
def loss(p: np.ndarray) -> float:
    """A bowl over two dials, p = [w, b], with its lowest point at w=3, b=-1."""
    w, b = p
    return (w - 3) ** 2 + 2 * (b + 1) ** 2

def gradient(p: np.ndarray) -> np.ndarray:
    """One slope per dial: how the loss changes if only that dial moves."""
    w, b = p
    return np.array([2 * (w - 3), 4 * (b + 1)])
```

`p` holds both dials in one vector, because that is how you will handle a million of them.

### Build 2: Measure a gradient by nudging

```python
def nudge_gradient(f, p: np.ndarray, h: float = 1e-6) -> np.ndarray:
    """Measure every slope by nudging one input and holding the others still."""
    p = p.astype(float)          # in whole numbers the nudge would be rounded away
    g = np.zeros_like(p)
    for i in range(len(p)):
        up, down = p.copy(), p.copy()
        up[i] += h
        down[i] -= h
        g[i] = (f(up) - f(down)) / (2 * h)
    return g
```

For each input, copy the point, nudge only that entry both ways, and measure. Notice the cost: two runs of `f` for every dial. With a million dials that is two million runs for a single gradient. This function is for *checking* gradients, never for training.

### Build 3: Check the hand-derived one

```python
here = np.array([0.0, 0.0])
print("gradient at (0, 0), by rule: ", gradient(here))
print("gradient at (0, 0), by nudge:", np.round(nudge_gradient(loss, here), 4))
```

Deriving a formula and confirming it numerically is called a **gradient check**.

### Build 4: Predict a step

```python
g = gradient(here)
step = np.array([0.01, 0.02])
print(f"predicted change g @ step = {g @ step:+.4f}, real change = {loss(here + step) - loss(here):+.4f}")
```

`g @ step` is the prediction and the subtraction is the truth.

### Build 5: Find the steepest direction

```python
for degrees in range(0, 360, 45):
    t = math.radians(degrees)
    direction = np.array([math.cos(t), math.sin(t)])
    change = loss(here + 0.01 * direction) - loss(here)
    print(f"step 0.01 at {degrees:3d} degrees: loss changes by {change:+.4f}")
angle = math.degrees(math.atan2(g[1], g[0]))
print(f"the gradient points at {angle:.0f} degrees, and its length is {np.linalg.norm(g):.2f}")
```

Each direction is an arrow of length 1, made from its angle's cosine and sine, so every step has the same length. `atan2` turns the gradient back into an angle so you can compare.

### Build 6: A pipeline and a fork

```python
# y = sin(u), u = 3x + 1: slopes multiply along the pipeline.
x = 0.5
by_rule = math.cos(3 * x + 1) * 3
by_nudge = nudge_gradient(lambda v: math.sin(3 * v[0] + 1), np.array([x]))[0]
print(f"chain rule: {by_rule:.4f}, nudge: {by_nudge:.4f}")
```

The outer slope, evaluated at what the inner function produced, times the inner slope.

```python
# y = u * v, where u = 3x and v = x^2 both use x: add the two routes.
x = 2.0
u, v = 3 * x, x ** 2
route_u, route_v = v * 3, u * (2 * x)
by_nudge = nudge_gradient(lambda p: (3 * p[0]) * p[0] ** 2, np.array([x]))[0]
print(f"through u: {route_u:.0f}, through v: {route_v:.0f}, total: {route_u + route_v:.0f}, nudge: {by_nudge:.0f}")
```

Each route is a product. The total is their sum. The nudge knows nothing about routes and gives the same answer.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
gradient at (0, 0), by rule:  [-6.  4.]
gradient at (0, 0), by nudge: [-6.  4.]
predicted change g @ step = +0.0200, real change = +0.0209
step 0.01 at   0 degrees: loss changes by -0.0599
step 0.01 at  45 degrees: loss changes by -0.0140
step 0.01 at  90 degrees: loss changes by +0.0402
step 0.01 at 135 degrees: loss changes by +0.0709
step 0.01 at 180 degrees: loss changes by +0.0601
step 0.01 at 225 degrees: loss changes by +0.0143
step 0.01 at 270 degrees: loss changes by -0.0398
step 0.01 at 315 degrees: loss changes by -0.0706
the gradient points at 146 degrees, and its length is 7.21
chain rule: -2.4034, nudge: -2.4034
through u: 12, through v: 24, total: 36, nudge: 36
```

Every "rule" must agree with its "nudge".

**Break it on purpose.** In `gradient`, change `4 * (b + 1)` to `2 * (b + 1)` and run it again. The first lines become:

```text
gradient at (0, 0), by rule:  [-6.  2.]
gradient at (0, 0), by nudge: [-6.  4.]
predicted change g @ step = -0.0200, real change = +0.0209
```

A forgotten factor of 2, from the `2 * (b + 1) ** 2` term. The nudge disagrees at once. And see the damage: the wrong gradient predicts that the step lowers the loss, when in truth it raises it.

### Take it further

- Add a third dial to `loss`, derive its slope, and check it. Give `here` and `step` a third number too, and take out the compass loop, which knows only two directions. `nudge_gradient` needs no change. Why?
- Make the steepest-direction loop go round in steps of 1 degree and confirm that the winner matches the gradient's own angle.
- Add a third route to the fork: `y = u * v + x`. What should the total be?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
nudge_gradient(f, inputs):
    for each input i:
        g[i] = slope of f when only input i is nudged
    return g

chain rule for y, which depends on x through several routes:
    total = 0
    for each route from x to y:
        total = total + product of the slopes along that route
    return total
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Gradients and the chain rule, every slope checked by nudging one input at a time."""
import math
import numpy as np

def loss(p: np.ndarray) -> float:
    """A bowl over two dials, p = [w, b], with its lowest point at w=3, b=-1."""
    w, b = p
    return (w - 3) ** 2 + 2 * (b + 1) ** 2

def gradient(p: np.ndarray) -> np.ndarray:
    """One slope per dial: how the loss changes if only that dial moves."""
    w, b = p
    return np.array([2 * (w - 3), 4 * (b + 1)])

def nudge_gradient(f, p: np.ndarray, h: float = 1e-6) -> np.ndarray:
    """Measure every slope by nudging one input and holding the others still."""
    p = p.astype(float)          # in whole numbers the nudge would be rounded away
    g = np.zeros_like(p)
    for i in range(len(p)):
        up, down = p.copy(), p.copy()
        up[i] += h
        down[i] -= h
        g[i] = (f(up) - f(down)) / (2 * h)
    return g

def main() -> None:
    here = np.array([0.0, 0.0])
    print("gradient at (0, 0), by rule: ", gradient(here))
    print("gradient at (0, 0), by nudge:", np.round(nudge_gradient(loss, here), 4))

    g = gradient(here)
    step = np.array([0.01, 0.02])
    print(f"predicted change g @ step = {g @ step:+.4f}, real change = {loss(here + step) - loss(here):+.4f}")

    for degrees in range(0, 360, 45):
        t = math.radians(degrees)
        direction = np.array([math.cos(t), math.sin(t)])
        change = loss(here + 0.01 * direction) - loss(here)
        print(f"step 0.01 at {degrees:3d} degrees: loss changes by {change:+.4f}")
    angle = math.degrees(math.atan2(g[1], g[0]))
    print(f"the gradient points at {angle:.0f} degrees, and its length is {np.linalg.norm(g):.2f}")

    # y = sin(u), u = 3x + 1: slopes multiply along the pipeline.
    x = 0.5
    by_rule = math.cos(3 * x + 1) * 3
    by_nudge = nudge_gradient(lambda v: math.sin(3 * v[0] + 1), np.array([x]))[0]
    print(f"chain rule: {by_rule:.4f}, nudge: {by_nudge:.4f}")

    # y = u * v, where u = 3x and v = x^2 both use x: add the two routes.
    x = 2.0
    u, v = 3 * x, x ** 2
    route_u, route_v = v * 3, u * (2 * x)
    by_nudge = nudge_gradient(lambda p: (3 * p[0]) * p[0] ** 2, np.array([x]))[0]
    print(f"through u: {route_u:.0f}, through v: {route_v:.0f}, total: {route_u + route_v:.0f}, nudge: {by_nudge:.0f}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
gradient at (0, 0), by rule:  [-6.  4.]
gradient at (0, 0), by nudge: [-6.  4.]
predicted change g @ step = +0.0200, real change = +0.0209
step 0.01 at   0 degrees: loss changes by -0.0599
step 0.01 at  45 degrees: loss changes by -0.0140
step 0.01 at  90 degrees: loss changes by +0.0402
step 0.01 at 135 degrees: loss changes by +0.0709
step 0.01 at 180 degrees: loss changes by +0.0601
step 0.01 at 225 degrees: loss changes by +0.0143
step 0.01 at 270 degrees: loss changes by -0.0398
step 0.01 at 315 degrees: loss changes by -0.0706
the gradient points at 146 degrees, and its length is 7.21
chain rule: -2.4034, nudge: -2.4034
through u: 12, through v: 24, total: 36, nudge: 36
```

The gradient by rule matches the gradient by nudging. The dot product of gradient and step predicts the real change to within a thousandth. Of eight directions, the steepest climb is the one nearest the gradient and the steepest descent is its opposite. The pipeline and the fork both agree with a direct nudge.

## Where it shows up

- **Training almost anything.** Nearly every learning algorithm on this track after [Linear Regression](/ai/ml/linear-regression/) computes a gradient and steps against it.
- **Automatic differentiation** in PyTorch, JAX and TensorFlow is Steps 5 and 6 run by the framework ([Build an Autograd Engine](/ai/neural-networks/autograd/) makes a tiny one).
- **Residual connections** in transformers are a deliberate fork: one route goes straight past the layer, with slope 1, so blame always gets through ([The Transformer](/ai/transformers/transformer-architecture/)).
- **Sensitivity analysis and saliency maps:** "which input pixels would change the output most?" is a gradient with respect to the input.

## Limits

- A gradient is local. It tells you about the slope under your feet, not about the valley on the other side of the hill.
- Flat regions give gradients near zero, so learning stalls even when the answer is still wrong. In a long pipeline the same happens to the early stages alone (Step 7). That is the vanishing-gradient problem of [Recurrent Networks](/ai/neural-networks/recurrent-networks/).
- Some choices have no gradient at all: picking a word, calling a tool. [From Base Model to Assistant](/ai/llms/base-model-to-assistant/) shows what is done instead.

## Check yourself

<details class="check">
<summary>For <code>L = (w − 3)² + 2 × (b + 1)²</code>, what is the gradient at <code>w = 3, b = −1</code>, and what does that tell you?</summary>
<p><code>[0, 0]</code>. Both slopes vanish, and since both squared terms are zero there, the loss is 0: this is the bottom of the bowl.</p>
</details>

<details class="check">
<summary>The gradient at your position is <code>[0.001, −50]</code>. Which dial matters right now, and which way should it go?</summary>
<p>The second. A small change to it moves the loss fifty thousand times as much as the same change to the first. Its slope is negative, so raise it.</p>
</details>

<details class="check">
<summary>The gradient is <code>[3, −1]</code> and you step by <code>[0.1, 0.3]</code>. Roughly how does the loss change?</summary>
<p>The dot product is 0.3 − 0.3 = 0, so to a first approximation it does not change. You walked along a contour line.</p>
</details>

<details class="check">
<summary>A value feeds two later operations. The blame coming back is 2 along one route and −2 along the other. What is the value's slope?</summary>
<p>0. The two effects of nudging it cancel exactly, so the output does not move.</p>
</details>

<details class="check">
<summary>Why estimate a slope by nudging when you have a formula, and why not train that way?</summary>
<p>To check the formula, because a wrong gradient often still half-works and is hard to spot otherwise. Training that way would need two full runs of the model for every single weight, at every step.</p>
</details>
