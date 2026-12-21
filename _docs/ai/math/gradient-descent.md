---
title: "Gradient Descent"
description: "The one optimisation algorithm you need: measure the slope, take a small step downhill, repeat. See what the step size does, and why a noisy estimate of the slope is good enough."
level: Beginner
time: 15 min
prereqs:
  - /ai/math/derivatives-and-gradients/
next:
  - /ai/ml/linear-regression/
  - /ai/neural-networks/backpropagation/
---

## The problem

[Derivatives and Gradients](/ai/math/derivatives-and-gradients/) ended with a gauge reading "error" and a gradient saying which way each dial raises it. Now turn the dials. The plan is as simple as it sounds: you are on a foggy hillside and want the valley. Feel the slope under your feet, step downhill, repeat. Everything interesting is in the size of the step.

## Building the idea

### Step 1: The update rule

`new = old − learning_rate × gradient`. The gradient points uphill, so subtract it. The **learning rate** is how far you step for a given slope.

### Step 2: Too small a step is slow

With a learning rate of 0.01 the program has barely left the start after 25 steps: loss 3.5, down from 11.

### Step 3: A good step converges

At 0.1 the loss is 0.0001 after 25 steps.

### Step 4: Too large a step overshoots, then explodes

The bowl is steeper along `b` than along `w`. At 0.55, each step along `b` lands further up the opposite wall than where it started: the loss reaches 18,000 while `w` has already converged. One learning rate has to suit the steepest direction, which makes it too timid for the shallow ones. That mismatch is the core difficulty of optimisation.

### Step 5: Momentum and Adam, in one paragraph

Two fixes are in universal use. **Momentum** keeps a running average of recent gradients, like a heavy ball: it speeds up along a consistent slope and damps zig-zagging. **Adam** also tracks how large each parameter's gradients usually are and scales each parameter's step accordingly, so steep and shallow directions each get a sensible step. Adam with a learning rate near 0.001 is the default for neural networks; the tiny GPT on [Build a GPT from Scratch](/ai/transformers/build-a-gpt/) uses it. That is as deep as this track goes on optimisers.

### Step 6: Stochastic gradient descent

The true gradient averages over every training example, which is far too slow for a billion examples. Instead, estimate it from a random handful (a **mini-batch**) and step. The estimate is noisy but points roughly downhill, and you get thousands of steps in the time one exact step would take. The noise even helps: it shakes the search out of poor spots.

### Step 7: What "converged" means

Not "found the best possible answer". The loss surface of a neural network has many valleys. In practice most of the ones gradient descent finds are about equally good, which is one of the pleasant surprises of deep learning.

## Try it yourself

TODO-TRY gradient-descent

<!--SPEC
Stage 680×380. Left: a contour plot (`plot` + `path` contours) of a chosen
landscape with the path of steps drawn as a polyline and the current point
amber. Right: loss-versus-step curve.

- Fields: landscape (Bowl, Ravine, Two valleys), learning rate (`range`, log-scaled 0.001 to 1.2), optimiser (Plain, Momentum, Adam), start point (click on the contour plot, or two sliders).
- Frames: one per step, caption explains the step: "Slope along b is steep (−12), so this step jumps across the valley."
- Presets as buttons: "Too small", "About right", "Too large".
- Ravine + Plain shows zig-zag; switching to Momentum straightens it. Two valleys shows that the start point decides which minimum you reach.
- Panels: step count, loss, learning rate.

Things to try: find the largest learning rate that still converges on the bowl; on the ravine, compare steps-to-converge for Plain and Momentum; start on the ridge between the two valleys and move the start by a hair. SPEC-->

## Build it by hand

**What you will have at the end.** The training loop behind every model in this track, in six lines, and a feel for the one setting that makes or breaks it.

**Before you start.** [Derivatives and Gradients](/ai/math/derivatives-and-gradients/).

### Build 1: A loss and its gradient

Training means finding the inputs that make a loss as small as possible. Reuse the bowl from [Derivatives and Gradients](/ai/math/derivatives-and-gradients/), whose lowest point is at `w = 3`, `b = -1`, and its hand-derived gradient.

```python
def loss(w: float, b: float) -> float:
    return (w - 3) ** 2 + 2 * (b + 1) ** 2      # lowest at w=3, b=-1

def gradient(w: float, b: float) -> tuple[float, float]:
    return 2 * (w - 3), 4 * (b + 1)
```

In a real model `w` and `b` are millions of weights and the gradient comes from backpropagation. The loop you are about to write does not change.

### Build 2: Walk downhill

The gradient points uphill. So take a small step the other way, look again, and repeat.

```python
def descend(lr: float, steps: int = 25) -> tuple[float, float, float]:
    w, b = 0.0, 0.0                              # start somewhere
    for _ in range(steps):
        gw, gb = gradient(w, b)                  # which way is uphill?
        w, b = w - lr * gw, b - lr * gb          # step the other way
    return w, b, loss(w, b)
```

The line that matters is `w - lr * gw`. `lr` is the **learning rate** (also called step size): how far to move for a given slope. Steps shrink by themselves near the bottom, because the slope shrinks there.

### Build 3: Try four step sizes

The learning rate is the first thing to tune in any training run. See why.

```python
def main() -> None:
    for lr in (0.01, 0.1, 0.4, 0.55):
        w, b, final = descend(lr)
        print(f"lr={lr:<5} w={w:9.3f} b={b:9.3f} loss={final:12.4f}")
```

Too small (0.01) and 25 steps barely leave the start. About right (0.1) and you arrive. Larger (0.4) is faster still on this bowl. Too large (0.55) and each step overshoots the bottom by more than the last, so the loss grows without limit: the run **diverges**.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
lr=0.01  w=    1.190 b=   -0.640 loss=      3.5373
lr=0.1   w=    2.989 b=   -1.000 loss=      0.0001
lr=0.4   w=    3.000 b=   -1.000 loss=      0.0000
lr=0.55  w=    3.000 b=  -96.396 loss=  18200.8763
```

For `lr=0.1` the result should be within a hair of `w=3`, `b=-1` with a loss near zero.

**Break it on purpose.** Change `w, b = w - lr * gw, b - lr * gb` to `w, b = w + lr * gw, b + lr * gb` and run it again. These lines change:

```text
lr=0.01  w=   -1.922 b=    1.666 loss=     38.4377
lr=0.1   w= -283.189 b= 4498.880 loss=40579736.4229
lr=0.4   w=-7226594.763 b=23677382999.797 loss=1121236983756555419648.0000
lr=0.55  w=-340881646.777 b=4253529586510.736 loss=36185028002861703078346752.0000
```

With a plus sign you climb. Every step moves away from the bottom and the loss explodes at every learning rate. A sign error in the update is the classic training bug: the loss goes up from the first step.

### Take it further

- Find, by experiment, the largest learning rate that still converges for this loss. Then explain it: which input sets the limit, and why? (Look at the gradient's two factors.)
- Print the loss at every step for `lr=0.1` and `lr=0.4` and describe the two curves.
- Add **momentum**: keep a running average of past gradients and step along that. Start from `velocity = 0.9 * velocity + gradient`. It is half of the Adam method used later ([Training in Practice](/ai/neural-networks/training-in-practice/)).

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
gradient_descent(params, learning_rate, steps):
    repeat steps times:
        batch = a random handful of training examples
        grad  = gradient of the loss on batch, with respect to params
        params = params - learning_rate * grad
    return params
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Gradient descent: walk downhill, and see what the step size does."""

def loss(w: float, b: float) -> float:
    return (w - 3) ** 2 + 2 * (b + 1) ** 2      # lowest at w=3, b=-1

def gradient(w: float, b: float) -> tuple[float, float]:
    return 2 * (w - 3), 4 * (b + 1)

def descend(lr: float, steps: int = 25) -> tuple[float, float, float]:
    w, b = 0.0, 0.0                              # start somewhere
    for _ in range(steps):
        gw, gb = gradient(w, b)                  # which way is uphill?
        w, b = w - lr * gw, b - lr * gb          # step the other way
    return w, b, loss(w, b)

def main() -> None:
    for lr in (0.01, 0.1, 0.4, 0.55):
        w, b, final = descend(lr)
        print(f"lr={lr:<5} w={w:9.3f} b={b:9.3f} loss={final:12.4f}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
lr=0.01  w=    1.190 b=   -0.640 loss=      3.5373
lr=0.1   w=    2.989 b=   -1.000 loss=      0.0001
lr=0.4   w=    3.000 b=   -1.000 loss=      0.0000
lr=0.55  w=    3.000 b=  -96.396 loss=  18200.8763
```

TODO-INCODE

<!--INCODE
`m5_gradient_descent.py` runs 25 steps at four learning rates. The 0.55 row is
the one to discuss: `w` is exactly 3.000 and `b` is −96.4.
INCODE-->

## Where it shows up

- **All of deep learning.** Every network on this track from [Backpropagation](/ai/neural-networks/backpropagation/) onward is trained by a variant of this loop.
- **Linear and logistic regression** at scale ([Linear Regression](/ai/ml/linear-regression/), [Logistic Regression](/ai/ml/logistic-regression/)).
- **Fine-tuning** is the same loop, started from trained weights instead of random ones, with a smaller learning rate ([Fine-tuning and LoRA](/ai/llms/fine-tuning-and-lora/)).

## Limits

- Needs a slope: discrete choices (which tool to call, which word to emit) cannot be optimised this way directly.
- The learning rate must be chosen, and a bad choice fails silently (slow) or loudly (NaN).
- It finds *a* low point, not *the* lowest. For neural networks this matters less than you would expect; for small non-convex problems it can matter a lot.

## Check yourself

<details class="check">
<summary>Your training loss is rising and then becomes NaN. What is the first thing to try?</summary>
<p>Lower the learning rate. The steps are overshooting.</p>
</details>

<details class="check">
<summary>Why is a noisy gradient from 32 examples acceptable when the dataset has a million?</summary>
<p>It points roughly the right way on average, and you can take about 30,000 such steps for the cost of one exact one.</p>
</details>

<details class="check">
<summary>In the program, why does <code>w</code> converge at learning rate 0.55 while <code>b</code> diverges?</summary>
<p>The loss is twice as curved along <code>b</code>, so the same learning rate is a twice-as-aggressive step there, past the point of stability.</p>
</details>

<details class="check">
<summary>What does momentum buy you in a long narrow valley?</summary>
<p>The side-to-side components of successive gradients cancel in the running average, while the along-the-valley components add up.</p>
</details>
