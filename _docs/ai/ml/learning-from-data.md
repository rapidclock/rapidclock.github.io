---
title: "Learning from Data"
description: "Machine learning replaces hand-written rules with a function fitted to examples. The catch is that fitting the examples is easy; doing well on new ones is the whole game."
level: Beginner
time: 15 min
prereqs:
  - /ai/math/vectors/
next:
  - /ai/ml/linear-regression/
  - /ai/ml/trees-and-forests/
  - /ai/ml/clustering-and-pca/
  - /ai/neural-networks/training-in-practice/
---

## The problem

Write a function that decides whether an email is spam.

You start with rules. It contains "lottery". It has five exclamation marks. The sender's address is a string of digits. Each rule catches some spam and the list grows. Within a week the spammers write "l0ttery", and you add a rule for that. A year later you have two thousand rules, they contradict each other, and nobody dares delete one.

There is another way. Collect 100,000 emails that people have already marked as spam or not, and let a program find what separates them. When spammers change tactics, you collect fresh examples and run it again. You have traded *writing rules* for *collecting examples*.

That trade is machine learning. A [search program](/ai/search/) works with knowledge somebody wrote down. From here on, the knowledge comes from data.

It comes with one trap, which this page is about. Fitting the examples you have is easy. Doing well on examples you have not seen is the whole game.

## Building the idea

### Step 1: The setup

Every example is described by **features**: the inputs, as a list of numbers. For an email that might be how often each word appears, and how many messages the sender has sent before.

In **supervised learning**, each example also has a **label**: the right answer. Spam, or not.

A **model** is a function with adjustable numbers inside it, its **parameters**. **Training** means adjusting the parameters until the model's outputs match the labels. If the label is a number, such as a house price, the task is **regression**. If it is a category, such as spam or not, it is **classification**.

### Step 2: A loss turns "match the labels" into a number

"Match the labels" is too vague to optimise. So define a **loss**: one number that says how far the predictions are from the labels. Training is then a precise task: make the loss small.

You already have the parts. Squared error for numbers. Cross-entropy for categories ([Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/)). Gradient descent to push the loss down ([Gradient Descent](/ai/math/gradient-descent/)).

### Step 3: Memorising is not learning

Here is a model with a loss of exactly zero: store every training email with its label, and look the answer up.

It is perfect on the 100,000 emails it has seen and useless on the next one, unless that is an exact copy. Nobody wants a spam filter for last year's mail. The real goal is **generalisation**: doing well on data the model has *not* seen.

And that creates a measurement problem. The loss on the training data cannot tell a model that learned the pattern from one that memorised the examples. Both score well.

### Step 4: So hold some data back

The fix is simple, and it is the most important habit in the field. Before training, set aside part of the data. Fit on the **training set**. Measure on the **test set**, which the model never sees while it is being fitted.

The test score is your estimate of how the model will do in the real world. The training score is only a measure of how hard it tried.

### Step 5: Too simple, too flexible

Watch the two scores come apart. The program takes 15 points from a sine wave, adds a little noise, and fits three curves of increasing flexibility. It scores each on its 15 training points and on 200 fresh ones:

```text
degree  train error  test error
     1        0.127       0.198
     3        0.020       0.061
     9        0.007       4.021
```

**Degree 1** is a straight line. It cannot bend to follow a wave, so it is poor on both sets. This is **underfitting**: the model is too simple for the pattern.

**Degree 3** can bend twice. It follows the wave and does well on both.

**Degree 9** has enough freedom to pass close to all 15 points, so its training error is the best of the three. Between the points it wobbles, and beyond the first and the last of them it shoots away. The few test points out there bring in nearly all of its error, and on new data it is sixty times worse than degree 3. This is **overfitting**. It did not learn the wave. It learned the noise in those particular fifteen points.

If you had looked only at training error, you would have picked the worst model.

### Step 6: The diagnostic

Two numbers, read together, tell you what is wrong.

| Training error | Test error | Diagnosis | Try |
| --- | --- | --- | --- |
| High | High | Underfitting | A more flexible model, or better features |
| Low | High | Overfitting | More data, a simpler model, or a penalty on complexity |
| Low | Low | Working | Ship it |

High and low are measured against what is possible, not against 0. Here the noise alone costs 0.04 (its spread, 0.2, squared), so 0.061 is low. On new data no model gets below that floor. (On the training data it can, by learning the noise.) Real data has a floor too: some labels are wrong, and some of what decides the answer was never recorded. Nobody tells you how high it is. If a more flexible model does not help, you have probably reached it.

A penalty on complexity is called **regularisation**. More data is the strongest cure of the three: with 1,000 points in place of 15, the degree-9 curve has no room to swing.

Neural networks bend the "simpler model" advice. A very large one, stopped early, often does better on new data than a small one. [Choosing a Network's Layers](/ai/neural-networks/choosing-layers/) shows it and explains why.

### Step 7: Three sets, not two

One more trap. Suppose you try twenty variations of your model and keep the one with the best test score. You have now used the test set to make a choice, twenty times. The winner may simply be the one that got lucky on those particular test examples. You have overfitted to the test set, by hand.

So keep three sets. Train on the training set. Make every choice, which model, which settings, using a **validation set**. Touch the test set once, at the very end, to report an honest number.

### Step 8: Other kinds of learning, named

Everything above assumed labels. There are other arrangements, and the track will meet each.

- **Unsupervised learning**: no labels. Find structure in the data itself ([Clustering and PCA](/ai/ml/clustering-and-pca/)).
- **Self-supervised learning**: labels made from the data, such as "predict the next word". This is how LLMs are trained ([Language Models](/ai/transformers/language-models/)).
- **Reinforcement learning**: no labels, but a reward for good outcomes ([Monte Carlo Reinforcement Learning](/ai/monte-carlo/reinforcement-learning/), [From Base Model to Assistant](/ai/llms/base-model-to-assistant/), [Reasoning Models](/ai/frontier/reasoning-models/)).

The trap is the same in all of them: doing well on what you trained on proves nothing.

## What people get wrong

- **"Low training error means a good model."** It means the model fits what it was shown. A lookup table has zero training error.
- **"A more powerful model is always better."** With 15 points, the most flexible model was by far the worst. Flexibility has to be paid for with data.
- **"The test set is for tuning."** The moment you choose anything by its test score, the test score stops being an honest estimate.
- **"Overfitting is a bug in the code."** It is what flexible models do with too little data. The code can be perfect.
- **"A high test score means it will work in production."** Only if production data looks like the test data. A model tested on 2019 emails faces 2026 spammers.
- **"The model found the cause."** It found a pattern that predicts the label. Whether changing the feature would change the outcome is a different question, and one that data alone does not answer.

## Try it yourself

{% include viz.html type="fit-explorer" %}

Amber dots are the training points the model sees; small grey dots are test points it never sees. The thin grey curve is the hidden rule the data came from, and the bold blue curve is the fitted polynomial. The small plot on the right shows training and test error for every degree, with the current degree marked. Errors above 10 or below 0.001 are drawn on its edge.

1. Slide the degree from 1 to 12. Training error keeps falling the whole way. Test error falls, turns and rises. "best degree here" names its lowest point.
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

Read the table downwards. Training error falls with every increase in degree. Test error falls, then rises. The straight line is too simple to follow a wave (**underfitting**). Degree 9 has bent itself around the noise in those particular fifteen points (**overfitting**), so it does badly on new ones.

**Break it on purpose.** Change `x_test, y_test = make_data(200, rng)` to `x_test, y_test = x_train, y_train` and run it again. These lines change:

```text
     1        0.127       0.127
     3        0.020       0.020
     9        0.007       0.007
```

Now you are testing on the training data. The second column copies the first and the most overfitted model looks like the best one. Many inflated results in machine learning are a version of this mistake.

### Take it further

- Raise the training set from 15 points to 200 and rerun. What happens to the degree-9 model, and why? (Its test error falls from 4.021 to 0.046, a little below degree 3. Hardly a gap is left in which the curve could swing.)
- Replace `np.polyfit` with your own: build a matrix whose columns are `x**0, x**1, ..., x**degree` and solve it with `np.linalg.lstsq` ([Linear Regression](/ai/ml/linear-regression/) explains that function). Your coefficients come out with the lowest power first. `np.polyval` wants the highest first, so give `mse` the reversed list, `coeffs[::-1]`. (The table is then the same as before. Without the reversal you get no error, and 3.310 for degree 3.)
- Split the training data again into a training part and a **validation set**, and choose the degree using validation error only. Then report test error once. That is the standard workflow ([Evaluating Models](/ai/ml/evaluating-models/)). (Fit on the first 10 points and choose with the last 5: the validation errors are 0.202, 0.039 and 22.269, so degree 3 wins. Fitted again on all 15 points it has the test error 0.061.)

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
<p>Overfitting: the model has fitted details of its training examples that do not hold in general. Get more data, use a simpler model, or add regularisation.</p>
</details>

<details class="check">
<summary>Training error 28%, test error 30%. What happened and what would you try?</summary>
<p>Probably underfitting. The model cannot capture the pattern even on data it has seen. More data will not help. Try a more flexible model or more informative features. If neither helps, the labels are this noisy, and no model will do better.</p>
</details>

<details class="check">
<summary>Why is choosing a model by its test score a mistake?</summary>
<p>You would be fitting your choices to the test set. The winner's score is then partly luck, and you have no untouched data left to find out how much. Choose on a validation set.</p>
</details>

<details class="check">
<summary>In the program, degree 9 has the lowest training error. Why is it the worst model?</summary>
<p>With ten adjustable numbers and fifteen points it can pass close to every point, noise included. Where there are no points nothing holds it, so it leaves the true curve, most of all beyond the first and the last point.</p>
</details>

<details class="check">
<summary>A model gets 99% on a test set drawn from 2019 data. Should you expect 99% in 2026?</summary>
<p>No. The test score estimates performance on data like the test data. If the world has changed since, which for spam it certainly has, the estimate no longer applies.</p>
</details>
