# Build it by hand: M5. Gradient descent

Program: `code/m5_gradient_descent.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** The training loop behind every model in this track, in six lines, and a feel for the one setting that makes or breaks it.

**Before you start.** M2.

## Build 1: A loss and its gradient

Training means finding the inputs that make a loss as small as possible. Reuse the bowl from M2, whose lowest point is at `w = 3`, `b = -1`, and its hand-derived gradient.

```python
def loss(w: float, b: float) -> float:
    return (w - 3) ** 2 + 2 * (b + 1) ** 2      # lowest at w=3, b=-1

def gradient(w: float, b: float) -> tuple[float, float]:
    return 2 * (w - 3), 4 * (b + 1)
```

In a real model `w` and `b` are millions of weights and the gradient comes from backpropagation. The loop you are about to write does not change.

## Build 2: Walk downhill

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

## Build 3: Try four step sizes

The learning rate is the first thing to tune in any training run. See why.

```python
def main() -> None:
    for lr in (0.01, 0.1, 0.4, 0.55):
        w, b, final = descend(lr)
        print(f"lr={lr:<5} w={w:9.3f} b={b:9.3f} loss={final:12.4f}")
```

Too small (0.01) and 25 steps barely leave the start. About right (0.1) and you arrive. Larger (0.4) is faster still on this bowl. Too large (0.55) and each step overshoots the bottom by more than the last, so the loss grows without limit: the run **diverges**.

## Check it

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

## Take it further

- Find, by experiment, the largest learning rate that still converges for this loss. Then explain it: which input sets the limit, and why? (Look at the gradient's two factors.)
- Print the loss at every step for `lr=0.1` and `lr=0.4` and describe the two curves.
- Add **momentum**: keep a running average of past gradients and step along that. Start from `velocity = 0.9 * velocity + gradient`. It is half of the Adam method used later (N3).
