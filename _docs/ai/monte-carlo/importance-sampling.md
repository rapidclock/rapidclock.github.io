---
title: "Importance Sampling"
description: "When the event you care about almost never happens, plain simulation almost never sees it. Importance sampling draws from a different distribution in which the event is common and corrects with weights. Learn the one-line identity behind it, how to choose the proposal, how it fails silently, and why it weakens as dimensions grow."
level: Intermediate
time: 30 min
math: true
prereqs:
  - /ai/monte-carlo/error-and-sample-size/
  - /ai/monte-carlo/sampling-from-distributions/
  - /ai/monte-carlo/variance-reduction/
next:
  - /ai/monte-carlo/quasi-monte-carlo/
papers:
  - veach-1995
---

## The problem

A component's stress follows a bell curve, and it fails when the stress is more than 4.5 standard deviations above normal. How likely is that?

For this toy case the exact answer is known: 3.4 in a million. Suppose it were not, and simulate. [How Wrong Is the Estimate](/ai/monte-carlo/error-and-sample-size/) did exactly this with a million draws and saw the event three times. For an answer good to 10% you need about a hundred occurrences, which means 29 million draws. If one draw is a line of NumPy, that is fine. If one draw is a finite-element simulation of a bridge, it is several lifetimes.

Rare events are often the ones that matter: a structure failing, a portfolio losing half its value, a queue overflowing, a packet arriving corrupted. And a plain simulation spends essentially all of its effort on the ordinary cases that contribute nothing to the answer.

The techniques of [the previous page](/ai/monte-carlo/variance-reduction/) do not help. They tidy up the noise in whatever the simulation produces, and what it produces is 999,997 uneventful runs.

So the question for this page: **how do you estimate the chance of something that almost never happens, without waiting for it to happen by itself?**

## Building the idea

### Step 1: Cheat, and keep accounts

Here is a blunt idea. If the event is too rare, change the experiment so that it is common. Then undo the effect of the change with arithmetic.

Take the smallest example. An outcome has probability 0.01. Instead of sampling it honestly, use a rigged process that produces it half the time. In ten draws you might see it three times, far more than it deserves.

Now correct for the rigging. Under the real probabilities the rare outcome should occur 1 time in 100. The rigged process produces it 50 times in 100. So each occurrence has been over-produced by a factor of 50 and should count for 0.01 / 0.5 = 0.02 of an occurrence. Ordinary outcomes are under-produced (50 times in 100 instead of 99) and each counts for 0.99 / 0.5 = 1.98.

Estimate the rare outcome's probability by adding up the corrected counts of its occurrences and dividing by the number of draws:

```text
ten draws, rare outcome marked: [0 1 1 1 0 0 0 0 0 0]  estimate 0.006
10,000 draws: estimate 0.01 (true 0.01)
```

With ten draws, three occurrences at 0.02 each give 0.06 / 10 = 0.006. With ten thousand, 0.0100. The rigged process delivered thousands of occurrences to average over, where honest sampling would have delivered about a hundred.

Three names. The distribution you care about is the **target**. The rigged one you actually draw from is the **proposal**. The correction factor for each draw, target probability divided by proposal probability, is its **importance weight**. The method is **importance sampling**.

### Step 2: The identity that makes it legal

Write *p* for the target and *q* for the proposal, and *f* for the quantity being averaged (here, 1 if the event occurred and 0 otherwise). The average of *f* under the target is a sum over all outcomes:

$$\sum_x f(x)\,p(x) \;=\; \sum_x f(x)\,\frac{p(x)}{q(x)}\,q(x)$$

The right side only multiplies and divides by *q*. But read it as an average: it is the average, under *q*, of *f* times the weight *p/q*. So:

> the average of *f* under the target = the average of (*f* × weight) under the proposal

Draw from *q*, multiply each *f* by its weight, and take the ordinary mean. The estimate is unbiased, and its standard error comes from the usual formula applied to the weighted values.

One condition is hidden in the division. The proposal must be able to produce every outcome that matters: wherever *f* times *p* is not zero, *q* must not be zero. A proposal that cannot reach part of the event will silently leave that part out of the answer.

### Step 3: The rare event, made common

Back to the bell curve and the threshold at 4.5. Use as proposal the same bell curve slid to the right, so that it is centred on the threshold. Half its draws now exceed 4.5. Each draw's weight is the height of the original curve at that point divided by the height of the shifted one.

The table tries five positions for the proposal, with 10,000 draws each.

```text
P(Z > 4.5), exact 3.398e-06, from 10,000 samples
proposal centre   estimate     standard error   relative
            0.0   0.000e+00    0.0e+00               -
            2.0   4.424e-06    5.4e-07           12.2%
            4.5   3.313e-06    7.5e-08            2.3%
            6.0   3.330e-06    1.3e-07            4.0%
            9.0   1.074e-06    9.7e-07           90.0%
plain sampling would need 576,772,877 samples for that standard error: 57,677 times as many
```

Centred at 0, the proposal is the target itself: plain sampling. It saw nothing and reports zero, with a standard error of zero, the false certainty of a sample that has not met the event.

Centred at 4.5, the estimate is 3.31 in a million with a relative error of 2.3%. The last line puts that in perspective: plain sampling would need 577 million draws for the same accuracy. Ten thousand did it. That is a factor of 58,000, in a different league from anything on the previous page.

The other rows show there is a best place to aim. Centred at 2, the proposal still under-produces the event. At 6 it has overshot a little and is still good. At 9 it has overshot badly: every draw exceeds 4.5, but almost all are far beyond it, in a region where the target is vanishingly thin. The part of the event that carries nearly all its probability, just above 4.5, is now the rare thing.

### Step 4: What makes a good proposal

The lesson of that table generalises. The ideal proposal puts its samples in proportion to *f* times *p*: where the quantity of interest is large *and* the target gives it real probability. For a rare event, that is the most likely way for the event to happen, which is nearly always just across the boundary. It is not the most dramatic part of the event, and it is not the centre of the target.

You cannot use the ideal proposal exactly, since writing it down requires the answer you are looking for. You approximate it, and there is one way to get the approximation dangerously wrong. Change the question to something ordinary, the average of x² under the standard bell curve, which is exactly 1. Try two proposals centred correctly at 0: one half as wide as the target, one twice as wide.

```text
estimating the average of x squared (exact 1.0) with proposals of different width, 5 runs each
  proposal width 0.5:  1.59+/-0.74  0.66+/-0.04  0.61+/-0.04  0.70+/-0.05  0.86+/-0.18
      last run: largest weight is 4.0% of the total, effective samples 503
  proposal width 2.0:  1.02+/-0.01  1.00+/-0.01  1.00+/-0.01  1.00+/-0.01  0.99+/-0.01
      last run: largest weight is 0.0% of the total, effective samples 6,623
```

The wide proposal is fine: between 0.99 and 1.02 every time. The narrow one gives 0.66, 0.61 and 0.70, each with a small standard error that excludes the true value, then 0.86 ± 0.18, and once 1.59 ± 0.74.

Here is what happened. The narrow proposal almost never produces values beyond ±2, where x² is large and the target still has real probability. About half the runs contain none, and the rest only a handful, so they are missing that part of the answer and come out low, with no sign of trouble. Occasionally a run produces one that lies further out still, at 2.3 or beyond. Its weight is enormous, because the target is far taller than the proposal out there, and that single draw throws the estimate upward. The average over all runs is still 1, as the identity promises. It gets there by being too low four times in five and far too high once in a while.

This is the central hazard of importance sampling: **a proposal that is too narrow gives estimates that are usually wrong and look right.** The weights can vary without limit, and in the worst cases the variance of the estimate is infinite. The half-width proposal above is such a case: for this question, any bell-curve proposal narrower than about 0.71 of the target's width has infinite variance. That is why its error bars cannot be trusted at any sample size. Over 2,000 repeats of that experiment, the typical estimate is 0.81 and two runs in three come out below 0.9.

The working rule: the proposal's tails must be at least as heavy as the target's wherever *f* matters. If unsure, make the proposal wider. A too-wide proposal wastes some samples. A too-narrow one lies.

### Step 5: Checking the weights

Since the danger lies in the weights, look at them. The standard summary is the **effective sample size**:

$$\text{ESS} = \frac{\left(\sum w\right)^2}{\sum w^2}$$

It answers: how many equally weighted samples would be worth as much as this weighted set? The reason for this particular formula: a weighted average of *n* equally noisy values has variance σ² Σw² / (Σw)², which is the variance of a plain average of (Σw)² / Σw² values.

```text
effective sample size by hand: 4.0 for equal weights, 1.06 when one weight dominates
```

Four equal weights are worth four samples. Weights of 10, 0.1, 0.1 and 0.1 are worth barely one: the estimate is being decided by a single draw. In the x² experiment the narrow proposal's last run had an effective sample size of 503 out of 10,000, and the wide one 6,623.

Treat the effective sample size as a smoke alarm. A low value is a sign of trouble, with one exception that comes below. A high value is not proof of safety: if no sample happened to land in the neglected region, the weights you have all look moderate. The runs that gave 0.66, 0.61 and 0.70 are the proof: each had 2,000 to 2,600 effective samples, and no weight above 0.6% of the total. The 503 belong to the run that gave 0.86, and the run that gave 1.59 had 62. The alarm rings where a rare value was caught, and stays quiet where it was missed. It is a convention for summarising weights, not a guarantee, and two further checks belong beside it. Look at the largest single weight as a share of the total. And repeat the whole estimate with different seeds, which shows whether the answers agree. Even that can be fooled. Ask for the chance that the value lies beyond 4.5 on *either* side, and keep the proposal at +4.5. Every seed answers about 3.4 in a million with an error of 2%, and the truth is 6.8. No check on the samples can report a region that no sample ever reaches. So work out first in how many ways the event can happen.

There is one more subtlety, in the last line of the program's output for this step:

```text
the proposal centred at 4.5, judged the same way: 4 effective samples
```

The proposal centred at 4.5, which did so brilliantly in Step 3, has an effective sample size of 4. Both facts are true. As a general-purpose stand-in for the target it is useless, since nearly all the target's probability is where that proposal rarely goes. For the single question it was designed for, it is excellent, because the high-weight samples near zero have *f* = 0 and do not enter the answer. A proposal is good or bad *for a particular question*. Judge a special-purpose proposal by the standard error of its estimate, and keep the effective sample size for cases where one weighted sample is used to answer many questions.

### Step 6: Many inputs, and why the method tires

Real failures depend on several things going wrong together. Suppose ten independent loads, each a standard bell curve, and failure when their total exceeds 15. The total has spread √10 ≈ 3.16, so this is a 4.7-standard-deviation event with probability about one in a million. (It has an exact answer, used here for checking.)

Where should the proposal go? The most likely way for ten loads to total 15 is for each to be 1.5: every load moderately high, which is far more probable than one load being enormous. So shift every input's mean to 1.5. The weight of a sample is the product of the ten per-input weights.

```text
ten inputs, P(sum > 15): exact 1.051e-06, estimate 1.060e-06 +/- 2.5e-08, 5005 of 10,000 samples in the region
```

Half the samples land in the failure region, and the estimate is 1.060 in a million ± 2%, against an exact 1.051.

That success hides a warning about dimension. Because the weight is a product over the inputs, small mismatches multiply. Give the proposal a spread 20% too wide in every input, which was the *safe* direction in one dimension, and watch the effective sample size:

```text
inputs   effective samples out of 10,000 (proposal 20% too wide in every input)
     1       9522
    10       6145
    50        643
   200         15
```

With one input, 95% of the samples are effective. With 200 inputs, 15 out of 10,000. A mismatch that costs 5% per dimension costs 0.95 to the power 200 overall. (That product predicts less than one effective sample at 200 inputs. The measured 15 is itself too optimistic, for the reason Step 5 gave: the largest weights are the ones a sample is least likely to contain.)

This is the reason importance sampling on its own does not solve high-dimensional problems such as the posterior distributions of Bayesian statistics. A proposal good enough in hundreds of dimensions at once is as hard to find as the answer. The methods that do work there either abandon independent proposals for small local moves ([Metropolis-Hastings](/ai/monte-carlo/metropolis-hastings/)) or apply importance sampling in many small steps with resampling in between ([Particle Filters](/ai/monte-carlo/particle-filters/)).

### Step 7: When the target is known only by its shape

In all of the above the weight was *p/q* with both heights computable. Often the target is known only up to a constant factor: you can compute a curve with the right shape but not the number that scales its area to 1. This is the normal situation in Bayesian inference.

If the weights are all wrong by the same unknown factor, divide it out. Replace the plain mean with a weighted average:

$$\text{estimate} = \frac{\sum w\, f}{\sum w}$$

Any constant multiplying every weight appears in the top and the bottom and cancels. This is **self-normalised importance sampling**.

Try it on a curve given only by its shape, θ⁷(1 − θ)³ for θ between 0 and 1, with uniform random numbers as the proposal. Its mean is known to be 8/12.

```text
mean of the unnormalised curve: 0.6675 +/- 0.0014 (exact 0.6667); effective samples 4703
```

The weighted average recovers 0.667. It comes with an error bar, as every estimate in this section must. The standard error of a self-normalised estimate has a one-line formula of its own:

$$\text{standard error} = \frac{\sqrt{\sum w^2\,(f - \text{estimate})^2}}{\sum w}$$

For this run it gives 0.0014. Repeating the whole estimate 4,000 times with fresh random numbers gives a scatter of 0.0014, so the formula can be trusted here. With equal weights it reduces to the familiar s/√n. The curve is one you will meet again: it is what you believe about a coin's bias after seeing seven heads and three tails, and [Bayesian Inference](/ai/monte-carlo/bayesian-inference/) starts from it.

The price is a small bias. A ratio of two averages is a biased estimator, as [How Wrong Is the Estimate](/ai/monte-carlo/error-and-sample-size/) showed, with a bias that shrinks in proportion to 1/n and is negligible when the effective sample size is large. Self-normalising often *reduces* the variance too, so many practitioners use it even when the constant is known. Do not use it for a rare event. The proposal at 4.5 had 4 effective samples out of 10,000. Divide by the sum of those weights, and a typical run answers 9.6 in a million where the truth is 3.4.

### Step 8: When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- rare events whose most likely cause you can identify
- a quantity dominated by a small region of the input space
- you already have samples from one distribution and need answers about another (reweighting)
- few to moderately many inputs, or a structure that lets you design the proposal input by input

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- you cannot say where the important region is: a badly aimed proposal is worse than plain sampling
- hundreds of interacting dimensions with no structure to exploit
- the proposal's tails are lighter than the target's
- you have no known-answer case, and no budget for replications, to validate against

</div>
</div>

## What people get wrong

- **"Aim the proposal at the event."** Aim it at where the event is *most probable under the target*: the edge of the failure region nearest the ordinary cases, not its dramatic interior.
- **"All my samples hit the event, so the estimate must be good."** The proposal centred at 9 in Step 3 hit every time and was off by a factor of three. Hits are only useful if they are the *typical* hits.
- **"The standard error is small, so the answer is right."** With a too-narrow proposal the standard error is computed from samples that have not seen the heavy weights. It fails for the same reason as the error bar of a heavy-tailed quantity.
- **"A high effective sample size means the proposal is fine."** It means the weights you happened to draw are even. It cannot report on regions you never sampled.
- **"Importance sampling is a variance reduction trick, so it can only help."** Unlike the methods on the previous page it can increase variance without limit.
- **"Weights can be computed directly as p/q."** In many dimensions, the product of densities underflows to zero. Add logarithms, and exponentiate only at the end. If that still underflows, subtract the largest log-weight first, as this page's program does for the effective sample size. All weights are then off by one common factor. It cancels in the effective sample size and in the weighted average of Step 7. In the plain estimate it does not: multiply the result by the exponential of that largest log-weight.

## Try it yourself

{% include viz.html type="importance-sampling" %}

The solid curve is the target. The dashed curve is the proposal the samples are drawn from. In the lower panel each sample is a stick as tall as its weight.

1. Start with the proposal at centre 0, width 1: plain sampling. Step to the second frame. How many of 400 samples reached the shaded region?
2. Slide **Proposal centre** to 3. Many samples now count, each with a small weight. Compare the run-to-run scatter with step 1.
3. Slide the centre to 6. Samples all land in the region, but far to the right. What happened to the scatter, and to the largest weight?
4. Change **Question** to *Average of x squared*, set the centre to 0 and the **width** to 0.5. Press **Sample again** several times and watch the estimate: mostly below 1, occasionally far above.
5. Widen the proposal to 2 and press **Sample again** a few times. The estimate stays close to 1, and no single stick towers over the rest. (The tallest is always drawn at full height.)

## Build it by hand

**What you will have at the end.** A general importance-sampling estimator with its standard error and effective sample size, applied to a tail probability, a ten-input failure probability, a deliberately bad proposal, and an unnormalised target.

**Before you start.** Densities from [Distributions as Curves](/ai/math/continuous-distributions/), and logarithms of products from [Exponentials and Logarithms](/ai/math/exponentials-and-logarithms/). `math.erfc` gives exact bell-curve tail areas for checking.

### Build 1: Helpers

```python
from math import erfc, sqrt

import numpy as np


def normal_tail(x: float) -> float:
    """Exact P(Z > x) for a standard normal Z."""
    return 0.5 * erfc(x / sqrt(2))


def log_normal_density(x: np.ndarray, mean: float = 0.0, spread: float = 1.0) -> np.ndarray:
    """Logarithm of the bell curve's height, without the constant that the weights never need."""
    return -((x - mean) ** 2) / (2 * spread**2) - np.log(spread)
```

Weights are ratios of densities, so any constant that appears in both target and proposal cancels. Working with logarithms turns the ratio into a difference and, for many inputs, the product into a sum.

### Build 2: The estimator and its diagnostics

```python
def importance_estimate(values: np.ndarray, weights: np.ndarray) -> tuple[float, float]:
    """Average of value x weight, with its standard error. Samples must come from the proposal."""
    terms = values * weights
    return float(terms.mean()), float(terms.std(ddof=1) / np.sqrt(len(terms)))


def effective_sample_size(weights: np.ndarray) -> float:
    """How many equally weighted samples these weights are worth."""
    return float(weights.sum() ** 2 / (weights**2).sum())
```

`importance_estimate` is the plain Monte Carlo estimator applied to the weighted values, so its standard error is the usual one.

### Build 3: A tail probability

```python
def tail_probability(threshold: float, shift: float, n: int, rng: np.random.Generator) -> tuple[float, float, float]:
    """P(Z > threshold), sampling from a bell curve moved to `shift`."""
    x = rng.normal(shift, 1.0, size=n)
    weights = np.exp(log_normal_density(x) - log_normal_density(x, mean=shift))     # target height / proposal height
    estimate, error = importance_estimate((x > threshold).astype(float), weights)
    return estimate, error, effective_sample_size(weights)
```

Three lines do the work: draw from the proposal, compute the weights, average the weighted indicator.

### Build 4: Ten inputs

```python
def sum_exceeds(threshold: float, inputs: int, shift: float, n: int, rng: np.random.Generator) -> tuple[float, float, int]:
    """P(sum of `inputs` independent standard normals > threshold), with every input's mean moved to `shift`."""
    x = rng.normal(shift, 1.0, size=(n, inputs))
    log_weights = (log_normal_density(x) - log_normal_density(x, mean=shift)).sum(axis=1)
    hit = x.sum(axis=1) > threshold
    estimate, error = importance_estimate(hit.astype(float), np.exp(log_weights))
    return estimate, error, int(hit.sum())
```

Each row of `x` is one sample of ten inputs. The log-weights of the ten inputs are summed across each row, which multiplies the ten weights.

### Build 5: An unnormalised target

```python
def self_normalised(values: np.ndarray, weights: np.ndarray) -> tuple[float, float]:
    """Weighted average and its standard error. Works when the weights are only known up to a constant factor."""
    estimate = float((values * weights).sum() / weights.sum())
    error = float(np.sqrt((weights**2 * (values - estimate) ** 2).sum()) / weights.sum())
    return estimate, error
```

The function returns the estimate and its standard error together, so that a caller cannot take one without the other.

### Build 6: The experiments

```python
rng = np.random.default_rng(0)

# A rare outcome (probability 0.01) sampled from a proposal that produces it half the time.
rare = rng.random(10) < 0.5
weights = np.where(rare, 0.01 / 0.5, 0.99 / 0.5)
print("ten draws, rare outcome marked:", rare.astype(int), " estimate", round(float(np.mean(rare * weights)), 4))
rare = rng.random(10_000) < 0.5
print("10,000 draws: estimate", round(float(np.mean(rare * np.where(rare, 0.02, 1.98))), 4), "(true 0.01)")
```

```python
truth = normal_tail(4.5)
print(f"\nP(Z > 4.5), exact {truth:.3e}, from 10,000 samples")
print("proposal centre   estimate     standard error   relative")
for shift in (0.0, 2.0, 4.5, 6.0, 9.0):
    estimate, error, _ = tail_probability(4.5, shift, 10_000, rng)
    relative = f"{error / estimate:8.1%}" if estimate > 0 else "       -"
    print(f"{shift:15.1f}   {estimate:.3e}    {error:.1e}        {relative}")
```

```python
estimate, error, _ = tail_probability(4.5, 4.5, 10_000, rng)
plain_needed = truth * (1 - truth) / error**2
print(f"plain sampling would need {plain_needed:,.0f} samples for that standard error: {plain_needed / 10_000:,.0f} times as many")
```

Plain sampling's variance for a probability *p* is p(1 − p)/n. Setting that equal to the square of the achieved standard error and solving for *n* gives the number of plain samples that would match it.

```python
exact_sum = normal_tail(15 / sqrt(10))
estimate, error, hits = sum_exceeds(15.0, 10, 1.5, 10_000, rng)
print(f"\nten inputs, P(sum > 15): exact {exact_sum:.3e}, estimate {estimate:.3e} +/- {error:.1e}, {hits} of 10,000 samples in the region")
```

```python
print("\nestimating the average of x squared (exact 1.0) with proposals of different width, 5 runs each")
for width in (0.5, 2.0):
    results = []
    for _ in range(5):
        x = rng.normal(0.0, width, size=10_000)
        w = np.exp(log_normal_density(x) - log_normal_density(x, spread=width))
        estimate, error = importance_estimate(x**2, w)
        results.append(f"{estimate:.2f}+/-{error:.2f}")
    print(f"  proposal width {width}: ", "  ".join(results))
    print(f"      last run: largest weight is {w.max() / w.sum():.1%} of the total, effective samples {effective_sample_size(w):,.0f}")
```

```python
print("\neffective sample size by hand:", effective_sample_size(np.array([1.0, 1.0, 1.0, 1.0])), "for equal weights,",
      round(effective_sample_size(np.array([10.0, 0.1, 0.1, 0.1])), 2), "when one weight dominates")
print("inputs   effective samples out of 10,000 (proposal 20% too wide in every input)")
for inputs in (1, 10, 50, 200):
    x = rng.normal(0.0, 1.2, size=(10_000, inputs))
    log_w = (log_normal_density(x) - log_normal_density(x, spread=1.2)).sum(axis=1)
    print(f"{inputs:6d}   {effective_sample_size(np.exp(log_w - log_w.max())):8.0f}")
print(f"the proposal centred at 4.5, judged the same way: {tail_probability(4.5, 4.5, 10_000, rng)[2]:.0f} effective samples")
```

Subtracting the largest log-weight before exponentiating scales all the weights by one constant, which the effective sample size ignores, and prevents the exponential from underflowing.

```python
# A curve known only by its shape: theta^7 * (1 - theta)^3 on 0..1. Its mean is 8/12.
theta = rng.random(10_000)
shape = theta**7 * (1 - theta) ** 3
estimate, error = self_normalised(theta, shape)
print(f"\nmean of the unnormalised curve: {estimate:.4f} +/- {error:.4f} (exact {8 / 12:.4f}); effective samples {effective_sample_size(shape):.0f}")
```

With a uniform proposal the weight is simply the curve's height.

### Check it

Run the complete program. It prints:

```text
ten draws, rare outcome marked: [0 1 1 1 0 0 0 0 0 0]  estimate 0.006
10,000 draws: estimate 0.01 (true 0.01)

P(Z > 4.5), exact 3.398e-06, from 10,000 samples
proposal centre   estimate     standard error   relative
            0.0   0.000e+00    0.0e+00               -
            2.0   4.424e-06    5.4e-07           12.2%
            4.5   3.313e-06    7.5e-08            2.3%
            6.0   3.330e-06    1.3e-07            4.0%
            9.0   1.074e-06    9.7e-07           90.0%
plain sampling would need 576,772,877 samples for that standard error: 57,677 times as many

ten inputs, P(sum > 15): exact 1.051e-06, estimate 1.060e-06 +/- 2.5e-08, 5005 of 10,000 samples in the region

estimating the average of x squared (exact 1.0) with proposals of different width, 5 runs each
  proposal width 0.5:  1.59+/-0.74  0.66+/-0.04  0.61+/-0.04  0.70+/-0.05  0.86+/-0.18
      last run: largest weight is 4.0% of the total, effective samples 503
  proposal width 2.0:  1.02+/-0.01  1.00+/-0.01  1.00+/-0.01  1.00+/-0.01  0.99+/-0.01
      last run: largest weight is 0.0% of the total, effective samples 6,623

effective sample size by hand: 4.0 for equal weights, 1.06 when one weight dominates
inputs   effective samples out of 10,000 (proposal 20% too wide in every input)
     1       9522
    10       6145
    50        643
   200         15
the proposal centred at 4.5, judged the same way: 4 effective samples

mean of the unnormalised curve: 0.6675 +/- 0.0014 (exact 0.6667); effective samples 4703
```

- Both rare-event estimates agree with their exact values to within about two standard errors.
- The x² experiment shows the two signatures of a bad proposal: estimates that disagree with each other by more than their error bars, and a visible share of the weight in one sample.
- The effective sample size falls steadily as inputs are added.

**Break it on purpose.** In the ten-input experiment, overshoot. Change the shift from `1.5` to `3.0`, so that the proposal expects a total of 30 instead of 15. The line becomes:

```text
ten inputs, P(sum > 15): exact 1.051e-06, estimate 2.652e-09 +/- 1.3e-09, 10000 of 10,000 samples in the region
```

Every sample is a failure, and the estimate is 400 times too small with an error bar that rules out the truth. The proposal now lives far inside the failure region. The part of the region that holds its probability, totals just over 15, is 4.7 standard deviations of the proposal away, which 10,000 draws essentially never reach. Different seeds give different wrong answers, nearly all far too low. This is Step 4's hazard in ten dimensions, and the only defence is the one this page keeps using: test the method on a case whose answer you know.

### Take it further

1. **Your turn.** A queue overflows if 30 or more requests arrive in a second. Arrivals per second are Poisson with mean 10. Design an importance-sampling proposal and state the weight. *Answer: propose from a Poisson with mean 30, so that about half the draws overflow. The weight of a draw k is (Poisson probability of k with mean 10) ÷ (the same with mean 30), which simplifies to e²⁰ × (1/3)ᵏ. The exact chance, for checking, is 2.51 in ten million.*
2. For the bell-curve tail, try a proposal that is exponential beyond the threshold: x = 4.5 + an exponential draw with rate 4.5. Every draw is in the region. Is the estimate better than the shifted bell curve's? (Much better: a standard error of 0.09% in place of 2.3%. Beyond 4.5 the bell curve falls almost exactly like this exponential, so the weights are nearly equal.)
3. Estimate P(sum > 15) by shifting only *one* input to 15 and leaving nine alone. Compare the estimate and its standard error with those from shifting all ten to 1.5, and with the exact value. (You get something like 10⁻³⁰ ± 10⁻³⁰, although half the samples are in the region. The standard error is tiny because the estimate is. One load of 15 is an absurdly unlikely way to reach 15, and the draws never come near the likely one.)
4. Use self-normalised importance sampling to estimate the *variance* of the θ⁷(1 − θ)³ curve. *The exact value is 32/1872 ≈ 0.0171.*
5. Repeat the dimension experiment with the proposal 20% too *narrow*. How fast does the effective sample size fall now? (Faster. Typical values are 8,500, 2,200, 120 and 8. They jump from seed to seed, and they flatter: the true value for 50 inputs is below 1.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
importance_sample(f, target p, proposal q, n):
    for i in 1..n:
        x_i = draw from q
        w_i = p(x_i) / q(x_i)             # in logs when there are many inputs
    estimate = mean(f(x_i) * w_i)         # p and q both fully known
    or
    estimate = sum(f * w) / sum(w)        # p known only up to a constant

choose q:
    centre it where f * p is largest       # the likeliest way for the event to occur
    tails at least as heavy as p's

check:
    standard error of f * w
    effective sample size = (sum w)^2 / sum(w^2)
    largest weight / sum of weights
    repeat with other seeds; test on a known answer
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Importance sampling: sample where it matters, then weight each sample by how over-represented it is."""
from math import erfc, sqrt

import numpy as np


def normal_tail(x: float) -> float:
    """Exact P(Z > x) for a standard normal Z."""
    return 0.5 * erfc(x / sqrt(2))


def log_normal_density(x: np.ndarray, mean: float = 0.0, spread: float = 1.0) -> np.ndarray:
    """Logarithm of the bell curve's height, without the constant that the weights never need."""
    return -((x - mean) ** 2) / (2 * spread**2) - np.log(spread)


def importance_estimate(values: np.ndarray, weights: np.ndarray) -> tuple[float, float]:
    """Average of value x weight, with its standard error. Samples must come from the proposal."""
    terms = values * weights
    return float(terms.mean()), float(terms.std(ddof=1) / np.sqrt(len(terms)))


def effective_sample_size(weights: np.ndarray) -> float:
    """How many equally weighted samples these weights are worth."""
    return float(weights.sum() ** 2 / (weights**2).sum())


def tail_probability(threshold: float, shift: float, n: int, rng: np.random.Generator) -> tuple[float, float, float]:
    """P(Z > threshold), sampling from a bell curve moved to `shift`."""
    x = rng.normal(shift, 1.0, size=n)
    weights = np.exp(log_normal_density(x) - log_normal_density(x, mean=shift))     # target height / proposal height
    estimate, error = importance_estimate((x > threshold).astype(float), weights)
    return estimate, error, effective_sample_size(weights)


def sum_exceeds(threshold: float, inputs: int, shift: float, n: int, rng: np.random.Generator) -> tuple[float, float, int]:
    """P(sum of `inputs` independent standard normals > threshold), with every input's mean moved to `shift`."""
    x = rng.normal(shift, 1.0, size=(n, inputs))
    log_weights = (log_normal_density(x) - log_normal_density(x, mean=shift)).sum(axis=1)
    hit = x.sum(axis=1) > threshold
    estimate, error = importance_estimate(hit.astype(float), np.exp(log_weights))
    return estimate, error, int(hit.sum())


def self_normalised(values: np.ndarray, weights: np.ndarray) -> tuple[float, float]:
    """Weighted average and its standard error. Works when the weights are only known up to a constant factor."""
    estimate = float((values * weights).sum() / weights.sum())
    error = float(np.sqrt((weights**2 * (values - estimate) ** 2).sum()) / weights.sum())
    return estimate, error


def main() -> None:
    rng = np.random.default_rng(0)

    # A rare outcome (probability 0.01) sampled from a proposal that produces it half the time.
    rare = rng.random(10) < 0.5
    weights = np.where(rare, 0.01 / 0.5, 0.99 / 0.5)
    print("ten draws, rare outcome marked:", rare.astype(int), " estimate", round(float(np.mean(rare * weights)), 4))
    rare = rng.random(10_000) < 0.5
    print("10,000 draws: estimate", round(float(np.mean(rare * np.where(rare, 0.02, 1.98))), 4), "(true 0.01)")

    truth = normal_tail(4.5)
    print(f"\nP(Z > 4.5), exact {truth:.3e}, from 10,000 samples")
    print("proposal centre   estimate     standard error   relative")
    for shift in (0.0, 2.0, 4.5, 6.0, 9.0):
        estimate, error, _ = tail_probability(4.5, shift, 10_000, rng)
        relative = f"{error / estimate:8.1%}" if estimate > 0 else "       -"
        print(f"{shift:15.1f}   {estimate:.3e}    {error:.1e}        {relative}")

    estimate, error, _ = tail_probability(4.5, 4.5, 10_000, rng)
    plain_needed = truth * (1 - truth) / error**2
    print(f"plain sampling would need {plain_needed:,.0f} samples for that standard error: {plain_needed / 10_000:,.0f} times as many")

    exact_sum = normal_tail(15 / sqrt(10))
    estimate, error, hits = sum_exceeds(15.0, 10, 1.5, 10_000, rng)
    print(f"\nten inputs, P(sum > 15): exact {exact_sum:.3e}, estimate {estimate:.3e} +/- {error:.1e}, {hits} of 10,000 samples in the region")

    print("\nestimating the average of x squared (exact 1.0) with proposals of different width, 5 runs each")
    for width in (0.5, 2.0):
        results = []
        for _ in range(5):
            x = rng.normal(0.0, width, size=10_000)
            w = np.exp(log_normal_density(x) - log_normal_density(x, spread=width))
            estimate, error = importance_estimate(x**2, w)
            results.append(f"{estimate:.2f}+/-{error:.2f}")
        print(f"  proposal width {width}: ", "  ".join(results))
        print(f"      last run: largest weight is {w.max() / w.sum():.1%} of the total, effective samples {effective_sample_size(w):,.0f}")

    print("\neffective sample size by hand:", effective_sample_size(np.array([1.0, 1.0, 1.0, 1.0])), "for equal weights,",
          round(effective_sample_size(np.array([10.0, 0.1, 0.1, 0.1])), 2), "when one weight dominates")
    print("inputs   effective samples out of 10,000 (proposal 20% too wide in every input)")
    for inputs in (1, 10, 50, 200):
        x = rng.normal(0.0, 1.2, size=(10_000, inputs))
        log_w = (log_normal_density(x) - log_normal_density(x, spread=1.2)).sum(axis=1)
        print(f"{inputs:6d}   {effective_sample_size(np.exp(log_w - log_w.max())):8.0f}")
    print(f"the proposal centred at 4.5, judged the same way: {tail_probability(4.5, 4.5, 10_000, rng)[2]:.0f} effective samples")

    # A curve known only by its shape: theta^7 * (1 - theta)^3 on 0..1. Its mean is 8/12.
    theta = rng.random(10_000)
    shape = theta**7 * (1 - theta) ** 3
    estimate, error = self_normalised(theta, shape)
    print(f"\nmean of the unnormalised curve: {estimate:.4f} +/- {error:.4f} (exact {8 / 12:.4f}); effective samples {effective_sample_size(shape):.0f}")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Rendering.** A path tracer has to average incoming light over all directions, and nearly all of it comes from a few: the lamps, and the mirror direction of shiny surfaces. Renderers sample those directions preferentially and weight the results. Without it a film frame would need far more rays.
- **Its origin.** The method was developed around 1950 by Herman Kahn and colleagues at RAND for nuclear shielding: the fraction of particles that get through a thick shield is tiny, so simulated particles were steered towards the far side and weighted down.
- **Reliability and safety.** Failure probabilities of structures, power grids and aircraft systems, typically one in a million or less, are estimated by sampling around the most likely failure point.
- **Finance.** Losses in the far tail of a portfolio, and options that pay only after extreme moves, are priced by shifting the simulated market towards the extreme scenario.
- **Learning from logged data.** A recommender system wants to know how a new policy would have performed, using logs gathered under the old one. Each logged action is weighted by (probability under the new policy) ÷ (probability under the old). In that field the weights are called inverse propensity scores, and the same idea is off-policy evaluation in [reinforcement learning](/ai/monte-carlo/reinforcement-learning/).
- **Survey statistics.** If a survey reached twice as many city dwellers as their share of the population, each counts for half. Survey weights are importance weights.
- **Communications.** Bit error rates of one in a billion are estimated by simulating with amplified noise and weighting the errors.

### The papers

{% include paper.html id="veach-1995" %}

## Limits

- **It needs insight into the answer.** The proposal encodes where you believe the important region is. Where that belief is wrong, the method fails without warning.
- **Weights degenerate with dimension.** Unless the proposal matches the target closely in every coordinate, a handful of samples end up carrying all the weight.
- **Its own diagnostics can be fooled.** Standard error, effective sample size and maximum weight all rest on the samples drawn, and cannot report on regions the proposal never visits.
- **Several failure routes need several proposals.** If a system can fail in two quite different ways, a proposal aimed at one will miss the other. Mixtures of proposals, and the multiple importance sampling of the paper above, exist for this.
- **Adaptive schemes help and add risk.** Methods that learn the proposal from early samples (the cross-entropy method, adaptive importance sampling) can find good proposals automatically, and can also lock on to the first failure route they discover.

## Check yourself

<details class="check">
<summary>An outcome has probability 0.002 under the target and 0.2 under the proposal. What is its importance weight, and what does that number mean?</summary>
<p>0.002/0.2 = 0.01. The proposal produces this outcome 100 times more often than the target does, so each occurrence counts as one-hundredth of an occurrence.</p>
</details>

<details class="check">
<summary>Why must the proposal be non-zero everywhere that f × p is non-zero?</summary>
<p>Outcomes the proposal can never produce are never sampled, so their contribution to the average is simply absent from the estimate, however many samples are drawn. The estimate converges to the wrong value.</p>
</details>

<details class="check">
<summary>You estimate a failure probability with a proposal centred deep inside the failure region. Every sample is a failure. Why might the estimate still be far too low?</summary>
<p>Most of the failure probability lies near the boundary, where failures are most likely under the target. A proposal centred far inside rarely samples the boundary, so the estimate omits most of the probability, and the standard error, computed from the samples it has, does not reveal this.</p>
</details>

<details class="check">
<summary>Compute the effective sample size of the weights 3, 1, 1, 1.</summary>
<p>(3 + 1 + 1 + 1)² / (9 + 1 + 1 + 1) = 36/12 = 3. Four samples, one of which counts triple, are worth three equally weighted ones.</p>
</details>

<details class="check">
<summary>A proposal matches the target well enough to keep 90% of samples effective in one dimension. Roughly what share is effective if the same per-dimension mismatch holds independently in 50 dimensions?</summary>
<p>About 0.9⁵⁰ ≈ 0.005, half a percent. Weights multiply across independent dimensions, so the loss compounds.</p>
</details>

<details class="check">
<summary>When do you need the self-normalised estimator, and what do you give up by using it?</summary>
<p>When the target density is known only up to an unknown constant factor, as with a Bayesian posterior: dividing by the sum of the weights cancels the constant. The estimator is slightly biased, with a bias that shrinks in proportion to 1/n.</p>
</details>
