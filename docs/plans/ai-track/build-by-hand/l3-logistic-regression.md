# Build it by hand: L3. Logistic regression

Program: `code/l3_logistic_regression.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A classifier that outputs the probability of passing an exam, trained with the same loop as linear regression and one extra function.

**Before you start.** L2 and M4.

## Build 1: Squash a score into a probability

A weighted sum can be any number. A probability must lie between 0 and 1. The **sigmoid** function maps one to the other.

```python
def sigmoid(z: np.ndarray) -> np.ndarray:
    return 1 / (1 + np.exp(-z))                  # squashes any number into (0, 1)
```

Large positive scores map near 1, large negative ones near 0, and a score of 0 maps to exactly 0.5.

## Build 2: The data

```python
# [hours studied, hours slept] -> passed the exam?
X = np.array([[1, 5], [2, 4], [2, 7], [3, 5], [4, 6], [5, 4], [6, 7], [7, 5], [8, 6], [9, 7.0]])
y = np.array([0, 0, 0, 0, 1, 0, 1, 1, 1, 1.0])
```

Ten students: hours studied, hours slept, and whether they passed (1) or failed (0). This is **binary classification**: the label is one of two classes.

## Build 3: Train with cross-entropy

Squared error is a poor fit for probabilities. Use the loss from M4: minus the log of the probability given to what actually happened.

```python
w, b = np.zeros(2), 0.0
for step in range(1, 20_001):
    p = sigmoid(X @ w + b)                   # predicted probability of passing
    w -= 0.05 * X.T @ (p - y) / len(y)       # gradient of cross-entropy loss
    b -= 0.05 * (p - y).mean()
    if step in (1, 100, 20_000):
        loss = -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))
        print(f"step {step:5d} loss={loss:.3f}")
```

Compare the update with L2's: it is the same line with `p - y` in place of the error. That is not a coincidence; differentiating cross-entropy through a sigmoid leaves exactly `p - y`. The printed loss starts at 0.693, which is `-log(0.5)`: with zero weights the model says 50% for everyone.

## Build 4: Read and use the model

```python
print(f"w={np.round(w, 2)} b={b:.2f}")
accuracy = np.mean((sigmoid(X @ w + b) > 0.5) == y)
print(f"training accuracy: {accuracy:.0%}")
for hours, sleep in ((2, 6), (5, 6), (8, 6)):
    print(f"study {hours}h, sleep {sleep}h: P(pass)={sigmoid(np.array([hours, sleep]) @ w + b):.2f}")
```

Both weights are positive: study and sleep each raise the chance of passing. Where `X @ w + b = 0` the probability is exactly 0.5; that line through the feature space is the **decision boundary**.

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
step     1 loss=0.693
step   100 loss=0.416
step 20000 loss=0.119
w=[1.59 1.43] b=-14.66
training accuracy: 100%
study 2h, sleep 6h: P(pass)=0.05
study 5h, sleep 6h: P(pass)=0.87
study 8h, sleep 6h: P(pass)=1.00
```

Loss must fall from 0.693. Training accuracy should be 90%: one student who studied five hours failed anyway, and no straight boundary gets all ten right.

**Break it on purpose.** Change `w -= 0.05 * X.T @ (p - y) / len(y)` to `w -= 0.05 * X.T @ (y - p) / len(y)` and run it again. These lines change:

```text
step   100 loss=101.278
step 20000 loss=nan
w=[-3399.69 -3099.6 ] b=499.93
training accuracy: 50%
study 2h, sleep 6h: P(pass)=0.00
study 5h, sleep 6h: P(pass)=0.00
```

The sign is flipped, so the weights move uphill. The loss rises from the first step and then overflows. Compare this with M5's sign bug: it is the same mistake.

## Take it further

- Predict for a student who studied 20 hours. The model is extremely confident. Should it be, given the data only went up to 9?
- Extend to three classes: replace the sigmoid with a softmax over three scores and `w` with a `(features, 3)` matrix. That is **multinomial logistic regression**, and it is the final layer of every neural network classifier.
- Add a weight penalty as in L2 and watch the probabilities become less extreme.
