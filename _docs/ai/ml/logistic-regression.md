---
title: "Logistic Regression"
description: "Turn the weighted sum into a probability and you have a classifier. It is also, exactly, a single artificial neuron, so this page is the doorway to neural networks."
level: Beginner
time: 25 min
prereqs:
  - /ai/ml/linear-regression/
  - /ai/math/softmax-and-likelihood/
next:
  - /ai/ml/support-vector-machines/
  - /ai/ml/evaluating-models/
  - /ai/neural-networks/one-neuron/
papers:
  - goorbergh-2022
---

## The problem

Will a student pass the exam, given how many hours they studied and how many they slept the night before?

The answer is yes or no, and what you would really like is a probability: "87% likely to pass". Try the model you already have. Code pass as 1 and fail as 0 and fit a linear regression.

Two things go wrong. The model's output is a weighted sum, so it happily produces 1.7 for a diligent student and −0.4 for a lazy one. Neither is a probability. And squared error punishes the 1.7: the student passed, the model was *very* sure they would, and the loss treats that as a miss of 0.7 to be corrected. The fit bends to reduce its confidence in the easiest cases.

What is needed is a small change to the model, so that its output is always between 0 and 1, and a loss that understands probabilities.

## Building the idea

### Step 1: Squash the sum

Keep the weighted sum. Call it `z`:

```text
z = w · x + b
```

Then pass `z` through the **sigmoid** function, `1 / (1 + e^(−z))`. It is an S-shaped curve that turns any number into one between 0 and 1.

| `z` | −5 | −2 | 0 | 2 | 5 |
| --- | --- | --- | --- | --- | --- |
| sigmoid(`z`) | 0.01 | 0.12 | 0.50 | 0.88 | 0.99 |

Large positive `z` gives nearly 1. Large negative gives nearly 0. Zero gives exactly a half. The output can now be read as the probability of "pass", and no input can push it outside the range.

### Step 2: What `z` means

Think of `z` as the weight of evidence for "pass". Each feature adds to it or takes from it, in proportion to its weight. Zero means the evidence is balanced.

The trained program ends with weights 1.59 for hours studied and 1.43 for hours slept, and a bias of −14.66. Take a student who studied 5 hours and slept 6:

```text
z = 1.59 × 5 + 1.43 × 6 − 14.66 = 1.87        sigmoid(1.87) = 0.87
```

An 87% chance of passing. The large negative bias is the starting presumption: with no study and no sleep, you fail. Each hour of either chips away at it.

These scores have a name you will hear constantly: **logits**. The raw outputs of an LLM, one per word in its vocabulary, are logits.

`z` also has an exact meaning. The **odds** of passing are the chance of passing divided by the chance of failing, here 0.866 / 0.134 = 6.5, or 6.5 to 1. `z` is their natural logarithm, the **log-odds**: e^1.87 = 6.5. So each further hour of study adds 1.59 to `z`, which multiplies the odds by e^1.59 = 4.9.

### Step 3: The decision boundary is a straight line

The model says "pass" when the probability is above a half, which is when `z > 0`. The points where `z` is exactly zero form a straight line across the plane of study hours and sleep hours (a flat plane, with more features). One side is pass, the other fail, and the further a point is from the line, the more confident the model.

This is where using two features pays. In the data, one student studied 5 hours and failed. Another studied only 4 and passed. Hours of study alone cannot separate them. But the first slept 4 hours and the second slept 6, and the model's line, which tilts across both features, puts them on opposite sides: 27% and 57%.

### Step 4: Score with cross-entropy

The loss for one student is `−log(probability the model gave to what actually happened)`, the cross-entropy of [Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/).

| Model said | Student | Loss |
| --- | --- | --- |
| 87% pass | passed | 0.14 |
| 50% pass | passed | 0.69 |
| 13% pass | passed | 2.04 |
| 1% pass | passed | 4.61 |

Being right and confident costs almost nothing, and unlike squared error, being *more* confident and right always costs less. Being confidently wrong is punished without limit. This is the behaviour the problem asked for.

It also explains a number the program prints. At the first step, all weights are zero, so `z = 0` for every student and the model says 50% for everyone. The loss is `−log(0.5) = 0.693`.

### Step 5: The gradient has the same shape as before

How should a weight change? [Softmax and Likelihood](/ai/math/softmax-and-likelihood/) derived the slope for the score: prediction minus truth. The chain rule then multiplies by whatever the weight was multiplied by, its feature. So the slope of the loss for a weight is:

```text
average of (predicted probability − label) × feature
```

That is the linear-regression update, with the sigmoid applied to the prediction. If the model says 0.9 for a student who failed, the error is +0.9, and each weight is pushed down in proportion to that student's feature.

The tidy form is no accident. Sigmoid and cross-entropy were made for each other: the awkward terms from each cancel exactly, leaving "prediction minus truth".

### Step 6: More than two classes: softmax

For three or more classes, give each class its own weight vector and so its own logit. Then turn the logits into probabilities: raise *e* to each, and divide by the total. That is **softmax**.

Logits of 2, 1 and 0 become 0.67, 0.24 and 0.09. Bigger logits get bigger shares, every share is positive, and they add up to 1. With two classes, softmax reduces to the sigmoid.

Softmax is the last step of nearly every network that picks one class out of several, and of language models. (A yes-or-no network ends in a sigmoid.) When an LLM chooses the next word, it is doing softmax over its vocabulary.

### Step 7: You have just built a neuron

Look at the model again: a weighted sum of inputs, passed through a squashing function. That is exactly one artificial neuron. A neural network is many of these, wired in layers. [From Perceptron to Neural Network](/ai/neural-networks/perceptron-to-mlp/) starts from this picture.

## What people get wrong

- **"It is called regression, so it predicts a number."** It is a classifier. The name is historical: it regresses the *log-odds*.
- **"A straight boundary means a crude model."** It means straight in the features you give it. With good features, logistic regression is very hard to beat, and for years it ran the largest advertising systems there were.
- **"An output of 0.87 means 87% of such students pass."** Only if the model is **calibrated**. The number is what the model computed. Whether it matches reality is something you check ("The probabilities are off", below).
- **"The weights stop growing when the model is right."** If a line separates the classes perfectly, scaling up all the weights makes every prediction more confident and the loss smaller, for ever. Something must hold them back.
- **"Softmax picks the largest."** It gives a distribution. Choosing from it is a separate step.
- **"Accuracy is what it is trained on."** It is trained on cross-entropy, which rewards well-judged confidence. Accuracy only looks at which side of 0.5 each answer falls.

## Try it yourself

{% include viz.html type="logistic-boundary" %}

Circles are "yes" and crosses are "no". The background is shaded by the probability the model gives to "yes" at that spot, and the blue line is where that probability is exactly 0.5. The right plot is the sigmoid, with every point placed at its own `z`. Drag the three sliders, press Train, or click the plane to add a point.

1. On Separable, set the sliders by hand so the line splits the classes, with values between −1 and 1. Then multiply all three by 10. The line stays put, the shading sharpens, the points slide to the flat ends of the S, and the loss drops. This is why weights keep growing during training unless something penalises them.
2. Press Train on Overlapping. Some points stay on the wrong side of every line, so the loss levels off above 0.
3. Press Train on XOR-like. No straight line can put two opposite corners on one side and the other two on the other. That limit is where [From Perceptron to Neural Network](/ai/neural-networks/perceptron-to-mlp/) begins.

## Getting the data ready

- **Labels are 0 and 1.** Decide which class is 1 and write it down; every probability the model prints is "probability of class 1".
- **Check the class sizes.** If 1% of rows are positive, a model that always answers "no" is 99% accurate and useless. This is **class imbalance**. Keep it in mind when reading results ([Evaluating Models](/ai/ml/evaluating-models/)), and choose the threshold from the costs. Giving the rare class more weight in the loss does no more than move the threshold, and it spoils the probabilities ("One class is rare", below).
- **Scale the features**, as for [Linear Regression](/ai/ml/linear-regression/). It also makes the weights comparable with each other.
- **Rare categories** with a handful of rows each give one-hot columns the model cannot learn from. Group them into "other".
- Shared steps (gaps, splitting, the fit and transform recipe) are in [Preparing Data](/ai/ml/preparing-data/).

## Build it by hand

**What you will have at the end.** A classifier that outputs the probability of passing an exam, trained with the same loop as linear regression and one extra function.

**Before you start.** [Linear Regression](/ai/ml/linear-regression/) and [Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/).

### Build 1: Squash a score into a probability

A weighted sum can be any number. A probability must lie between 0 and 1. The **sigmoid** function maps one to the other.

```python
def sigmoid(z: np.ndarray) -> np.ndarray:
    return 1 / (1 + np.exp(-z))                  # squashes any number into (0, 1)
```

Large positive scores map near 1, large negative ones near 0, and a score of 0 maps to exactly 0.5.

### Build 2: The data

```python
# [hours studied, hours slept] -> passed the exam?
X = np.array([[1, 5], [2, 4], [2, 7], [3, 5], [4, 6], [5, 4], [6, 7], [7, 5], [8, 6], [9, 7.0]])
y = np.array([0, 0, 0, 0, 1, 0, 1, 1, 1, 1.0])
```

Ten students: hours studied, hours slept, and whether they passed (1) or failed (0). This is **binary classification**: the label is one of two classes.

### Build 3: Train with cross-entropy

Squared error is a poor fit for probabilities. Use the loss from [Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/): minus the log of the probability given to what actually happened.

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

Compare the update with [Linear Regression](/ai/ml/linear-regression/)'s: it is the same line with `p - y` in place of the error. That is not a coincidence; differentiating cross-entropy through a sigmoid leaves exactly `p - y`. The printed loss starts at 0.693, which is `-log(0.5)`: with zero weights the model says 50% for everyone.

### Build 4: Read and use the model

```python
print(f"w={np.round(w, 2)} b={b:.2f}")
accuracy = np.mean((sigmoid(X @ w + b) > 0.5) == y)
print(f"training accuracy: {accuracy:.0%}")
for hours, sleep in ((2, 6), (5, 6), (8, 6)):
    print(f"study {hours}h, sleep {sleep}h: P(pass)={sigmoid(np.array([hours, sleep]) @ w + b):.2f}")
```

Both weights are positive: study and sleep each raise the chance of passing. Where `X @ w + b = 0` the probability is exactly 0.5; that line through the feature space is the **decision boundary**.

### Check it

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

Loss must fall from 0.693, and training accuracy reaches 100%. The student who studied five hours and failed had slept only four, so a boundary that uses both features can put them on the right side.

**Break it on purpose.** Change `w -= 0.05 * X.T @ (p - y) / len(y)` to `w -= 0.05 * X.T @ (y - p) / len(y)` and run it again. These lines change:

```text
step   100 loss=101.278
step 20000 loss=nan
w=[-3399.69 -3099.6 ] b=499.93
training accuracy: 50%
study 2h, sleep 6h: P(pass)=0.00
study 5h, sleep 6h: P(pass)=0.00
study 8h, sleep 6h: P(pass)=0.00
```

The sign is flipped, so the weights move uphill. The loss rises from the first step and ends as `nan`. The weights have not overflowed. But some probabilities are now exactly 0 or 1, so the loss contains `0 * log(0)`, and NumPy answers `nan`. That also happens to a good model that is very sure. Libraries therefore compute the loss from the score. With `z = X @ w + b` it is `np.mean(np.logaddexp(0, z) - y * z)`, the same number without the `nan`. (`np.logaddexp(0, z)` is log(1 + e^z), computed without overflow.) Compare this with [Gradient Descent](/ai/math/gradient-descent/)'s sign bug: it is the same mistake.

### Take it further

- Predict for a student who studied 20 hours. The model is extremely confident. Should it be, given the data only went up to 9? (With 6 hours of sleep the chance of failing is 6 in a trillion. No data supports that. The model only continues its line, and nothing in the answer tells you that it has left the region it was trained on.)
- Extend to three classes: replace the sigmoid with a softmax over three scores and `w` with a `(features, 3)` matrix. That is **multinomial logistic regression**, and it is the final layer of most networks that pick one class out of several. (Give the two students who studied most a 2 and the other three who passed a 1. The loss starts at 1.099, which is ln 3, and ends at 0.210. For 5 hours of study and 6 of sleep the three probabilities are 0.14, 0.85 and 0.01.)
- Add a weight penalty as in [Linear Regression](/ai/ml/linear-regression/) and watch the probabilities become less extreme. (With `0.1 * w` added to the gradient of the weights, 0.87 for 5 and 6 hours becomes 0.69, and 0.05 for 2 and 6 hours becomes 0.11. One student lands on the wrong side.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
sigmoid(z) = 1 / (1 + exp(-z))

repeat:
    p = sigmoid(X · w + b)                 # predicted probability of "yes"
    w = w - learning_rate * average((p - y) * X)
    b = b - learning_rate * average(p - y)

softmax(logits):
    e = exp(each logit - largest logit)    # the same shares, and no overflow
    return e / sum(e)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Logistic regression: a line that outputs probabilities, trained by gradient descent."""
import numpy as np

def sigmoid(z: np.ndarray) -> np.ndarray:
    return 1 / (1 + np.exp(-z))                  # squashes any number into (0, 1)

def main() -> None:
    # [hours studied, hours slept] -> passed the exam?
    X = np.array([[1, 5], [2, 4], [2, 7], [3, 5], [4, 6], [5, 4], [6, 7], [7, 5], [8, 6], [9, 7.0]])
    y = np.array([0, 0, 0, 0, 1, 0, 1, 1, 1, 1.0])

    w, b = np.zeros(2), 0.0
    for step in range(1, 20_001):
        p = sigmoid(X @ w + b)                   # predicted probability of passing
        w -= 0.05 * X.T @ (p - y) / len(y)       # gradient of cross-entropy loss
        b -= 0.05 * (p - y).mean()
        if step in (1, 100, 20_000):
            loss = -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))
            print(f"step {step:5d} loss={loss:.3f}")

    print(f"w={np.round(w, 2)} b={b:.2f}")
    accuracy = np.mean((sigmoid(X @ w + b) > 0.5) == y)
    print(f"training accuracy: {accuracy:.0%}")
    for hours, sleep in ((2, 6), (5, 6), (8, 6)):
        print(f"study {hours}h, sleep {sleep}h: P(pass)={sigmoid(np.array([hours, sleep]) @ w + b):.2f}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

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

The first loss is 0.693, which is ln 2: with every weight at zero, the model says 50% for everyone, and −ln 0.5 = 0.693. At step 100 the loss is 0.416 and two of the ten students are still on the wrong side. The line separates all ten only after some 7,500 steps, and by step 20,000 the loss is 0.119. Read the weights as evidence: each hour of study adds 1.59 to the log-odds of passing and each hour of sleep adds 1.43, against a starting deficit of 14.66. Studying 5 hours and sleeping 6 gives `z = 1.59 × 5 + 1.43 × 6 − 14.66 ≈ 1.9`, and `sigmoid(1.9) ≈ 0.87`.

## Training it in practice

### The weights never settle

The loss keeps creeping down, the weights keep growing, and a tool may warn that the fit "did not converge". Your classes can be separated perfectly, at least in the training data, so more confidence always lowers the loss:

```text
1. Two classes with a clean gap between them
   decay  0.0: weight after 100, 10,000 and 100,000 steps: 3.4 7.8 10.1
   decay 0.01: weight after 100, 10,000 and 100,000 steps: 2.8 2.9 2.9
```

A little weight decay gives the loss a lowest point again. scikit-learn applies such a penalty unless you turn it off. If it happens with one feature that is suspiciously good, check whether that feature gives the answer away: a "date refunded" column will predict refunds perfectly.

### One class is rare

Two per cent of payments are fraud. You train, and the model catches 15% of it. The common reflex is to **balance** the classes: copy the rare rows until both are equally frequent, or invent new ones. It seems to work. Compare it with doing nothing except lowering the threshold:

```text
2. Fraud is 2.0% of new payments
   training  flag above  fraud caught  flags right  average probability
   plain            0.5           15%          64%                 2.0%
   balanced         0.5           83%           9%                24.4%
   plain           0.02           83%           9%                 2.0%
```

The last two rows catch the same fraud with the same share of false alarms. Balancing did not teach the model anything. It moved the threshold for you, and broke something on the way: the balanced model believes that 24% of payments are fraudulent, when 2% are. {% include paper.html id="goorbergh-2022" compact=true %} found the same on medical data, for several balancing methods.

So train on the data as it is and choose the threshold from the costs. If missing a fraud costs 50 times as much as a false alarm, flag anything above about 1 in 50. Balancing is still useful when there is so much data that you *want* to drop common rows to save time. Then correct the bias afterwards. Whatever you do, do not judge the result by accuracy: "never fraud" scores 98% ([Evaluating Models](/ai/ml/evaluating-models/)).

### The probabilities are off

Group the predictions: of all the cases given about 80%, did 80% happen? If not, a second, tiny logistic regression from the model's score to the true label, fitted on held-out data, repairs it. Plain logistic regression seldom needs this. Boosted trees, SVMs and neural networks often do.

<details class="check" markdown="1">
<summary>The program behind these numbers</summary>

```python
"""Weights that never stop growing, and rare classes: resample, or move the threshold?"""
import numpy as np

def sigmoid(z: np.ndarray) -> np.ndarray:
    return 1 / (1 + np.exp(-z))

def fit(X: np.ndarray, y: np.ndarray, decay: float = 0.0, steps: int = 3000, lr: float = 0.5) -> np.ndarray:
    """The last weight is the bias; it is not decayed."""
    A, w = np.column_stack([X, np.ones(len(X))]), np.zeros(X.shape[1] + 1)
    keep = np.append(np.ones(X.shape[1]), 0)
    for _ in range(steps):
        w -= lr * (A.T @ (sigmoid(A @ w) - y) / len(y) + decay * keep * w)
    return w

def predict(X: np.ndarray, w: np.ndarray) -> np.ndarray:
    return sigmoid(X @ w[:-1] + w[-1])

def main() -> None:
    X, y = np.array([[-2.0], [-1], [1], [2]]), np.array([0, 0, 1, 1])
    print("1. Two classes with a clean gap between them")
    for decay in (0.0, 0.01):
        print(f"   decay {decay:4}: weight after 100, 10,000 and 100,000 steps:",
              *(f"{fit(X, y, decay, steps)[0]:.1f}" for steps in (100, 10_000, 100_000)))

    rng = np.random.default_rng(0)
    def payments(n: int) -> tuple[np.ndarray, np.ndarray]:
        y = (rng.random(n) < 0.02).astype(int)            # 2% are fraud
        return rng.normal(0, 1, (n, 2)) + y[:, None] * np.array([1.6, 1.2]), y
    X, y = payments(20_000)
    X_new, y_new = payments(50_000)
    copies = np.concatenate([np.flatnonzero(y == 0), rng.choice(np.flatnonzero(y == 1), (y == 0).sum())])
    plain, balanced = fit(X, y), fit(X[copies], y[copies])
    print(f"2. Fraud is {y_new.mean():.1%} of new payments")
    print("   training  flag above  fraud caught  flags right  average probability")
    for name, w, threshold in (("plain", plain, 0.5), ("balanced", balanced, 0.5), ("plain", plain, 0.02)):
        p = predict(X_new, w)
        flagged = p > threshold
        print(f"   {name:8s}  {threshold:10}  {flagged[y_new == 1].mean():12.0%}  {y_new[flagged].mean():11.0%}  {p.mean():19.1%}")

if __name__ == "__main__":
    main()
```

</details>

## Where it shows up

- **Click prediction in advertising.** It did this job for years, with billions of weights. The largest systems are deep networks today, and their last step is still a sigmoid trained with this loss.
- **Credit and medical risk scores**, where each weight must be explainable.
- **The baseline for any classification task.** If a deep model does not beat it, use the simpler one.
- **The output layer of most neural classifiers and of LLMs** is softmax regression on learned features. With only two classes it is the logistic regression of this page.

## Limits

- A straight boundary. If the classes are not separable by a line in the features you supply, it cannot separate them.
- On perfectly separable data the weights grow forever; use regularisation.
- Probabilities are only trustworthy if the model is calibrated, and that has to be checked ("The probabilities are off", above).

## Check yourself

<details class="check">
<summary>Why is the loss 0.693 at the first step?</summary>
<p>All weights start at zero, so <code>z = 0</code> and the model predicts 0.5 for everyone. The loss is <code>−log(0.5) = 0.693</code>, the cost of a coin flip.</p>
</details>

<details class="check">
<summary>With the trained weights (1.59, 1.43, bias −14.66), what does the model predict for 2 hours of study and 6 of sleep?</summary>
<p><code>z = 3.18 + 8.58 − 14.66 = −2.90</code>, and the sigmoid of that is about 0.05. A 5% chance of passing.</p>
</details>

<details class="check">
<summary>The model outputs 0.5 for an input. Where is that input?</summary>
<p>Exactly on the decision boundary, where <code>w · x + b = 0</code> and the evidence is balanced.</p>
</details>

<details class="check">
<summary>What is the relationship between logistic regression and a neuron?</summary>
<p>They are the same thing: a weighted sum followed by a sigmoid.</p>
</details>

<details class="check">
<summary>Softmax receives logits <code>[2, 2, 2]</code>. What does it output, and what if they were <code>[102, 102, 102]</code>?</summary>
<p>One third each, both times. Softmax depends only on the differences between logits, so adding the same amount to all of them changes nothing. Programs use this: they subtract the largest logit first, because e^102 is too large for a 32-bit number.</p>
</details>

<details class="check">
<summary>Why does squared error suit this problem badly?</summary>
<p>It penalises a confident correct answer for overshooting the label, and it does not punish a confident wrong answer nearly enough. Cross-entropy does both the right way round.</p>
</details>
