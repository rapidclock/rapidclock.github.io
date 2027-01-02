---
title: "Linear Regression"
description: "The simplest model that learns: a weighted sum of the inputs. Fit it by gradient descent, see that the exact formula agrees, and read what the weights mean."
level: Beginner
time: 25 min
prereqs:
  - /ai/ml/learning-from-data/
  - /ai/math/gradient-descent/
next:
  - /ai/ml/logistic-regression/
---

## The problem

You know the size, number of rooms and rent of six flats. A seventh comes on the market: 70 m², three rooms. What should it cost?

| Size (m²) | Rooms | Rent (€ per month) |
| --- | --- | --- |
| 30 | 1 | 700 |
| 45 | 2 | 950 |
| 50 | 2 | 1,000 |
| 65 | 3 | 1,300 |
| 80 | 3 | 1,500 |
| 95 | 4 | 1,850 |

With one feature you could plot size against rent and draw a line through the dots by eye. But there are two features here, and real problems have twenty or two thousand. You cannot eyeball a line in twenty dimensions. You need a procedure that finds it.

That procedure is the simplest model that learns anything, and its parts, a weighted sum, a loss, gradient descent, are the parts of most models after it, up to the largest neural networks.

## Building the idea

### Step 1: The model is a weighted sum

Guess that rent is built up like this:

```text
rent = w_size × size + w_rooms × rooms + b
```

Each **weight** says how much the prediction moves when that feature goes up by one unit. The **bias** `b` is a fixed starting amount. In vector form the model is `w · x + b`, a dot product ([Vectors](/ai/math/vectors/)).

The whole problem is now: which three numbers?

### Step 2: Score a guess with squared error

To choose between two settings of the weights, you need a score. For each flat, take the predicted rent minus the actual rent. Square it. Average over the flats. This is the **mean squared error**.

Squaring does two jobs. It makes every miss positive, so that an overshoot and an undershoot cannot cancel. And it makes large misses count for much more than small ones: being €200 out on one flat costs twice as much as being €100 out on two.

### Step 3: Fit by gradient descent

Start with every weight at zero. Then the model predicts a rent of 0 for every flat, and every error is large and negative. Which way should `w_size` move?

The gradient answers. For each weight, it is twice the average of *error × that feature* over the flats. The errors are all negative and the sizes all positive, so the gradient for `w_size` comes out strongly negative. Gradient descent steps against the gradient: `w_size` goes up. Exactly what you would do by hand.

Later on, when the fit is nearly right, the same formula does something subtler. If the model overshoots on *large* flats and undershoots on small ones, the positive errors line up with large sizes, the gradient for `w_size` is positive, and the weight comes down. Each weight is adjusted according to how its own feature lines up with the mistakes. [The Gradient of a Layer](/ai/math/gradient-of-a-layer/) works through where this formula comes from.

The program does this 20,000 times, in about five lines of NumPy.

### Step 4: This loss is a bowl

For a weighted-sum model with squared error, the loss as a function of the weights is shaped like a bowl: one lowest point, and downhill leads to it from everywhere. Gradient descent cannot get stuck somewhere bad. This is unusual, and it is why linear regression is such a reliable tool.

Because the shape is so simple, there is also an exact formula for the lowest point. There the slope is zero for every weight at once: `X.T @ (X @ w - y) = 0`. (Give `X` a column of ones, and the bias is one more weight.) Sorted, this is `X.T @ X @ w = X.T @ y`, one equation for each weight. It is called the **normal equation**, and choosing the weights with the smallest sum of squared errors is called **least squares**. The program computes both, and they agree:

```text
gradient descent: w=[1.426 0.734] b=1.660
exact solution:   w=[1.426 0.734] b=1.660
```

When a problem has an exact answer, use it to check your iterative method. You will rarely have that luxury again.

The single lowest point has one condition: no column may follow exactly from the others. Give the model the size twice, in square metres and in square feet, and the two can share the credit in any way. The bowl then has a level valley floor, and the normal equation has no single answer. `np.linalg.solve` stops with `Singular matrix`, or rounding lets it return one of the many answers, sometimes with enormous weights, without a word. `np.linalg.lstsq` returns the answer with the smallest weights.

### Step 5: Read the weights

The program measures size in tens of square metres and rent in hundreds of euros. So the model it found says:

- every extra 10 m² adds about €143 a month,
- every extra room adds about €73 on top of that,
- and there is a base of €166.

For the seventh flat: 1.426 × 7 + 0.734 × 3 + 1.660 = 13.84, which is €1,384.

You can read this model, argue with it and explain its answer to a customer. That is why linear models survive in medicine, lending and economics, wherever a decision has to be justified.

One caution. "An extra room adds €73" means: comparing flats *of the same size*. Rooms and size rise together in this data, and the model has had to split the credit between them. With features this entangled, the split is shaky, and a few more flats could move it a good deal.

### Step 6: Prepare the features

The units above were chosen so that all the numbers are of similar size. That was deliberate. Put size in square metres and it is about 25 times larger than the number of rooms. The bowl becomes a long narrow ravine, and gradient descent zigzags across it for a very long time ([Gradient Descent](/ai/math/gradient-descent/)). Rescale each feature to a similar range first. [Preparing Data](/ai/ml/preparing-data/) shows how.

Features are also how a "linear" model fits curves. Add a column containing size squared and the model can bend, while still being a weighted sum of its inputs. Before deep learning, inventing features like that by hand was most of the work of machine learning.

### Step 7: Keep the weights small

With many features and little data, a linear model overfits like anything else, usually by giving some weights huge values that happen to cancel on the training set.

The cure is to add a penalty on the size of the weights to the loss. **Ridge** regression penalises their squares, which makes the weights smaller as a group. **Lasso** penalises their absolute values, which pushes useless weights to exactly zero and so suggests which features can be dropped. (Of two features that say nearly the same it often drops one, and that one need not be useless.) Both give up a little training error for a model that is more stable on new data. This is the regularisation promised in [Learning from Data](/ai/ml/learning-from-data/).

## What people get wrong

- **"Linear means it can only fit straight lines."** Linear in the *weights*. Hand it curved features and it fits curves.
- **"A large weight means an important feature."** Weights depend on units. Measure size in square centimetres and its weight becomes tiny. Compare weights only after putting features on the same scale.
- **"The weight on rooms is what a room is worth."** It is the difference between flats of equal size. When features move together, the individual weights are unstable.
- **"The weights show what causes rent."** They show what predicts it in this data.
- **"Gradient descent and the formula are different models."** The same model and the same answer, reached two ways. The formula is exact but slow when there are very many features. Gradient descent scales.
- **"It is too simple to be worth trying."** It trains in a moment and is hard to get wrong. If a complicated model cannot beat it, that is worth knowing first.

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

- Change `X` so that size is in square metres (30, 45, ...). Keep the learning rate and watch it diverge; then find a rate that works and count the steps it needs. (You get `nan` after 160 steps at 0.01 and still at 0.0003. 0.0002 works, but after 20,000 steps the weight on rooms is 0.154 in place of 0.734. Three correct decimals take about 420,000 steps, against 8,600 in the units of the page.)
- Add **L2 regularisation** (also called ridge): change the line of the weights to `w -= 0.01 * ((2 / len(y)) * (X.T @ error) + lam * w)` and see the weights shrink as `lam` grows. (For `lam` = 0.1, 1 and 10 they are [1.437 0.671], [1.347 0.588] and [0.78 0.336]. At 0.1 the size weight is a little larger than without the penalty: size takes over part of the work of rooms, which says nearly the same.)
- Compute R², the share of the variation in rent that the model explains: `1 - mse / np.var(y)`. (1 − 0.0656 / 14.56 = 0.995. It is measured on the six flats the model was fitted to, so it promises nothing for a seventh.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
w = zeros, b = 0
repeat:
    prediction = X · w + b                 # for every example at once
    error = prediction - y
    w = w - learning_rate * 2 * average(error * X)   # one slope per weight
    b = b - learning_rate * 2 * average(error)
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

## Training it in practice

The bowl has one lowest point, so the fitting is the easy part. What mostly goes wrong is that the lowest point is not where you wanted it.

### The weights change every time you retrain

This month a room is worth €150. Next month, with a few new rows, it is worth minus €40. The predictions hardly moved. What happened?

Size and rooms rise together, so many different splits of the credit between them fit almost equally well. The bowl has a long flat valley, and a few new rows slide the lowest point along it. Practitioners call these **correlated features**. The program below refits the model on 500 different samples of 20 flats, where a room is really worth €70:

```text
1. Refit on 500 different samples of 20 flats
   lam=   0: weight on rooms  0.69 +/- 1.28, error on new flats 0.75
   lam=   1: weight on rooms  0.65 +/- 0.31, error on new flats 0.71
   lam=  10: weight on rooms  0.58 +/- 0.05, error on new flats 0.82
   lam= 100: weight on rooms  0.31 +/- 0.04, error on new flats 4.16
   lam=1000: weight on rooms  0.05 +/- 0.01, error on new flats 11.18
```

With no penalty the weight on rooms is right on average and useless in any single fit: 0.69, give or take 1.28. A ridge penalty of 1 cuts that spread to a quarter *and* lowers the error. At 100 the penalty is so strong that it pulls the weights away from the truth. In the program below the penalty is one change to the normal equation: `lam` is added to every number on the diagonal. (`A` there is `X` with the mean of each column taken off. That leaves the bias out of the penalty.) With it, `np.linalg.solve` has a single answer even when one column follows from the others.

So put a small ridge penalty on by default. Choose its strength by trying values ten times apart and keeping the best on validation data. Standardise the features first, or the penalty will fall mostly on whichever feature has the smallest spread. (A small spread needs a large weight.) And if you need to *explain* a weight, drop one of two features that say the same thing, or report them together.

### A few rows drag the whole line

One rent in twenty typed with an extra zero:

```text
2. One rent typed with an extra zero
   squared error: 70 m^2 with 3 rooms costs  2811 euros
   Huber        : 70 m^2 with 3 rooms costs  1403 euros
```

Squared error makes that one mistake count for more than all the other flats together. Look at the data first: sort by the largest errors and read the top twenty rows. Fix what is a typo. For what is genuine but extreme, use a loss that stops squaring beyond some distance. The **Huber loss** does this, and in the gradient it is one line: clip each error at a limit. If the quantity spans several powers of ten, such as prices or incomes, predict its logarithm.

### The loss grows or turns into `nan`

The learning rate is too high for the steepest direction of the bowl. The usual cause is a feature that was never rescaled. Rescale it first, and only then lower the rate.

<details class="check" markdown="1">
<summary>The program behind these numbers</summary>

```python
"""Two ways a linear model goes wrong on real data, and the usual repairs."""
import numpy as np

def flats(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    size = rng.uniform(3, 10, n)
    rooms = size / 2.2 + rng.normal(0, 0.15, n)          # rooms nearly follow from size
    return np.stack([size, rooms], axis=1), 1.4 * size + 0.7 * rooms + 1.7 + rng.normal(0, 0.8, n)

def ridge(X: np.ndarray, y: np.ndarray, lam: float) -> tuple[np.ndarray, float]:
    """Least squares plus lam * (size of the weights squared). The bias is not penalised."""
    A, t = X - X.mean(axis=0), y - y.mean()
    w = np.linalg.solve(A.T @ A + lam * np.eye(X.shape[1]), A.T @ t)
    return w, y.mean() - X.mean(axis=0) @ w

def main() -> None:
    rng = np.random.default_rng(0)
    X_new, y_new = flats(5000, rng)
    samples = [flats(20, rng) for _ in range(500)]
    print("1. Refit on 500 different samples of 20 flats")
    for lam in (0, 1, 10, 100, 1000):
        fits = [ridge(X, y, lam) for X, y in samples]
        rooms = np.array([w[1] for w, _ in fits])
        error = np.mean([np.mean((X_new @ w + b - y_new) ** 2) for w, b in fits])
        print(f"   lam={lam:4d}: weight on rooms {rooms.mean():5.2f} +/- {rooms.std():4.2f}, error on new flats {error:.2f}")

    print("2. One rent typed with an extra zero")
    X, y = flats(20, rng)
    y[3] *= 10
    for name, limit in (("squared error", np.inf), ("Huber", 1.0)):
        w, b = np.zeros(2), y.mean()
        for _ in range(50_000):
            pull = np.clip(X @ w + b - y, -limit, limit)  # Huber: no flat pulls harder than the limit
            w -= 0.01 * X.T @ pull / len(y)
            b -= 0.01 * pull.mean()
        print(f"   {name:13s}: 70 m^2 with 3 rooms costs {100 * (w @ [7, 3] + b):5.0f} euros")

if __name__ == "__main__":
    main()
```

</details>

## Where it shows up

- **Forecasting and pricing** baselines everywhere; always try it first.
- **A/B test analysis and economics** (with confidence intervals on weights).
- **Inside neural networks:** every layer starts with exactly this weighted sum. The final layer of an LLM is a linear map onto vocabulary scores.
- **Probing** in interpretability ([Interpretability and Safety](/ai/frontier/interpretability-and-safety/)) fits linear models to a network's internals.

## Limits

- Only straight-line relationships, unless you engineer features.
- Sensitive to outliers because errors are squared.
- Correlated features make individual weights unstable and hard to interpret.
- The output is unbounded, so it is the wrong tool for probabilities. [Logistic Regression](/ai/ml/logistic-regression/) turns it into one.

## Check yourself

<details class="check">
<summary>The weight on "rooms" is 0.73 with rent in hundreds of euros. Say what that means in a sentence.</summary>
<p>Between two flats of the same size, the one with an extra room is predicted to cost about €73 a month more.</p>
</details>

<details class="check">
<summary>Using the fitted model, predict the rent of a 50 m² flat with two rooms, and compare with the real one in the table.</summary>
<p>1.426 × 5 + 0.734 × 2 + 1.660 = 10.26, so €1,026. The real rent is €1,000. The model is €26 out.</p>
</details>

<details class="check">
<summary>Why can gradient descent not get stuck in a bad local minimum here?</summary>
<p>For a linear model with squared error the loss is a bowl with a single lowest point. There are no other dips to get caught in.</p>
</details>

<details class="check">
<summary>One flat's rent was mistyped as ten times its value. What happens to the fit and why?</summary>
<p>The line is dragged towards that flat. Its error is huge, and squaring makes it dominate the average, so the model sacrifices the fit on every other flat to reduce it.</p>
</details>

<details class="check">
<summary>You change size from tens of square metres to square metres. What happens to its weight, and to the predictions?</summary>
<p>The weight becomes ten times smaller and the predictions do not change. Gradient descent, though, diverges at the old learning rate. At one small enough to work it needs far more steps, unless the features are rescaled.</p>
</details>
