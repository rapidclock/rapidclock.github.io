---
title: "How Wrong Is the Estimate"
description: "A Monte Carlo answer without an error bar is a rumour. Compute the error from a single run, plan how many samples a decision needs, see why the method shrugs off dimensions that defeat a grid, and learn the three situations in which the error bar lies."
level: Intermediate
time: 25 min
math: true
prereqs:
  - /ai/monte-carlo/estimating-by-sampling/
  - /ai/math/spread-and-estimates/
next:
  - /ai/monte-carlo/random-numbers/
---

## The problem

The last page modelled a request with retries and found that 99.44% of requests get an answer within two seconds. Suppose the service-level objective is 99.5%. The design misses it.

You only know that because the last page spent a million simulated requests. Suppose instead that six engineers each run the same model with 10,000 requests and their own seed:

```text
10,000 requests, seed 1        0.9933
10,000 requests, seed 2        0.9941
10,000 requests, seed 3        0.9933
10,000 requests, seed 4        0.9942
10,000 requests, seed 5        0.9941
10,000 requests, seed 6        0.9952
```

Five say the design fails the objective. One says it passes. Nobody made a mistake. Each of these is a correct Monte Carlo estimate, and the true value, worked out by hand for this model, is 0.99439.

A team that had only the sixth run would have shipped. A team with only the first would have judged the design worse than it is. The number that matters, the distance between 0.9944 and 0.9950, is smaller than the disagreement between runs.

So the question for this page: **from a single run, how do you know how far the estimate could be from the truth, and how many samples does it take to settle a decision?**

## Building the idea

### Step 1: See the scatter, and how it shrinks

Before any formula, measure the thing. Run the same estimate a thousand times at each of four sample sizes, and record how widely the thousand answers are spread (their standard deviation).

```text
     n   spread of 1,000 estimates   predicted
   100   0.00746                     0.00747
   400   0.00366                     0.00374
 1,600   0.00187                     0.00187
 6,400   0.00094                     0.00093
```

Every time the sample size is multiplied by four, the spread halves. A hundred requests leave the estimate wandering by 0.7 percentage points, which is more than the entire gap you are trying to see. Sixty-four times as many requests cut that by a factor of eight, not sixty-four.

This is the square-root law from [Averages, Spread and Estimates](/ai/math/spread-and-estimates/): the spread of an average of n independent outcomes is the spread of one outcome divided by √n. The right-hand column is that formula, and it matches what happened.

For Monte Carlo this law is both the good news and the bad news. Good, because you know the rate before you start. (This needs outcomes with a finite spread. Step 8 meets some without.) Bad, because the rate is slow: **four times the work for half the error, a hundred times the work for one more correct digit.**

### Step 2: Get the error from one run

Running the whole experiment a thousand times to learn its spread defeats the purpose. You do not need to. The formula has two ingredients, and one run supplies both:

$$\text{standard error} = \frac{s}{\sqrt{n}}$$

Here *s* is the standard deviation of the single outcomes in your run (the 10,000 zeros and ones) and *n* is how many there are. The **standard error** is the typical distance between your estimate and the truth.

```text
one run of 10,000: 0.9933, standard error 0.00082, 95% interval 0.9917 to 0.9949
spread of 1,000 such runs       0.00078
```

One run, looking only at itself, says its error is about 0.0008. A thousand separate runs, compared with each other, had a spread of 0.0008. The run predicted the scatter of an experiment that was never carried out, which is the part of this that feels like a trick and is not.

For a probability the spread of single outcomes has a shortcut, because they are all 0 or 1: $$s = \sqrt{p(1-p)}$$, where *p* is the estimated share. Here that is √(0.9933 × 0.0067) = 0.082.

### Step 3: Turn it into a range, and check the range

Averages of many independent outcomes follow a bell curve around the truth (the central limit theorem). A bell curve keeps 95% of its area within 1.96 standard deviations of its centre. So:

$$\text{estimate} \pm 1.96 \times \text{standard error}$$

is a range that should contain the truth about 95 times in 100. It is called a **95% confidence interval**. (A convention for the rest of this section: where a program prints `+/-` after an estimate, the number is one standard error unless the line says otherwise. Double it for a 95% range.) For the run above it is 0.9917 to 0.9949. The truth, 0.9944, is inside.

"Should contain the truth 95 times in 100" is a claim about behaviour, so test it. Build a thousand intervals from a thousand independent runs and count how many contain 0.99439. That share is the interval's **coverage**.

```text
intervals containing the truth  0.939   (n = 10,000)
intervals containing the truth  0.463   (n = 100)
```

At 10,000 requests per run the coverage is 94%, close to the promised 95. (That 0.939 is itself an estimate from 1,000 trials, with a standard error of 0.007.)

At 100 requests per run it is 46%. The error bar has failed, and it is worth seeing exactly how. A run of 100 requests expects to see 0.56 slow ones. More than half the runs see none at all. Such a run estimates the share on time as 1.000, measures the spread of its outcomes as zero, and reports an interval from 1.000 to 1.000: complete certainty about a wrong answer.

The error bar is computed from the sample. It can only know about what the sample contains. This is the first of three ways it lies: too few events. Step 5 returns to it. The second is heavy tails, in Step 8, and the third is samples that are not independent, in Break it on purpose.

### Step 4: Decide the sample size before you run

Turn the formula around. If you want the interval to be plus or minus some margin ε, you need

$$n = \left(\frac{1.96 \times s}{\varepsilon}\right)^2$$

You need *s* before you have run anything, so run a small batch first to measure it. That small batch is called a **pilot run**. The 10,000 requests above will do: *s* = 0.082. They contain 67 late requests, and that is what makes them a good pilot. A pilot of 100 would more likely than not see none, measure *s* = 0, and plan a main run of 0 requests.

Now the decision. The design's 0.9944 and the objective's 0.9950 are 0.0006 apart. To tell them apart the interval must be narrower than that gap, so ask for a margin of 0.0003.

```text
spread of single outcomes       0.0816
for +/- 0.001   need     25,569 requests
for +/- 0.0003  need    284,099 requests
for +/- 0.0001  need  2,556,883 requests
284,099 requests: 0.9943, 95% interval 0.9940 to 0.9946
```

About 284,000 requests. The program then runs exactly that many, and the interval comes back as 0.9940 to 0.9946. The objective of 0.9950 is outside it. The design fails, and now you can say so with a straight face.

Read the three planning lines again. Moving from ±0.001 to ±0.0001 costs a hundred times as many requests. This is why Monte Carlo answers usually come with two or three good digits and rarely with six, and why most methods in [Variance Reduction](/ai/monte-carlo/variance-reduction/) attack the same target: they leave the √n alone and make *s* smaller. (One of them, stratified sampling, beats the √n too when there are few inputs.)

### Step 5: Rare events need their own arithmetic

For a small probability, the absolute error is the wrong thing to look at. An estimate of 0.000003 ± 0.000003 has a tiny error and is useless. What matters is the error as a fraction of the answer, the **relative error**:

$$\frac{\text{standard error}}{p} = \sqrt{\frac{1-p}{p\,n}} \approx \frac{1}{\sqrt{\text{number of hits}}}$$

The relative error depends on how many times you *saw the event*, and on almost nothing else. Ten hits give you about 30%. A hundred hits give you 10%. For 10% you therefore need about 100/p samples.

Try it on the chance that a standard bell-curve value exceeds 4.5, which is 3.4 in a million:

```text
P(Z > 4.5) from a million draws: 3 hits, estimate 3.0e-06 (true 3.4e-06), relative error about 58%
```

A million draws, three hits. The estimate is in the right region by luck and carries an uncertainty of more than half its value. For 10% you would need 100 / 0.0000034, about 29 million draws. For a failure with probability one in a billion, a hundred billion.

Two rules follow. Do not report a probability until you have seen the event at least ten times, and prefer a hundred. And when the event is too rare for that to be affordable, plain sampling is the wrong tool: [Importance Sampling](/ai/monte-carlo/importance-sampling/) changes the experiment so that the rare thing happens often, then corrects for the change.

If you see no hits at all in n trials, the honest statement is the rule of three: the probability is very likely below 3/n. The reason is one line. If the true probability were 3/n, the chance of seeing no hits in n trials would be (1 − 3/n)ⁿ, which is about e⁻³, or 5%. So anything larger than 3/n would probably have shown itself.

For a share with a few hits, between one and ten, the standard interval is still unreliable and the rule of three does not apply. Use a Wilson interval, which stays honest for small counts: `statsmodels.stats.proportion.proportion_confint(hits, n, method="wilson")`.

### Step 6: Why it survives high dimensions

So far Monte Carlo looks like a slow method. Here is why it took over anyway.

Take a function of several inputs and ask for its average over all of them. The textbook approach is a grid: put *m* evenly spaced values along each input, evaluate the function at every combination, and average. With one input and a smooth function this is extremely accurate. But with *d* inputs the grid has $$m^d$$ points. Ten values each for twenty inputs is $$10^{20}$$ evaluations.

To compare the two fairly, give each the same budget, about a million function evaluations, and a test function whose true average is known to be exactly 1 in any number of dimensions (a product of one smooth bump per input).

```text
  d   points per axis   grid error   sampling error   its standard error   (1,048,576 points each)
  1         1,048,576     3.74e-13         1.56e-05   4.72e-04
  2             1,024     7.84e-07         1.61e-03   7.06e-04
  5                16     8.07e-03         1.04e-03   1.33e-03
 10                 4     2.95e-01         2.00e-04   2.62e-03
 20                 2     7.17e+00         4.11e-03   8.14e-03
```

Read down the "points per axis" column. A million points buy a million values along one axis, a thousand along each of two, sixteen along each of five, and only *two* along each of twenty. A grid with two values per input cannot see the shape of anything, and its answer is off by a factor of eight.

The sampling error stays small in every row, never above 0.005, and its standard error (0.0005 to 0.008, the last column) says honestly how far off each could have been. Random points do not line up along axes. A million of them is a million different values of *every* input at once.

The general rule: a simple grid's error shrinks like $$n^{-2/d}$$, which is spectacular for d = 1 and worthless for d = 20. Monte Carlo's shrinks like $$n^{-1/2}$$ whatever *d* is. The two rates cross at d = 4. Cleverer grids move the crossing point up a little, and none remove it. The collapse of grids as inputs are added is called the **curse of dimensionality**, and Monte Carlo's indifference to it is the reason the method exists.

One caution, visible in the table. Monte Carlo's *rate* ignores the dimension, but *s* need not. This test function gets spikier as inputs are added, so the standard error grew from 0.0005 to 0.008. Dimension does not slow the method down. A badly behaved function still can.

### Step 7: When the average is fine and the answer is still off

A worker handles one request at a time. From a sample of service times you want its capacity in requests per second, which is 1 divided by the mean service time. The true mean is 0.413 seconds, so the true capacity is 2.42 per second.

Estimate it from runs of 5, 50 and 500 measured requests, and repeat each run 20,000 times to see what the estimator does on average:

```text
true requests per second        2.420
samples per run   average of 20,000 runs   bias     spread of one run
              5   2.838                    +0.417   1.147
             50   2.458                    +0.038   0.327
            500   2.425                    +0.005   0.103
```

With 5 samples per run, the *average* of 20,000 estimates is 2.84. Averaging more runs will not fix this: the estimates are centred on the wrong value. An estimator whose average over many repeats differs from the truth is a **biased estimator**, and the gap is its **bias**. One whose average equals the truth at every sample size is **unbiased**.

The plain Monte Carlo average is unbiased: each outcome's expected value is the truth, and the expected value of an average is the average of the expected values. The trouble enters when you put an average through a curved function, here 1/x. A run whose mean time comes out low is inflated by the reciprocal more than a run that comes out high is deflated, so the errors no longer cancel.

Two things make this manageable.

1. The bias shrinks ten times when *n* grows ten times, while the scatter shrinks only about three times. At n = 500 the bias (0.005) is one-twentieth of the scatter (0.103). An estimator that closes in on the truth as n grows is called **consistent**. This one is: its bias and its scatter both shrink, and the bias shrinks faster, so for large samples the bias is the smaller problem.
2. The trap is splitting the work. Twenty thousand machines each averaging 5 samples and reporting 1/mean, then averaged together, give 2.84 from 100,000 samples. One machine pooling all 100,000 would give 2.42. **Pool first, transform last.**

Ratios of two averages behave the same way (revenue per order when the draws are visitors, average cost per failure), and so will the weighted averages of importance sampling later.

### Step 8: When the error bar itself is wrong

The whole apparatus rests on *s*, the spread of single outcomes, being a finite number that your sample has measured reasonably well. Some quantities violate that.

Upload sizes on a file service are a standard example. Most are small, and a few are thousands of times larger. Model them with a distribution of that kind (a Pareto distribution with true mean 3 megabytes) and repeat the coverage test from Step 3, beside the same test on ordinary response times:

```text
latency: intervals containing the truth      0.935
upload size: intervals containing the truth  0.795
upload size: largest single value is 2.2% of the total
```

For response times, 94% of intervals contain the truth. For upload sizes, 80%. One run in five reports a "95% interval" that misses. The √n law fails as well, because the true spread of these sizes is infinite. Ten times the uploads make the typical error of the mean only about two times smaller. For response times it is three times.

The mechanism is the same as the rare-event failure in Step 3. The mean is dominated by very large uploads that most samples do not contain. Until one arrives, the run underestimates both the mean and the spread, so the interval is too low and too narrow at once. A distribution like this, where rare extreme values carry a real share of the total, is called **heavy-tailed**.

Warning signs you can check in your own runs:

- The running average moves in sudden jumps and then drifts back slowly.
- The measured spread *s* keeps growing as you add samples instead of settling.
- The largest single outcome is a visible fraction of the whole sum. Here it is 2% of a sum of 10,000 values, where an even share would be 0.01%.

When you see them, report a median or a percentile, which a single huge value cannot drag, or treat the tail on its own with importance sampling.

### Step 9: What the error bar does and does not promise

<div class="verdict">
<div class="verdict-yes" markdown="1">

### The error bar is trustworthy when

- the outcomes are independent draws from the same process
- the event you are counting has occurred at least tens of times
- no single outcome is a noticeable share of the total
- you are estimating an average directly, or n is large enough that bias is far below the scatter

</div>
<div class="verdict-no" markdown="1">

### It misleads when

- samples are correlated (each one resembles the last), which makes n look larger than it is
- the event is so rare the sample has barely seen it
- the distribution is heavy-tailed
- **the model is wrong.** The interval measures sampling noise only. A simulation with a mistaken timeout reports a wrong answer to four tight decimals

</div>
</div>

## What people get wrong

- **"A million samples is plenty."** Plenty for what? For a mean with *s* near 1 it gives three digits. For a one-in-a-million event it gives one hit. Sample size means nothing without the quantity and the margin.
- **"The 95% interval has a 95% chance of containing the truth."** Close, but the 95% describes the procedure. Of all the intervals you will ever compute this way, about 95 in 100 contain their truth. Any particular one does or does not, and one in twenty of your reports is a miss.
- **"A narrow interval means an accurate answer."** It means a *precise* one. The interval says nothing about bias or about whether the model resembles reality.
- **"Rerun with another seed until the result looks right."** That is choosing the answer. Decide the sample size from the margin you need, run once, report the interval.
- **"Averaging the results of many small runs is the same as one big run."** For a plain average it is. For anything computed *from* an average (a ratio, a reciprocal, a percentile) it is not, as Step 7 showed.
- **"Monte Carlo beats the curse of dimensionality."** It beats the grid's version of it. If the function is concentrated in a tiny region of a large space, random points rarely land there, and *s* is enormous. That is the rare-event problem again.

## Try it yourself

{% include viz.html type="mc-error" %}

Each line is one complete run of 10,000 samples, drawn as its running average.

1. Step to the second frame. The lines fan out on the left and squeeze together on the right. Compare the width of the funnel at 100 samples and at 10,000: a hundred times the samples, a tenth of the width.
2. Read the panel: how many of the 200 runs have the truth inside their own 95% interval? Change **Seed** a few times and press **Run again**. The count moves around 190.
3. Step to the third frame. The histogram of 200 results matches a bell curve that was predicted from one run.
4. Choose **Mean response time**. Single outcomes are now lopsided. Has the bell shape of the results changed?
5. Choose **Mean upload size**. Watch for runs that leap upward. Check the coverage count, then look at where the histogram sits relative to the dashed line.

## Build it by hand

**What you will have at the end.** A program that puts an error bar on an estimate, proves by repetition that the bar means what it claims, plans a sample size, and then demonstrates each way the error bar fails.

**Before you start.** The retry model from [Estimating by Sampling](/ai/monte-carlo/estimating-by-sampling/), and standard error from [Averages, Spread and Estimates](/ai/math/spread-and-estimates/).

### Build 1: The system, and its exact answer

```python
from math import erf, log, pi, sqrt

import numpy as np


def on_time(n: int, rng: np.random.Generator) -> np.ndarray:
    """One True/False per simulated request: did it get its answer within 2 seconds?

    The retry design from the last page: an attempt times out after 1 s, then a 0.1 s pause, 3 attempts.
    """
    total = np.zeros(n)
    waiting = np.ones(n, dtype=bool)
    for _ in range(3):
        latency = rng.lognormal(mean=np.log(0.3), sigma=0.8, size=n)
        answered = waiting & (latency <= 1.0)
        timed_out = waiting & (latency > 1.0)
        total[answered] += latency[answered]
        total[timed_out] += 1.0 + 0.1
        waiting = timed_out
    return total <= 2.0
```

This is the last page's retry model, reduced to the one outcome this page studies: was the request answered within two seconds?

```python
def normal_cdf(z: float) -> float:
    return 0.5 * (1 + erf(z / sqrt(2)))


def exact_on_time() -> float:
    """The same share by hand: answer on attempt one, or time out and answer within 0.9 s on attempt two."""
    first = normal_cdf(log(1.0 / 0.3) / 0.8)
    second = normal_cdf(log(0.9 / 0.3) / 0.8)
    return first + (1 - first) * second
```

A coverage test needs the true value. A request is on time if the first attempt answers within its 1-second timeout, or if it times out and the second attempt answers within the 0.9 seconds that remain after the 1.1 seconds already spent. A lognormal time is below *t* when its logarithm is below log *t*, which is a bell-curve question, so `normal_cdf` answers it.

### Build 2: The error bar

```python
def standard_error(outcomes: np.ndarray) -> float:
    """How far the average of these outcomes typically sits from the true mean."""
    return float(np.std(outcomes, ddof=1) / np.sqrt(len(outcomes)))


def interval(outcomes: np.ndarray, z: float = 1.96) -> tuple[float, float]:
    """A 95% confidence interval for the true mean."""
    centre, se = float(np.mean(outcomes)), standard_error(outcomes)
    return centre - z * se, centre + z * se
```

`ddof=1` divides by n − 1 instead of n when measuring the spread, the standard correction when the mean was estimated from the same data. With thousands of samples it makes no visible difference.

```python
def samples_needed(spread: float, margin: float, z: float = 1.96) -> int:
    """Samples for a 95% interval of plus or minus `margin`, when single outcomes have this standard deviation."""
    return int(np.ceil((z * spread / margin) ** 2))
```

### Build 3: A test for any error bar

```python
def coverage(draw, truth: float, n: int, repeats: int, rng: np.random.Generator) -> float:
    """Share of `repeats` independent 95% intervals that contain the truth."""
    hits = 0
    for _ in range(repeats):
        low, high = interval(draw(n, rng))
        hits += low <= truth <= high
    return hits / repeats
```

`draw` is any function that produces n outcomes. The test builds an interval from each of many independent runs and counts how often the truth is inside. Use this whenever you invent a new estimator: if its 95% intervals do not cover about 95% of the time on a problem with a known answer, do not trust them on a problem without one.

### Build 4: Grid against sampling

```python
def bump(x: np.ndarray) -> np.ndarray:
    """One factor of the test integrand. Its average over 0..1 is exactly 1."""
    return (pi / 2) * np.sin(pi * x)


def grid_estimate(d: int, budget: int) -> tuple[float, int]:
    """Midpoint rule in d dimensions with at most `budget` points: m points per axis, m**d in all."""
    m = int(budget ** (1 / d) + 1e-9)          # rounded down; the 1e-9 saves a 16 that came out as 15.9999999999
    midpoints = (np.arange(m) + 0.5) / m
    one_axis = float(np.mean(bump(midpoints)))
    return one_axis**d, m                      # the integrand is a product, so the grid sum is too


def sampled_estimate(d: int, n: int, rng: np.random.Generator) -> tuple[float, float]:
    """Monte Carlo on the same integrand: n random points in the d-dimensional unit cube."""
    heights = np.ones(n)
    for _ in range(d):
        heights *= bump(rng.random(n))
    return float(np.mean(heights)), standard_error(heights)
```

`grid_estimate` uses a shortcut that is only available because this test function is a product of one factor per input: the average over the full grid equals the one-axis average raised to the power d. The answer is the same as visiting every grid point, without the million evaluations. `sampled_estimate` gets no such favour. It multiplies d random factors for each of n points.

### Build 5: Run the experiments

```python
rng = np.random.default_rng(0)
truth = exact_on_time()
print(f"exact share on time            {truth:.5f}")

for seed in range(1, 7):
    share = np.mean(on_time(10_000, np.random.default_rng(seed)))
    print(f"10,000 requests, seed {seed}        {share:.4f}")
```

```python
print("\n     n   spread of 1,000 estimates   predicted")
for n in (100, 400, 1_600, 6_400):
    estimates = [np.mean(on_time(n, rng)) for _ in range(1_000)]
    print(f"{n:6,d}   {np.std(estimates):.5f}                     {sqrt(truth * (1 - truth) / n):.5f}")
```

```python
run = on_time(10_000, np.random.default_rng(1))
low, high = interval(run)
print(f"\none run of 10,000: {np.mean(run):.4f}, standard error {standard_error(run):.5f}, 95% interval {low:.4f} to {high:.4f}")
estimates = [np.mean(on_time(10_000, rng)) for _ in range(1_000)]
print(f"spread of 1,000 such runs       {np.std(estimates):.5f}")
```

```python
print(f"intervals containing the truth  {coverage(on_time, truth, 10_000, 1_000, rng):.3f}   (n = 10,000)")
print(f"intervals containing the truth  {coverage(on_time, truth, 100, 1_000, rng):.3f}   (n = 100)")
```

```python
spread = np.std(run, ddof=1)
print(f"\nspread of single outcomes       {spread:.4f}")
for margin in (0.001, 0.0003, 0.0001):
    print(f"for +/- {margin:<6}  need {samples_needed(spread, margin):>10,d} requests")
big = on_time(samples_needed(spread, 0.0003), rng)
low, high = interval(big)
print(f"{len(big):,d} requests: {np.mean(big):.4f}, 95% interval {low:.4f} to {high:.4f}")
```

```python
z = rng.standard_normal(1_000_000)
hits = int(np.sum(z > 4.5))
print(f"\nP(Z > 4.5) from a million draws: {hits} hits, estimate {hits / 1e6:.1e} (true 3.4e-06), relative error about {1 / sqrt(hits) if hits else float('inf'):.0%}")
```

```python
budget = 2**20
print(f"\n  d   points per axis   grid error   sampling error   its standard error   ({budget:,d} points each)")
for d in (1, 2, 5, 10, 20):
    grid, m = grid_estimate(d, budget)
    sampled, se = sampled_estimate(d, budget, rng)
    print(f"{d:3d}   {m:15,d}   {abs(grid - 1):10.2e}   {abs(sampled - 1):14.2e}   {se:.2e}")
```

```python
true_rate = 1 / (0.3 * np.exp(0.8**2 / 2))
print(f"\ntrue requests per second        {true_rate:.3f}")
print("samples per run   average of 20,000 runs   bias     spread of one run")
for n in (5, 50, 500):
    times = rng.lognormal(np.log(0.3), 0.8, size=(20_000, n))
    rates = 1 / times.mean(axis=1)
    print(f"{n:15d}   {rates.mean():.3f}                    {rates.mean() - true_rate:+.3f}   {rates.std():.3f}")
```

`times` has 20,000 rows of n service times. `times.mean(axis=1)` is one mean per row, and `1 / ...` turns each into a capacity estimate.

```python
def latency(n, rng):
    return rng.lognormal(np.log(0.3), 0.8, size=n)

def upload_size(n, rng):
    return 1 + rng.pareto(1.5, size=n)                   # megabytes; true mean 3, a few are enormous

print(f"\nlatency: intervals containing the truth      {coverage(latency, 0.3 * np.exp(0.32), 10_000, 1_000, rng):.3f}")
print(f"upload size: intervals containing the truth  {coverage(upload_size, 3.0, 10_000, 1_000, rng):.3f}")
sizes = upload_size(10_000, rng)
print(f"upload size: largest single value is {sizes.max() / sizes.sum():.1%} of the total")
```

`rng.pareto(1.5)` draws from a heavy-tailed distribution starting at 0. Adding 1 gives sizes of at least 1 megabyte with a true mean of 3.

### Check it

Run the complete program. It prints:

```text
exact share on time            0.99439
10,000 requests, seed 1        0.9933
10,000 requests, seed 2        0.9941
10,000 requests, seed 3        0.9933
10,000 requests, seed 4        0.9942
10,000 requests, seed 5        0.9941
10,000 requests, seed 6        0.9952

     n   spread of 1,000 estimates   predicted
   100   0.00746                     0.00747
   400   0.00366                     0.00374
 1,600   0.00187                     0.00187
 6,400   0.00094                     0.00093

one run of 10,000: 0.9933, standard error 0.00082, 95% interval 0.9917 to 0.9949
spread of 1,000 such runs       0.00078
intervals containing the truth  0.939   (n = 10,000)
intervals containing the truth  0.463   (n = 100)

spread of single outcomes       0.0816
for +/- 0.001   need     25,569 requests
for +/- 0.0003  need    284,099 requests
for +/- 0.0001  need  2,556,883 requests
284,099 requests: 0.9943, 95% interval 0.9940 to 0.9946

P(Z > 4.5) from a million draws: 3 hits, estimate 3.0e-06 (true 3.4e-06), relative error about 58%

  d   points per axis   grid error   sampling error   its standard error   (1,048,576 points each)
  1         1,048,576     3.74e-13         1.56e-05   4.72e-04
  2             1,024     7.84e-07         1.61e-03   7.06e-04
  5                16     8.07e-03         1.04e-03   1.33e-03
 10                 4     2.95e-01         2.00e-04   2.62e-03
 20                 2     7.17e+00         4.11e-03   8.14e-03

true requests per second        2.420
samples per run   average of 20,000 runs   bias     spread of one run
              5   2.838                    +0.417   1.147
             50   2.458                    +0.038   0.327
            500   2.425                    +0.005   0.103

latency: intervals containing the truth      0.935
upload size: intervals containing the truth  0.795
upload size: largest single value is 2.2% of the total
```

- The spread table's two columns agree, which confirms the √n law on this system.
- One run's standard error (0.00082) matches the spread of a thousand runs (0.00078).
- Coverage is near 0.95 where the conditions hold and far below it in both failure cases shown: too few events (0.463), and heavy tails (0.795). Break it on purpose adds the third.

**Break it on purpose.** Samples that are not independent are the most common way to get a confident wrong answer. In the last block, change the body of `latency` to

```text
return np.repeat(rng.lognormal(np.log(0.3), 0.8, size=n // 10), 10)
```

Each run now holds 10,000 numbers, but only 1,000 were drawn; each is repeated ten times. The latency line becomes:

```text
latency: intervals containing the truth      0.459
```

The formula divided by √10,000 when the information in the sample was worth √1,000, so every interval is about three times too narrow. Real samples are rarely exact copies, but they are often *similar* to their neighbours: successive waits in a queue, successive states of a Markov chain. The same failure appears there, more quietly. [Simulating Processes over Time](/ai/monte-carlo/simulating-processes/) and [Is the Chain Working?](/ai/monte-carlo/mcmc-diagnostics/) both exist to deal with it.

### Take it further

1. **Your turn.** A cost simulation of 40,000 runs reports a mean of 512 with a spread of single outcomes of 180. What is the 95% interval, and how many runs would give ±1? *Answer: the standard error is 180/√40,000 = 0.9, so 512 ± 1.8. For ±1 you need (1.96 × 180 / 1)² ≈ 124,500 runs.*
2. An opinion poll wants ±3 percentage points on a share near 50%. How many people? *About 1,070, which is why so many polls ask about a thousand.*
3. Add Simpson's rule to `grid_estimate` (weights 1, 4, 2, 4, ..., 1 along each axis). Its error shrinks like $$n^{-4/d}$$. At what dimension does sampling overtake it? (The rule needs an odd number of values per axis, with the first at 0 and the last at 1. Take the largest odd m whose grid fits the budget.) *By the rates at d = 8. With this budget and this function already at d = 7: an error of 0.0030 for Simpson, a standard error of 0.0018 for sampling.*
4. Change the Pareto shape from 1.5 to 2.5, which has a finite spread. Does the coverage recover? Try 1.1. (The true mean moves with the shape. It is shape / (shape − 1), and `coverage` must be given the new one.) *Yes, about 0.945 around a mean of 1.667. With 1.1 and a mean of 11 it falls to about 0.26.*
5. Write `coverage` for the *median* of upload sizes, using the bootstrap from a later page, and compare it with the mean's 0.795. (The true median is $$2^{1/1.5} = 1.587$$.) *About 0.95.*

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
estimate_with_error(outcomes):
    n        = number of outcomes
    estimate = mean(outcomes)
    s        = standard deviation of outcomes
    se       = s / sqrt(n)
    return estimate, estimate - 1.96 * se, estimate + 1.96 * se

samples_needed(s, margin):
    return (1.96 * s / margin) ^ 2        # s from a small pilot run

before trusting the interval:
    events seen >= 10 (better 100)?        # else relative error ~ 1 / sqrt(events)
    largest outcome a tiny share of the sum?
    outcomes independent of each other?
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""How wrong is a Monte Carlo estimate? Error bars, sample sizes, and three ways they fail."""
from math import erf, log, pi, sqrt

import numpy as np


def on_time(n: int, rng: np.random.Generator) -> np.ndarray:
    """One True/False per simulated request: did it get its answer within 2 seconds?

    The retry design from the last page: an attempt times out after 1 s, then a 0.1 s pause, 3 attempts.
    """
    total = np.zeros(n)
    waiting = np.ones(n, dtype=bool)
    for _ in range(3):
        latency = rng.lognormal(mean=np.log(0.3), sigma=0.8, size=n)
        answered = waiting & (latency <= 1.0)
        timed_out = waiting & (latency > 1.0)
        total[answered] += latency[answered]
        total[timed_out] += 1.0 + 0.1
        waiting = timed_out
    return total <= 2.0


def normal_cdf(z: float) -> float:
    return 0.5 * (1 + erf(z / sqrt(2)))


def exact_on_time() -> float:
    """The same share by hand: answer on attempt one, or time out and answer within 0.9 s on attempt two."""
    first = normal_cdf(log(1.0 / 0.3) / 0.8)
    second = normal_cdf(log(0.9 / 0.3) / 0.8)
    return first + (1 - first) * second


def standard_error(outcomes: np.ndarray) -> float:
    """How far the average of these outcomes typically sits from the true mean."""
    return float(np.std(outcomes, ddof=1) / np.sqrt(len(outcomes)))


def interval(outcomes: np.ndarray, z: float = 1.96) -> tuple[float, float]:
    """A 95% confidence interval for the true mean."""
    centre, se = float(np.mean(outcomes)), standard_error(outcomes)
    return centre - z * se, centre + z * se


def samples_needed(spread: float, margin: float, z: float = 1.96) -> int:
    """Samples for a 95% interval of plus or minus `margin`, when single outcomes have this standard deviation."""
    return int(np.ceil((z * spread / margin) ** 2))


def coverage(draw, truth: float, n: int, repeats: int, rng: np.random.Generator) -> float:
    """Share of `repeats` independent 95% intervals that contain the truth."""
    hits = 0
    for _ in range(repeats):
        low, high = interval(draw(n, rng))
        hits += low <= truth <= high
    return hits / repeats


def bump(x: np.ndarray) -> np.ndarray:
    """One factor of the test integrand. Its average over 0..1 is exactly 1."""
    return (pi / 2) * np.sin(pi * x)


def grid_estimate(d: int, budget: int) -> tuple[float, int]:
    """Midpoint rule in d dimensions with at most `budget` points: m points per axis, m**d in all."""
    m = int(budget ** (1 / d) + 1e-9)          # rounded down; the 1e-9 saves a 16 that came out as 15.9999999999
    midpoints = (np.arange(m) + 0.5) / m
    one_axis = float(np.mean(bump(midpoints)))
    return one_axis**d, m                      # the integrand is a product, so the grid sum is too


def sampled_estimate(d: int, n: int, rng: np.random.Generator) -> tuple[float, float]:
    """Monte Carlo on the same integrand: n random points in the d-dimensional unit cube."""
    heights = np.ones(n)
    for _ in range(d):
        heights *= bump(rng.random(n))
    return float(np.mean(heights)), standard_error(heights)


def main() -> None:
    rng = np.random.default_rng(0)
    truth = exact_on_time()
    print(f"exact share on time            {truth:.5f}")

    for seed in range(1, 7):
        share = np.mean(on_time(10_000, np.random.default_rng(seed)))
        print(f"10,000 requests, seed {seed}        {share:.4f}")

    print("\n     n   spread of 1,000 estimates   predicted")
    for n in (100, 400, 1_600, 6_400):
        estimates = [np.mean(on_time(n, rng)) for _ in range(1_000)]
        print(f"{n:6,d}   {np.std(estimates):.5f}                     {sqrt(truth * (1 - truth) / n):.5f}")

    run = on_time(10_000, np.random.default_rng(1))
    low, high = interval(run)
    print(f"\none run of 10,000: {np.mean(run):.4f}, standard error {standard_error(run):.5f}, 95% interval {low:.4f} to {high:.4f}")
    estimates = [np.mean(on_time(10_000, rng)) for _ in range(1_000)]
    print(f"spread of 1,000 such runs       {np.std(estimates):.5f}")

    print(f"intervals containing the truth  {coverage(on_time, truth, 10_000, 1_000, rng):.3f}   (n = 10,000)")
    print(f"intervals containing the truth  {coverage(on_time, truth, 100, 1_000, rng):.3f}   (n = 100)")

    spread = np.std(run, ddof=1)
    print(f"\nspread of single outcomes       {spread:.4f}")
    for margin in (0.001, 0.0003, 0.0001):
        print(f"for +/- {margin:<6}  need {samples_needed(spread, margin):>10,d} requests")
    big = on_time(samples_needed(spread, 0.0003), rng)
    low, high = interval(big)
    print(f"{len(big):,d} requests: {np.mean(big):.4f}, 95% interval {low:.4f} to {high:.4f}")

    z = rng.standard_normal(1_000_000)
    hits = int(np.sum(z > 4.5))
    print(f"\nP(Z > 4.5) from a million draws: {hits} hits, estimate {hits / 1e6:.1e} (true 3.4e-06), relative error about {1 / sqrt(hits) if hits else float('inf'):.0%}")

    budget = 2**20
    print(f"\n  d   points per axis   grid error   sampling error   its standard error   ({budget:,d} points each)")
    for d in (1, 2, 5, 10, 20):
        grid, m = grid_estimate(d, budget)
        sampled, se = sampled_estimate(d, budget, rng)
        print(f"{d:3d}   {m:15,d}   {abs(grid - 1):10.2e}   {abs(sampled - 1):14.2e}   {se:.2e}")

    true_rate = 1 / (0.3 * np.exp(0.8**2 / 2))
    print(f"\ntrue requests per second        {true_rate:.3f}")
    print("samples per run   average of 20,000 runs   bias     spread of one run")
    for n in (5, 50, 500):
        times = rng.lognormal(np.log(0.3), 0.8, size=(20_000, n))
        rates = 1 / times.mean(axis=1)
        print(f"{n:15d}   {rates.mean():.3f}                    {rates.mean() - true_rate:+.3f}   {rates.std():.3f}")

    def latency(n, rng):
        return rng.lognormal(np.log(0.3), 0.8, size=n)

    def upload_size(n, rng):
        return 1 + rng.pareto(1.5, size=n)                   # megabytes; true mean 3, a few are enormous

    print(f"\nlatency: intervals containing the truth      {coverage(latency, 0.3 * np.exp(0.32), 10_000, 1_000, rng):.3f}")
    print(f"upload size: intervals containing the truth  {coverage(upload_size, 3.0, 10_000, 1_000, rng):.3f}")
    sizes = upload_size(10_000, rng)
    print(f"upload size: largest single value is {sizes.max() / sizes.sum():.1%} of the total")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Rendering.** A path tracer estimates each pixel's brightness by sampling light paths. The grain in a quick preview is the standard error made visible, and the "samples per pixel" setting is *n*: four times the samples for half the noise, which is why final frames take hours.
- **Polls and A/B tests.** "Plus or minus three points" from a thousand respondents is Step 4 with p = 0.5. Sample-size calculators for experiments use a relative of that formula, about 16 s²/δ² people in each of the two groups to find a difference of δ. That is about four times what Step 4 gives for a margin of δ, because both groups have an error and a real difference should be found in 80% of the tests.
- **Model evaluation.** A benchmark score is an average over test questions. With 500 questions and a score near 70%, the 95% interval is ±4 points, so a one-point lead on a leaderboard may be nothing but noise ([Evaluating LLMs](/ai/llms/evaluating-llms/)).
- **Reliability engineering.** Measuring a failure rate near one in a million to within 10% takes on the order of a hundred million plain runs, by Step 5, and even the bare claim "below one in a million" takes three million runs with no failure at all. Safety cases for aircraft and reactors never rely on plain sampling for this reason.
- **Finance.** A derivative priced by simulation is quoted with its standard error, and a trading desk sets the sample size from the error it can tolerate against the price it quotes ([Project: Pricing an Option](/ai/monte-carlo/project-option-pricing/)).
- **High-dimensional integrals** in physics and statistics, where the alternative is a grid with more points than atoms in the universe.

## Limits

- **The interval covers sampling error only.** Wrong inputs, a wrong model and bugs are outside it, and are usually larger.
- **The √n rate cannot be beaten by plain sampling.** Later pages reduce *s* (variance reduction), change what is sampled (importance sampling) or replace random points with evenly spread ones (quasi-Monte Carlo), and each has conditions.
- **The bell-curve approximation needs enough samples.** For lopsided outcomes, "enough" can be thousands. For heavy tails there may be no such number.
- **Percentiles need different error bars.** The formula here is for means. A 99th percentile's uncertainty depends on how many samples lie beyond it, and [the bootstrap](/ai/monte-carlo/bootstrap/) is the practical way to get it.
- **Confidence intervals are easy to misread.** They describe the long-run behaviour of the method. Statements like "the probability that the true value is above 0.995" need the Bayesian machinery of [a later page](/ai/monte-carlo/bayesian-inference/).

## Check yourself

<details class="check">
<summary>A run of 2,500 samples gives a mean of 40 with a spread of single outcomes of 10. What is the 95% interval? What would it be with 10,000 samples?</summary>
<p>The standard error is 10/√2,500 = 0.2, so 40 ± 0.39. With four times the samples the standard error halves to 0.1, so ± 0.2.</p>
</details>

<details class="check">
<summary>You need a failure probability of about 0.0002 to within 10% of its value. Roughly how many plain samples?</summary>
<p>About 100 hits, so 100 / 0.0002 = 500,000 samples. The relative error is about 1/√hits, and 1/√100 is 10%.</p>
</details>

<details class="check">
<summary>A colleague reports "0 failures in 5,000 runs, so the failure probability is 0 ± 0". What should the report say?</summary>
<p>That the failure probability is very likely below 3/5,000 = 0.0006 (the rule of three). The sample saw no failures, so its measured spread is zero, and the formula's interval is meaningless.</p>
</details>

<details class="check">
<summary>An integral over 30 inputs is to be estimated with a billion function evaluations. How many grid values per input could a grid afford, and what does that tell you?</summary>
<p>The 30th root of a billion is just under 2. Two values per input cannot resolve any shape, so the grid is useless. A billion random points give an error of s/√(10⁹), about s/31,600, regardless of the 30.</p>
</details>

<details class="check">
<summary>Ten machines each simulate 100 requests and report the 99th percentile. You average the ten numbers. Why is this not the 99th percentile of the 1,000 requests?</summary>
<p>A percentile is not a plain average, so it is biased in small samples. The 99th percentile of 100 values is about the second largest, and on average that lies too low: for the retries of the last page it averages 1.67 seconds, where the true value is 1.785. Averaging ten biased numbers keeps the bias. Pool the 1,000 requests, then take the percentile.</p>
</details>

<details class="check">
<summary>Your running average sat near 3.1 for 50,000 samples, then jumped to 3.6 after a single sample and has been sliding back since. What does this suggest, and what should you do?</summary>
<p>A heavy tail: one outcome was large enough to move an average of 50,000. The error bar before the jump was too narrow and too low. Check how much of the sum the largest few values hold, report a median or percentile as well, and consider importance sampling for the tail.</p>
</details>
