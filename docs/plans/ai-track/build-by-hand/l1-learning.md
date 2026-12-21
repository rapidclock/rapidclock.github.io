# Build it by hand: L1. What learning is

Program: `code/l1_learning.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** An experiment that fits three curves to the same fifteen points and shows, in a table, the difference between memorising data and learning from it.

**Before you start.** [NumPy for this track](m0-numpy.md), builds 3 and 7.

## Build 1: Make data with a known pattern

To study learning you need a case where you know the right answer. Invent a hidden rule, add noise, and see whether a model can recover the rule from samples.

```python
def make_data(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    x = rng.uniform(-1, 1, n)
    y = np.sin(3 * x) + rng.normal(0, 0.2, n)      # true pattern + noise
    return x, y
```

The rule is `sin(3x)`. The `rng.normal` term adds measurement **noise**: random error that carries no information. A model's job is to capture the rule and ignore the noise.

## Build 2: Score a fit

A fitted curve needs a score: how far are its predictions from the data, on average?

```python
def mse(coeffs: np.ndarray, x: np.ndarray, y: np.ndarray) -> float:
    return float(np.mean((np.polyval(coeffs, x) - y) ** 2))
```

**Mean squared error**: take each miss, square it so that big misses count for more and signs do not cancel, and average. `np.polyval` evaluates a polynomial (a curve of the form `a + b*x + c*x**2 + ...`) at the given points.

## Build 3: Hold back data the model never sees

The key move in all of machine learning: keep some data aside. Fit on the **training set**; judge on the **test set**.

```python
rng = np.random.default_rng(1)
x_train, y_train = make_data(15, rng)          # what the model sees
x_test, y_test = make_data(200, rng)           # what it will meet later
```

Both sets come from the same rule. The model will only ever be shown the first.

## Build 4: Fit curves of rising flexibility

```python
print("degree  train error  test error")
for degree in (1, 3, 9):
    coeffs = np.polyfit(x_train, y_train, degree)
    print(f"{degree:6d}  {mse(coeffs, x_train, y_train):11.3f}  {mse(coeffs, x_test, y_test):10.3f}")
```

`np.polyfit` finds the polynomial of the given **degree** (its highest power) that minimises squared error on the training points. Degree 1 is a straight line. Degree 9 has ten adjustable numbers for fifteen points and can wriggle through almost all of them.

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
degree  train error  test error
     1        0.127       0.198
     3        0.020       0.061
     9        0.007       4.021
```

Read the table across. Training error falls with every increase in degree. Test error falls, then rises. The straight line is too simple to follow a wave (**underfitting**). Degree 9 has bent itself around the noise in those particular fifteen points (**overfitting**), so it does badly on new ones.

**Break it on purpose.** Change `x_test, y_test = make_data(200, rng)` to `x_test, y_test = x_train, y_train` and run it again. These lines change:

```text
     1        0.127       0.127
     3        0.020       0.020
     9        0.007       0.007
```

Now you are testing on the training data. The second column copies the first and the most overfitted model looks like the best one. Every inflated result in machine learning is a version of this mistake.

## Take it further

- Raise the training set from 15 points to 200 and rerun. What happens to the degree-9 model, and why?
- Replace `np.polyfit` with your own: build a matrix whose columns are `x**0, x**1, ..., x**degree` and solve it with `np.linalg.lstsq` (L2 explains that function).
- Split the training data again into a training part and a **validation set**, and choose the degree using validation error only. Then report test error once. That is the standard workflow (L7).
