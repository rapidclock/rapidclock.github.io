---
title: "Logistic Regression"
description: "Turn the weighted sum into a probability and you have a classifier. It is also, exactly, a single artificial neuron, so this page is the doorway to neural networks."
level: Beginner
time: 20 min
prereqs:
  - /ai/ml/linear-regression/
  - /ai/math/entropy-and-cross-entropy/
next:
  - /ai/ml/support-vector-machines/
  - /ai/ml/evaluating-models/
  - /ai/neural-networks/perceptron-to-mlp/
---

## The problem

Will a student pass, given hours studied and hours slept? The answer is yes or no, and you would like a probability. Linear regression gives numbers like 1.7 or −0.4, which are not probabilities, and it treats "very confidently correct" as an error to be reduced.

## Building the idea

### Step 1: Squash the sum

Compute the same weighted sum `z = w · x + b`, then pass it through the **sigmoid**, `1 / (1 + e^(−z))`, an S-shaped curve that maps any number into the range 0 to 1. Large positive `z` gives nearly 1, large negative nearly 0, and `z = 0` gives exactly 0.5.

### Step 2: What `z` means

It is the evidence for "yes", in units called log-odds or **logits**. Each feature adds or removes evidence in proportion to its weight. The word logit follows you all the way to LLMs, whose raw outputs are logits over the vocabulary.

### Step 3: The decision boundary is a straight line

The model says "yes" when `z > 0`. The set of points where `w · x + b = 0` is a line (a plane, with more features). On one side yes, on the other no, and the further from the line, the more confident.

### Step 4: Score with cross-entropy

The loss is `−log(probability given to the correct answer)` from [Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/). Confidently wrong costs a lot; confidently right costs almost nothing.

### Step 5: The gradient is the same shape as before

The slope of the loss for a weight is "average of (predicted probability − label) × feature". It is the linear-regression update with a sigmoid inside. This is not a coincidence; sigmoid and cross-entropy are designed to fit together.

### Step 6: More than two classes: softmax

Give each class its own weight vector and its own logit, then turn the logits into a distribution: exponentiate each and divide by the total. That is **softmax**. It is the last step of every neural classifier and every language model.

### Step 7: You have just built a neuron

Weighted sum, then a squashing function. [From Perceptron to Neural Network](/ai/neural-networks/perceptron-to-mlp/) starts from exactly this picture.

## Try it yourself

{% include viz.html type="logistic-boundary" %}

Circles are "yes" and crosses are "no". The background is shaded by the probability the model gives to "yes" at that spot, and the blue line is where that probability is exactly 0.5. The right plot is the sigmoid, with every point placed at its own `z`. Drag the three sliders, press Train, or click the plane to add a point.

1. On Separable, set the sliders by hand so the line splits the classes. Then multiply all three by 10. The line stays put, the shading sharpens, the points slide to the flat ends of the S, and the loss drops. This is why weights keep growing during training unless something penalises them.
2. Press Train on Overlapping. Some points stay on the wrong side of every line, so the loss levels off above 0.
3. Press Train on XOR-like. No straight line can put two opposite corners on the same side. That limit is where [From Perceptron to Neural Network](/ai/neural-networks/perceptron-to-mlp/) begins.

## Getting the data ready

- **Labels are 0 and 1.** Decide which class is 1 and write it down; every probability the model prints is "probability of class 1".
- **Check the class sizes.** If 1% of rows are positive, a model that always answers "no" is 99% accurate and useless. This is **class imbalance**. Keep it in mind when reading results ([Evaluating Models](/ai/ml/evaluating-models/)), and consider giving the rare class more weight in the loss.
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

The sign is flipped, so the weights move uphill. The loss rises from the first step and then overflows. Compare this with [Gradient Descent](/ai/math/gradient-descent/)'s sign bug: it is the same mistake.

### Take it further

- Predict for a student who studied 20 hours. The model is extremely confident. Should it be, given the data only went up to 9?
- Extend to three classes: replace the sigmoid with a softmax over three scores and `w` with a `(features, 3)` matrix. That is **multinomial logistic regression**, and it is the final layer of every neural network classifier.
- Add a weight penalty as in [Linear Regression](/ai/ml/linear-regression/) and watch the probabilities become less extreme.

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
    e = exp(each logit)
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

The first loss is 0.693, which is ln 2: with every weight at zero, the model says 50% for everyone, and −ln 0.5 = 0.693. By step 100 the boundary has found the gap, and by step 20,000 the loss is 0.119 with every student classified correctly. Read the weights as evidence: each hour of study adds 1.59 to the log-odds of passing and each hour of sleep adds 1.43, against a starting deficit of 14.66. Studying 5 hours and sleeping 6 gives `z = 1.59 × 5 + 1.43 × 6 − 14.66 ≈ 1.9`, and `sigmoid(1.9) ≈ 0.87`.

## Where it shows up

- **Click-through and conversion prediction** in advertising, at billions of features.
- **Credit and medical risk scores**, where each weight must be explainable.
- **The baseline for any classification task.** If a deep model does not beat it, something is wrong.
- **The output layer of every neural classifier and LLM** is softmax regression on learned features.

## Limits

- A straight boundary. If the classes are not separable by a line in the features you supply, it cannot separate them.
- On perfectly separable data the weights grow forever; use regularisation.
- Probabilities are only trustworthy if the model is calibrated ([Evaluating Models](/ai/ml/evaluating-models/)).

## Check yourself

<details class="check">
<summary>Why is the loss 0.693 at the first step?</summary>
<p>With zero weights the model says 0.5 for everyone, and <code>−ln(0.5) = 0.693</code>.</p>
</details>

<details class="check">
<summary>The model outputs 0.5 for an input. Where is that input?</summary>
<p>Exactly on the decision boundary, where <code>w · x + b = 0</code>.</p>
</details>

<details class="check">
<summary>What is the relationship between logistic regression and a neuron?</summary>
<p>They are the same computation: a weighted sum followed by a squashing function.</p>
</details>

<details class="check">
<summary>Softmax receives logits <code>[2, 2, 2]</code>. What does it output?</summary>
<p>One third each. Only differences between logits matter.</p>
</details>
