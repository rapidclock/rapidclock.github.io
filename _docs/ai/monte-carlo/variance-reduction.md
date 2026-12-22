---
title: "Variance Reduction"
description: "Plain Monte Carlo pays a hundred times the work for each extra digit. Variance reduction gets the same answer from fewer samples by using what you already know about the problem. Build six techniques, measure what each one buys, and see the case where one of them makes things worse."
level: Intermediate
time: 30 min
math: true
prereqs:
  - /ai/monte-carlo/error-and-sample-size/
  - /ai/monte-carlo/sampling-from-distributions/
  - /ai/math/joint-distributions/
next:
  - /ai/monte-carlo/importance-sampling/
---

## The problem

A service reserves 100 units of capacity. Hourly demand averages 90 units with a standard deviation of 20. Demand above 100 overflows to on-demand capacity, which is expensive. You want the expected overflow per hour, and what raising the reservation to 105 would save.

Simulate it: draw a demand, compute the overflow, average. With 1,000 samples the answer comes back as about 3.95 units with a standard error of 0.27, an uncertainty of 7%. The saving from the extra capacity, estimated from two such runs, is 1.33 ± 0.34: you cannot tell whether the change is worth making.

[How Wrong Is the Estimate](/ai/monte-carlo/error-and-sample-size/) gave the price of doing better by brute force. The error is s/√n. To make it ten times smaller, run a hundred times as many samples. If each sample is one line of arithmetic, do that. If each is a ten-minute simulation of a data centre, you cannot.

The formula has two parts, and only one of them is fixed. Nothing can be done about the √n. But *s*, the spread of the quantity being averaged, depends on how the estimate is constructed, and there is more than one construction with the same average.

So the question for this page: **how do you rearrange a simulation so that it gives the same answer with far less scatter, without running more samples?**

## Building the idea

One principle is behind every technique here: **do not leave to chance anything you already know.** Each method identifies something known about the problem (a symmetry, a mean, how the inputs are distributed, the fact that two runs are being compared) and uses it to cancel noise that plain sampling would leave in.

This problem is simple enough to have an exact answer, 3.9559, which lets every method be checked. The measure of success throughout is: how many times fewer samples does the method need than plain sampling for the same accuracy? That is the ratio of the variances. To measure it honestly, each estimator is run 2,000 times and the scatter of its answers observed directly.

```text
exact expected overflow        3.9559

method (1,000 samples)         mean    spread   times fewer samples
plain                          3.950   0.2669
antithetic                     3.942   0.2250      1.4
control variate                3.938   0.1718      2.4
stratified                     3.956   0.0056   2268.3
```

Plain sampling is the baseline. The next three steps explain the other rows.

### Step 1: Antithetic pairs

Plain sampling can be unlucky: a batch might happen to contain mostly high demands. A simple way to rule that out is to make sure every high draw is matched by a low one.

Demand is built from a standard normal value *z*: demand = 90 + 20z. For every *z* you draw, also use −z. One gives a demand above 90, the other an equally unusual demand below it. Compute the overflow for both and average the pair. These mirrored draws are **antithetic variates**.

Why should this help? When one member of the pair gives a high overflow, the other gives a low one (usually zero). Their errors point in opposite directions and partly cancel within the pair.

The table says it helps a little: 1.4 times fewer samples. The cancelling is weak because overflow is so lopsided. The low-demand partner's overflow is zero whether demand was a little below 90 or far below. It cannot go *negative* to balance its partner's excess.

Now apply the same trick to a different quantity: how far demand lands from the forecast in either direction, |demand − 90|.

```text
a cost that is symmetric: |demand - 90|
plain                         15.935   0.3776
antithetic                    15.920   0.5289      0.5
```

The antithetic estimate is *worse* than plain sampling: it needs twice as many samples. This quantity is symmetric. A demand 15 above forecast and its mirror image 15 below have exactly the same miss. The second member of each pair repeats the first, so 1,000 samples contain only 500 distinct pieces of information.

The rule: antithetic pairs help when the output moves steadily in one direction as the input rises, help most when the relationship is close to a straight line, and hurt when the output treats high and low inputs alike.

### Step 2: Control variates

In any given batch of 1,000 simulated hours, the average demand will not be exactly 90. Perhaps it came out at 90.8. You know the true mean is 90, because you chose it. So you know this batch ran a little hot, and a batch with high demand will have overestimated the overflow.

Use that. Correct the overflow estimate by an amount proportional to how far the batch's average demand strayed:

$$\text{corrected} = \overline{\text{overflow}} - \beta\,\bigl(\overline{\text{demand}} - 90\bigr)$$

The quantity whose true mean you know (demand) is the **control variate**. The multiplier β says how many units of overflow error to expect per unit of demand error. That is the slope of the best straight line through a plot of overflow against demand, and it is estimated from the same samples:

$$\beta = \frac{\text{covariance of overflow and demand}}{\text{variance of demand}}$$

The correction averages to zero, since the batch's mean demand is right on average. So the corrected estimate has the same average as the plain one, with less scatter.

How much less depends on one number: the correlation ρ between the output and the control. The variance that remains is the fraction 1 − ρ² of the original.

```text
correlation of overflow with demand 0.746; predicted gain 1 / (1 - rho^2) = 2.3
```

Overflow and demand have correlation 0.75, which predicts 2.3 times fewer samples, and the table measured 2.4. The formula is worth memorising for what it says about choosing a control. A correlation of 0.75 gives a factor of 2. A correlation of 0.99 gives a factor of 50. The gains are all in the last few points of correlation.

So the best control is a quantity that closely tracks your output *and* whose mean you know exactly. The classic source is a simplified version of the same problem that has a formula. Pricing a complicated financial contract, use a simple contract on the same simulated prices. Simulating a complicated queue, use the textbook queue driven by the same arrivals. [Project: Pricing an Option](/ai/monte-carlo/project-option-pricing/) gets a factor in the thousands this way.

### Step 3: Stratified sampling

A thousand random draws do not cover the range of demand evenly. By chance, some regions get more points than their share and others fewer. That unevenness is pure noise, and it can be removed.

Recall from [Sampling from Any Distribution](/ai/monte-carlo/sampling-from-distributions/) that a demand is produced by putting a uniform number through the inverse of the cumulative curve. Instead of drawing 1,000 uniform numbers at random, cut the line from 0 to 1 into 1,000 equal slices and draw exactly one number in each. Every slice of the demand distribution, from the lowest 0.1% to the highest 0.1%, is now represented exactly once. The slices are **strata**, and this is **stratified sampling**.

The table's last row: 2,268 times fewer samples. A thousand stratified samples do the work of two million random ones.

The size of the gain has a reason. Scatter in a plain estimate comes from two sources: variation of the output *between* slices, and variation *within* a slice. Stratifying removes the first entirely. With a thousand thin slices of a smooth function, almost nothing varies within a slice, so almost nothing is left.

That is also the limitation. The method needs you to cut the input space into slices, and it worked so well here because there is one input.

### Step 4: Several inputs: Latin hypercube sampling

Suppose demand is the total of five regions, each uncertain. To stratify fully you would slice each input and take every combination of slices. Ten slices per input is 100,000 combinations for five inputs, and $$10^{20}$$ for twenty. This is the grid from an earlier page, with the same fate.

A compromise keeps most of the benefit. Slice each input into *n* slices, where *n* is the number of samples you intend to run. Arrange for each input's samples to use each of its slices exactly once. Then pair the inputs up at random: sample 1 might use slice 37 of the first input, slice 802 of the second, and so on. Every input, looked at on its own, is perfectly stratified. Only the *combinations* are left to chance. This is **Latin hypercube sampling**.

```text
five regions (five inputs)
plain                          3.963   0.2636
Latin hypercube                3.960   0.1607      2.7
conditioning                   3.960   0.2171      1.5
```

With five inputs, the Latin hypercube row shows 2.7 times fewer samples. (The third row belongs to the next step.) Far from the two thousand of Step 3, because overflow depends on the *combination* of regions (several running high at once), which Latin hypercube sampling does not control. It removes the part of the noise that comes from each input separately. For models that are close to a sum of separate effects, that is most of the noise. It never hurts, and it costs almost nothing, which is why it is the default sampling scheme in much engineering software.

### Step 5: Conditioning: do part of it exactly

The last row of that block uses a different idea. Simulate four of the five regions. Given their total, the fifth region is a single normal variable, and the expected overflow over one normal variable has an exact formula. So do not sample the fifth region at all. For each simulated set of four, compute the exact average over the fifth, and average those.

The gain here is modest, 1.5 times, because one input of five was removed. The principle is general and sometimes dramatic: **whatever part of the problem can be averaged exactly, average exactly, and simulate only the rest.** Each random draw you replace with its exact average is noise removed at no cost. This is called **conditioning** (in statistics, Rao-Blackwellisation, after the two people who proved it can never increase variance).

### Step 6: Comparing two designs: common random numbers

Back to the decision. How much overflow does raising capacity from 100 to 105 save? The obvious approach runs the simulation twice, once at each capacity, and subtracts.

```text
saving from capacity 105 (exact 1.3326)
separate random numbers        1.330   0.3432
common random numbers          1.331   0.0689     24.8
```

With separate random numbers, the saving is 1.33 with a scatter of 0.34. With the *same* simulated demands fed to both capacities, the scatter is 0.07: 25 times fewer samples for the same accuracy.

The reasoning is the one behind the paired bootstrap of [the previous page](/ai/monte-carlo/bootstrap/). Each run's result is mostly determined by which demands happened to be drawn. With separate draws, that luck differs between the two runs and pollutes the difference. With shared draws, both designs face the same hours, the same luck appears in both results, and it subtracts out. Using the same random inputs for every alternative being compared is called **common random numbers**.

This is the most valuable technique on the page for everyday work, and the cheapest: seed both runs identically. One practical point makes it succeed or fail. The two runs must use each random number *for the same purpose*. If design B draws one extra number early on, every later draw is shifted and the runs are no longer facing the same events. Give each source of randomness in a model (arrivals, service times, failures) its own generator, spawned as in [Where Random Numbers Come From](/ai/monte-carlo/random-numbers/), so that a change in one part does not disturb the others.

### Step 7: Choosing among them

| Technique | Uses the knowledge that | Typical gain | Backfires when |
| --- | --- | --- | --- |
| Common random numbers | you are comparing alternatives | large | runs fall out of step |
| Control variate | a related quantity's mean is known | 1 / (1 − ρ²) | the "known" mean is wrong |
| Stratified | the input distribution can be sliced | very large for 1 or 2 inputs | never, but hard beyond a few inputs |
| Latin hypercube | each input can be sliced | modest to large | never; little help if interactions dominate |
| Antithetic | the output rises steadily with the input | small to modest | the output is symmetric |
| Conditioning | part of the model has an exact average | varies | never |

They combine. A serious simulation might use common random numbers across designs, Latin hypercube inputs, and a control variate on the output.

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- each sample is expensive, so fewer samples is real money or time
- you are comparing designs (always use common random numbers)
- a simplified version of the model has a known answer (control variate)
- a few inputs dominate and can be stratified

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- samples are so cheap that running more is easier than being clever
- the quantity is a rare event: these methods trim noise, they do not make rare things common ([Importance Sampling](/ai/monte-carlo/importance-sampling/) does)
- you cannot measure the gain: an unmeasured variance reduction is a hope

</div>
</div>

## What people get wrong

- **"Variance reduction changes the answer."** Done correctly, each method has the same average as plain sampling. Only the scatter changes. If the answer shifts, there is a bug.
- **"The standard error formula still applies."** Stratified and antithetic samples are not independent, so s/√n computed across them is wrong, usually too large. Measure the error by repeating the whole estimate with different seeds, or use the formula on the independent units (the pairs, not their members).
- **"Antithetic sampling is free, so always turn it on."** Step 1 showed it doubling the cost for a symmetric quantity. Check the direction of the relationship first.
- **"Any correlated quantity makes a good control."** You must know its mean *exactly*. An estimated mean puts back the noise you were removing, and a wrong one adds a bias that no sample size cures.
- **"A 2× gain is not worth the trouble."** It is the same as halving the compute bill for that simulation, permanently.
- **"I used the same seed for both designs, so I have common random numbers."** Only if both designs consume the random stream in the same order for the same purposes. Verify by checking that the difference's scatter actually dropped.

## Try it yourself

{% include viz.html type="variance-reduction" %}

The left panel shows where one batch of 20 samples fell. The right panel compares 400 complete estimates made the plain way (top) and with the chosen method (bottom).

1. With **Antithetic pairs** and the overflow quantity, look at the violet bars at the top of the left plot joining each draw to its mirror image. Step forward and compare the two strips on the right.
2. Change **Quantity** to the symmetric miss. The cost curve is now a V. Each pair lands at the same height on both arms. The bottom strip is wider than the top.
3. Choose **Stratified**. The 20 points are spread one per slice. The bottom strip collapses to a narrow column.
4. Choose **Control variate** with the overflow quantity. The points on the left are plain random draws. All the improvement is in the correction.
5. Press **New batch** several times in stratified mode and watch how little the left-hand picture changes compared with the other methods.

## Build it by hand

**What you will have at the end.** Six variance-reduction techniques as short functions, and a measuring harness that reports for each how many times fewer samples it needs than plain sampling.

**Before you start.** Inverse transform sampling from [Sampling from Any Distribution](/ai/monte-carlo/sampling-from-distributions/), and covariance and correlation from [Two Variables Together](/ai/math/joint-distributions/). The program uses `NormalDist().inv_cdf` from Python's standard library for the inverse of the bell curve's cumulative curve.

### Build 1: The model and its exact answer

```python
def overflow(demand: np.ndarray, capacity: float = CAPACITY) -> np.ndarray:
    """Units of demand that do not fit in the reserved capacity."""
    return np.maximum(demand - capacity, 0.0)


def exact_overflow(mean: float, spread: float, capacity: float = CAPACITY) -> float:
    """The known answer when demand is normal: used only to check the estimators."""
    k = (capacity - mean) / spread
    return spread * (exp(-k * k / 2) / sqrt(2 * pi) - k * (1 - 0.5 * (1 + erf(k / sqrt(2)))))
```

The formula in `exact_overflow` is specific to a normal demand. It is there so that every estimator can be checked against the truth.

### Build 2: Plain and antithetic

```python
def plain(n: int, rng: np.random.Generator, cost=overflow) -> float:
    demand = MEAN + SPREAD * rng.standard_normal(n)
    return float(np.mean(cost(demand)))
```

```python
def antithetic(n: int, rng: np.random.Generator, cost=overflow) -> float:
    """Draw half as many values and use each twice: once as z, once as -z."""
    z = rng.standard_normal(n // 2)
    high, low = cost(MEAN + SPREAD * z), cost(MEAN - SPREAD * z)
    return float(np.mean((high + low) / 2))
```

Both use *n* evaluations of the cost. The antithetic version draws *n*/2 random values and evaluates the cost at each value and at its mirror image.

### Build 3: A control variate

```python
def control_variate(n: int, rng: np.random.Generator) -> float:
    """Correct the estimate using a quantity whose true mean is known: demand itself, mean 90."""
    demand = MEAN + SPREAD * rng.standard_normal(n)
    cost = overflow(demand)
    slope = np.cov(cost, demand)[0, 1] / np.var(demand, ddof=1)
    return float(np.mean(cost) - slope * (np.mean(demand) - MEAN))
```

`np.cov(cost, demand)[0, 1]` is the covariance of the two arrays. Dividing by the variance of demand gives the slope β.

### Build 4: Stratified sampling

```python
def stratified(n: int, rng: np.random.Generator) -> float:
    """Cut the 0-to-1 line into n equal slices and draw exactly one uniform number in each."""
    u = (np.arange(n) + rng.random(n)) / n
    demand = MEAN + SPREAD * inverse_normal(u)
    return float(np.mean(overflow(demand)))
```

`np.arange(n)` is 0, 1, ..., n − 1. Adding a random fraction to each and dividing by *n* puts one point in each slice of width 1/n.

### Build 5: Five inputs

```python
REGIONS = 5
REGION_MEAN, REGION_SPREAD = MEAN / REGIONS, SPREAD / sqrt(REGIONS)   # five independent regions that add up to the same total


def plain_regions(n: int, rng: np.random.Generator) -> float:
    demand = REGION_MEAN + REGION_SPREAD * rng.standard_normal((n, REGIONS))
    return float(np.mean(overflow(demand.sum(axis=1))))


def latin_hypercube(n: int, rng: np.random.Generator) -> float:
    """Stratify every input at once: each column uses each of its n slices exactly once, in a shuffled order."""
    u = (rng.permuted(np.tile(np.arange(n), (REGIONS, 1)), axis=1).T + rng.random((n, REGIONS))) / n
    demand = REGION_MEAN + REGION_SPREAD * inverse_normal(u)
    return float(np.mean(overflow(demand.sum(axis=1))))


def conditioned(n: int, rng: np.random.Generator) -> float:
    """Simulate four regions, then use the exact formula for the average over the fifth."""
    first_four = (REGION_MEAN + REGION_SPREAD * rng.standard_normal((n, REGIONS - 1))).sum(axis=1)
    k = (CAPACITY - first_four - REGION_MEAN) / REGION_SPREAD
    exact_given_four = REGION_SPREAD * (np.exp(-k * k / 2) / sqrt(2 * pi) - k * (1 - normal_cdf(k)))
    return float(np.mean(exact_given_four))
```

In `latin_hypercube`, `np.tile` makes five rows each holding the slice numbers 0 to n − 1, and `rng.permuted(..., axis=1)` shuffles each row independently. After the transpose, each column is one input's slices in a random order. `conditioned` applies the exact formula from Build 1 to the fifth region for every simulated set of four.

### Build 6: Measure, and compare designs

```python
def measure(label: str, estimator, baseline: float | None = None, n: int = 1_000, repeats: int = 2_000, **kwargs) -> float:
    """Run an estimator many times and report how much its answers scatter."""
    rng = np.random.default_rng(1)
    answers = np.array([estimator(n, rng, **kwargs) for _ in range(repeats)])
    spread = float(answers.std())
    gain = "" if baseline is None else f"   {(baseline / spread) ** 2:6.1f}"
    print(f"{label:28s} {answers.mean():7.3f}   {spread:.4f}{gain}")
    return spread
```

Every call uses a fresh generator with the same seed, so all methods are tested on equal terms. The reported gain is the baseline's variance divided by the method's.

```python
def saving(n: int, rng: np.random.Generator, shared: bool) -> float:
    """Expected overflow avoided by raising capacity from 100 to 105."""
    demand = MEAN + SPREAD * rng.standard_normal(n)
    other = demand if shared else MEAN + SPREAD * rng.standard_normal(n)
    return float(np.mean(overflow(demand, 100.0)) - np.mean(overflow(other, 105.0)))
```

The only difference between the two modes is whether the second capacity is evaluated on the same `demand` array or on a newly drawn one.

```python
truth = exact_overflow(MEAN, SPREAD)
print(f"exact expected overflow        {truth:.4f}")
print("\nmethod (1,000 samples)         mean    spread   times fewer samples")
base = measure("plain", plain)
measure("antithetic", antithetic, base)
measure("control variate", control_variate, base)
measure("stratified", stratified, base)
```

```python
def absolute_miss(demand: np.ndarray) -> np.ndarray:
    return np.abs(demand - MEAN)                       # how far demand lands from its forecast, in either direction

print("\na cost that is symmetric: |demand - 90|")
base_abs = measure("plain", plain, cost=absolute_miss)
measure("antithetic", antithetic, base_abs, cost=absolute_miss)
```

```python
print("\nfive regions (five inputs)")
base5 = measure("plain", plain_regions)
measure("Latin hypercube", latin_hypercube, base5)
measure("conditioning", conditioned, base5)
```

```python
print(f"\nsaving from capacity 105 (exact {truth - exact_overflow(MEAN, SPREAD, 105.0):.4f})")
separate = measure("separate random numbers", saving, shared=False)
measure("common random numbers", saving, separate, shared=True)
```

```python
rng = np.random.default_rng(2)
demand = MEAN + SPREAD * rng.standard_normal(100_000)
rho = np.corrcoef(overflow(demand), demand)[0, 1]
print(f"\ncorrelation of overflow with demand {rho:.3f}; predicted gain 1 / (1 - rho^2) = {1 / (1 - rho**2):.1f}")
```

### Check it

Run the complete program. It takes a few seconds and prints:

```text
exact expected overflow        3.9559

method (1,000 samples)         mean    spread   times fewer samples
plain                          3.950   0.2669
antithetic                     3.942   0.2250      1.4
control variate                3.938   0.1718      2.4
stratified                     3.956   0.0056   2268.3

a cost that is symmetric: |demand - 90|
plain                         15.935   0.3776
antithetic                    15.920   0.5289      0.5

five regions (five inputs)
plain                          3.963   0.2636
Latin hypercube                3.960   0.1607      2.7
conditioning                   3.960   0.2171      1.5

saving from capacity 105 (exact 1.3326)
separate random numbers        1.330   0.3432
common random numbers          1.331   0.0689     24.8

correlation of overflow with demand 0.746; predicted gain 1 / (1 - rho^2) = 2.3
```

- Every method's mean is within its scatter of the exact values 3.9559 and 1.3326. None has shifted the answer.
- The control variate's measured gain (2.4) matches the prediction from the correlation (2.3).
- The antithetic gain is above 1 for overflow and below 1 for the symmetric cost.

**Break it on purpose.** In `control_variate`, pretend you misremember the true mean demand: change `- MEAN)` to `- 92.0)`. The row becomes:

```text
control variate                4.555   0.1873      2.0
```

The scatter is still small and the gain column still looks healthy. The estimate is 4.56, where the truth is 3.96: wrong by 15%, with a tight error bar round the wrong number. A control variate converts error in the control's assumed mean directly into bias in the answer. Use only controls whose mean you can derive, not ones you estimated in an earlier run.

### Take it further

1. **Your turn.** You estimate a project's mean cost by simulation: each run draws a labour cost and a materials cost and applies a complicated penalty rule. The correlation between total cost and labour cost is 0.9, and labour cost's mean is known. How many times fewer runs does a control variate need? What if you also control for materials and the combined correlation rises to 0.98? *Answer: 1/(1 − 0.81) = 5.3 times fewer. At 0.98, 1/(1 − 0.9604) = 25 times fewer.*
2. Apply antithetic pairs *within* the control-variate estimator. Do the gains multiply?
3. Stratify with only 10 slices and 100 draws in each. How much of the gain of 1,000 slices remains?
4. Use Latin hypercube sampling on the schedule model from [Simulating a System](/ai/monte-carlo/simulating-systems/). The triangular distribution's inverse cumulative curve can be written in closed form.
5. Break common random numbers on purpose: in `saving` with `shared=True`, reverse the order of the demand array for the second capacity. Explain the result.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
antithetic:
    for each z drawn: average f(z) and f(-z)

control variate (C has known mean m):
    beta = cov(Y, C) / var(C)
    estimate = mean(Y) - beta * (mean(C) - m)

stratified (one input):
    u_i = (i + uniform) / n,  i = 0 .. n-1
    estimate = mean( f(inverse_cdf(u_i)) )

Latin hypercube (d inputs):
    for each input: slices 0 .. n-1 in a shuffled order, one point in each

common random numbers:
    evaluate every design on the same random inputs
    estimate differences from the paired results

always: measure the gain by repeating the whole estimate
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Variance reduction: six ways to get the same answer from fewer samples, each measured against plain sampling."""
from math import erf, exp, pi, sqrt
from statistics import NormalDist

import numpy as np

MEAN, SPREAD, CAPACITY = 90.0, 20.0, 100.0
inverse_normal = np.vectorize(NormalDist().inv_cdf)          # the bell curve's cumulative curve, read backwards
normal_cdf = np.vectorize(lambda z: 0.5 * (1 + erf(z / sqrt(2))))


def overflow(demand: np.ndarray, capacity: float = CAPACITY) -> np.ndarray:
    """Units of demand that do not fit in the reserved capacity."""
    return np.maximum(demand - capacity, 0.0)


def exact_overflow(mean: float, spread: float, capacity: float = CAPACITY) -> float:
    """The known answer when demand is normal: used only to check the estimators."""
    k = (capacity - mean) / spread
    return spread * (exp(-k * k / 2) / sqrt(2 * pi) - k * (1 - 0.5 * (1 + erf(k / sqrt(2)))))


def plain(n: int, rng: np.random.Generator, cost=overflow) -> float:
    demand = MEAN + SPREAD * rng.standard_normal(n)
    return float(np.mean(cost(demand)))


def antithetic(n: int, rng: np.random.Generator, cost=overflow) -> float:
    """Draw half as many values and use each twice: once as z, once as -z."""
    z = rng.standard_normal(n // 2)
    high, low = cost(MEAN + SPREAD * z), cost(MEAN - SPREAD * z)
    return float(np.mean((high + low) / 2))


def control_variate(n: int, rng: np.random.Generator) -> float:
    """Correct the estimate using a quantity whose true mean is known: demand itself, mean 90."""
    demand = MEAN + SPREAD * rng.standard_normal(n)
    cost = overflow(demand)
    slope = np.cov(cost, demand)[0, 1] / np.var(demand, ddof=1)
    return float(np.mean(cost) - slope * (np.mean(demand) - MEAN))


def stratified(n: int, rng: np.random.Generator) -> float:
    """Cut the 0-to-1 line into n equal slices and draw exactly one uniform number in each."""
    u = (np.arange(n) + rng.random(n)) / n
    demand = MEAN + SPREAD * inverse_normal(u)
    return float(np.mean(overflow(demand)))


REGIONS = 5
REGION_MEAN, REGION_SPREAD = MEAN / REGIONS, SPREAD / sqrt(REGIONS)   # five independent regions that add up to the same total


def plain_regions(n: int, rng: np.random.Generator) -> float:
    demand = REGION_MEAN + REGION_SPREAD * rng.standard_normal((n, REGIONS))
    return float(np.mean(overflow(demand.sum(axis=1))))


def latin_hypercube(n: int, rng: np.random.Generator) -> float:
    """Stratify every input at once: each column uses each of its n slices exactly once, in a shuffled order."""
    u = (rng.permuted(np.tile(np.arange(n), (REGIONS, 1)), axis=1).T + rng.random((n, REGIONS))) / n
    demand = REGION_MEAN + REGION_SPREAD * inverse_normal(u)
    return float(np.mean(overflow(demand.sum(axis=1))))


def conditioned(n: int, rng: np.random.Generator) -> float:
    """Simulate four regions, then use the exact formula for the average over the fifth."""
    first_four = (REGION_MEAN + REGION_SPREAD * rng.standard_normal((n, REGIONS - 1))).sum(axis=1)
    k = (CAPACITY - first_four - REGION_MEAN) / REGION_SPREAD
    exact_given_four = REGION_SPREAD * (np.exp(-k * k / 2) / sqrt(2 * pi) - k * (1 - normal_cdf(k)))
    return float(np.mean(exact_given_four))


def measure(label: str, estimator, baseline: float | None = None, n: int = 1_000, repeats: int = 2_000, **kwargs) -> float:
    """Run an estimator many times and report how much its answers scatter."""
    rng = np.random.default_rng(1)
    answers = np.array([estimator(n, rng, **kwargs) for _ in range(repeats)])
    spread = float(answers.std())
    gain = "" if baseline is None else f"   {(baseline / spread) ** 2:6.1f}"
    print(f"{label:28s} {answers.mean():7.3f}   {spread:.4f}{gain}")
    return spread


def saving(n: int, rng: np.random.Generator, shared: bool) -> float:
    """Expected overflow avoided by raising capacity from 100 to 105."""
    demand = MEAN + SPREAD * rng.standard_normal(n)
    other = demand if shared else MEAN + SPREAD * rng.standard_normal(n)
    return float(np.mean(overflow(demand, 100.0)) - np.mean(overflow(other, 105.0)))


def main() -> None:
    truth = exact_overflow(MEAN, SPREAD)
    print(f"exact expected overflow        {truth:.4f}")
    print("\nmethod (1,000 samples)         mean    spread   times fewer samples")
    base = measure("plain", plain)
    measure("antithetic", antithetic, base)
    measure("control variate", control_variate, base)
    measure("stratified", stratified, base)

    def absolute_miss(demand: np.ndarray) -> np.ndarray:
        return np.abs(demand - MEAN)                       # how far demand lands from its forecast, in either direction

    print("\na cost that is symmetric: |demand - 90|")
    base_abs = measure("plain", plain, cost=absolute_miss)
    measure("antithetic", antithetic, base_abs, cost=absolute_miss)

    print("\nfive regions (five inputs)")
    base5 = measure("plain", plain_regions)
    measure("Latin hypercube", latin_hypercube, base5)
    measure("conditioning", conditioned, base5)

    print(f"\nsaving from capacity 105 (exact {truth - exact_overflow(MEAN, SPREAD, 105.0):.4f})")
    separate = measure("separate random numbers", saving, shared=False)
    measure("common random numbers", saving, separate, shared=True)

    rng = np.random.default_rng(2)
    demand = MEAN + SPREAD * rng.standard_normal(100_000)
    rho = np.corrcoef(overflow(demand), demand)[0, 1]
    print(f"\ncorrelation of overflow with demand {rho:.3f}; predicted gain 1 / (1 - rho^2) = {1 / (1 - rho**2):.1f}")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Simulation-based optimisation.** Tuning staffing levels, inventory policies or traffic-signal timings by simulation compares thousands of candidate designs. Common random numbers are what make the comparisons sharp enough to rank them.
- **Online experiments.** A widely used technique in A/B testing, known as CUPED, is a control variate: each user's pre-experiment behaviour, whose mean is the same in both arms, is used to subtract noise from the measured outcome. Its authors at Microsoft reported that it removed about half the variance of their experiment metrics, which halves the traffic an experiment needs.
- **Derivative pricing.** Antithetic paths and control variates are standard in pricing libraries. An option on an average price is priced with a closely related option that has a formula as its control.
- **Engineering uncertainty analysis.** Latin hypercube sampling is the default design in tools for reservoir, climate and structural simulation, where one run can take hours and a budget of a few hundred runs must cover dozens of inputs.
- **Rendering.** Film renderers stratify the samples within each pixel and across the lens and light sources, which is a large part of why modern images converge with tens of samples per pixel instead of thousands.
- **Reinforcement learning.** The "baseline" subtracted in policy-gradient methods is a control variate, covered in [Monte Carlo Gradients](/ai/monte-carlo/monte-carlo-gradients/).

## Limits

- **Every technique needs problem knowledge.** No knowledge, no reduction. This is why variance reduction is a craft and plain sampling is a commodity.
- **Gains shrink as dimension and interaction grow.** Stratification's thousand-fold gain in one dimension became less than three-fold in five.
- **Error estimation gets harder.** Once samples are deliberately dependent, the simple standard-error formula no longer applies, and you must replicate.
- **They do not fix rare events.** If plain sampling sees the event three times in a million, a control variate will give you a slightly better estimate from three events. The next page changes how often the event occurs.
- **Added code is added risk.** A bug in a variance-reduction step usually produces a biased answer with a small error bar, the worst combination. Always validate on a case with a known answer, as this page did.

## Check yourself

<details class="check">
<summary>A method reduces the standard error from 0.30 to 0.10 at the same sample size. How many times fewer samples does it need than plain sampling for equal accuracy?</summary>
<p>Nine. The variance ratio is (0.30/0.10)² = 9, and the samples needed are proportional to variance.</p>
</details>

<details class="check">
<summary>You are estimating the average of z² for a standard normal z. Would antithetic pairs help?</summary>
<p>No, they would hurt. (−z)² equals z², so the second member of each pair duplicates the first, and you pay for two evaluations to get one piece of information.</p>
</details>

<details class="check">
<summary>A control variate has correlation 0.5 with your output. What fraction of the variance remains? Is it worth using?</summary>
<p>1 − 0.25 = 75% remains, a gain of 1.33. Usually worth it if the control is already being computed, since the correction is one line. Not worth much extra work.</p>
</details>

<details class="check">
<summary>Why does stratifying one input into n slices with one sample each work so well for a smooth function, and why does the gain fade with many inputs?</summary>
<p>It removes all variation between slices, leaving only the tiny variation within each thin slice. With many inputs you cannot afford a sample in every combination of slices, and methods that stratify each input separately leave the variation due to combinations untouched.</p>
</details>

<details class="check">
<summary>Two queue designs are simulated with the same seed, but design B's code draws one extra random number at start-up. What happens to the comparison?</summary>
<p>From that point on, each random number is used for a different purpose in B than in A (what was A's third service time is B's fourth arrival gap, and so on). The runs no longer experience the same events, the shared luck no longer cancels, and the benefit of common random numbers is lost. Give each source of randomness its own stream.</p>
</details>

<details class="check">
<summary>After adding a control variate your estimate moved from 12.4 ± 0.5 to 13.9 ± 0.1. What should you suspect?</summary>
<p>That the control's "known" mean is wrong. A correct control variate keeps the estimate within the original error bar and shrinks the bar. A shift of three standard errors with a tight new bar is the signature of a biased control.</p>
</details>
