# Build it by hand: L2. Linear regression

Program: `code/l2_linear_regression.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A model that predicts rent from size and rooms, trained from zero by gradient descent, and checked against the exact answer.

**Before you start.** M5. [Preparing data](d1-preparing-data.md) explains why the sizes here are written in tens of square metres.

## Build 1: The data

Six flats, two features each, and the rent we want to predict.

```python
# Flats: [size in 10 m^2, rooms] -> rent in hundreds of euros.
X = np.array([[3.0, 1], [4.5, 2], [5.0, 2], [6.5, 3], [8.0, 3], [9.5, 4]])
y = np.array([7.0, 9.5, 10.0, 13.0, 15.0, 18.5])
```

`X` has one row per flat and one column per feature. `y` holds the answers, called **labels** or **targets**. The units are chosen so that all the numbers are of similar size; D1 shows what happens when they are not.

## Build 2: Predict, measure, adjust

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

## Build 3: The exact answer, for comparison

Linear regression is unusual: its best weights can be computed directly, with no loop.

```python
# 2. The exact answer (least squares), by solving a linear system.
Xb = np.column_stack([X, np.ones(len(y))])   # a column of 1s learns the bias
exact, *_ = np.linalg.lstsq(Xb, y, rcond=None)
print(f"exact solution:   w={np.round(exact[:2], 3)} b={exact[2]:.3f}")
```

Appending a column of ones lets the bias be learned as one more weight. `np.linalg.lstsq` (least squares) then solves for the weights that minimise squared error. The two methods agree to three decimals.

## Build 4: Use it

```python
flat = np.array([7.0, 3])
print(f"predicted rent for 70 m^2, 3 rooms: {100 * (flat @ w + b):.0f} euros")
print(f"mean squared error: {np.mean((X @ w + b - y) ** 2):.4f}")
```

A prediction is one dot product. The weights are readable: each extra 10 m² adds about 143 euros, each room about 73.

## Check it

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

## Take it further

- Change `X` so that size is in square metres (30, 45, ...). Keep the learning rate and watch it diverge; then find a rate that works and count the steps it needs.
- Add **L2 regularisation** (also called ridge): add `lam * w` to the weight gradient and see the weights shrink as `lam` grows.
- Compute R², the share of the variation in rent that the model explains: `1 - mse / np.var(y)`.
