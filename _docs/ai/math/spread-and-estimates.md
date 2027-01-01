---
title: "Averages, Spread and Estimates"
description: "How far values stray from their average, why the spread of a sum grows like √n, and how much to trust a number measured on a sample. The statistics behind initialisation, layer norm, attention's √d and every benchmark score."
level: Beginner
time: 20 min
math: true
prereqs:
  - /ai/math/vectors/
  - /ai/math/probability/
next:
  - /ai/math/entropy-and-cross-entropy/
  - /ai/ml/evaluating-models/
  - /ai/math/rank-and-svd/
  - /ai/math/continuous-distributions/
---

## The problem

You test a new prompt on 100 questions and it gets 72 right. The old prompt got 68. Do you ship the new one?

Think about what would happen if you tested it again on 100 *different* questions. You would not get exactly 72. You might get 75, or 66. If scores bounce around by that much on their own, a gap of 4 means nothing at all.

So the number 72 is only half the information. The other half is how far it could easily have been from that, and this page is about that second half. The same idea turns up in places that look unrelated: why attention divides by √d, why a network's starting weights are drawn from such a narrow range, and why its layers keep re-centring their numbers.

## Building the idea

### Step 1: An average hides the spread

Two coffee machines pour 10 ml of milk on average. One pours 9, 10, 11. The other pours 0, 10, 20. Same average, and only one of them is usable.

Write the average as $$\bar{x}$$ ("x bar"), or as μ (mu), its usual symbol for a whole population. It says where the values are centred. We need a second number for how far they stray.

### Step 2: Measure the typical distance

Take the second machine. The distances from the average are −10, 0 and +10. Averaging those gives 0, because the highs always cancel the lows. So square them first: 100, 0, 100. The average of the squares is 66.7, the **variance**.

Its unit is square millilitres, which nobody can picture. Take the square root to come back: 8.16 ml. That is the **standard deviation**, written σ (sigma). Read it as *the typical distance from the average*.

$$\sigma = \sqrt{\frac{1}{n}\sum_i (x_i - \bar{x})^2}$$

For the first machine it is 0.82. This page often just says **spread**, and always means the standard deviation.

### Step 3: Put everything on the same scale

A flat has 3 rooms and 80 square metres. Is it more unusual in rooms or in area? You cannot compare rooms with metres. You *can* ask, for each, how many spreads it is from the average:

$$z = \frac{x - \bar{x}}{\sigma}$$

This is **standardising**, and z is called a **z-score**. Whatever you started with, the result has average 0 and spread 1. (Only a column of equal values fails: its spread is 0, and you cannot divide by 0.) Both coffee machines become the same list:

```text
standardised: [-1.22  0.    1.22] [-1.22  0.    1.22]
```

You will do this to the columns of a table before training ([Preparing Data](/ai/ml/preparing-data/)), so that no feature shouts louder merely because of its units. A transformer does it to its own internal numbers in every block, under the name layer normalisation ([The Transformer](/ai/transformers/transformer-architecture/)).

### Step 4: The bell curve

Many quantities pile up around their average and thin out evenly on both sides: heights, measurement errors, the total of many dice. The shape is the **normal distribution**, also called Gaussian or the **bell curve**. Two numbers describe it completely, the average and the spread, so it is written $$\mathcal{N}(\mu, \sigma^2)$$. One fact about it is worth memorising. The program draws 100,000 values and counts:

```text
bell curve, share within 1, 2, 3 spreads: [0.684, 0.955, 0.997]
```

**About 68% lie within one spread, 95% within two, and 99.7% within three.** Two spreads out is unusual. Four is a sign that something else is going on.

A word on reading the curve. Its height is not a probability. The chance that somebody is *exactly* 170.000… cm tall is zero. The height is a **density**, and probability is the *area* under the curve between two values. That is why a density can be larger than 1.

`rng.normal(0, 1)` draws from this curve. It is where a network's starting weights come from, and the noise in a diffusion model.

### Step 5: Add random things up and the spread grows by √n

A walker flips a coin each second and steps left or right. After 100 steps, how far from the start? Not 100, because lefts and rights mostly cancel. Not 0 either, because they rarely cancel perfectly. The answer is about 10, which is √100.

The rule behind it: **for independent quantities, variances add.** With n of them the variance is n times as big, so the spread is only √n times as big.

This is not a curiosity. A dot product is a sum of d terms. Take vectors of random numbers with average 0 and spread 1. Each term is a product of two of them, and for independent numbers with average 0 the spreads multiply, so each term has spread 1 × 1 = 1:

```text
dot products of length    4: spread   2.0, after dividing by sqrt(d): 1.01
dot products of length   64: spread   7.8, after dividing by sqrt(d): 0.98
dot products of length 1024: spread  31.7, after dividing by sqrt(d): 0.99
```

The longer the vectors, the wilder the scores: about √d. Divide by √d and the spread is 1 again, whatever the length. **That is the √d in attention.** Without it, scores of 30 and −30 go into softmax, which answers with a flat 100% and 0%, and learning stops ([Attention](/ai/transformers/attention/)).

It also sets a network's starting weights. A neuron adds up n inputs, so with weights of spread 1 its output would have a spread of about √n. The next layer would multiply that again, and ten layers later the numbers have exploded. Starting the weights with a spread near 1/√n holds the signal steady ([Training in Practice](/ai/neural-networks/training-in-practice/)).

### Step 6: Average random things and the spread shrinks by √n

An average is a sum divided by n. The sum's spread grows by √n, and dividing by n leaves $$\sqrt{n}/n = 1/\sqrt{n}$$. Roll a die n times and average:

```text
average of   1 rolls: spread 1.708, formula 1.708
average of  25 rolls: spread 0.341, formula 0.342
average of 100 rolls: spread 0.171, formula 0.171
average of 400 rolls: spread 0.085, formula 0.085
```

This is why measuring more helps, and also why it is expensive: **four times the data buys only half the error.** The spread of an average has its own name, the **standard error**: $$\sigma / \sqrt{n}$$.

There is a bonus. A single die roll is flat, with every face equally likely. An average of 25 rolls follows a bell curve almost perfectly. That happens for nearly any starting shape, and it is the **central limit theorem**. It is the reason bell curves are everywhere, and the reason the 68–95 rule applies to averages even when it does not apply to the raw data.

It also explains the mini-batch. A slope averaged over 32 examples is a noisy estimate of the true slope, with an error about 1/√32 as large as from a single example. Going to 3,200 examples costs 100 times as much and is 10 times better, which is rarely a good trade.

### Step 7: Put error bars on a score

Back to 72 out of 100. A score is an average of 1s (right) and 0s (wrong). The spread of a single such answer is $$\sqrt{p(1-p)}$$, here √(0.72 × 0.28) = 0.45. (It comes from Step 2. Of 100 answers 72 lie 0.28 above the average and 28 lie 0.72 below it, so the variance is 0.72 × 0.28² + 0.28 × 0.72² = 0.72 × 0.28.) Divide by √100 for the standard error: 0.045. Two of those on each side cover about 95%:

```text
n=   100: score 0.72 +/- 0.090, which held in 94% of repeats
n=  1000: score 0.72 +/- 0.028, which held in 96% of repeats
n= 10000: score 0.72 +/- 0.009, which held in 95% of repeats
```

That range is a **confidence interval**. With 100 questions, the prompt's true ability could easily be anywhere from 63% to 81%. The old prompt's 68 is comfortably inside. You have learnt almost nothing about which is better.

The third column checks the claim by brute force: repeat the whole test 20,000 times and count how often the score lands in the range. It does, about 95% of the time.

A shortcut to carry in your head: **the error bar is roughly ±1/√n.** 100 questions gives ±10 points, 1,000 gives ±3, 10,000 gives ±1. Whenever somebody announces a 1-point gain on a 500-question benchmark, you now know what to ask.

### Step 8: Do two things move together?

Bigger flats cost more. How strongly? Standardise both columns, multiply them pair by pair, and average. When both are above average together, or below together, the product is positive. The result is the **correlation**, from −1 to +1:

```text
correlation of rent with size +0.96, with floor +0.26
```

Size and rent rise almost in step. The floor number says little.

You have met this calculation before. It is the **cosine** of [Vectors](/ai/math/vectors/), applied to two lists after subtracting their averages. Before dividing by the spreads, the same average product is called the **covariance**.

## What people get wrong

- **"The average describes a typical case."** Not if the data is lopsided. Put one billionaire in a room and the average person there is a millionaire. Look at the middle value (the **median**) as well.
- **"The standard error is the spread of the data."** The spread describes individual values and does not shrink with more data. The standard error describes your *average*, and does.
- **"Ten times the data, a tenth of the error."** About a third. It goes by the square root.
- **"The error bar covers every way I could be wrong."** It covers only the luck of which questions were drawn. If the questions are leaked, too easy, or unlike what your users ask, the interval is narrow and wrong.
- **"Correlation means one causes the other."** Ice-cream sales and drownings rise together, because of summer. A model that learns the link will still predict well, until something changes the summer.
- **"Everything is a bell curve."** Averages usually are. Incomes, word counts and file sizes are not, and there "three spreads out" happens all the time.

## Try it yourself

{% include viz.html type="averages" caption="Each run draws 3,000 averages. The thick bar reaches one spread to each side of the mean." %}

1. Start at n = 1 with the die. The shape is flat. Raise n slowly. When does it start to look like a bell?
2. Note the spread at n = 25, then find the n that halves it.
3. Switch the source to the lopsided one. Does the average still end up a bell? Does it take longer?
4. Pick "A question, right 72% of the time" and set n to 100. Which scores would not surprise you?
5. Switch to the bell curve and shade 2 spreads. Move the centre and the spread. What happens to the percentage?

## Build it by hand

**What you will have at the end.** The standard deviation, standardising and correlation from scratch, and a set of experiments that *measure* the √n rules instead of asking you to believe them.

**Before you start.** [NumPy for this track](/ai/math/numpy/), builds 3 and 7, and [Probability](/ai/math/probability/).

### Build 1: The typical distance

```python
def spread(x: np.ndarray) -> float:
    """Standard deviation: the typical distance from the mean."""
    distance = x - x.mean()
    variance = (distance ** 2).mean()        # average squared distance
    return float(np.sqrt(variance))          # back to the original units
```

Subtract, square, average, square root. The square root is only there to undo the squaring of the units.

### Build 2: Standardise

```python
def standardise(x: np.ndarray) -> np.ndarray:
    """How many standard deviations each value is from the mean."""
    return (x - x.mean()) / spread(x)
```

The two coffee machines show what it does and what it throws away:

```python
steady, wild = np.array([9.0, 10.0, 11.0]), np.array([0.0, 10.0, 20.0])
print(f"means {steady.mean():.0f} and {wild.mean():.0f}, spreads {spread(steady):.2f} and {spread(wild):.2f}")
print("standardised:", np.round(standardise(steady), 2), np.round(standardise(wild), 2))
```

The spreads differ by a factor of ten, and after standardising the lists are identical.

### Build 3: Count under the bell

```python
rng = np.random.default_rng(0)
z = rng.normal(0, 1, 100_000)
print("bell curve, share within 1, 2, 3 spreads:", [round(float((np.abs(z) < k).mean()), 3) for k in (1, 2, 3)])
```

`rng` is the seeded generator, and Builds 4 to 6 go on drawing from it. `np.abs(z) < k` is an array of true and false, and its mean is the share that is true.

### Build 4: Sums grow

```python
for d in (4, 64, 1024):
    q, k = rng.normal(0, 1, (4000, d)), rng.normal(0, 1, (4000, d))
    scores = (q * k).sum(axis=1)         # 4,000 dot products of random vectors
    print(f"dot products of length {d:4d}: spread {spread(scores):5.1f}, after dividing by sqrt(d): {spread(scores / np.sqrt(d)):.2f}")
```

Each row of `q` and `k` is one random vector, so `scores` holds 4,000 dot products. The spread follows √d: √1024 is 32, and it measures 31.7.

### Build 5: Averages settle

```python
# Averages of n rolls of a die: centred on 3.5, and tighter as n grows.
one_roll = spread(np.arange(1, 7))
for n in (1, 25, 100, 400):
    averages = rng.integers(1, 7, (20_000, n)).mean(axis=1)
    print(f"average of {n:3d} rolls: spread {spread(averages):.3f}, formula {one_roll / np.sqrt(n):.3f}")
```

This repeats the experiment "roll n dice and average them" 20,000 times. The spread of those 20,000 answers is the standard error, and it matches σ/√n to within 0.001.

### Build 6: Error bars, tested

```python
# A model that is right 72% of the time, tested on n questions.
for n in (100, 1000, 10_000):
    error = np.sqrt(0.72 * 0.28 / n)     # standard error of a share
    runs = rng.binomial(n, 0.72, 20_000) / n
    inside = (np.abs(runs - 0.72) < 2 * error).mean()
    print(f"n={n:6d}: score 0.72 +/- {2 * error:.3f}, which held in {inside:.0%} of repeats")
```

`rng.binomial(n, 0.72)` counts the correct answers in a test of n questions. The program pretends to know the true ability, 72%, and checks how often a test lands inside the error bar.

### Build 7: Correlation

```python
def correlation(x: np.ndarray, y: np.ndarray) -> float:
    """Average product of two standardised lists: +1 together, 0 unrelated, -1 opposite."""
    return float((standardise(x) * standardise(y)).mean())
```

```python
size = np.array([30.0, 50.0, 60.0, 80.0, 110.0])
rent = np.array([700.0, 900.0, 1300.0, 1250.0, 1900.0])
floor = np.array([3.0, 1.0, 4.0, 1.0, 3.0])
print(f"correlation of rent with size {correlation(size, rent):+.2f}, with floor {correlation(floor, rent):+.2f}")
```

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
means 10 and 10, spreads 0.82 and 8.16
standardised: [-1.22  0.    1.22] [-1.22  0.    1.22]
bell curve, share within 1, 2, 3 spreads: [0.684, 0.955, 0.997]
dot products of length    4: spread   2.0, after dividing by sqrt(d): 1.01
dot products of length   64: spread   7.8, after dividing by sqrt(d): 0.98
dot products of length 1024: spread  31.7, after dividing by sqrt(d): 0.99
average of   1 rolls: spread 1.708, formula 1.708
average of  25 rolls: spread 0.341, formula 0.342
average of 100 rolls: spread 0.171, formula 0.171
average of 400 rolls: spread 0.085, formula 0.085
n=   100: score 0.72 +/- 0.090, which held in 94% of repeats
n=  1000: score 0.72 +/- 0.028, which held in 96% of repeats
n= 10000: score 0.72 +/- 0.009, which held in 95% of repeats
correlation of rent with size +0.96, with floor +0.26
```

**Break it on purpose.** In `standardise`, forget to centre: change `return (x - x.mean()) / spread(x)` to `return x / spread(x)`. These lines change:

```text
standardised: [11.02 12.25 13.47] [0.   1.22 2.45]
correlation of rent with size +8.09, with floor +6.15
```

A correlation of 8 is impossible, so here the bug announces itself. In a real pipeline it would not. The columns would simply arrive off-centre, and training would be slower for no visible reason.

### Take it further

- Compare two models. Draw one score from a 72% model and one from a 68% model with 100 questions each, 20,000 times. How often does the *worse* model win?
- Do it again, but give both models the same questions: 60 easy ones that both always get right, and 40 hard ones that they get right 30% and 20% of the time. The averages are still 72 and 68, but the worse model now wins only half as often. Why?
- Replace the die with something very lopsided, such as `rng.exponential(1, ...)`. Does the √n rule still hold?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
spread(x):
    distance = x - average(x)
    return square root of average(distance * distance)

standardise(x): return (x - average(x)) / spread(x)

correlation(x, y): return average(standardise(x) * standardise(y))

error_bar(share, n):                 # covers about 95%
    return 2 * square root of (share * (1 - share) / n)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Mean, spread, the bell curve, 1/sqrt(n), error bars and correlation, all measured."""
import numpy as np

def spread(x: np.ndarray) -> float:
    """Standard deviation: the typical distance from the mean."""
    distance = x - x.mean()
    variance = (distance ** 2).mean()        # average squared distance
    return float(np.sqrt(variance))          # back to the original units

def standardise(x: np.ndarray) -> np.ndarray:
    """How many standard deviations each value is from the mean."""
    return (x - x.mean()) / spread(x)

def correlation(x: np.ndarray, y: np.ndarray) -> float:
    """Average product of two standardised lists: +1 together, 0 unrelated, -1 opposite."""
    return float((standardise(x) * standardise(y)).mean())

def main() -> None:
    rng = np.random.default_rng(0)

    steady, wild = np.array([9.0, 10.0, 11.0]), np.array([0.0, 10.0, 20.0])
    print(f"means {steady.mean():.0f} and {wild.mean():.0f}, spreads {spread(steady):.2f} and {spread(wild):.2f}")
    print("standardised:", np.round(standardise(steady), 2), np.round(standardise(wild), 2))

    z = rng.normal(0, 1, 100_000)
    print("bell curve, share within 1, 2, 3 spreads:", [round(float((np.abs(z) < k).mean()), 3) for k in (1, 2, 3)])

    for d in (4, 64, 1024):
        q, k = rng.normal(0, 1, (4000, d)), rng.normal(0, 1, (4000, d))
        scores = (q * k).sum(axis=1)         # 4,000 dot products of random vectors
        print(f"dot products of length {d:4d}: spread {spread(scores):5.1f}, after dividing by sqrt(d): {spread(scores / np.sqrt(d)):.2f}")

    # Averages of n rolls of a die: centred on 3.5, and tighter as n grows.
    one_roll = spread(np.arange(1, 7))
    for n in (1, 25, 100, 400):
        averages = rng.integers(1, 7, (20_000, n)).mean(axis=1)
        print(f"average of {n:3d} rolls: spread {spread(averages):.3f}, formula {one_roll / np.sqrt(n):.3f}")

    # A model that is right 72% of the time, tested on n questions.
    for n in (100, 1000, 10_000):
        error = np.sqrt(0.72 * 0.28 / n)     # standard error of a share
        runs = rng.binomial(n, 0.72, 20_000) / n
        inside = (np.abs(runs - 0.72) < 2 * error).mean()
        print(f"n={n:6d}: score 0.72 +/- {2 * error:.3f}, which held in {inside:.0%} of repeats")

    size = np.array([30.0, 50.0, 60.0, 80.0, 110.0])
    rent = np.array([700.0, 900.0, 1300.0, 1250.0, 1900.0])
    floor = np.array([3.0, 1.0, 4.0, 1.0, 3.0])
    print(f"correlation of rent with size {correlation(size, rent):+.2f}, with floor {correlation(floor, rent):+.2f}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
means 10 and 10, spreads 0.82 and 8.16
standardised: [-1.22  0.    1.22] [-1.22  0.    1.22]
bell curve, share within 1, 2, 3 spreads: [0.684, 0.955, 0.997]
dot products of length    4: spread   2.0, after dividing by sqrt(d): 1.01
dot products of length   64: spread   7.8, after dividing by sqrt(d): 0.98
dot products of length 1024: spread  31.7, after dividing by sqrt(d): 0.99
average of   1 rolls: spread 1.708, formula 1.708
average of  25 rolls: spread 0.341, formula 0.342
average of 100 rolls: spread 0.171, formula 0.171
average of 400 rolls: spread 0.085, formula 0.085
n=   100: score 0.72 +/- 0.090, which held in 94% of repeats
n=  1000: score 0.72 +/- 0.028, which held in 96% of repeats
n= 10000: score 0.72 +/- 0.009, which held in 95% of repeats
correlation of rent with size +0.96, with floor +0.26
```

Dot products spread out like √d until you divide by it. Averages tighten like 1/√n. The error bars hold in about 95% of repeats, as promised.

In NumPy, `x.std()` is the standard deviation. Some textbooks and tools divide by n − 1 instead of n, which corrects a small bias when the average itself comes from the same sample. With thousands of values you will not see the difference.

## Where it shows up

- **Scaled dot-product attention** divides by √d for exactly the reason in Step 5 ([Attention](/ai/transformers/attention/)).
- **Weight initialisation, batch norm and layer norm** all exist to keep the spread of the signal near 1 ([Training in Practice](/ai/neural-networks/training-in-practice/)).
- **Leaderboards and A/B tests** need error bars before anyone picks a winner ([Evaluating LLMs](/ai/llms/evaluating-llms/)).
- **Random forests** average many noisy trees, because an average is steadier than its parts ([Trees and Forests](/ai/ml/trees-and-forests/)).
- **Diffusion models** turn a picture into bell-curve noise a little at a time, and learn to go back ([Diffusion](/ai/images/diffusion-models/)).

## Limits

- The √n rules need *independent* draws. A hundred questions copied from one template, or a hundred frames of one video, carry far less information than a hundred separate ones.
- The error bar here is rough when n is small or the share is close to 0% or 100%. A test with 30 out of 30 right does not have zero uncertainty.
- Correlation sees straight-line links only. A perfect U-shaped relation can have a correlation of 0.
- The bell curve is the only curve on this page, and its shape was taken as given. Other quantities that can take any value, such as a waiting time, have curves of their own: [Distributions as Curves](/ai/math/continuous-distributions/). For an error bar on a statistic that has no formula, see [The Bootstrap](/ai/monte-carlo/bootstrap/).

## Check yourself

<details class="check">
<summary>Find the mean and standard deviation of 2, 4, 4, 6.</summary>
<p>The mean is 4. The squared distances are 4, 0, 0, 4, which average 2. The standard deviation is √2, about 1.41.</p>
</details>

<details class="check">
<summary>Your error bar is ±4 points. How many more questions do you need for ±1?</summary>
<p>Sixteen times as many in total. A quarter of the error needs 4² times the data.</p>
</details>

<details class="check">
<summary>A paper reports 81.3% against 80.1% on a benchmark of 1,000 questions. Are you convinced?</summary>
<p>No. The rule of thumb gives about ±3 points for each score (more precisely ±2.5), and the gap is 1.2.</p>
</details>

<details class="check">
<summary>Queries and keys have 64 numbers each, all with spread 1. What is the typical size of their dot product, and what do you divide by to bring it back to 1?</summary>
<p>About √64 = 8, so divide by 8.</p>
</details>

<details class="check">
<summary>A neuron adds up 256 inputs of spread 1. Roughly what spread should its weights have for the output to have spread 1?</summary>
<p>About 1/√256 = 1/16. Each product then has a spread of 1/16, and adding 256 of them multiplies the spread by 16.</p>
</details>

<details class="check">
<summary>Why square the distances in Step 2 when you could simply average them?</summary>
<p>The plain distances always average to exactly 0, because the average is the point where highs and lows balance. Squaring makes them all positive.</p>
</details>
