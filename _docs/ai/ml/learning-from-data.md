---
title: "Learning from Data"
description: "Machine learning replaces hand-written rules with a function fitted to examples. The catch is that fitting the examples is easy; doing well on new ones is the whole game."
level: Beginner
time: 15 min
prereqs:
  - /ai/math/vectors-and-matrices/
next:
  - /ai/ml/linear-regression/
  - /ai/ml/trees-and-forests/
  - /ai/ml/clustering-and-pca/
  - /ai/neural-networks/training-in-practice/
---

## The problem

Write a function that decides whether an email is spam. You start with rules: contains "lottery", has many exclamation marks. Spammers adapt within a week and your rule list grows without end. The other approach: collect 100,000 emails that people already labelled, and let a program find the pattern. You have traded writing rules for collecting examples. Section 2 was about searching with knowledge you wrote down; from here on, the knowledge comes from data.

## Building the idea

### Step 1: The setup

Each example has **features** (the inputs, as a vector: word counts, sender reputation) and, in **supervised learning**, a **label** (the answer: spam or not). A **model** is a function with adjustable numbers, its **parameters**. **Training** adjusts the parameters so the model's outputs match the labels. Predicting a number is **regression**; predicting a category is **classification**.

### Step 2: A loss turns "match the labels" into a number

Measure how far predictions are from labels; training means making that number small. You already have the pieces: squared error for numbers, cross-entropy ([Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/)) for categories, gradient descent ([Gradient Descent](/ai/math/gradient-descent/)) to shrink them.

### Step 3: Memorising is not learning

A model that stores every training example scores perfectly on them and knows nothing about the next one. The goal is **generalisation**: doing well on data the model has not seen.

### Step 4: So hold some data back

Split the examples: fit on the **training set**, measure on a **test set** the model never touches during fitting. The test score is your estimate of real-world performance. This single habit is the most important practice in the field.

### Step 5: Too simple, too flexible

The program fits curves to 15 noisy points from a sine wave. A straight line cannot bend: high error on both sets (**underfitting**). A cubic fits well on both. A degree-9 polynomial threads nearly every training point (error 0.007) and swings wildly between them (test error 4.0): **overfitting**. It has learned the noise.

### Step 6: The diagnostic

Compare the two errors. Both high: the model is too simple or the features are poor. Training low and test high: too flexible for the amount of data. The cures for overfitting are more data, a simpler model, or a penalty on complexity (**regularisation**).

### Step 7: Three sets, not two

If you try twenty model variants and keep the one with the best test score, you have fitted the test set by hand. Keep a third, **validation**, set for making choices, and touch the test set once at the end.

### Step 8: Other kinds of learning, named

Without labels, find structure: **unsupervised** learning ([Clustering and PCA](/ai/ml/clustering-and-pca/)). With labels manufactured from the data itself, such as "predict the next word": **self-supervised** learning, which is how LLMs are trained ([Language Models](/ai/transformers/language-models/)). With rewards instead of labels: **reinforcement** learning (touched in [Game Trees: Minimax and Alpha-Beta](/ai/search/game-trees/), [From Base Model to Assistant](/ai/llms/base-model-to-assistant/) and [Reasoning Models](/ai/frontier/reasoning-models/)).

## Try it yourself

{% include viz.html type="fit-explorer" %}

Amber dots are the training points the model sees; hollow dots are test points it never sees. The dashed curve is the hidden rule the data came from, and the bold curve is the fitted polynomial. The small plot on the right shows training and test error for every degree, with the current degree marked.

1. Slide the degree from 1 to 12 and find the degree with the lowest test error. Notice that training error keeps falling the whole way.
2. At degree 9, press New sample a few times and watch the curve thrash. Then raise the number of training points to 100 and try again.
3. Set the noise to zero. With nothing random to memorise, a high degree stops hurting.

## Build it by hand

**What you will have at the end.** An experiment that fits three curves to the same fifteen points and shows, in a table, the difference between memorising data and learning from it.

**Before you start.** [NumPy for this track](/ai/math/numpy/), builds 3 and 7.

### Build 1: Make data with a known pattern

To study learning you need a case where you know the right answer. Invent a hidden rule, add noise, and see whether a model can recover the rule from samples.

```python
def make_data(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    x = rng.uniform(-1, 1, n)
    y = np.sin(3 * x) + rng.normal(0, 0.2, n)      # true pattern + noise
    return x, y
```

The rule is `sin(3x)`. The `rng.normal` term adds measurement **noise**: random error that carries no information. A model's job is to capture the rule and ignore the noise.

### Build 2: Score a fit

A fitted curve needs a score: how far are its predictions from the data, on average?

```python
def mse(coeffs: np.ndarray, x: np.ndarray, y: np.ndarray) -> float:
    return float(np.mean((np.polyval(coeffs, x) - y) ** 2))
```

**Mean squared error**: take each miss, square it so that big misses count for more and signs do not cancel, and average. `np.polyval` evaluates a polynomial (a curve of the form `a + b*x + c*x**2 + ...`) at the given points.

### Build 3: Hold back data the model never sees

The key move in all of machine learning: keep some data aside. Fit on the **training set**; judge on the **test set**.

```python
rng = np.random.default_rng(1)
x_train, y_train = make_data(15, rng)          # what the model sees
x_test, y_test = make_data(200, rng)           # what it will meet later
```

Both sets come from the same rule. The model will only ever be shown the first.

### Build 4: Fit curves of rising flexibility

```python
print("degree  train error  test error")
for degree in (1, 3, 9):
    coeffs = np.polyfit(x_train, y_train, degree)
    print(f"{degree:6d}  {mse(coeffs, x_train, y_train):11.3f}  {mse(coeffs, x_test, y_test):10.3f}")
```

`np.polyfit` finds the polynomial of the given **degree** (its highest power) that minimises squared error on the training points. Degree 1 is a straight line. Degree 9 has ten adjustable numbers for fifteen points and can wriggle through almost all of them.

### Check it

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

### Take it further

- Raise the training set from 15 points to 200 and rerun. What happens to the degree-9 model, and why?
- Replace `np.polyfit` with your own: build a matrix whose columns are `x**0, x**1, ..., x**degree` and solve it with `np.linalg.lstsq` ([Linear Regression](/ai/ml/linear-regression/) explains that function).
- Split the training data again into a training part and a **validation set**, and choose the degree using validation error only. Then report test error once. That is the standard workflow ([Evaluating Models](/ai/ml/evaluating-models/)).

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
train, validation, test = split(examples)

for each candidate model:
    fit the model's parameters on train
    score it on validation

best = the candidate with the best validation score
report best's score on test, once
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Underfitting and overfitting: fit curves of rising flexibility to noisy data."""
import numpy as np

def make_data(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    x = rng.uniform(-1, 1, n)
    y = np.sin(3 * x) + rng.normal(0, 0.2, n)      # true pattern + noise
    return x, y

def mse(coeffs: np.ndarray, x: np.ndarray, y: np.ndarray) -> float:
    return float(np.mean((np.polyval(coeffs, x) - y) ** 2))

def main() -> None:
    rng = np.random.default_rng(1)
    x_train, y_train = make_data(15, rng)          # what the model sees
    x_test, y_test = make_data(200, rng)           # what it will meet later
    print("degree  train error  test error")
    for degree in (1, 3, 9):
        coeffs = np.polyfit(x_train, y_train, degree)
        print(f"{degree:6d}  {mse(coeffs, x_train, y_train):11.3f}  {mse(coeffs, x_test, y_test):10.3f}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
degree  train error  test error
     1        0.127       0.198
     3        0.020       0.061
     9        0.007       4.021
```

Degree 1 is too stiff: both errors are high, so it underfits. Degree 3 has the right shape and the lowest test error. Degree 9 has the lowest training error of the three and a test error sixty times worse than degree 3: with fifteen points and ten coefficients it has bent itself through the noise. Change the seed in `main()` and run again; the degree 9 test error jumps around while the other two barely move.

## Where it shows up

Everywhere on the rest of the track. Concretely: spam filters, credit scoring, demand forecasting, ad ranking, medical image triage, and the pretraining of every LLM.

## Limits

- A model learns the data it is given, including its gaps and biases. If the future differs from the training data (**distribution shift**), test scores mislead.
- Labels cost money and contain mistakes.
- A fitted pattern is a correlation. It does not tell you what happens if you intervene.

## Check yourself

<details class="check">
<summary>Training error 1%, test error 30%. What happened and what would you try?</summary>
<p>Overfitting. More data, a simpler model, or regularisation.</p>
</details>

<details class="check">
<summary>Why is choosing a model by its test score a mistake?</summary>
<p>The test set then influenced a decision, so it no longer measures performance on unseen data.</p>
</details>

<details class="check">
<summary>A model gets 99% on a test set drawn from 2019 data. Should you expect 99% in 2026?</summary>
<p>Only if the world has not changed. Test scores assume the future looks like the test set.</p>
</details>
