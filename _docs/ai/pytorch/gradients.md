---
title: "Gradients"
description: "PyTorch can tell you how any result moves when you nudge any number that went into it. Fit a curve with that, aim a ball through a simulation, find wrong labels, and learn the rules that trip people up."
level: Beginner
time: 25 min
kind: guide
requires:
  python: [torch]
prereqs:
  - /ai/pytorch/tensors/
next:
  - /ai/pytorch/models/
---

## Why it matters

The page on [NumPy and SciPy](/languages/frameworks/python/numpy-scipy/) fits a cooling curve with one call to `curve_fit`. The curve has three unknown numbers. A small network has fifty thousand, and a language model has billions. No method that tries things out can search that many directions.

There is one kind of information that scales: for every number, the direction in which to move it. That is a **gradient**, and PyTorch works it out for you. You write the calculation forwards. It finds the way back.

If you want to see how this works inside, [Build an Autograd Engine](/ai/neural-networks/autograd/) makes a small one from nothing. This page is about using it.

## The mental model

### Step 1: A gradient answers "what if I nudge this?"

An electrician works 3 hours at 40 an hour, with a call-out fee of 20, plus 10% tax. How does the bill change if the job takes a little longer?

You could try it: add a hundredth of an hour, and look. Or you could ask for the slope.

```python
"""A gradient is the answer to: if I nudge this number, how far does the result move?"""
import torch


def bill(hours: torch.Tensor, rate: torch.Tensor) -> torch.Tensor:
    return (hours * rate + 20) * 1.1            # work, a call-out fee, and tax


if __name__ == "__main__":
    hours = torch.tensor(3.0, requires_grad=True)
    rate = torch.tensor(40.0, requires_grad=True)
    total = bill(hours, rate)
    print("total", total.item(), "made by", total.grad_fn.name())

    total.backward()
    print("slope for hours:", round(hours.grad.item(), 3))
    print("slope for rate: ", round(rate.grad.item(), 3))

    with torch.no_grad():
        print("nudge hours by 0.01:", round(((bill(hours + 0.01, rate) - total) / 0.01).item(), 1))
        print("nudge rate by 0.01: ", round(((bill(hours, rate + 0.01) - total) / 0.01).item(), 1))
```

```text
total 154.0 made by MulBackward0
slope for hours: 44.0
slope for rate:  3.3
nudge hours by 0.01: 44.0
nudge rate by 0.01:  3.3
```

One more hour costs 44 more. One more on the hourly rate costs 3.30 more. The nudge and the slope agree. The difference is the price. A nudge needs one full calculation **for each number**. `backward()` finds all the slopes in one go, for about the cost of two or three calculations, no matter how many numbers there are.

### Step 2: It keeps a record

`requires_grad=True` says: watch what happens to this number. From then on, every result remembers which operation made it, and from what. You saw it above: the total knows that it was `made by MulBackward0`, a multiplication.

`total.backward()` walks that record from the end to the start. The slopes end up in `.grad` of the numbers you asked to have watched. Then the record is thrown away, and the next calculation makes a new one. So the calculation may be different every time. It can have loops, and it can have ifs.

### Step 3: Slopes are added, not replaced

Call `backward()` again after a second calculation, and the new slopes are **added** to what is in `.grad` already. That is useful if a batch doesn't fit into memory: do it in pieces, and let the slopes add up. It also means that you have to clear them yourself, once for each step. That is what `optimiser.zero_grad()` is for.

### Step 4: Sometimes you don't want a record

Recording costs memory, because the values on the way have to be kept. Switch it off when you only want answers.

| You write | It means | Use it for |
| --- | --- | --- |
| `with torch.no_grad():` | nothing in here is recorded | changing a weight by hand |
| `with torch.inference_mode():` | the same, stricter and a little faster | measuring and predicting |
| `x.detach()` | this value, without its history | using a result as a plain number |

## Fit a curve: the whole idea in twenty lines

This is the coffee from the SciPy page: the same twelve measurements, the same three unknowns. Guess, measure the error, ask for the slopes, take a step.

```python
"""Find the three numbers of a cooling curve by following slopes."""
import torch


def cooling(t: torch.Tensor, room: torch.Tensor, start: torch.Tensor, k: torch.Tensor) -> torch.Tensor:
    """Newton's law of cooling: temperature after t minutes."""
    return room + (start - room) * torch.exp(-k * t)


if __name__ == "__main__":
    minutes = torch.arange(0.0, 60.0, 5.0)
    wobble = torch.tensor([0.3, -0.2, 0.1, -0.3, 0.2, 0.0, -0.1, 0.2, -0.2, 0.1, 0.0, -0.1])
    measured = cooling(minutes, torch.tensor(22.0), torch.tensor(90.0), torch.tensor(0.05)) + wobble

    room, start, k = (torch.tensor(guess, requires_grad=True) for guess in (15.0, 70.0, 0.1))
    optimiser = torch.optim.Adam([{"params": [room, start], "lr": 0.5},
                                  {"params": [k], "lr": 0.002}])
    for step in range(1501):
        loss = ((cooling(minutes, room, start, k) - measured) ** 2).mean()
        optimiser.zero_grad()
        loss.backward()
        optimiser.step()
        if step in (0, 100, 500, 1500):
            print(f"step {step:4}  error {loss.item():8.3f}  room {room.item():5.1f}  start {start.item():5.1f}  k {k.item():.3f}")
```

```text
step    0  error  421.443  room  15.5  start  70.5  k 0.098
step  100  error    0.406  room  24.2  start  90.6  k 0.055
step  500  error    0.029  room  22.1  start  90.2  k 0.050
step 1500  error    0.029  room  22.1  start  90.2  k 0.050
```

Room 22.1, start 90.2, k 0.050: the same answer that `curve_fit` gave. For three numbers SciPy is the better tool, and it is faster. But nothing in this loop would change for three billion.

One detail is worth a look. The temperatures are given steps of 0.5, and `k` gets steps of 0.002. A change of 0.5 degrees is nothing. A change of 0.5 in `k` turns the curve into a cliff. **How far to step depends on the size of the number**, and that is why the inputs of a network are all brought to about the same size, near 1. Then one step size fits all of its weights.

## Aim a ball: gradients through a simulation

The record doesn't care whether the calculation looks like a network. Here it is a ball that flies through the air in small steps of time, with drag, in a plain `while` loop. The question: at which angle does it land at 45 metres?

```python
"""Aim a ball at a target by taking the gradient of a whole simulation."""
import math

import torch


def distance(angle: torch.Tensor, speed: float = 30.0, drag: float = 0.01, dt: float = 0.02) -> torch.Tensor:
    """How far a ball flies through the air. An ordinary loop with an ordinary if."""
    x, y = torch.tensor(0.0), torch.tensor(1.5)
    vx, vy = speed * torch.cos(angle), speed * torch.sin(angle)
    while True:
        v = torch.sqrt(vx ** 2 + vy ** 2)
        vx, vy = vx - drag * v * vx * dt, vy - (9.81 + drag * v * vy) * dt
        if y + vy * dt < 0:
            return x + vx * (y / -vy)           # the last piece, down to the ground
        x, y = x + vx * dt, y + vy * dt


if __name__ == "__main__":
    target = 45.0
    angle = torch.tensor(math.radians(8), requires_grad=True)
    for attempt in range(5):
        reached = distance(angle)
        slope, = torch.autograd.grad(reached, angle)
        print(f"throw {attempt + 1}: {math.degrees(angle.item()):5.1f} degrees, lands at {reached.item():5.1f} m")
        with torch.no_grad():
            angle += (target - reached) / slope      # the step that would hit, if the curve were straight
```

```text
throw 1:   8.0 degrees, lands at  28.0 m
throw 2:  18.3 degrees, lands at  43.2 m
throw 3:  19.8 degrees, lands at  44.9 m
throw 4:  19.8 degrees, lands at  45.0 m
throw 5:  19.8 degrees, lands at  45.0 m
```

The slope says how many metres you gain for a little more angle. Four throws are enough. People use the same trick to design lenses, tune robots and fit physical models: write the simulation in PyTorch, and ask it which way to go.

`torch.autograd.grad(result, input)` returns the slope and leaves `.grad` alone. It is handy when you don't have an optimiser.

## Hold a value still

Multiply a number by a copy of itself that has been detached, and the slope only counts one of the two:

```python
"""Three ways to say: do not record this."""
import torch

if __name__ == "__main__":
    weight = torch.tensor(2.0, requires_grad=True)

    with torch.no_grad():
        print("in no_grad, has a history: ", (weight * 3).requires_grad)

    price = weight * 3
    frozen = price.detach()
    (price * frozen).backward()
    print("with detach, slope:        ", weight.grad.item(), "(6 counts as a plain number)")

    weight.grad = None
    price = weight * 3
    (price * price).backward()
    print("without detach, slope:     ", weight.grad.item())

    total = 0.0
    for _ in range(3):
        total = total + (weight * 3) ** 2
    print("a running total of losses: ", total, "keeps every step alive")
```

```text
in no_grad, has a history:  False
with detach, slope:         18.0 (6 counts as a plain number)
without detach, slope:      36.0
a running total of losses:  tensor(108., grad_fn=<AddBackward0>) keeps every step alive
```

The line "with detach" shows the everyday reason for it: a value should be **used** without being **blamed**. A target made by another network is the usual example.

The last line is a leak that everybody writes once. `total += loss` keeps the record of every step alive, and memory climbs until the program dies. Write `total += loss.item()`. That is the plain number.

## Ask every example separately

`backward()` gives one slope for the whole batch. Sometimes you want one **for each row**. `torch.func` has the tools. `grad` turns a function into the function of its slope, and `vmap` runs a function for one example on a whole batch at once.

Which rows pull hardest at the weights? Mostly the ones that don't fit, and among those are the wrong labels:

```python
"""Which example pulls hardest? One gradient for each row finds wrong labels."""
import torch
from torch.func import grad, vmap


def loss_of_one(weights: torch.Tensor, x: torch.Tensor, y: torch.Tensor) -> torch.Tensor:
    return torch.nn.functional.binary_cross_entropy_with_logits(x @ weights, y)


if __name__ == "__main__":
    make = torch.Generator().manual_seed(1)
    x = torch.randn(300, 3, generator=make)
    y = (x @ torch.tensor([2.0, -1.0, 0.5]) > 0).float()
    wrong = [12, 57, 101, 188, 243]
    y[wrong] = 1 - y[wrong]                              # five labels typed in wrongly

    each = vmap(grad(loss_of_one), in_dims=(None, 0, 0))    # the same weights, one x and one y at a time
    weights = torch.zeros(3)
    for _ in range(300):
        weights -= 0.5 * each(weights, x, y).mean(dim=0)

    slopes = each(weights, x, y)
    print("one gradient for each row:", tuple(slopes.shape))
    suspects = slopes.norm(dim=1).topk(8).indices.tolist()
    print("look at these 8 rows of 300 first:", suspects)
    print("wrong labels among them:", sorted(set(suspects) & set(wrong)))
```

```text
one gradient for each row: (300, 3)
look at these 8 rows of 300 first: [57, 243, 188, 93, 18, 31, 101, 268]
wrong labels among them: [57, 101, 188, 243]
```

Someone who checks 8 rows of 300 finds 4 of the 5 mistakes. Try this on your own data before you buy more of it.

## Give an operation your own slope

Rounding is a staircase. It is flat nearly everywhere, so its slope is 0, and nothing before it can learn. But a model that will run with only a few bits for each number should be trained with rounding in place. (With 8 bits it is usually enough to round at the end, as in [Shipping a Model](/ai/pytorch/shipping/).) The way out is a small lie: round on the way forward, and on the way back pretend that nothing happened.

```python
"""Give an operation a slope of your own."""
import torch


class RoundButLearn(torch.autograd.Function):
    @staticmethod
    def forward(ctx, x: torch.Tensor) -> torch.Tensor:
        return x.round()

    @staticmethod
    def backward(ctx, slope: torch.Tensor) -> torch.Tensor:
        return slope                            # pretend that rounding was not there


if __name__ == "__main__":
    for name, rounding in [("torch.round", torch.round), ("ours", RoundButLearn.apply)]:
        crates = torch.tensor(1.2, requires_grad=True)
        for _ in range(20):
            cost = (rounding(crates) - 4) ** 2  # exactly 4 crates are wanted
            slope, = torch.autograd.grad(cost, crates)
            with torch.no_grad():
                crates -= 0.1 * slope
        print(f"{name:12} slope at the end {slope.item():5.1f}, crates {rounding(crates).item():.0f}")
```

```text
torch.round  slope at the end   0.0, crates 1
ours         slope at the end   0.0, crates 4
```

With the honest slope the number never moves. With the lie it finds 4. This is called a straight-through estimator, and it is how [models with very few bits](/ai/frontier/efficient-inference/) are trained.

## Mistakes that bite

- **`.grad` is `None`.** Either `backward()` hasn't run, or the tensor is a result and not a starting point. `w = torch.randn(3, requires_grad=True) * 0.1` is a result. Do the arithmetic first, and then call `w.requires_grad_()`.
- **"Trying to backward through the graph a second time."** The record is gone after the first call. Do the calculation again. If it happens in a training loop, something from the last step is still in this one, and it needs a `detach()`.
- **"... has been modified by an inplace operation."** You changed a value that the way back still needed. Write `x = x + 1` in place of `x += 1`.
- **A step that breaks the record.** `.item()`, `int()`, `.detach().numpy()` and `torch.tensor(x)` return plain numbers. If they stand in the middle of a model, everything before them stops learning, and no error tells you.
- **Asking for the slope of a choice.** `argmax`, `>` and `round` are flat. Train with something smooth, such as `softmax`, and choose only at the end.
- **Updating a weight while it is being watched.** Put the update inside `torch.no_grad()`. An optimiser does this for you.

## Your turn

You are fencing a field of 200 square metres. One long side is a wall, so three sides need a fence: the other long side, and two short ones. How long should the long side be, to use the least fence? Start at 5 metres and follow the slope. You should arrive at a field of 20 by 10 metres, with 40 metres of fence.

<details class="check" markdown="1">
<summary>The program</summary>

```python
import torch

if __name__ == "__main__":
    long = torch.tensor(5.0, requires_grad=True)
    for _ in range(100):
        fence = long + 2 * (200 / long)
        slope, = torch.autograd.grad(fence, long)
        with torch.no_grad():
            long -= 0.5 * slope
    print(f"long side {long.item():.1f}, short side {200 / long.item():.1f}, fence {fence.item():.1f}")
```

```text
long side 20.0, short side 10.0, fence 40.0
```

</details>

## Check yourself

<details class="check">
<summary>A model has ten million weights. Why not find each slope with a nudge?</summary>
<p>That takes ten million forward calculations for one step. <code>backward()</code> takes about as long as two or three, because it reuses each slope on the way for everything that lies before it.</p>
</details>

<details class="check">
<summary>You forget zero_grad(). What does the tenth step use?</summary>
<p>The sum of the slopes of all ten batches. With plain SGD the steps get longer and longer. AdamW evens out the length, but the direction is old as well: most of that sum was measured where the weights were some time ago.</p>
</details>

<details class="check">
<summary>What is the difference between no_grad and detach?</summary>
<p><code>no_grad</code> is a room: whatever is calculated inside it is not recorded. <code>detach</code> is a pair of scissors: it cuts one value loose from its history, while everything else goes on being recorded.</p>
</details>

<details class="check">
<summary>The slope of the loss for one weight is exactly 0.0, for every batch. Name two possible reasons.</summary>
<p>Its unit is switched off (a ReLU that only ever gets numbers below zero), or a flat operation such as <code>round</code> stands between the weight and the loss. If the record had been cut, by a <code>detach</code>, an <code>.item()</code> or an <code>argmax</code>, then <code>.grad</code> would not be 0.0 but <code>None</code>.</p>
</details>
