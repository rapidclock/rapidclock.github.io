---
title: "Linear Regression"
description: "The simplest model that learns: a weighted sum of the inputs. Fit it by gradient descent, see that the exact formula agrees, and read what the weights mean."
level: Beginner
time: 20 min
prereqs:
  - /ai/ml/learning-from-data/
  - /ai/math/gradient-descent/
next:
  - /ai/ml/logistic-regression/
---

## The problem

You have six flats with their size, number of rooms and rent, and want to price a seventh. Eyeballing a line through a scatter plot works for one feature. With two or twenty features you need a procedure.

## Building the idea

### Step 1: The model is a weighted sum

`rent = w_size × size + w_rooms × rooms + b`. Each weight says how much the prediction moves when that feature moves by one unit; the bias `b` is the prediction when every feature is zero. In vector form: `prediction = w · x + b`, a dot product ([Vectors and Matrices](/ai/math/vectors-and-matrices/)).

### Step 2: Score it with squared error

For each flat, take prediction minus actual rent, square it, and average over the flats: **mean squared error**. Squaring makes errors positive and makes big misses count much more than small ones.

### Step 3: Fit by gradient descent

The gradient of the loss with respect to a weight is "the average of error × that feature". If the model overshoots on large flats, the error is positive where size is large, the gradient for `w_size` is positive, and the update lowers `w_size`. Twenty lines of NumPy.

### Step 4: This loss is a bowl

Mean squared error for a linear model has one minimum and no local traps, so gradient descent always finds it. There is even an exact formula (least squares). The program computes both and they agree to three decimals: `w = [1.426, 0.734], b = 1.660`.

### Step 5: Read the weights

Each extra 10 m² adds about €143 a month; each extra room adds €73 on top. This readability is why linear models survive in medicine, economics and anywhere a decision must be explained.

### Step 6: Prepare the features

If one feature is in square metres and another in millions, the loss bowl becomes a narrow ravine and gradient descent crawls ([Gradient Descent](/ai/math/gradient-descent/)). Rescale each feature to a similar range first. A linear model can also fit curves if you hand it curved features (size squared); choosing features by hand like this was most of ML before deep learning.

### Step 7: Keep the weights small

Adding a penalty on the size of the weights (**ridge** uses squared size, **lasso** uses absolute size) trades a little training error for stability, and lasso pushes useless weights to exactly zero. This is the regularisation promised in [Learning from Data](/ai/ml/learning-from-data/).

## Try it yourself

{% include viz.html type="regression-line" %}

Each red square has a side equal to how far the line misses that point, so the total red area is the sum of squared errors the model is trying to shrink. Drag the slope and intercept sliders, click the plot to add a point, or let gradient descent or the exact formula do the fitting.

1. Fit the line by hand until the red area stops shrinking, then press Jump to exact fit and compare.
2. Choose One outlier and jump to the exact fit. One far-off point has a huge square, so the line tilts to shrink it. Squared error is very sensitive to outliers.
3. Choose Curved. Even the best line leaves misses above it at both ends and below it in the middle. A pattern in the misses means the model is the wrong shape.

## Getting the data ready

- **Scale the features** if you fit by gradient descent; [Preparing Data](/ai/ml/preparing-data/) measures what happens if you do not. The exact formula on this page does not need scaling.
- **Look for outliers.** Squared error punishes a large miss heavily, so one mistyped value can tilt the whole line. Plot each feature against the target before fitting.
- **Mind the units.** A weight is "change in the target per unit of the feature". Record the units, or the weights cannot be read.
- **A skewed target** such as price or income often fits better after taking its logarithm, so the model predicts ratios and not differences.
- Gaps and categories: fill and one-hot encode, as in [Preparing Data](/ai/ml/preparing-data/).

## Build it by hand

**What you will have at the end.** A model that predicts rent from size and rooms, trained from zero by gradient descent, and checked against the exact answer.

**Before you start.** [Gradient Descent](/ai/math/gradient-descent/). [Preparing data](/ai/ml/preparing-data/) explains why the sizes here are written in tens of square metres.

### Build 1: The data

Six flats, two features each, and the rent we want to predict.

```python
# Flats: [size in 10 m^2, rooms] -> rent in hundreds of euros.
X = np.array([[3.0, 1], [4.5, 2], [5.0, 2], [6.5, 3], [8.0, 3], [9.5, 4]])
y = np.array([7.0, 9.5, 10.0, 13.0, 15.0, 18.5])
```

`X` has one row per flat and one column per feature. `y` holds the answers, called **labels** or **targets**. The units are chosen so that all the numbers are of similar size; [Preparing Data](/ai/ml/preparing-data/) shows what happens when they are not.

### Build 2: Predict, measure, adjust

The model is a weighted sum: `rent = w1 * size + w2 * rooms + b`. The `w` values are **weights** and `b` is the **bias**, the prediction when every feature is zero. Start them at zero and improve them by gradient descent on mean squared error.

```python
# 1. Gradient descent on mean squared error.
w, b = np.zeros(2), 0.0
for step in range(20_000):
    error = X @ w + b - y                    # prediction minus truth, per flat
    w -= 0.01 * (2 / len(y)) * (X.T @ error)  # slope of the loss for each weight
    b -= 0.01 * (2 / len(y)) * error.sum()
print(f"gradient descent: w={np.round(w, 3)} b={b:.3f}")
```

`X @ w + b` predicts all six rents at once. `error` is how far each is off. The gradient for the weights is `X.T @ error`: for each feature, the errors weighted by that feature's values. If flats with large `size` are being under-predicted, the size weight goes up. The factor `2 / len(y)` comes from differentiating the average of squares.

### Build 3: The exact answer, for comparison

Linear regression is unusual: its best weights can be computed directly, with no loop.

```python
# 2. The exact answer (least squares), by solving a linear system.
Xb = np.column_stack([X, np.ones(len(y))])   # a column of 1s learns the bias
exact, *_ = np.linalg.lstsq(Xb, y, rcond=None)
print(f"exact solution:   w={np.round(exact[:2], 3)} b={exact[2]:.3f}")
```

Appending a column of ones lets the bias be learned as one more weight. `np.linalg.lstsq` (least squares) then solves for the weights that minimise squared error. The two methods agree to three decimals.

### Build 4: Use it

```python
flat = np.array([7.0, 3])
print(f"predicted rent for 70 m^2, 3 rooms: {100 * (flat @ w + b):.0f} euros")
print(f"mean squared error: {np.mean((X @ w + b - y) ** 2):.4f}")
```

A prediction is one dot product. The weights are readable: each extra 10 m² adds about 143 euros, each room about 73.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
gradient descent: w=[1.426 0.734] b=1.660
exact solution:   w=[1.426 0.734] b=1.660
predicted rent for 70 m^2, 3 rooms: 1384 euros
mean squared error: 0.0656
```

The `gradient descent` and `exact solution` lines must match.

**Break it on purpose.** Change `for step in range(20_000):` to `for step in range(200):` and run it again. These lines change:

```text
gradient descent: w=[1.602 0.627] b=0.754
predicted rent for 70 m^2, 3 rooms: 1385 euros
mean squared error: 0.1579
```

After 200 steps the weights have not settled: they are still far from the exact solution and the error is higher. Gradient descent gives you the answer only if you let it converge; comparing against a known answer is how you find out.

### Take it further

- Change `X` so that size is in square metres (30, 45, ...). Keep the learning rate and watch it diverge; then find a rate that works and count the steps it needs.
- Add **this page regularisation** (also called ridge): add `lam * w` to the weight gradient and see the weights shrink as `lam` grows.
- Compute R², the share of the variation in rent that the model explains: `1 - mse / np.var(y)`.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
w = zeros, b = 0
repeat:
    prediction = X · w + b                 # for every example at once
    error = prediction - y
    w = w - learning_rate * average(error * X)   # one slope per weight
    b = b - learning_rate * average(error)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Linear regression two ways: gradient descent and the exact formula."""
import numpy as np

def main() -> None:
    # Flats: [size in 10 m^2, rooms] -> rent in hundreds of euros.
    X = np.array([[3.0, 1], [4.5, 2], [5.0, 2], [6.5, 3], [8.0, 3], [9.5, 4]])
    y = np.array([7.0, 9.5, 10.0, 13.0, 15.0, 18.5])

    # 1. Gradient descent on mean squared error.
    w, b = np.zeros(2), 0.0
    for step in range(20_000):
        error = X @ w + b - y                    # prediction minus truth, per flat
        w -= 0.01 * (2 / len(y)) * (X.T @ error)  # slope of the loss for each weight
        b -= 0.01 * (2 / len(y)) * error.sum()
    print(f"gradient descent: w={np.round(w, 3)} b={b:.3f}")

    # 2. The exact answer (least squares), by solving a linear system.
    Xb = np.column_stack([X, np.ones(len(y))])   # a column of 1s learns the bias
    exact, *_ = np.linalg.lstsq(Xb, y, rcond=None)
    print(f"exact solution:   w={np.round(exact[:2], 3)} b={exact[2]:.3f}")

    flat = np.array([7.0, 3])
    print(f"predicted rent for 70 m^2, 3 rooms: {100 * (flat @ w + b):.0f} euros")
    print(f"mean squared error: {np.mean((X @ w + b - y) ** 2):.4f}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
gradient descent: w=[1.426 0.734] b=1.660
exact solution:   w=[1.426 0.734] b=1.660
predicted rent for 70 m^2, 3 rooms: 1384 euros
mean squared error: 0.0656
```

Gradient descent and the exact solver land on the same weights, which is the point of the comparison: the loop is not approximating some other answer, it is walking to the bottom of the same bowl. Read the weights as prices. A size weight of 1.426 means each extra 10 m² adds about 143 euros a month, and a rooms weight of 0.734 means each extra room adds about 73. A mean squared error of 0.0656 is in hundreds of euros squared, so a typical miss is about √0.0656 ≈ 0.26 hundred, or 26 euros.

## Where it shows up

- **Forecasting and pricing** baselines everywhere; always try it first.
- **A/B test analysis and economics** (with confidence intervals on weights).
- **Inside neural networks:** every layer starts with exactly this weighted sum. The final layer of an LLM is a linear map onto vocabulary scores.
- **Probing** in interpretability ([Interpretability and Safety](/ai/frontier/interpretability-and-safety/)) fits linear models to a network's internals.

## Limits

- Only straight-line relationships, unless you engineer features.
- Sensitive to outliers because errors are squared.
- Correlated features make individual weights unstable and hard to interpret.
- The output is unbounded, so it is the wrong tool for probabilities. That is the next page.

## Check yourself

<details class="check">
<summary>The weight on "rooms" is 0.73 with rent in hundreds of euros. Say what that means in a sentence.</summary>
<p>Holding size fixed, each extra room adds about €73 to the predicted monthly rent.</p>
</details>

<details class="check">
<summary>Why can gradient descent not get stuck in a bad local minimum here?</summary>
<p>The loss surface is a single bowl; every downhill path leads to the same bottom.</p>
</details>

<details class="check">
<summary>One flat's rent was mistyped as ten times its value. What happens to the fit and why?</summary>
<p>The line is dragged towards it: squaring makes that one error count a hundred times more than an ordinary miss.</p>
</details>
