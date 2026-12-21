# Build it by hand: M2. Derivatives and gradients

Program: `code/m2_gradients.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A function that measures any slope by nudging, and a hand-computed gradient and chain rule that it confirms.

## Build 1: Measure a slope by nudging

A **derivative** answers one question: if I increase the input a tiny bit, how much does the output change, per unit of input? You can measure that without any calculus.

```python
def slope(f, x: float, h: float = 1e-6) -> float:
    """Nudge x a little each way and see how much f moves."""
    return (f(x + h) - f(x - h)) / (2 * h)
```

Move `x` a hair to the right and a hair to the left, and divide the change in output by the distance between the two points. Using both sides (the **central difference**) is more accurate than nudging one way. This six-line function is the referee for every gradient you will derive by hand in this track.

## Build 2: A loss with two inputs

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

## Build 3: Check the hand-derived gradient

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

## Build 4: The chain rule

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

`f` triples its input, so its slope is 3. `g` is a sine, whose slope at `u` is `cos(u)`. The pipeline's slope is `cos(f(x)) * 3`: the outer slope, evaluated at what the inner function produced, times the inner slope. Backpropagation (N2) is this rule applied thousands of times.

## Check it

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

## Take it further

- Add a third input to `loss`, derive its slope, and check it by nudging.
- Make `h` in `slope` much larger (0.5) and much smaller (1e-13) and watch the answer degrade both ways. Why does a tiny `h` hurt?
- Write `numeric_gradient(f, point)` that takes a function of a list of inputs and returns all the slopes. You will reuse it to check backpropagation.
