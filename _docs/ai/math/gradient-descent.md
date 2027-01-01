---
title: "Gradient Descent"
description: "Measure the slope, take a small step downhill, repeat. See what the step size does, why a ravine defeats it, and how momentum and Adam repair it in a few lines each."
level: Beginner
time: 20 min
math: true
prereqs:
  - /ai/math/derivatives-and-gradients/
next:
  - /ai/math/gradient-of-a-layer/
  - /ai/ml/linear-regression/
  - /ai/neural-networks/backpropagation/
---

## The problem

[Gradients and the Chain Rule](/ai/math/derivatives-and-gradients/) left you with a gauge reading "error" and a gradient that says, for every dial, which way raises it. Now turn the dials.

The plan is as simple as it sounds. You are on a hillside in thick fog and want to reach the valley. You cannot see it. You can feel which way the ground slopes under your feet. So: step downhill, feel again, step again.

That really is the algorithm that trains every neural network. And it leaves exactly one question open, which turns out to hold all the difficulty: *how big a step?* Too small and you will not arrive in your lifetime. Too big and, as you will see, you do not merely miss the valley. You are thrown out of it.

## Building the idea

### Step 1: The update rule

One line:

```text
new = old − learning_rate × gradient
```

In a paper it reads $$\theta \leftarrow \theta - \eta \nabla L(\theta)$$, with $$\theta$$ (theta) for all the dials together and $$\eta$$ (eta) for the learning rate.

The gradient points uphill, so subtract it. The **learning rate** is how far you move for a given slope. Apply the line to every dial, recompute the gradient at the new position, and repeat. That is **gradient descent**.

The page's example is the bowl from the last page, `loss = (w − 3)² + 2 × (b + 1)²`. Its lowest point is at `w = 3`, `b = −1`, where the loss is 0. Start at `(0, 0)`, where the loss is 11, and take 25 steps at four different learning rates.

### Step 2: Too small a step is slow

```text
lr=0.01  w=    1.190 b=   -0.640 loss=      3.5373
```

Every step went the right way. After 25 of them, `w` has covered only 40% of the distance to 3. Each step removes 2% of what remains, and 2% of a shrinking remainder shrinks too. Nothing is broken. It is just slow, which in practice means expensive.

### Step 3: A good step converges

```text
lr=0.1   w=    2.989 b=   -1.000 loss=      0.0001
```

Ten times the step, and the loss is down from 11 to 0.0001. Each step now removes 20% of the remaining distance for `w` and 40% for `b`. The steps shrink by themselves as the bottom approaches, because the slope does.

### Step 4: Too large a step overshoots, then explodes

```text
lr=0.4   w=    3.000 b=   -1.000 loss=      0.0000
lr=0.55  w=    3.000 b=  -96.396 loss=  18200.8763
```

At 0.4 everything is fine. At 0.55, `w` has arrived perfectly and `b` is at −96 with a loss of eighteen thousand. Same run, same step size, and one dial converged while the other blew up.

Work it out for `b`. The slope in that direction is `4 × (b + 1)`: four times the distance from the bottom. So a step moves `b` by `0.55 × 4 = 2.2` times that distance, *towards* the bottom. It goes past it, and lands 1.2 times as far away on the other side. The next step does the same from there. Each step multiplies the error by −1.2: overshoot, and grow by a fifth. After 25 steps that is a factor of 95.

Along `w` the bowl is half as steep. The same step moves `w` by 1.1 times its distance from the bottom: a small overshoot, to one tenth of the distance on the far side. That shrinks quickly.

Here is the central difficulty of optimisation. There is one learning rate and many directions, and the bowl is steeper in some than in others. The step must be small enough for the *steepest* direction, or that direction explodes. That makes it needlessly timid in every shallow one. Real loss surfaces have millions of directions with wildly different steepness.

There is a rule here you can use. Along a direction of steepness k, one step multiplies your distance from the bottom by $$1 - \text{lr} \times k$$. For `b`, k is 4, so at 0.55 the factor is −1.2. You converge only while that factor lies between −1 and 1, which means **the learning rate must stay below 2 divided by the steepest k**.

### Step 5: The ravine

Take a landscape 100 times steeper along one dial than the other. Its steepness is 100 along `b` and 1 along `w`. The rule caps the learning rate at 0.02. At 0.019, each step removes only 1.9% of the remaining distance along `w`. The program starts at a loss of 100 and takes 100 steps:

```text
ravine at the start:           loss=  100.0000
plain, lr=0.021, 100 steps:    loss= 9.495e+09
plain, lr=0.019, 100 steps:    loss=    1.0784
```

Just over the limit it explodes. Just under it, it crawls. There is no good setting, and real networks are full of ravines like this. Two remedies are in universal use, and each is a few lines.

### Step 6: Momentum: remember where you were going

Picture a heavy ball rolling down the ravine. It does not turn on the spot at every bump. Keep a **velocity**, a decaying sum of recent gradients, and step along that:

```text
velocity = 0.9 × velocity + gradient
new = old − learning_rate × velocity
```

Along the floor of the ravine the gradient is small and always points the same way, so the velocity builds up, to as much as ten times a single gradient. Across the ravine the gradient keeps flipping sign, the zigzag of Step 4, and successive terms largely cancel. So the ball gains speed along the floor and none across it. It does not come to rest across the ravine any sooner. Like a real ball it swings from wall to wall for a while, and only then settles. This is **momentum**.

### Step 7: Adam: give every dial its own step size

**Adam** attacks the problem directly. If one dial's slopes are usually around 100 and another's around 1, divide each by its usual size and both become about 1. So keep two running averages per dial:

- `m`, the average recent slope. This is momentum again: which way, on balance?
- `v`, the average recent *squared* slope. Its square root is the slope's usual size.

Then step by `m / √v`. Whatever the steepness, that ratio is about 1 while the slope keeps its direction, so every dial moves about one learning rate per step. The unit of the learning rate has become "how far a dial moves", not "how far per unit of slope".

Two small repairs complete it. Both averages start at 0, so early on they are too small. Each step `m` keeps 0.9 of its old value and `v` keeps 0.999, so dividing `m` by `1 − 0.9^t` and `v` by `1 − 0.999^t` undoes that exactly (t counts the steps). And a tiny 10⁻⁸ under the line avoids dividing by zero.

```text
plain, lr=0.019, 100 steps:    loss=    1.0784
momentum, lr=0.019, 100 steps: loss=    0.0027
adam, lr=0.5, 100 steps:       loss=    0.0018
```

After the same 100 steps on the same ravine, both leave plain descent hundreds of times behind. Adam with a rate near 0.001 is the default for neural networks, and the tiny GPT on [Build a GPT from Scratch](/ai/transformers/build-a-gpt/) is trained by exactly the lines you will write below.

You need no other optimiser until well after your own GPT. Then [Optimisation and Training Dynamics](/ai/llms/training-dynamics/) measures what an update really does, and [Advanced Pre-training Techniques](/ai/llms/advanced-pre-training/) introduces Muon.

### Step 8: Stochastic gradient descent

One more problem. The true gradient is an average over every training example. With a billion examples, one exact step means a billion calculations.

So do not compute it exactly. Pick a small random handful of examples, a **mini-batch**, compute the gradient on those, and step. The estimate is noisy. It still points roughly downhill, and you get thousands of rough steps in the time one exact step would take. This is **stochastic gradient descent**, and it is not a compromise. The noise even helps, by shaking the search out of poor resting places.

### Step 9: What "converged" means

It means the loss has stopped falling. It does not mean the best possible answer has been found.

The bowl on this page has a single lowest point. The loss surface of a neural network has countless valleys, and where you end up depends on where you started and the path you took. A pleasant surprise of deep learning is that this matters much less than anyone expected: most of the valleys gradient descent finds are about equally good.

## What people get wrong

- **"A bigger learning rate just learns faster."** Up to a threshold. Past it, each step lands further from the bottom than the last and the loss grows without limit.
- **"If it diverges, the model or the data is wrong."** Usually the step is too large for the steepest direction. Lower the learning rate first.
- **"A small learning rate is the safe choice."** It is safe from explosions and may never get anywhere. Slow failure is still failure, and harder to notice.
- **"Gradient descent finds the best solution."** It finds a low point reachable from where it started.
- **"Adam removes the need to choose a learning rate."** It evens out the *relative* steps between dials. The overall size is still yours to pick, and still the first thing to tune.
- **"Mini-batches are a shortcut that costs accuracy."** They are how all large models are trained, and the noise is part of why it works.
- **"The loss should fall at every step."** With mini-batches it jitters. Look at the trend.

## Try it yourself

{% include viz.html type="gradient-descent" %}

The left plot is a contour map of the loss over two dials, `w` and `b`; the right plot is the loss after each step, on a log scale so that both tiny and huge losses fit. Press Run, then Play. Click the map to start somewhere else.

1. On the bowl, try the three presets. Then find the largest learning rate that still converges.
2. Switch to the ravine with the Plain optimiser. It zigzags across the steep direction a few times, then crawls along the shallow one. Switch to Momentum and compare. Which one brings `w` to 3, and which one swings longer? Then set the learning rate to 0.125 and try both again. (Momentum passes `w = 3` at step 14, while plain descent is at 1.1 after 30 steps. It pays with wide swings, so by then the two losses are about equal. At 0.125 plain descent bounces between the two walls for ever, and momentum still settles.)
3. On two valleys, the start sits on the ridge between them. Move the start a hair left or right. Which valley you end in depends on where you started.

## Build it by hand

**What you will have at the end.** The training loop behind every model in this track, in six lines, a feel for the one setting that makes or breaks it, and momentum and Adam written from scratch.

**Before you start.** [Gradients and the Chain Rule](/ai/math/derivatives-and-gradients/).

### Build 1: A loss and its gradient

Training means finding the inputs that make a loss as small as possible. Reuse the bowl from [Gradients and the Chain Rule](/ai/math/derivatives-and-gradients/), whose lowest point is at `w = 3`, `b = -1`, and its hand-derived gradient.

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
for lr in (0.01, 0.1, 0.4, 0.55):
    w, b, final = descend(lr)
    print(f"lr={lr:<5} w={w:9.3f} b={b:9.3f} loss={final:12.4f}")
```

Too small (0.01) and 25 steps end halfway. About right (0.1) and you arrive. Larger (0.4) is faster still on this bowl. Too large (0.55) and each step overshoots the bottom by more than the last, so the loss grows without limit: the run **diverges**.

### Build 4: A ravine

```python
# A ravine: 100 times steeper along b than along w. Lowest at (0, 0).
def ravine(p: list[float]) -> float:
    return 0.5 * p[0] ** 2 + 50 * p[1] ** 2

def ravine_gradient(p: list[float]) -> list[float]:
    return [p[0], 100 * p[1]]
```

The slopes are `p[0]` and `100 * p[1]`, so the second dial is 100 times as steep. The dials are now in a list, so the same line of code can treat each one in turn.

```python
def plain(lr: float, steps: int) -> float:
    p = [10.0, 1.0]
    for _ in range(steps):
        g = ravine_gradient(p)
        p = [p[i] - lr * g[i] for i in range(2)]
    return ravine(p)
```

This is `descend` again on the new landscape.

### Build 5: Momentum

```python
def momentum(lr: float, steps: int, keep: float = 0.9) -> float:
    p, velocity = [10.0, 1.0], [0.0, 0.0]
    for _ in range(steps):
        g = ravine_gradient(p)
        for i in range(2):
            velocity[i] = keep * velocity[i] + g[i]          # remember past slopes
            p[i] -= lr * velocity[i]
    return ravine(p)
```

Each dial has its own velocity. `keep=0.9` means a gradient still counts for about a third after ten steps, since 0.9¹⁰ = 0.35.

### Build 6: Adam

```python
def adam(lr: float, steps: int, b1: float = 0.9, b2: float = 0.999) -> float:
    p, m, v = [10.0, 1.0], [0.0, 0.0], [0.0, 0.0]
    for t in range(1, steps + 1):
        g = ravine_gradient(p)
        for i in range(2):
            m[i] = b1 * m[i] + (1 - b1) * g[i]               # average slope
            v[i] = b2 * v[i] + (1 - b2) * g[i] ** 2          # average squared slope
            m_hat = m[i] / (1 - b1 ** t)                     # undo the start from zero
            v_hat = v[i] / (1 - b2 ** t)
            p[i] -= lr * m_hat / (math.sqrt(v_hat) + 1e-8)   # slope / its usual size
    return ravine(p)
```

Read the last line first: the average slope divided by its usual size. `m` and `v` are the two running averages, and the two `_hat` lines undo their start from zero. On step 1, `m` is 0.1 × g, and dividing by `1 - 0.9` gives back exactly g.

```python
print(f"ravine at the start:           loss={ravine([10.0, 1.0]):10.4f}")
print(f"plain, lr=0.021, 100 steps:    loss={plain(0.021, 100):10.4g}")
print(f"plain, lr=0.019, 100 steps:    loss={plain(0.019, 100):10.4f}")
print(f"momentum, lr=0.019, 100 steps: loss={momentum(0.019, 100):10.4f}")
print(f"adam, lr=0.5, 100 steps:       loss={adam(0.5, 100):10.4f}")
```

Each optimiser gets 100 steps from the same start.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
lr=0.01  w=    1.190 b=   -0.640 loss=      3.5373
lr=0.1   w=    2.989 b=   -1.000 loss=      0.0001
lr=0.4   w=    3.000 b=   -1.000 loss=      0.0000
lr=0.55  w=    3.000 b=  -96.396 loss=  18200.8763
ravine at the start:           loss=  100.0000
plain, lr=0.021, 100 steps:    loss= 9.495e+09
plain, lr=0.019, 100 steps:    loss=    1.0784
momentum, lr=0.019, 100 steps: loss=    0.0027
adam, lr=0.5, 100 steps:       loss=    0.0018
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
- Delete the two `_hat` corrections from `adam` and use `m` and `v` directly. Print the first five steps both ways. What goes wrong at the start?
- Make the ravine 10,000 times steeper instead of 100. Which of the three methods needs its learning rate changed? (Try them one at a time. A run that explodes stops the program with an `OverflowError`.)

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

adam, for each dial, at step t:
    m = 0.9 * m + 0.1 * slope
    v = 0.999 * v + 0.001 * slope * slope
    m_hat = m / (1 - 0.9^t);  v_hat = v / (1 - 0.999^t)
    dial = dial - learning_rate * m_hat / (sqrt(v_hat) + tiny)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Gradient descent: walk downhill, see what the step size does, then fix a ravine."""
import math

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

# A ravine: 100 times steeper along b than along w. Lowest at (0, 0).
def ravine(p: list[float]) -> float:
    return 0.5 * p[0] ** 2 + 50 * p[1] ** 2

def ravine_gradient(p: list[float]) -> list[float]:
    return [p[0], 100 * p[1]]

def plain(lr: float, steps: int) -> float:
    p = [10.0, 1.0]
    for _ in range(steps):
        g = ravine_gradient(p)
        p = [p[i] - lr * g[i] for i in range(2)]
    return ravine(p)

def momentum(lr: float, steps: int, keep: float = 0.9) -> float:
    p, velocity = [10.0, 1.0], [0.0, 0.0]
    for _ in range(steps):
        g = ravine_gradient(p)
        for i in range(2):
            velocity[i] = keep * velocity[i] + g[i]          # remember past slopes
            p[i] -= lr * velocity[i]
    return ravine(p)

def adam(lr: float, steps: int, b1: float = 0.9, b2: float = 0.999) -> float:
    p, m, v = [10.0, 1.0], [0.0, 0.0], [0.0, 0.0]
    for t in range(1, steps + 1):
        g = ravine_gradient(p)
        for i in range(2):
            m[i] = b1 * m[i] + (1 - b1) * g[i]               # average slope
            v[i] = b2 * v[i] + (1 - b2) * g[i] ** 2          # average squared slope
            m_hat = m[i] / (1 - b1 ** t)                     # undo the start from zero
            v_hat = v[i] / (1 - b2 ** t)
            p[i] -= lr * m_hat / (math.sqrt(v_hat) + 1e-8)   # slope / its usual size
    return ravine(p)

def main() -> None:
    for lr in (0.01, 0.1, 0.4, 0.55):
        w, b, final = descend(lr)
        print(f"lr={lr:<5} w={w:9.3f} b={b:9.3f} loss={final:12.4f}")
    print(f"ravine at the start:           loss={ravine([10.0, 1.0]):10.4f}")
    print(f"plain, lr=0.021, 100 steps:    loss={plain(0.021, 100):10.4g}")
    print(f"plain, lr=0.019, 100 steps:    loss={plain(0.019, 100):10.4f}")
    print(f"momentum, lr=0.019, 100 steps: loss={momentum(0.019, 100):10.4f}")
    print(f"adam, lr=0.5, 100 steps:       loss={adam(0.5, 100):10.4f}")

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
ravine at the start:           loss=  100.0000
plain, lr=0.021, 100 steps:    loss= 9.495e+09
plain, lr=0.019, 100 steps:    loss=    1.0784
momentum, lr=0.019, 100 steps: loss=    0.0027
adam, lr=0.5, 100 steps:       loss=    0.0018
```

The first four lines take twenty-five steps from `(0, 0)` at four learning rates. At 0.01 the point is still on its way. At 0.1 and 0.4 it reaches the bottom, `w = 3`, `b = -1`. The 0.55 row is the interesting one: `w` is exactly 3.000, yet `b` is at -96 and the loss is 18,200. The bowl is twice as steep along `b`, so a step size that is fine for `w` overshoots further along `b` every time. The last five lines are the ravine. Plain descent explodes at 0.021 and is still at 1.08 at 0.019; momentum and Adam both finish below 0.003.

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
<p>Lower the learning rate, by a factor of three to ten. Steps that overshoot make the error grow every step until the numbers overflow. If the loss rises from the very first step even at tiny rates, check the sign of the update.</p>
</details>

<details class="check">
<summary>In the program, why does <code>w</code> converge at learning rate 0.55 while <code>b</code> diverges?</summary>
<p>The bowl is twice as steep along <code>b</code>. A step of 0.55 carries <code>b</code> past the bottom to 1.2 times its previous distance, so its error grows every step. The same step carries <code>w</code> to only 0.1 times its distance, so its error shrinks.</p>
</details>

<details class="check">
<summary>For this bowl, what is the largest learning rate at which <code>b</code> still converges?</summary>
<p>Just under 0.5. A step changes the distance from the bottom by a factor of <code>1 − 4 × lr</code>, and that must be between −1 and 1. At exactly 0.5 the factor is −1 and <code>b</code> bounces between two points for ever.</p>
</details>

<details class="check">
<summary>Why is a noisy gradient from 32 examples acceptable when the dataset has a million?</summary>
<p>It points roughly the right way, and it is thirty thousand times cheaper. Many rough steps make far more progress than one exact step.</p>
</details>

<details class="check">
<summary>What does momentum buy you in a long narrow valley?</summary>
<p>Speed along the floor. The gradient there is small but always points the same way, so the velocity builds up to ten times its size. Across the valley it keeps reversing and the terms largely cancel, so the swings do not speed up as well.</p>
</details>

<details class="check">
<summary>Two dials have steady slopes of 0.01 and 50. With a learning rate of 0.001, how far does each move in one step of plain descent, and in one step of Adam?</summary>
<p>Plain descent moves them 0.00001 and 0.05. Adam divides each slope by its usual size, so both move by about 0.001.</p>
</details>
