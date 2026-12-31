---
title: NumPy and SciPy
description: Numerical computing in Python. NumPy arrays, vectorised arithmetic and broadcasting, then SciPy for fitting models, solving equations and statistical tests, with the numerical habits that keep results trustworthy.
permalink: /languages/frameworks/python/numpy-scipy/
level: Intermediate
time: 30 min
prereqs:
  - /languages/arrays/
next:
  - /languages/frameworks/python/pandas/
  - /languages/frameworks/python/pytorch/
requires:
  python: [numpy, scipy]
---

## What it's for

Python lists are flexible but slow for numbers: every element is a separate object, and every `+` goes through the interpreter. **NumPy** stores numbers in one contiguous block of memory with a single type, like a C array, and runs arithmetic on whole arrays in compiled code. A loop over a million numbers that takes half a second in plain Python takes a millisecond in NumPy. Nearly every numerical library in Python (pandas, scikit-learn, PyTorch, matplotlib) is built on NumPy arrays or speaks their format.

**SciPy** sits on top and supplies the algorithms scientists and engineers reach for: optimisation and curve fitting, root finding, statistics and hypothesis tests, interpolation, integration, signal processing, sparse matrices and linear algebra. You describe the problem; SciPy runs a well-tested numerical method.

## The mental model

**An array has a shape and a dtype.** `np.array([[1, 2, 3], [4, 5, 6]])` has shape `(2, 3)` and dtype `int64`. Every element has the same type, which is what makes it fast. Mixing in a float converts everything to float.

**Operations apply element by element.** `a * 2`, `a + b`, `np.sqrt(a)` and `a > 0` all produce a new array of the same shape. This is called vectorisation: you write the formula once, NumPy runs the loop.

**Broadcasting stretches smaller arrays to fit.** A `(3, 4)` grid minus a `(3, 1)` column subtracts each row's value from that whole row. Shapes are compared from the right; a dimension of size 1 is stretched to match. It's how you normalise rows or columns without a loop.

**Axes say which direction to reduce.** `grid.mean(axis=0)` averages down the columns (one result per column); `axis=1` averages across each row. `keepdims=True` keeps the reduced axis as size 1, so the result broadcasts straight back against the original.

**Masks select.** `a[a > 0]` keeps the positive elements; `np.flatnonzero(mask)` gives their positions. This replaces most `if` statements inside loops.

**SciPy takes functions and arrays.** You pass a Python function (the model, the equation, the thing to minimise) and NumPy arrays of data; SciPy calls your function many times and returns the answer, usually as an array or a result object.

## A complete example

Four everyday numerical jobs: finding faulty sensor readings, centring a grid of measurements, fitting a physical model to data and solving it, and testing whether a change really made a page faster.

```python
import numpy as np
from scipy import optimize, stats


def find_spikes(readings: np.ndarray, threshold: float = 3.5) -> np.ndarray:
    """Indexes of readings far from the median, using the median absolute
    deviation (MAD), which outliers can't drag around the way they drag
    the mean and standard deviation."""
    median = np.median(readings)
    mad = np.median(np.abs(readings - median))
    robust_z = 0.6745 * (readings - median) / mad
    return np.flatnonzero(np.abs(robust_z) > threshold)


def cooling(t, room, start, k):
    """Newton's law of cooling: temperature after t minutes."""
    return room + (start - room) * np.exp(-k * t)


if __name__ == "__main__":
    # 1. Whole-array arithmetic: no loops, one dtype, compiled speed.
    temps = np.array([21.0, 21.4, 21.1, 35.2, 21.3, 20.9, 21.2, -4.0, 21.0, 21.3])
    z = (temps - temps.mean()) / temps.std()
    print("plain z-score flags:", np.flatnonzero(np.abs(z) > 3).tolist())
    print("robust (MAD) flags: ", find_spikes(temps).tolist())

    # 2. Broadcasting: a (3, 4) grid minus a (3, 1) column of row means.
    grid = np.array([[20.0, 22.0, 24.0, 22.0],
                     [30.0, 31.0, 29.0, 30.0],
                     [10.0, 10.5, 11.0, 12.5]])
    centered = grid - grid.mean(axis=1, keepdims=True)
    print("row means:", grid.mean(axis=1).tolist())
    print("centered:")
    print(centered)

    # 3. Fit a model to measurements with scipy.optimize.curve_fit.
    minutes = np.arange(0, 60, 5, dtype=float)
    wobble = np.array([0.3, -0.2, 0.1, -0.3, 0.2, 0.0, -0.1, 0.2, -0.2, 0.1, 0.0, -0.1])
    measured = cooling(minutes, 22.0, 90.0, 0.05) + wobble
    params, _ = optimize.curve_fit(cooling, minutes, measured, p0=[20, 80, 0.1])
    room, start, k = params
    print(f"fitted: room {room:.1f} C, start {start:.1f} C, k {k:.3f}/min")
    # Solve the fitted model for when the coffee reaches 60 C.
    t60 = optimize.brentq(lambda t: cooling(t, *params) - 60, 0, 120)
    print(f"drinkable (60 C) after {t60:.1f} minutes")

    # 4. Is the new page really faster? Welch's t-test on load times (ms).
    old = np.array([212, 198, 230, 205, 221, 240, 199, 215, 226, 208], dtype=float)
    new = np.array([190, 201, 185, 179, 210, 188, 195, 183, 199, 192], dtype=float)
    result = stats.ttest_ind(new, old, equal_var=False)
    print(f"mean old {old.mean():.1f} ms, new {new.mean():.1f} ms")
    print(f"t = {result.statistic:.2f}, p = {result.pvalue:.4f}")
    print("faster at the 5% level:", bool(result.pvalue < 0.05 and new.mean() < old.mean()))
# plain z-score flags: []
# robust (MAD) flags:  [3, 7]
# row means: [22.0, 30.0, 11.0]
# centered:
# [[-2.   0.   2.   0. ]
#  [ 0.   1.  -1.   0. ]
#  [-1.  -0.5  0.   1.5]]
# fitted: room 22.1 C, start 90.2 C, k 0.050/min
# drinkable (60 C) after 11.6 minutes
# mean old 215.4 ms, new 192.2 ms
# t = -4.41, p = 0.0004
# faster at the 5% level: True
```

The first two lines are the interesting ones. The plain z-score found **no** outliers, even though 35.2 °C and −4.0 °C are obviously wrong: the two bad readings inflate the standard deviation so much that nothing is more than 3 deviations away. The median and the median absolute deviation (MAD) barely move when a few values are wild, so the robust version flags exactly readings 3 and 7. When your data might contain errors, prefer statistics that outliers can't drag.

`curve_fit` recovered the parameters used to generate the data (room 22, start 90, k 0.05) despite the noise, and `brentq` then solved the fitted model for the time it reaches 60 °C. The t-test says a 23 ms improvement this consistent would happen by chance about 4 times in 10,000 if the pages were really the same speed.

## Mistakes that bite

- **Looping over elements.** `for i in range(len(a)): out[i] = a[i] * 2` throws away NumPy's speed. Write `out = a * 2`. If a formula has an `if`, use `np.where(cond, x, y)` or a mask.
- **Shapes that broadcast by accident.** A `(3,)` array and a `(3, 1)` array combine into a `(3, 3)` grid, not three values. Print `.shape` when a result looks too big, and use `keepdims=True` or `[:, None]` to say which way you mean.
- **Views, not copies.** Slicing (`b = a[2:5]`) gives a view of the same memory: changing `b` changes `a`. Call `.copy()` when you need an independent array.
- **Integer overflow and division.** An `int32` array silently wraps around at about 2.1 billion. Watch the dtype of counts and sums, and use `float64` for anything you'll divide.
- **Comparing floats with `==`.** `0.1 + 0.2 == 0.3` is `False`. Use `np.isclose` or `np.allclose` with a tolerance.
- **NaN spreading.** One `NaN` makes `a.sum()` and `a.mean()` return `NaN`. Find them with `np.isnan`, or use `np.nansum` and `np.nanmean` deliberately.
- **Fits without a starting guess.** `curve_fit` and `minimize` start from `p0`. A bad or missing guess can converge to nonsense or fail. Give a realistic starting point and check the fitted values make sense.
- **Reading p-values as effect sizes.** A tiny p-value means "unlikely to be chance", not "a big difference". Report the difference itself (23 ms here) next to it.

## When to use it

Use NumPy whenever you compute on many numbers at once: measurements, images (an image is a 3-D array), simulations, signals, matrices, model features. Use SciPy when the task has a standard numerical method behind it, such as fitting, optimising, integrating, interpolating or testing, instead of writing that method yourself. Numerical methods have edge cases that SciPy's implementations already handle.

NumPy is the wrong tool for labelled, mixed-type tables (pandas), for data with lots of text, and for small one-off calculations where a list and a loop are clearer.

## Alternatives

| Option | Choose it when |
| --- | --- |
| [pandas](/languages/frameworks/python/pandas/) | Tables with named columns, mixed types, dates and missing values |
| statsmodels | Regression and statistical models with full summaries and diagnostics |
| scikit-learn | Machine learning: classification, clustering, model selection |
| [PyTorch](/languages/frameworks/python/pytorch/) or JAX | You need automatic gradients or a GPU |
| Numba | A loop can't be vectorised; compile it to machine code with a decorator |

## Check yourself

<details class="check">
<summary>Why did the plain z-score flag nothing in the sensor readings?</summary>
<p>The two bad readings pulled the mean and inflated the standard deviation, so every reading, including the bad ones, ended up less than 3 standard deviations from the mean. The median and MAD are robust to a few extreme values.</p>
</details>

<details class="check">
<summary>grid has shape (3, 4). What shape is grid.mean(axis=1), and why does the example pass keepdims=True?</summary>
<p>(3,): one mean per row. With keepdims=True it is (3, 1), which broadcasts across each row of the (3, 4) grid, so each row has its own mean subtracted.</p>
</details>

<details class="check">
<summary>b = a[:3]; b[0] = 99. What happens to a?</summary>
<p>a[0] becomes 99 as well. Slices are views onto the same memory. Use a[:3].copy() for an independent array.</p>
</details>
