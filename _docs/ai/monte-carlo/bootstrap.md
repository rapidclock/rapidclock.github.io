---
title: "The Bootstrap"
description: "You have one sample and a statistic with no error-bar formula: a 95th percentile, a ratio, a correlation. The bootstrap gets the error bar by resampling the sample itself. Learn why that is legitimate, how to compare two systems fairly, what a p-value is, and where the method breaks."
level: Intermediate
time: 25 min
math: true
prereqs:
  - /ai/monte-carlo/error-and-sample-size/
  - /ai/math/continuous-distributions/
  - /ai/monte-carlo/simulating-processes/
next:
  - /ai/monte-carlo/variance-reduction/
papers:
  - efron-1979
---

## The problem

A new build has been serving traffic for an hour and you have 400 response times. The service-level objective is a 95th percentile under 500 milliseconds. You sort the 400 numbers and read off the value 5% from the top: 468 ms. Under the limit.

Before you announce that, you want to know how firm the 468 is. Another 400 requests would give a different number. How different?

For a mean you would know what to do: the standard error is the spread divided by √n. But this is a percentile. Its uncertainty depends on how thickly the data is packed around the 95% mark, and the formula for that requires the height of the true distribution's curve at that point, which is exactly the kind of thing you do not know.

Percentiles are not special in this. A ratio of two averages, a correlation, the difference between two models' median error on a shared test set, the area under a curve: for most statistics that people actually report, either no error-bar formula exists or it rests on assumptions you cannot check.

Every page so far has put Monte Carlo to work on a *model* you can run as often as you like. Here there is no model. There is a pile of data and no way to get more.

So the question for this page: **how do you put an error bar on any statistic at all, from a single sample, with no formula?**

## Building the idea

### Step 1: What you would do if you could

In this page's program the "production system" is a function, so for once you can cheat and do the ideal experiment: collect 400 fresh response times, compute the 95th percentile, and repeat 5,000 times.

```text
5,000 fresh samples of 400: the P95 really varies by 30.5 ms
```

Across fresh samples the P95 varies by about 30 ms. That number is the true standard error of "the P95 of 400 requests", and it is what an error bar should report. In real life you cannot compute it this way, because you get one sample.

### Step 2: Resample the sample

Here is the idea, due to Bradley Efron in 1979. You do not have the population. You have a sample of it, and the sample is your best picture of what the population looks like. So treat the sample *as if it were* the population, and draw from it.

Concretely: from your 400 values, draw 400 values at random **with replacement**, meaning each draw picks from all 400 again, so some values are picked twice or three times and others not at all. That is one **bootstrap resample**. Compute the statistic on it. Repeat a few thousand times, and look at how the statistic varies.

Do it by hand on five numbers: 3, 5, 8, 12, 40, whose median is 8.

```text
resample [ 5.  5.  8. 12. 40.]  median 8.0
resample [ 3.  3.  3.  3. 40.]  median 3.0
resample [ 8. 12. 12. 40. 40.]  median 12.0
```

Three resamples, three medians: 8, 3, 12. The second resample happened to pick the 3 four times. Each resample is a plausible alternative version of the data, built only from values that were really observed, in proportions that vary the way sampling varies.

"With replacement" is essential. Drawing 400 from 400 *without* replacement just returns the same 400 values in a different order, and every statistic comes out identical. On average a resample contains about 63% of the original values, with the rest of its places filled by repeats.

The name comes from the phrase "pulling yourself up by your own bootstraps": getting something for nothing. It is a fair description of how the method feels, and not of what it does. The information comes from the sample. Resampling is only a way of reading out what the sample already says about its own variability.

### Step 3: Does it give the right answer?

Apply it to the 400 response times.

```text
sample P95 468 ms   (true value, unknown in practice: 483 ms)
bootstrap: standard error 26.8 ms, 95% interval 418 to 531 ms
```

The bootstrap standard error is 26.8 ms. The truth from Step 1 was 30.5 ms. From one sample and no formula, the bootstrap came out 12% below a number that otherwise took 5,000 fresh samples to find. That is a lucky sample. An error bar for a P95 from 400 values is itself rough: nine such samples in ten give between 19 and 46 ms.

The interval is read straight off the resampled values: sort them and take the range that holds the middle 95%. This is the **percentile interval**. Here it runs from 418 to 531 ms. The objective of 500 is inside it, so the announcement has to wait: this sample cannot tell a P95 of 470 from one of 520.

Two more checks, in the spirit of [How Wrong Is the Estimate](/ai/monte-carlo/error-and-sample-size/).

```text
mean: bootstrap standard error 7.03 ms, formula s/sqrt(n) 6.99 ms
```

For the mean, where a formula exists, the bootstrap agrees with it: 7.03 against 6.99. It is the same error bar, reached without the formula.

```text
intervals containing the truth: P95 with n=400 0.95,  P95 with n=20 0.66,  median with n=20 0.93
```

And the coverage test. Over 400 separate experiments, each with its own sample of 400 and its own bootstrap, the interval contained the true P95 in 95% of them. The median of 20 values does nearly as well, with 93%. The P95 of 20 values is a failure, with 66%, and Step 6 comes back to it.

Why does it work? The spread of a statistic depends on the shape of the population. The sample's shape approximates the population's shape, and increasingly well as n grows. So the spread of the statistic under resampling from the sample approximates its spread under sampling from the population. The approximation is as good as the sample is a faithful miniature of the population *in the respects the statistic cares about*, a qualification that Step 6 turns into specific failures.

### Step 4: Comparing two systems on the same test

The most frequent use in machine learning: model A scores 66.0% on a 500-question benchmark, model B scores 71.2%. Is B better, or was it lucky on this set of questions?

A first attempt: bootstrap each model's score separately and look at the difference.

```text
model A 66.0%   model B 71.2%   both right or both wrong on 68% of questions
B - A, resampling each model separately: -0.6% to +11.0%
```

The interval for B minus A runs from −0.6 to +11.0 points. It includes zero, so by this analysis B might not be better at all.

But the two models answered *the same questions*, and that fact has been thrown away. Hard questions are hard for both, and easy ones easy for both: here they are both right or both wrong on 68% of questions. (Two unrelated models with these scores would agree on about 57%: 0.66 × 0.712 for both right plus 0.34 × 0.288 for both wrong.) Much of the variation in each model's score comes from which questions happened to be in the test, and that variation is shared. It should cancel when you take the difference.

To let it cancel, resample *questions*, and for each resampled question carry both models' results along together. This is the **paired bootstrap**.

```text
B - A, resampling questions (paired):    +0.2% to +10.0%
```

Now the interval is +0.2 to +10.0. It excludes zero. Same data, same resampling idea, a different and correct choice of what to resample, and the conclusion changes. (Accuracy is a plain mean, so here a formula would do as well. The difference is the mean of 500 gaps, each +1, 0 or −1. Their s/√n is 2.5 points, and 5.2 ± 2 × 2.5 gives +0.2 to +10.2. For a metric that is not a mean, the resampling works unchanged.)

The rule generalises: **resample the unit that was sampled independently.** Here that is the question. In an A/B test where each user contributes many page views, it is the user, not the page view. Resampling a finer unit than the truly independent one pretends you have more independent data than you do, and the intervals come out too narrow.

### Step 5: Could it be chance? The permutation test

A confidence interval says how large the difference might be. A related question is blunter: could a difference this big arise if the two models were really the same?

Make "really the same" concrete. If A and B were equally good, then on each question the labels "A" and "B" would be arbitrary, and swapping the two results would be just as likely an outcome. So manufacture the world of no difference: for each question, swap the two models' results with probability one half, and recompute the gap. Do that 20,000 times, and see how often the shuffled gap is at least as large as the gap actually observed.

```text
permutation test p-value: 0.0483
```

In 4.8% of shuffles, pure label-swapping produced a gap of 5.2 points or more, in one direction or the other. (Counting both directions makes the test *two-sided*: it asks whether the models differ, not whether B in particular is ahead.) That share is the **p-value**: the probability, *if there were truly no difference*, of seeing a result at least as extreme as the one you got. A small p-value says the data would be surprising in a world of no difference. The procedure is a **permutation test**, and the assumption of no difference is called the **null hypothesis**. This is the paired form, for two results on the same items. When the two groups are different items (two sets of users, say), the test shuffles which group each item belongs to instead. Exercise 4 builds that one.

The p-value is the most misread number in statistics, so be exact about what 0.048 is not:

- It is not the probability that the models are the same. It is computed *assuming* they are the same.
- It is not the probability that the result is a fluke.
- It says nothing about how big or important the difference is. With enough questions, a difference of 0.1 points gets a tiny p-value.

The convention of calling p below 0.05 "significant" is only a convention, and 0.048 is on its edge: about one comparison in twenty between identical models would produce a p-value this small. The interval from Step 4 is the more useful report, because it shows the plausible size of the effect, from barely anything to ten points.

### Step 6: Where it breaks

The bootstrap assumes the sample is a good miniature of the population for the statistic in question. Four situations violate that, and the first three are demonstrated in the program.

**Extremes.** Ask the bootstrap about the maximum response time.

```text
maximum: sample 1133 ms; 63% of resamples have exactly that maximum; none can exceed it
```

A resample's maximum can only be a value that is in the sample. About 63% of resamples contain the sample's largest value and return exactly that. The true population has slower responses than any you have seen, and the bootstrap has no way to produce them. The same weakness affects very high percentiles: the P99.9 of 400 values is the maximum under another name.

**Too few points near the statistic.** Step 3's coverage line showed that the P95 interval from only 20 samples contains the truth 66% of the time, not 95%. With 20 points, the 95th percentile sits between the largest two values, so it is an extreme in disguise. The median of the same 20 points does acceptably (93%), since half the data lies on each side of it. As a guide, want at least 10 to 20 observations beyond the percentile you are estimating. Even with 400 samples and 20 beyond, the misses are lopsided: when the interval fails, the truth is about three times as likely to be above it as below. That is the fault the refined intervals in Limits were designed to correct.

**Data that is not independent.** Readings of a metric taken every second resemble their neighbours. Resampling individual readings scrambles the order and destroys that resemblance, and with it the reason the mean is uncertain.

```text
time series mean: true standard error 0.228, plain bootstrap 0.049, block bootstrap 0.187
```

The plain bootstrap reports a standard error of 0.049 when the truth is 0.228, nearly five times too small. This is the autocorrelation failure from [the previous page](/ai/monte-carlo/simulating-processes/). The fix mirrors batch means: resample whole consecutive *blocks* of the series, so that neighbours stay together. The **block bootstrap** gives 0.187, close to the truth and slightly low, as it tends to be.

**A sample that does not represent the population.** If the hour of traffic you measured was a quiet one, every resample is a quiet hour. The bootstrap measures sampling variability. It cannot detect that the sample was taken from the wrong place.

### Step 7: When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- any statistic computed from independent observations: medians, percentiles in the body of the data, ratios, correlations, differences, model metrics
- comparing two systems measured on the same items (paired)
- at least several dozen observations
- you can afford to recompute the statistic a few thousand times

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- extremes: the maximum, or a percentile with few points beyond it
- heavy-tailed data, where the sample has not seen the values that dominate
- very small samples (under about 20)
- dependent data resampled as if independent: use blocks, or resample the independent unit
- a plain mean with plenty of data: s/√n is the same answer for less work

</div>
</div>

## What people get wrong

- **"Resampling creates new data."** It creates none. A thousand resamples of 400 points contain exactly the information of the 400 points. What grows with the number of resamples is only the accuracy with which you read out the error bar.
- **"More resamples means a narrower interval."** The interval's width is set by the size of the original sample. Beyond a few thousand resamples it stops changing.
- **"The bootstrap fixes a small sample."** It reports honestly on a small sample at best, and at worst (Step 6) over-confidently.
- **"The interval excludes zero, so the effect is large."** It says the effect is probably not zero. Read the interval's ends for the size.
- **"p = 0.03 means a 97% chance the effect is real."** It means that if there were no effect, data this extreme would appear 3% of the time. The chance the effect is real also depends on how plausible it was beforehand.
- **"I bootstrapped the test set, so I have accounted for everything."** Only for the choice of test questions. Variation from training seeds, prompt wording and sampling temperature is a separate matter, and needs those to be varied too.

## Try it yourself

{% include viz.html type="bootstrap-resample" %}

1. Press **Resample once** a few times. Watch which sample values fade (left out) and where stacks appear (picked more than once). The rose line, this resample's median, jumps about. Now and then two resamples in a row give the same median, as the first two do here.
2. Press **Resample 2,000 times**. The pile at the bottom is the bootstrap distribution, and the dashed lines mark the 95% interval.
3. Change **Statistic** to *Mean*, then *90th percentile*. Which has the widest interval relative to its value? With 30 points, how many lie beyond the 90th percentile?
4. Choose *Maximum* and resample 2,000 times. The pile is a few spikes. Read the caption.
5. With the median selected, type 2 into **Sample**, press **Clear** to draw that sample, and resample 2,000 times. Do the same with 3 and 4. Each is a different 30 requests from the same system. Compare how much the amber line moves across samples with the interval width any one of them reports.

## Build it by hand

**What you will have at the end.** A bootstrap in three lines that works for any statistic, a paired version for comparing two systems, a permutation test, a block bootstrap, and a coverage test that shows when each can be trusted.

**Before you start.** Percentiles from [Distributions as Curves](/ai/math/continuous-distributions/). In NumPy, indexing an array with an array of positions (`data[picks]`) returns the values at those positions, in the shape of `picks`.

### Build 1: The bootstrap

```python
def bootstrap(data: np.ndarray, statistic, resamples: int, rng: np.random.Generator) -> np.ndarray:
    """Compute `statistic` on many resamples of `data`, each drawn from it with replacement and the same size."""
    n = len(data)
    picks = rng.integers(0, n, size=(resamples, n))       # each row: n positions chosen at random, repeats allowed
    return statistic(data[picks], axis=1)


def interval(values: np.ndarray, level: float = 0.95) -> tuple[float, float]:
    """The middle `level` of the values: the percentile interval."""
    tail = (1 - level) / 2 * 100
    low, high = np.percentile(values, [tail, 100 - tail])
    return float(low), float(high)
```

`picks` has one row per resample, each row holding *n* positions drawn from 0 to n − 1 with repeats. `data[picks]` turns positions into values, giving a table with one resample per row. Any function that can work along `axis=1` (most of NumPy's can) then yields one statistic per resample. Mind the memory: the two tables hold 16 bytes for every value of every resample. That is 32 MB here, but 8 GB for 100,000 values and 5,000 resamples. For data of that size, call the function in portions of 100 resamples and join the results.

```python
def p95(x: np.ndarray, axis=None) -> np.ndarray:
    return np.percentile(x, 95, axis=axis)
```

### Build 2: Paired resampling and the permutation test

```python
def paired_difference(a: np.ndarray, b: np.ndarray, resamples: int, rng: np.random.Generator) -> np.ndarray:
    """Resample whole test items, keeping each item's two results together. Returns resampled values of mean(b) - mean(a)."""
    picks = rng.integers(0, len(a), size=(resamples, len(a)))
    return b[picks].mean(axis=1) - a[picks].mean(axis=1)
```

One set of `picks` indexes both arrays. That single shared line is what keeps each question's two results together.

```python
def permutation_p_value(a: np.ndarray, b: np.ndarray, shuffles: int, rng: np.random.Generator) -> float:
    """If the two labels meant nothing, how often would shuffling them give a gap at least this large?"""
    gap = b.astype(float) - a.astype(float)
    observed = abs(gap.mean())
    flips = rng.choice([-1.0, 1.0], size=(shuffles, len(gap)))      # swap the labels on a random half of the items
    shuffled = np.abs((flips * gap).mean(axis=1))
    return float((np.sum(shuffled >= observed - 1e-12) + 1) / (shuffles + 1))      # the real labelling counts as one shuffle
```

Swapping the two results on a question changes the sign of that question's gap. So multiplying each gap by a random +1 or −1 and averaging gives the gap in one shuffled world. The tiny `1e-12` guards against a tie being lost to rounding. The `+ 1` on top and bottom counts the real labelling as one of the possible shuffles, which it is. Without it a strong effect would return a p-value of exactly 0, a claim that no finite number of shuffles can support. With it, the smallest answer 20,000 shuffles can give is 1 in 20,001.

### Build 3: Blocks for dependent data

```python
def block_bootstrap_means(series: np.ndarray, block: int, resamples: int, rng: np.random.Generator) -> np.ndarray:
    """Resample a time series in whole consecutive blocks, so that neighbours stay neighbours."""
    n = len(series)
    count = n // block
    starts = rng.integers(0, n - block + 1, size=(resamples, count))
    offsets = np.arange(block)
    return series[starts[:, :, None] + offsets].reshape(resamples, -1).mean(axis=1)
```

Each resample is built from randomly chosen stretches of `block` consecutive readings. `starts[:, :, None] + offsets` expands each starting position into the full run of positions in its block.

### Build 4: A population to test against

```python
def latencies(n: int, rng: np.random.Generator) -> np.ndarray:
    """Response times in milliseconds. In real life this function is the production system, and you get one call."""
    return rng.lognormal(mean=np.log(180), sigma=0.6, size=n)
```

### Build 5: The experiments

```python
rng = np.random.default_rng(0)

five = np.array([3.0, 5.0, 8.0, 12.0, 40.0])
for _ in range(3):
    again = np.sort(rng.choice(five, size=5, replace=True))
    print("resample", again, " median", np.median(again))
```

```python
sample = latencies(400, rng)
true_p95 = 180 * np.exp(0.6 * 1.6449)
print(f"\nsample P95 {p95(sample):.0f} ms   (true value, unknown in practice: {true_p95:.0f} ms)")
boot = bootstrap(sample, p95, 5_000, rng)
low, high = interval(boot)
print(f"bootstrap: standard error {boot.std():.1f} ms, 95% interval {low:.0f} to {high:.0f} ms")
```

```python
fresh = np.array([p95(latencies(400, rng)) for _ in range(5_000)])
print(f"5,000 fresh samples of 400: the P95 really varies by {fresh.std():.1f} ms")
```

```python
boot_mean = bootstrap(sample, np.mean, 5_000, rng)
print(f"mean: bootstrap standard error {boot_mean.std():.2f} ms, formula s/sqrt(n) {sample.std(ddof=1) / np.sqrt(400):.2f} ms")
```

```python
def coverage(statistic, truth: float, n: int, experiments: int = 400) -> float:
    hits = 0
    for _ in range(experiments):
        low, high = interval(bootstrap(latencies(n, rng), statistic, 1_000, rng))
        hits += low <= truth <= high
    return hits / experiments

print(f"\nintervals containing the truth: P95 with n=400 {coverage(p95, true_p95, 400):.2f},  P95 with n=20 {coverage(p95, true_p95, 20):.2f},"
      f"  median with n=20 {coverage(np.median, 180.0, 20):.2f}")
```

```python
questions = 500
difficulty = rng.normal(0, 1.5, size=questions)                  # hard questions are hard for both models
model_a = rng.random(questions) < 1 / (1 + np.exp(-(1.0 - difficulty)))
model_b = rng.random(questions) < 1 / (1 + np.exp(-(1.3 - difficulty)))
print(f"\nmodel A {model_a.mean():.1%}   model B {model_b.mean():.1%}   both right or both wrong on {np.mean(model_a == model_b):.0%} of questions")
separate = bootstrap(model_b.astype(float), np.mean, 5_000, rng) - bootstrap(model_a.astype(float), np.mean, 5_000, rng)
low, high = interval(separate)
print(f"B - A, resampling each model separately: {low:+.1%} to {high:+.1%}")
low, high = interval(paired_difference(model_a.astype(float), model_b.astype(float), 5_000, rng))
print(f"B - A, resampling questions (paired):    {low:+.1%} to {high:+.1%}")
print(f"permutation test p-value: {permutation_p_value(model_a, model_b, 20_000, rng):.4f}")
```

Each question gets a difficulty, and each model answers correctly with a probability that falls as difficulty rises. That shared difficulty is what makes the two models' results correlated, as real models' are.

```python
boot_max = bootstrap(sample, np.max, 5_000, rng)
print(f"\nmaximum: sample {sample.max():.0f} ms; {np.mean(boot_max == sample.max()):.0%} of resamples have exactly that maximum; none can exceed it")
```

```python
def drifting(n: int) -> np.ndarray:
    """A metric whose each reading is close to the last: 90% of the previous deviation carries over."""
    noise = rng.standard_normal(n)
    out = np.zeros(n)
    for i in range(1, n):
        out[i] = 0.9 * out[i - 1] + noise[i]
    return out

truth = np.std([drifting(2_000).mean() for _ in range(1_000)])
series = drifting(2_000)
plain = bootstrap(series, np.mean, 2_000, rng).std()
blocked = block_bootstrap_means(series, 100, 2_000, rng).std()
print(f"time series mean: true standard error {truth:.3f}, plain bootstrap {plain:.3f}, block bootstrap {blocked:.3f}")
```

### Check it

Run the complete program. It takes a few seconds and prints:

```text
resample [ 5.  5.  8. 12. 40.]  median 8.0
resample [ 3.  3.  3.  3. 40.]  median 3.0
resample [ 8. 12. 12. 40. 40.]  median 12.0

sample P95 468 ms   (true value, unknown in practice: 483 ms)
bootstrap: standard error 26.8 ms, 95% interval 418 to 531 ms
5,000 fresh samples of 400: the P95 really varies by 30.5 ms
mean: bootstrap standard error 7.03 ms, formula s/sqrt(n) 6.99 ms

intervals containing the truth: P95 with n=400 0.95,  P95 with n=20 0.66,  median with n=20 0.93

model A 66.0%   model B 71.2%   both right or both wrong on 68% of questions
B - A, resampling each model separately: -0.6% to +11.0%
B - A, resampling questions (paired):    +0.2% to +10.0%
permutation test p-value: 0.0483

maximum: sample 1133 ms; 63% of resamples have exactly that maximum; none can exceed it
time series mean: true standard error 0.228, plain bootstrap 0.049, block bootstrap 0.187
```

- The bootstrap standard error of the P95 (26.8) is close to the true variation across fresh samples (30.5).
- For the mean, the bootstrap and the formula agree to two digits.
- Coverage is 0.95 where the method should work and visibly short where Step 6 says it fails.

**Break it on purpose.** Resample *without* replacement. In `bootstrap`, replace the `picks` line with

```text
picks = np.argsort(rng.random((resamples, n)), axis=1)
```

which makes each row a random reordering of all *n* positions. The line that begins with `bootstrap:` becomes:

```text
bootstrap: standard error 0.0 ms, 95% interval 468 to 468 ms
```

Every resample is the whole sample in a different order, so every P95 is 468. A zero-width interval is an obvious symptom. The subtler versions of the same mistake are not: drawing fewer than *n* values makes intervals too wide, and resampling too fine a unit (page views in place of users, Step 4) makes them too narrow, both with perfectly ordinary-looking output.

### Take it further

1. **Your turn.** An A/B test has 2,000 users per arm. Each user has a number of sessions and a number of purchases. The metric is total purchases divided by total sessions. Describe the bootstrap for the difference in this metric between arms. *Answer: within each arm, resample users with replacement, carrying each user's sessions and purchases together. Recompute total purchases ÷ total sessions for the resampled arm. Do this for both arms, take the difference, and repeat a few thousand times. Resampling sessions instead would treat one user's sessions as independent, and the interval would be too narrow.*
2. Compute a bootstrap interval for the *ratio* of the P95 to the median of the 400 response times. (About 2.4 to 3.1, around 2.7. The truth is 2.68.)
3. Run the coverage test for the P99 with n = 400 and n = 4,000. How many observations lie beyond the P99 in each case? (4 and 40. The coverage is about 0.90 and 0.93.)
4. Apply the permutation test to two sets of response times that were *not* measured on the same requests, by pooling them and shuffling which belong to "A". Take `latencies(400, rng)` twice, then multiply the second set by 1.15. (Without the factor, p comes out below 0.05 about once in twenty tries. With it, in about 17 of 20.)
5. Vary the block length in the block bootstrap from 5 to 500. Where does the estimate settle, and what goes wrong at each end? (Averaged over many series, it is highest between 50 and 200, at about 0.20. Blocks of 5 give 0.10, because most of the resemblance is cut. Blocks of 500 put only 4 blocks into a resample: 0.17 on average, and anything from 0.10 to 0.26 for a single series.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
bootstrap(data, statistic, B):
    repeat B times:
        resample = n values drawn from data, with replacement
        record statistic(resample)
    standard error = spread of the recorded values
    95% interval   = their 2.5th to 97.5th percentile

paired comparison of two systems on the same items:
    resample items; keep each item's two results together
    record mean(system B) - mean(system A)

permutation test (paired):
    observed = mean gap
    repeat: swap the two labels on a random half of the items
            record the shuffled mean gap
    p-value = share of shuffled gaps at least as large as observed
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""The bootstrap: an error bar for any statistic, from one sample, by resampling the sample itself."""
import numpy as np


def bootstrap(data: np.ndarray, statistic, resamples: int, rng: np.random.Generator) -> np.ndarray:
    """Compute `statistic` on many resamples of `data`, each drawn from it with replacement and the same size."""
    n = len(data)
    picks = rng.integers(0, n, size=(resamples, n))       # each row: n positions chosen at random, repeats allowed
    return statistic(data[picks], axis=1)


def interval(values: np.ndarray, level: float = 0.95) -> tuple[float, float]:
    """The middle `level` of the values: the percentile interval."""
    tail = (1 - level) / 2 * 100
    low, high = np.percentile(values, [tail, 100 - tail])
    return float(low), float(high)


def p95(x: np.ndarray, axis=None) -> np.ndarray:
    return np.percentile(x, 95, axis=axis)


def paired_difference(a: np.ndarray, b: np.ndarray, resamples: int, rng: np.random.Generator) -> np.ndarray:
    """Resample whole test items, keeping each item's two results together. Returns resampled values of mean(b) - mean(a)."""
    picks = rng.integers(0, len(a), size=(resamples, len(a)))
    return b[picks].mean(axis=1) - a[picks].mean(axis=1)


def permutation_p_value(a: np.ndarray, b: np.ndarray, shuffles: int, rng: np.random.Generator) -> float:
    """If the two labels meant nothing, how often would shuffling them give a gap at least this large?"""
    gap = b.astype(float) - a.astype(float)
    observed = abs(gap.mean())
    flips = rng.choice([-1.0, 1.0], size=(shuffles, len(gap)))      # swap the labels on a random half of the items
    shuffled = np.abs((flips * gap).mean(axis=1))
    return float((np.sum(shuffled >= observed - 1e-12) + 1) / (shuffles + 1))      # the real labelling counts as one shuffle


def block_bootstrap_means(series: np.ndarray, block: int, resamples: int, rng: np.random.Generator) -> np.ndarray:
    """Resample a time series in whole consecutive blocks, so that neighbours stay neighbours."""
    n = len(series)
    count = n // block
    starts = rng.integers(0, n - block + 1, size=(resamples, count))
    offsets = np.arange(block)
    return series[starts[:, :, None] + offsets].reshape(resamples, -1).mean(axis=1)


def latencies(n: int, rng: np.random.Generator) -> np.ndarray:
    """Response times in milliseconds. In real life this function is the production system, and you get one call."""
    return rng.lognormal(mean=np.log(180), sigma=0.6, size=n)


def main() -> None:
    rng = np.random.default_rng(0)

    five = np.array([3.0, 5.0, 8.0, 12.0, 40.0])
    for _ in range(3):
        again = np.sort(rng.choice(five, size=5, replace=True))
        print("resample", again, " median", np.median(again))

    sample = latencies(400, rng)
    true_p95 = 180 * np.exp(0.6 * 1.6449)
    print(f"\nsample P95 {p95(sample):.0f} ms   (true value, unknown in practice: {true_p95:.0f} ms)")
    boot = bootstrap(sample, p95, 5_000, rng)
    low, high = interval(boot)
    print(f"bootstrap: standard error {boot.std():.1f} ms, 95% interval {low:.0f} to {high:.0f} ms")

    fresh = np.array([p95(latencies(400, rng)) for _ in range(5_000)])
    print(f"5,000 fresh samples of 400: the P95 really varies by {fresh.std():.1f} ms")

    boot_mean = bootstrap(sample, np.mean, 5_000, rng)
    print(f"mean: bootstrap standard error {boot_mean.std():.2f} ms, formula s/sqrt(n) {sample.std(ddof=1) / np.sqrt(400):.2f} ms")

    def coverage(statistic, truth: float, n: int, experiments: int = 400) -> float:
        hits = 0
        for _ in range(experiments):
            low, high = interval(bootstrap(latencies(n, rng), statistic, 1_000, rng))
            hits += low <= truth <= high
        return hits / experiments

    print(f"\nintervals containing the truth: P95 with n=400 {coverage(p95, true_p95, 400):.2f},  P95 with n=20 {coverage(p95, true_p95, 20):.2f},"
          f"  median with n=20 {coverage(np.median, 180.0, 20):.2f}")

    questions = 500
    difficulty = rng.normal(0, 1.5, size=questions)                  # hard questions are hard for both models
    model_a = rng.random(questions) < 1 / (1 + np.exp(-(1.0 - difficulty)))
    model_b = rng.random(questions) < 1 / (1 + np.exp(-(1.3 - difficulty)))
    print(f"\nmodel A {model_a.mean():.1%}   model B {model_b.mean():.1%}   both right or both wrong on {np.mean(model_a == model_b):.0%} of questions")
    separate = bootstrap(model_b.astype(float), np.mean, 5_000, rng) - bootstrap(model_a.astype(float), np.mean, 5_000, rng)
    low, high = interval(separate)
    print(f"B - A, resampling each model separately: {low:+.1%} to {high:+.1%}")
    low, high = interval(paired_difference(model_a.astype(float), model_b.astype(float), 5_000, rng))
    print(f"B - A, resampling questions (paired):    {low:+.1%} to {high:+.1%}")
    print(f"permutation test p-value: {permutation_p_value(model_a, model_b, 20_000, rng):.4f}")

    boot_max = bootstrap(sample, np.max, 5_000, rng)
    print(f"\nmaximum: sample {sample.max():.0f} ms; {np.mean(boot_max == sample.max()):.0%} of resamples have exactly that maximum; none can exceed it")

    def drifting(n: int) -> np.ndarray:
        """A metric whose each reading is close to the last: 90% of the previous deviation carries over."""
        noise = rng.standard_normal(n)
        out = np.zeros(n)
        for i in range(1, n):
            out[i] = 0.9 * out[i - 1] + noise[i]
        return out

    truth = np.std([drifting(2_000).mean() for _ in range(1_000)])
    series = drifting(2_000)
    plain = bootstrap(series, np.mean, 2_000, rng).std()
    blocked = block_bootstrap_means(series, 100, 2_000, rng).std()
    print(f"time series mean: true standard error {truth:.3f}, plain bootstrap {plain:.3f}, block bootstrap {blocked:.3f}")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Model evaluation.** Benchmark scores with bootstrap intervals, and paired bootstrap or permutation tests for "is this model better", are standard practice in machine translation and increasingly in language-model evaluation ([Evaluating LLMs](/ai/llms/evaluating-llms/)).
- **Random forests.** Each tree is trained on a bootstrap resample of the training rows. The same resampling that measures variability here is used there to *create* variety among the trees ([Decision Trees and Random Forests](/ai/ml/trees-and-forests/)).
- **Experimentation platforms.** A/B testing systems bootstrap by user to get intervals for ratio metrics and percentiles, where formula-based intervals are unreliable.
- **Evolutionary biology.** The "bootstrap support" printed on the branches of published family trees of species is the share of resampled datasets in which that branch reappears.
- **Performance engineering.** Benchmarking tools such as Criterion report bootstrap intervals for mean and median run times, and use them to decide whether a change is a regression.
- **Finance.** Historical simulation of risk resamples past daily returns to build possible futures, often in blocks to preserve the way turbulent days cluster.

### The papers

{% include paper.html id="efron-1979" %}

## Limits

- **It inherits every flaw of the sample.** Bias in how the data was collected passes straight through.
- **It is weakest where it is most wanted.** Tails and extremes are what service objectives and risk limits are about, and they are where resampling has least to work with.
- **The percentile interval is the simplest of several.** For skewed statistics, refinements (the "BCa" interval is the usual one) give better coverage, by up to a few points. They do not rescue the P95 of 20 values: there BCa covers about 64%, no more than the plain interval. Statistical libraries provide them: in SciPy, `scipy.stats.bootstrap` uses BCa by default, and `scipy.stats.permutation_test` covers the paired and unpaired tests. Both take two groups as unpaired unless you say otherwise. For two models on the same questions, pass `paired=True` to the first and `permutation_type='samples'` to the second. Without them, the example of Step 4 gives −0.8 to +10.8 points and p = 0.09.
- **Dependence must be respected by hand.** The method has no way to know that your rows are sessions from the same user or readings a second apart. Choosing the resampling unit is your job.
- **It quantifies sampling variability only.** Like every error bar in this section, it is silent about whether you measured the right thing.

## Check yourself

<details class="check">
<summary>A sample has 1,000 values. Roughly how many distinct original values appear in one bootstrap resample, and what fills the remaining places?</summary>
<p>About 632. The other 368 places hold second, third and further copies of values already picked.</p>
</details>

<details class="check">
<summary>You run 500 resamples and get an interval of 40 to 60. A colleague says to run 50,000 resamples to narrow it. Will that work?</summary>
<p>No. The interval's width reflects the size of the original sample. More resamples only make the two end points steadier. To narrow the interval you need more data.</p>
</details>

<details class="check">
<summary>Two models are scored on the same 1,000 questions. Why does a paired bootstrap give a narrower interval for their difference than bootstrapping each separately?</summary>
<p>Much of each score's uncertainty comes from which questions were chosen, and that part is common to both models. Resampling questions with both results attached moves the two scores together, so the shared part cancels in the difference. Resampling separately treats it as two independent sources of noise and adds them.</p>
</details>

<details class="check">
<summary>A permutation test gives p = 0.30. Does this show the two systems perform the same?</summary>
<p>No. It shows the data is unsurprising if they do, which is also what you would see if a real difference exists but the test is too small to reveal it. Look at the confidence interval: if it is wide, you have learned little either way.</p>
</details>

<details class="check">
<summary>Why can the bootstrap not give a sensible interval for the largest value a system will ever produce?</summary>
<p>Every resample is made of observed values, so no resample can contain anything beyond the sample's largest. The resampled maxima pile up on a few of the top observed values, and the interval never extends above what was seen, though the true population does.</p>
</details>

<details class="check">
<summary>You have per-request latencies from 50 users, about 200 requests each. What do you resample to get an interval for the overall median latency?</summary>
<p>Users. Requests from the same user share that user's network, device and usage pattern, so they are not independent. Draw 50 users with replacement, pool all the requests of the drawn users, and take the median.</p>
</details>
