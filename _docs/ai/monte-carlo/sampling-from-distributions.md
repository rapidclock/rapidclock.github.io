---
title: "Sampling from Any Distribution"
description: "A generator hands you uniform numbers between 0 and 1. Simulations need exponential waits, bell-curve noise, lopsided sizes and inputs that move together. Learn the two general techniques that turn one into the other, where each stops working, and build a synthetic traffic generator with them."
level: Intermediate
time: 25 min
math: true
prereqs:
  - /ai/monte-carlo/random-numbers/
  - /ai/math/continuous-distributions/
  - /ai/math/joint-distributions/
next:
  - /ai/monte-carlo/simulating-systems/
papers:
  - eckhardt-1987
---

## The problem

You are load-testing a service before a launch and need ten minutes of realistic synthetic traffic. Realistic means several things at once:

- 70% of requests are reads, 20% writes, 8% searches and 2% exports.
- Requests arrive at random, 50 per second on average, sometimes in bursts and sometimes with gaps.
- Payloads are mostly a few kilobytes, with occasional exports of many megabytes.
- Traffic follows the time of day, with a morning and an evening peak.
- When the database is slow, the cache in front of it tends to be slow too.

Your random number generator offers one thing: numbers spread evenly between 0 and 1. None of the five requirements is an even spread between 0 and 1.

Every simulation has this gap between what the generator provides and what the model needs. Libraries close it for the common named distributions. They do not close it for the curve you measured from last month's logs, or for a density you can compute but nobody has named.

So the question for this page: **how do you turn uniform random numbers into draws from whatever distribution you need, including one that has no name?**

## Building the idea

### Step 1: A table of choices

Start with request types. Lay the four shares end to end along a line from 0 to 1:

```text
0                              0.70        0.90   0.98 1
|------------ read ------------|-- write --|search|ex|
```

Draw a uniform number and see which stretch it lands in. A number below 0.70 is a read. One between 0.70 and 0.90 is a write. Because the number is equally likely to be anywhere on the line, the chance of landing in a stretch equals its length.

The boundaries 0.70, 0.90, 0.98, 1.00 are running totals of the shares. That list of running totals is the **cumulative distribution**: for each outcome, the probability of getting that outcome or any earlier one.

```text
request types   read 0.701  write 0.200  search 0.079  export 0.020
```

Two hundred thousand draws, and every observed share is within 0.002 of the table.

### Step 2: The same trick for a continuous quantity

Now the gaps between arrivals. When requests come independently at an average rate of 50 per second, the time from one to the next follows an **exponential distribution**: short gaps are common, long ones increasingly rare. (Why arrivals behave this way is a topic for [Simulating Processes over Time](/ai/monte-carlo/simulating-processes/).)

A continuous quantity has a cumulative curve instead of a list of running totals. For the exponential, the share of gaps shorter than *x* seconds is

$$F(x) = 1 - e^{-50x}$$

The reason for that shape: at a steady rate of 50 per second, the chance that *no* request arrives during a stretch of *x* seconds is e^(−50x), falling by the same factor for every extra millisecond of waiting. The chance that the gap is shorter than *x* is one minus that.

It starts at 0, climbs steeply, and levels off towards 1.

Do exactly what Step 1 did. Draw a uniform number *u*, treat it as a height between 0 and 1, and find the *x* at which the curve reaches that height. That means solving $$1 - e^{-50x} = u$$ for *x*:

$$x = -\frac{\ln(1-u)}{50}$$

(Since 1 − u is as uniform as u, you could use ln u. The code keeps 1 − u because `rng.random()` can return exactly 0 and never exactly 1, so the logarithm is always safe.)

```text
gaps           mean 0.0201 s (1/50 = 0.0200)   longer than 0.1 s: 0.0071 (exp(-5) = 0.0067)
```

The average gap is 0.02 seconds, as it should be for 50 arrivals a second, and the share of gaps longer than a tenth of a second is close to the exact value.

Why does this work? Ask what share of draws come out below some value *x*. A draw is below *x* exactly when its *u* was below F(x), and a uniform number is below F(x) with probability F(x). So the draws have cumulative curve *F*, which is what was wanted.

This is the **inverse transform method**: put a uniform number through the cumulative curve backwards. Stanislaw Ulam proposed it for the first computer simulations, and John von Neumann set it down in a 1947 letter, beside a second method of his own (Step 5). It uses exactly one uniform number per draw and wastes nothing.

### Step 3: When there is no formula to invert

The inverse transform needs the cumulative curve solved for *x*. For the exponential that took one line of algebra. For the time-of-day pattern there is no formula at all, only a curve: high around 9 in the morning, high again around 6 in the evening, low overnight.

You do not need a formula. Tabulate the curve on a fine grid, add up the area strip by strip to get the cumulative curve as a second table, and read *that* table backwards with interpolation: for a given height *u*, find the two grid points whose cumulative values straddle it and take the proportionate position between them.

```text
time of day    before noon: 0.482 (by area 0.482)   median 12.86 h
```

The share of traffic before noon agrees with the share of area before noon, measured directly from the curve.

This is the general-purpose tool for one-dimensional distributions. The curve can come from a formula, a histogram of real data, or a sketch. It does not even need to enclose an area of 1, since dividing the running total by its final value fixes that.

### Step 4: The bell curve's own shortcut

The normal distribution deserves a note because nearly everything uses it. Its cumulative curve has no formula that can be inverted by algebra. Libraries use fast numerical methods. The classic hand method is worth seeing once.

Picture a cloud of points whose horizontal and vertical positions are two independent standard normal values. The cloud is round: it looks the same from every direction. So each point's *angle* around the centre is uniform between 0 and 360 degrees. And the *squared distance* from the centre follows an exponential distribution with mean 2, which Step 2 knows how to draw. The reason: the cloud's density at a point depends only on its squared distance d from the centre, as e^(−d/2). Equal steps in d are rings of equal area, so d itself has density proportional to e^(−d/2), and that is an exponential distribution with mean 2. Draw an angle and a distance, convert to horizontal and vertical positions, and you have two normal values for the price of two uniform numbers. This is the **Box-Muller transform**.

```text
Box-Muller     mean -0.000  spread 1.002  within 1: 0.6816 (0.6827)  correlation of the pair -0.004
```

Mean 0, spread 1, 68% within one standard deviation, and no correlation between the two outputs.

From normal values, others follow by arithmetic. Multiply by σ and add μ to move and stretch the bell. Take the exponential to get a **lognormal** value, the lopsided shape used for latencies and sizes.

### Step 5: Rejection, when you only know the shape

There is a second general technique that needs even less than the first: only the ability to compute the curve's height at any point.

Draw a box around the curve. Throw a point into the box, uniformly. If it lands under the curve, keep its horizontal position as your draw. If it lands above, discard it and throw again.

Tall parts of the curve catch more points than low parts, in exact proportion to their height. So the kept positions are distributed according to the curve. This is **rejection sampling**, von Neumann's method from the same letter. It is the dart-throwing of [the first page](/ai/monte-carlo/estimating-by-sampling/) with a different purpose: there you counted the points under the curve, and here you keep them.

```text
rejection      before noon: 0.481   median 12.86 h   kept 0.395 of tries (area ratio 0.395)
```

The same time-of-day distribution as Step 3, with the same share before noon and the same median. The price is in the last numbers: only 39.5% of throws were kept, which is the curve's area divided by the box's area. The rest of the work was thrown away.

Two things about rejection sampling matter later.

**It works with an unnormalised curve.** The height function here does not enclose an area of 1, and nothing had to be done about it. A method that needs only relative heights is exactly what Bayesian statistics requires, where the curve's total area is the one thing nobody can compute. [Metropolis-Hastings](/ai/monte-carlo/metropolis-hastings/) is built on the same property.

**The box must cover the curve everywhere.** If the curve pokes above the box, the excess is silently shaved off and the draws come from a different distribution. A tighter enclosing shape than a box (any curve you can already sample from, scaled to sit above the target) wastes less, and the rule is the same: it must be above the target at every point.

### Step 6: Why rejection fails in many dimensions

Rejection sampling extends to several variables without any change: enclose the target, throw points, keep those inside. To see what happens to the waste, take the simplest shape there is, a ball of radius 1, enclosed in the smallest cube that holds it.

```text
  d   share of tries kept   tries per kept point
  2   7.85e-01              1.3      (sampled: 7.87e-01)
  3   5.24e-01              1.9      (sampled: 5.24e-01)
  5   1.64e-01              6.1      (sampled: 1.64e-01)
 10   2.49e-03              401.5      (sampled: 2.48e-03)
 20   2.46e-08              40,631,627.6
```

In two dimensions (a circle in a square), 79% of throws are kept. In ten dimensions, one throw in four hundred. In twenty, one in forty million.

A ball is a *friendly* case: one compact lump in the centre of its box. Almost all of a high-dimensional cube's volume is out in its corners, far from the centre. Real targets in statistics are thinner than a ball and have hundreds of dimensions, and the kept share would be a number with hundreds of zeros.

This is the wall that the second half of this section exists to get around. [Markov chain methods](/ai/monte-carlo/metropolis-hastings/) stop throwing points blindly at the whole space. They take a point that is already in a good region and move it a little.

### Step 7: Variables that move together

The last requirement: database and cache latency that rise and fall together. Two separate draws are independent by construction. To make them related, build both from shared ingredients.

Take two independent standard normal values, $$z_1$$ and $$z_2$$. Keep the first, and make a second that is partly a copy of the first and partly fresh:

$$a = z_1 \qquad b = \rho\, z_1 + \sqrt{1-\rho^2}\; z_2$$

The number ρ, between −1 and 1, is how much of *b* is copied from *a*, and it comes out as their correlation. The square root keeps *b*'s spread at exactly 1: the variance contributed by the copy, ρ², plus the variance of the fresh part, 1 − ρ², is 1.

Then turn each into a latency by Step 4's route: scale, and take the exponential.

```text
correlated     of the logs 0.699   of the latencies 0.625
both slow      0.0282   if independent 0.0045
```

The underlying normal values have correlation 0.70, as requested. Note which numbers that is true of: the normal values. The latencies themselves come out at 0.625, because correlation measures a straight-line link and the exponential bends the line. If you need a particular correlation in the final quantities, set ρ a little higher and check.

The second line is why this matters. The database is slow about 7% of the time and so is the cache. If they were independent, both would be slow together 0.45% of the time. With the correlation, it is 2.8%, six times as often. A load test that drew them independently would under-test the worst case by that factor.

Three notes for real models.

- **More than two variables.** Put the covariances in a matrix Σ. `L = np.linalg.cholesky(Σ)` returns its **Cholesky factor**: a triangular matrix with L Lᵀ = Σ. Draw a row z of independent standard normal values and compute `x = mu + z @ L.T`. Then x has means `mu` and covariance Σ. For two variables with spread 1, L is [[1, 0], [ρ, √(1 − ρ²)]], which is exactly the recipe above. `rng.multivariate_normal(mu, Σ)` does all of this in one call.
- **Other shapes.** The exponential gave lognormal values. For any other shape add one step: put each correlated normal value through the bell curve's own cumulative curve, which turns it into a uniform number, then put that uniform number through the inverse cumulative curve of the shape you want (Step 2 or 3). The uniform numbers are linked because the normal values were. This route, correlated normals first and then a transform of each, is called a **Gaussian copula**. It lets you choose each variable's distribution and the dependence between them separately.
- **A warning.** A copula built on normal values makes joint extremes rarer than many real systems do. Mortgage losses before 2008 were modelled this way, and defaults turned out to cluster far more than the model allowed. If your interest is in everything going wrong at once, model the shared cause explicitly (one "bad day" factor that worsens everything) instead of relying on a correlation number.

### Step 8: Mixtures, and the finished generator

Payload sizes are two populations: ordinary requests of a few kilobytes and exports of several megabytes. Do not look for one curve with two humps. Sample the way the data arises: first choose which population (Step 1), then draw from that population's distribution. A distribution built this way is a **mixture**.

Assembling three of the pieces for ten minutes of traffic, the request types, the exponential gaps and the payload mixture (adding the time-of-day pattern is exercise 5):

```text
traffic        30,003 requests in 600 s   busiest second: 70 requests
payloads       median 4.1 kB   mean 195 kB   exports are 2.1% of requests and 98% of bytes
```

About 30,000 requests, as 50 a second for 600 seconds should give. Two facts fall out that a table of averages would have hidden. The busiest single second had 70 requests, 40% above the average rate, from nothing but chance. And exports, 2% of requests, are 98% of the bytes.

## What people get wrong

- **"The library has a function for it, so I do not need to know this."** Until the distribution is one you measured, or two inputs must be correlated, or you need to know why a sampler is slow. The library's functions are these same techniques with decades of tuning.
- **"`rng.exponential(50)` gives a rate of 50."** NumPy's argument is the *mean* (the scale), so that call gives gaps averaging 50 seconds. Likewise `rng.lognormal(mean, sigma)` takes the mean and spread of the *logarithm*. Check every parameter against a printed sample mean before trusting a model.
- **"Rejection sampling is approximate."** It is exact, provided the enclosing shape covers the target. What varies is the cost.
- **"Correlation 0.7 means they agree 70% of the time."** It measures how tightly the two move along a line, on a scale from −1 to 1. Its effect on joint extremes has to be computed, as in Step 7.
- **"To get correlated latencies, mix two uniform numbers the way Step 7 mixes normals."** A weighted sum of uniform numbers is no longer uniform, so the inverse transform then gives the wrong distribution. Mix normal values, where a weighted sum is still normal, then transform.
- **"Sorting random arrival times is the same as adding random gaps."** It is, for a fixed count over a fixed window, and that is a useful shortcut. But adding gaps also makes the *count* random, which a real ten minutes would be.

## Try it yourself

{% include viz.html type="sampling-methods" %}

The lower strip collects the draws. The upper panel shows how each one is made.

1. With **Inverse transform** and **Exponential waits**, press **Draw 1** several times. Each uniform height on the left edge becomes one value on the bottom axis. Notice how a wide range of heights all land at small values, where the curve is steep.
2. Press **Draw 2,000**. The histogram fills in under the target.
3. Change **Target** to *Two rush hours*. The cumulative curve has two steep stretches and a flat shelf between. Uniform heights rarely land on the shelf's narrow range, so midday draws are rare.
4. Switch **Method** to *Rejection* and draw 2,000. Compare **share kept** with **curve area ÷ box area**.
5. Choose *A narrow spike* under rejection. Nearly everything is thrown away. Then switch back to inverse transform for the same target: no waste at all.

## Build it by hand

**What you will have at the end.** Six small sampling functions, each checked against a known value, and a traffic generator assembled from them.

**Before you start.** Cumulative curves from [Distributions as Curves](/ai/math/continuous-distributions/), correlation from [Two Variables Together](/ai/math/joint-distributions/), and `np.cumsum` and `np.searchsorted` from [NumPy for This Track](/ai/math/numpy/). Build 2 explains `np.interp`.

### Build 1: Choices from a table

```python
from math import gamma, pi

import numpy as np


def sample_discrete(shares: np.ndarray, u: np.ndarray) -> np.ndarray:
    """Pick an index for each u: index k is chosen when u falls in the k-th stretch of the 0-to-1 line."""
    totals = np.cumsum(shares)
    return np.searchsorted(totals / totals[-1], u)
```

`np.cumsum` turns the shares into the running totals 0.70, 0.90, 0.98, 1.00. Dividing by the last total makes the line end at exactly 1, so that percentages, counts and rounded shares work too. `np.searchsorted` finds, for each *u*, the first total that is at least *u*, which is the index of the stretch it landed in.

### Build 2: Inverse transform, by formula and by table

```python
def sample_exponential(rate: float, u: np.ndarray) -> np.ndarray:
    """Invert the cumulative curve 1 - exp(-rate * x) = u by hand."""
    return -np.log(1 - u) / rate
```

```python
def sample_from_curve(xs: np.ndarray, heights: np.ndarray, u: np.ndarray) -> np.ndarray:
    """Inverse transform for any curve given as heights on a grid. The heights need not enclose an area of 1."""
    strips = (heights[1:] + heights[:-1]) / 2 * np.diff(xs)       # area of each strip
    cumulative = np.concatenate([[0.0], np.cumsum(strips)])
    cumulative /= cumulative[-1]
    return np.interp(u, cumulative, xs)                           # read the cumulative curve backwards
```

`np.interp(u, cumulative, xs)` is the "read it backwards" step. Normally you would give it an *x* and ask for the curve's height. Swapping the two arrays asks the opposite question: at what *x* does the cumulative curve reach height *u*? It needs `cumulative` to be increasing. A curve with a stretch of zero height gives repeated values there, so add a tiny floor to the heights if yours has one.

### Build 3: Bell-curve values and rejection

```python
def box_muller(u1: np.ndarray, u2: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Two uniform numbers in, two independent standard bell-curve numbers out."""
    radius = np.sqrt(-2 * np.log(1 - u1))
    angle = 2 * pi * u2
    return radius * np.cos(angle), radius * np.sin(angle)
```

The radius line is Step 2 again: `-2 * np.log(1 - u1)` is an exponential draw with mean 2 for the squared distance, which is where the 2 comes from, and the square root turns it into a distance.

```python
def rejection_sample(curve, low: float, high: float, top: float, n: int, rng: np.random.Generator) -> tuple[np.ndarray, float]:
    """Throw points into the box [low, high] x [0, top] and keep the x of those under the curve.

    Returns n kept values and the share of all tries that were kept.
    """
    kept, tries = np.empty(0), 0
    while len(kept) < n:
        x = rng.uniform(low, high, size=n)
        y = rng.uniform(0, top, size=n)
        kept = np.concatenate([kept, x[y <= curve(x)]])
        tries += n
    return kept[:n], len(kept) / tries
```

The loop throws *n* points at a time and continues until enough have been kept.

```python
def ball_share(d: int) -> float:
    """Exact share of the cube from -1 to 1 in d dimensions that lies inside the unit ball."""
    return pi ** (d / 2) / gamma(d / 2 + 1) / 2**d
```

The volume of a ball in *d* dimensions has a formula involving the gamma function, a smooth extension of the factorial. Dividing by the cube's volume, 2 to the power *d*, gives the share kept.

### Build 4: Dependence and the target curve

```python
def correlated_pair(rho: float, z1: np.ndarray, z2: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Mix two independent standard normals into two with correlation rho."""
    return z1, rho * z1 + np.sqrt(1 - rho**2) * z2
```

```python
def rush_hours(t: np.ndarray) -> np.ndarray:
    """Relative request rate by hour of day: a morning peak, an evening peak, a low background."""
    return np.exp(-((t - 9) ** 2) / (2 * 1.5**2)) + 0.8 * np.exp(-((t - 18) ** 2) / (2 * 2.0**2)) + 0.15
```

### Build 5: Check each sampler, then assemble

```python
rng = np.random.default_rng(0)
n = 200_000

names = ["read", "write", "search", "export"]
shares = np.array([0.70, 0.20, 0.08, 0.02])
kinds = sample_discrete(shares, rng.random(n))
print("request types  ", "  ".join(f"{name} {np.mean(kinds == k):.3f}" for k, name in enumerate(names)))
```

```python
gaps = sample_exponential(50.0, rng.random(n))
print(f"gaps           mean {gaps.mean():.4f} s (1/50 = 0.0200)   longer than 0.1 s: {np.mean(gaps > 0.1):.4f} (exp(-5) = {np.exp(-5):.4f})")
```

```python
hours = np.linspace(0, 24, 2_401)
by_table = sample_from_curve(hours, rush_hours(hours), rng.random(n))
strips = (rush_hours(hours)[1:] + rush_hours(hours)[:-1]) / 2 * np.diff(hours)
print(f"time of day    before noon: {np.mean(by_table < 12):.3f} (by area {strips[:1200].sum() / strips.sum():.3f})   median {np.median(by_table):.2f} h")
```

```python
z1, z2 = box_muller(rng.random(n), rng.random(n))
print(f"Box-Muller     mean {z1.mean():+.3f}  spread {z1.std():.3f}  within 1: {np.mean(np.abs(z1) < 1):.4f} (0.6827)  correlation of the pair {np.corrcoef(z1, z2)[0, 1]:+.3f}")
```

```python
by_rejection, kept_share = rejection_sample(rush_hours, 0, 24, 1.2, n, rng)
print(f"rejection      before noon: {np.mean(by_rejection < 12):.3f}   median {np.median(by_rejection):.2f} h   kept {kept_share:.3f} of tries (area ratio {strips.sum() / (24 * 1.2):.3f})")
```

```python
print("\n  d   share of tries kept   tries per kept point")
for d in (2, 3, 5, 10, 20):
    share = ball_share(d)
    line = f"{d:3d}   {share:.2e}              {1 / share:,.1f}"
    if d <= 10:
        points = rng.uniform(-1, 1, size=(1_000_000, d))
        line += f"      (sampled: {np.mean(np.sum(points**2, axis=1) <= 1):.2e})"
    print(line)
```

```python
a, b = correlated_pair(0.7, rng.standard_normal(n), rng.standard_normal(n))
database = 0.3 * np.exp(0.8 * a)                    # two lognormal latencies that rise and fall together
cache = 0.1 * np.exp(0.8 * b)
both_slow = np.mean((database > 1.0) & (cache > 0.33))
print(f"\ncorrelated     of the logs {np.corrcoef(a, b)[0, 1]:.3f}   of the latencies {np.corrcoef(database, cache)[0, 1]:.3f}")
print(f"both slow      {both_slow:.4f}   if independent {np.mean(database > 1.0) * np.mean(cache > 0.33):.4f}")
```

```python
# Ten minutes of synthetic traffic at 50 requests per second.
gaps = sample_exponential(50.0, rng.random(40_000))
arrivals = np.cumsum(gaps)
arrivals = arrivals[arrivals < 600.0]
count = len(arrivals)
kinds = sample_discrete(shares, rng.random(count))
is_export = kinds == 3
size_kb = np.where(is_export, rng.lognormal(np.log(5_000), 1.0, count), rng.lognormal(np.log(4), 0.6, count))
print(f"\ntraffic        {count:,d} requests in 600 s   busiest second: {np.bincount(arrivals.astype(int)).max()} requests")
print(f"payloads       median {np.median(size_kb):.1f} kB   mean {size_kb.mean():.0f} kB   exports are {np.mean(is_export):.1%} of requests and {size_kb[is_export].sum() / size_kb.sum():.0%} of bytes")
```

`np.cumsum(gaps)` turns gaps into arrival times. The 40,000 gaps reach well past 600 seconds at this rate. For a higher rate or a longer window draw more of them, or the traffic stops early without an error. `np.where(is_export, big, small)` draws a size for every request from both populations and keeps the appropriate one.

### Check it

Run the complete program. It prints:

```text
request types   read 0.701  write 0.200  search 0.079  export 0.020
gaps           mean 0.0201 s (1/50 = 0.0200)   longer than 0.1 s: 0.0071 (exp(-5) = 0.0067)
time of day    before noon: 0.482 (by area 0.482)   median 12.86 h
Box-Muller     mean -0.000  spread 1.002  within 1: 0.6816 (0.6827)  correlation of the pair -0.004
rejection      before noon: 0.481   median 12.86 h   kept 0.395 of tries (area ratio 0.395)

  d   share of tries kept   tries per kept point
  2   7.85e-01              1.3      (sampled: 7.87e-01)
  3   5.24e-01              1.9      (sampled: 5.24e-01)
  5   1.64e-01              6.1      (sampled: 1.64e-01)
 10   2.49e-03              401.5      (sampled: 2.48e-03)
 20   2.46e-08              40,631,627.6

correlated     of the logs 0.699   of the latencies 0.625
both slow      0.0282   if independent 0.0045

traffic        30,003 requests in 600 s   busiest second: 70 requests
payloads       median 4.1 kB   mean 195 kB   exports are 2.1% of requests and 98% of bytes
```

Every sampler is checked against something independent of it: a known share, a formula, an area measured directly, or a second method. The table method and the rejection method reach the same distribution by unrelated routes, and agree.

**Break it on purpose.** In `main`, change the box height from `1.2` to `0.6` in both places: in the call of `rejection_sample` and in the area ratio that is printed after it. Both peaks of the curve now poke out of the box. The line becomes:

```text
rejection      before noon: 0.459   median 13.61 h   kept 0.635 of tries (area ratio 0.789)
```

No error is raised. The share before noon has dropped from 0.482 to 0.459 and the median has moved by 45 minutes, because the top of each peak was shaved off. The symptom is in the last two numbers: fewer throws were kept than the area ratio promises. The missing ones belong to the part of the curve above the box. If you write a rejection sampler, check that the enclosing height really is a maximum, and compare the kept share with the area you expect.

### Take it further

1. **Your turn.** Job durations follow a curve with cumulative share $$F(x) = 1 - 1/x^2$$ for x ≥ 1 (hours). Derive the inverse transform, then estimate the mean. *Answer: solving 1 − 1/x² = u gives x = 1/√(1 − u). The mean is exactly 2 hours, and your estimate will be noticeably unsteady from run to run: this is a heavy-tailed distribution.*
2. Draw a **triangular** distribution on 0 to 1 with its peak at 0.3 in three ways: by formula, with `sample_from_curve`, and by rejection. Compare the cost. *The mean is 0.433 in all three. The first two use one uniform number for each draw. Rejection in the tightest box keeps half of its throws and needs two numbers for each, so it uses about four.*
3. Replace the box in `rejection_sample` with a scaled bell curve centred on the spike from the visual. The spike is a bell curve of area 1 with mean 6 and spread 0.35, plus a flat 0.02, for x from 0 to 10. How much does the kept share improve? *From 0.10 to 0.71 with a bell of spread 0.5, scaled by 1.5. But this bell alone falls below the flat 0.02 on both sides of the spike, and most draws from there go missing without an error. Add a flat strip to it, and draw from bell and strip as a mixture (Step 8).*
4. Generate three latencies with a chosen 3 × 3 covariance table using `np.linalg.cholesky`, and check the sample covariances against the table. *The normal values match it. Their exponentials, the latencies, do not, for the reason given in Step 7. If `cholesky` raises "Matrix is not positive definite", look for a contradiction in the table: correlations of 0.9, 0.9 and −0.9 cannot hold together.*
5. Make the arrival rate follow `rush_hours`: draw candidate arrivals at the peak rate, then keep each with probability (rate at that time) ÷ (peak rate). This is rejection sampling applied to time, known as **thinning**. *`rush_hours` takes hours, not seconds, and its largest value is 1.15. Over a whole day about 41% of the candidates stay, 0.482 of them before noon, as in Step 3.*

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
inverse transform (one variable, cumulative curve F known):
    u = uniform(0, 1)
    return the x where F(x) = u          # by formula, or by table lookup

rejection (height function f known, box or envelope above it):
    repeat:
        x = uniform over the box's width
        y = uniform(0, box height)
    until y < f(x)
    return x

correlated pair with correlation rho:
    z1, z2 = two independent standard normals
    return z1, rho * z1 + sqrt(1 - rho^2) * z2

mixture:
    pick a component by its share
    draw from that component
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Turn uniform random numbers into draws from any distribution, and assemble a synthetic traffic generator."""
from math import gamma, pi

import numpy as np


def sample_discrete(shares: np.ndarray, u: np.ndarray) -> np.ndarray:
    """Pick an index for each u: index k is chosen when u falls in the k-th stretch of the 0-to-1 line."""
    totals = np.cumsum(shares)
    return np.searchsorted(totals / totals[-1], u)


def sample_exponential(rate: float, u: np.ndarray) -> np.ndarray:
    """Invert the cumulative curve 1 - exp(-rate * x) = u by hand."""
    return -np.log(1 - u) / rate


def sample_from_curve(xs: np.ndarray, heights: np.ndarray, u: np.ndarray) -> np.ndarray:
    """Inverse transform for any curve given as heights on a grid. The heights need not enclose an area of 1."""
    strips = (heights[1:] + heights[:-1]) / 2 * np.diff(xs)       # area of each strip
    cumulative = np.concatenate([[0.0], np.cumsum(strips)])
    cumulative /= cumulative[-1]
    return np.interp(u, cumulative, xs)                           # read the cumulative curve backwards


def box_muller(u1: np.ndarray, u2: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Two uniform numbers in, two independent standard bell-curve numbers out."""
    radius = np.sqrt(-2 * np.log(1 - u1))
    angle = 2 * pi * u2
    return radius * np.cos(angle), radius * np.sin(angle)


def rejection_sample(curve, low: float, high: float, top: float, n: int, rng: np.random.Generator) -> tuple[np.ndarray, float]:
    """Throw points into the box [low, high] x [0, top] and keep the x of those under the curve.

    Returns n kept values and the share of all tries that were kept.
    """
    kept, tries = np.empty(0), 0
    while len(kept) < n:
        x = rng.uniform(low, high, size=n)
        y = rng.uniform(0, top, size=n)
        kept = np.concatenate([kept, x[y <= curve(x)]])
        tries += n
    return kept[:n], len(kept) / tries


def ball_share(d: int) -> float:
    """Exact share of the cube from -1 to 1 in d dimensions that lies inside the unit ball."""
    return pi ** (d / 2) / gamma(d / 2 + 1) / 2**d


def correlated_pair(rho: float, z1: np.ndarray, z2: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Mix two independent standard normals into two with correlation rho."""
    return z1, rho * z1 + np.sqrt(1 - rho**2) * z2


def rush_hours(t: np.ndarray) -> np.ndarray:
    """Relative request rate by hour of day: a morning peak, an evening peak, a low background."""
    return np.exp(-((t - 9) ** 2) / (2 * 1.5**2)) + 0.8 * np.exp(-((t - 18) ** 2) / (2 * 2.0**2)) + 0.15


def main() -> None:
    rng = np.random.default_rng(0)
    n = 200_000

    names = ["read", "write", "search", "export"]
    shares = np.array([0.70, 0.20, 0.08, 0.02])
    kinds = sample_discrete(shares, rng.random(n))
    print("request types  ", "  ".join(f"{name} {np.mean(kinds == k):.3f}" for k, name in enumerate(names)))

    gaps = sample_exponential(50.0, rng.random(n))
    print(f"gaps           mean {gaps.mean():.4f} s (1/50 = 0.0200)   longer than 0.1 s: {np.mean(gaps > 0.1):.4f} (exp(-5) = {np.exp(-5):.4f})")

    hours = np.linspace(0, 24, 2_401)
    by_table = sample_from_curve(hours, rush_hours(hours), rng.random(n))
    strips = (rush_hours(hours)[1:] + rush_hours(hours)[:-1]) / 2 * np.diff(hours)
    print(f"time of day    before noon: {np.mean(by_table < 12):.3f} (by area {strips[:1200].sum() / strips.sum():.3f})   median {np.median(by_table):.2f} h")

    z1, z2 = box_muller(rng.random(n), rng.random(n))
    print(f"Box-Muller     mean {z1.mean():+.3f}  spread {z1.std():.3f}  within 1: {np.mean(np.abs(z1) < 1):.4f} (0.6827)  correlation of the pair {np.corrcoef(z1, z2)[0, 1]:+.3f}")

    by_rejection, kept_share = rejection_sample(rush_hours, 0, 24, 1.2, n, rng)
    print(f"rejection      before noon: {np.mean(by_rejection < 12):.3f}   median {np.median(by_rejection):.2f} h   kept {kept_share:.3f} of tries (area ratio {strips.sum() / (24 * 1.2):.3f})")

    print("\n  d   share of tries kept   tries per kept point")
    for d in (2, 3, 5, 10, 20):
        share = ball_share(d)
        line = f"{d:3d}   {share:.2e}              {1 / share:,.1f}"
        if d <= 10:
            points = rng.uniform(-1, 1, size=(1_000_000, d))
            line += f"      (sampled: {np.mean(np.sum(points**2, axis=1) <= 1):.2e})"
        print(line)

    a, b = correlated_pair(0.7, rng.standard_normal(n), rng.standard_normal(n))
    database = 0.3 * np.exp(0.8 * a)                    # two lognormal latencies that rise and fall together
    cache = 0.1 * np.exp(0.8 * b)
    both_slow = np.mean((database > 1.0) & (cache > 0.33))
    print(f"\ncorrelated     of the logs {np.corrcoef(a, b)[0, 1]:.3f}   of the latencies {np.corrcoef(database, cache)[0, 1]:.3f}")
    print(f"both slow      {both_slow:.4f}   if independent {np.mean(database > 1.0) * np.mean(cache > 0.33):.4f}")

    # Ten minutes of synthetic traffic at 50 requests per second.
    gaps = sample_exponential(50.0, rng.random(40_000))
    arrivals = np.cumsum(gaps)
    arrivals = arrivals[arrivals < 600.0]
    count = len(arrivals)
    kinds = sample_discrete(shares, rng.random(count))
    is_export = kinds == 3
    size_kb = np.where(is_export, rng.lognormal(np.log(5_000), 1.0, count), rng.lognormal(np.log(4), 0.6, count))
    print(f"\ntraffic        {count:,d} requests in 600 s   busiest second: {np.bincount(arrivals.astype(int)).max()} requests")
    print(f"payloads       median {np.median(size_kb):.1f} kB   mean {size_kb.mean():.0f} kB   exports are {np.mean(is_export):.1%} of requests and {size_kb[is_export].sum() / size_kb.sum():.0%} of bytes")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Language models.** Choosing the next token is Step 1: the model outputs a table of probabilities and the sampler draws from it. Temperature and top-p reshape the table first ([Sampling: Choosing the Next Token](/ai/transformers/sampling/)).
- **Load testing and capacity planning.** In k6, Locust and Gatling a test is a script, so it can draw its payloads from any distribution, as this page did. Look up how your tool spaces the arrivals. A constant arrival rate in k6 and `constantUsersPerSec` in Gatling start them at even intervals, without the bursts of Step 2. In Gatling, adding `.randomized` changes that.
- **Rendering.** A path tracer chooses the direction of each bounced ray by inverse transform on the surface's reflection pattern, so that rays are sent where light is likely to come from.
- **Synthetic data.** Tabular generators for testing and privacy fit each column's distribution and a copula for the dependence between columns, then sample as in Step 7.
- **Finance and insurance.** Portfolio risk models draw correlated returns through a Cholesky factor. Catastrophe models draw event counts and loss sizes from fitted distributions.
- **Every later page of this section.** Proposals in Metropolis-Hastings, particles in a filter and rollouts in tree search all begin as uniform numbers put through the techniques here.

### The papers

{% include paper.html id="eckhardt-1987" %}

## Limits

- **Inverse transform is for one variable at a time.** Several dependent variables need a construction like Step 7 or a chain of conditional draws, and a general joint distribution has neither available.
- **Rejection sampling's cost is the wasted area,** and it grows without bound as the target narrows or the dimension rises. Beyond about ten dimensions it is rarely usable.
- **A table and a box end somewhere.** What lies beyond the ends is never drawn, and no error is raised. A table of Step 7's database latency that stops at 2 seconds gives a 99th percentile of 1.58 seconds instead of 1.93. Before you trust a tail, check how much of the curve lies beyond the ends.
- **Both need the distribution written down.** If all you can do is *run* a system, not compute its density, you simulate it directly ([the next page](/ai/monte-carlo/simulating-systems/)).
- **A fitted distribution is a claim about the world.** Sampling from it perfectly does not make it right. The choice between, say, a lognormal and a heavier-tailed shape for sizes changes tail results far more than any sampling error.
- **Correlation is a thin description of dependence.** Two models with the same correlation can disagree completely about how often everything fails together.

## Check yourself

<details class="check">
<summary>A die is loaded: faces 1 to 5 have probability 0.1 each and face 6 has 0.5. The uniform number drawn is 0.47. Which face comes up?</summary>
<p>The running totals are 0.1, 0.2, 0.3, 0.4, 0.5, 1.0. The first total at or above 0.47 is 0.5, the fifth, so the face is 5.</p>
</details>

<details class="check">
<summary>For exponential gaps with rate 2 per second, what gap does the uniform number 0.5 produce, and what is that value called?</summary>
<p>−ln(1 − 0.5)/2 = 0.347 seconds. Half of all draws fall below it, so it is the median.</p>
</details>

<details class="check">
<summary>A curve has area 3 and you enclose it in a box of width 5 and height 2. What share of throws does rejection sampling keep, and how many throws does it take on average to get 1,000 draws?</summary>
<p>3/10 = 30% are kept, so about 1,000/0.3 ≈ 3,300 throws.</p>
</details>

<details class="check">
<summary>Why can rejection sampling use a curve whose area is unknown, when inverse transform by formula cannot?</summary>
<p>Rejection only compares a random height with the curve's height at one point, so scaling the whole curve (and the box) changes nothing. The inverse transform needs the cumulative curve to end at exactly 1, which requires knowing the total area. (The table version gets round this by measuring the area numerically, which is practical only in one dimension.)</p>
</details>

<details class="check">
<summary>You set ρ = 0 in Step 7's recipe. What are a and b? What about ρ = 1?</summary>
<p>With ρ = 0, b is just z₂: two independent values. With ρ = 1, b equals z₁: the same value twice. In between, b is a blend, with ρ setting how much is shared.</p>
</details>

<details class="check">
<summary>Rejection sampling of a ball in 20 dimensions keeps one throw in forty million. Why does this doom the method for high-dimensional statistics, and what is the alternative idea?</summary>
<p>Real targets usually fill an even smaller share of the box around them, so essentially every blind throw is wasted. The alternative is to stop proposing points from scratch: start from a point already in a likely region and make small random moves that tend to stay there. That is a Markov chain sampler.</p>
</details>
