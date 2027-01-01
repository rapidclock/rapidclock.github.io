---
title: "Distributions as Curves"
description: "Times, sizes and prices do not come in a short list of outcomes, so their probabilities cannot sit in a table. Learn to read a density curve, turn areas into probabilities, read percentiles off the cumulative curve, recognise the common shapes, and spot a heavy tail."
level: Beginner
time: 25 min
math: true
prereqs:
  - /ai/math/probability/
  - /ai/math/spread-and-estimates/
next:
  - /ai/math/joint-distributions/
  - /ai/monte-carlo/estimating-by-sampling/
---

## The problem

A food delivery company promises "your order in 45 minutes". You have the times of 10,000 past deliveries, and three questions from the business:

1. How often do we break the promise?
2. What time could we promise and keep nine times in ten?
3. How many minutes late are we, on average, per order?

[Probability](/ai/math/probability/) gave you a tool for this: a table with one row per outcome and a probability beside it. Try to build that table here.

```text
distinct values: 10000 of 10000; exactly 30 minutes: 0
```

Every one of the 10,000 times is different: 31.3121 minutes, 28.6102 minutes, and so on. The table has 10,000 rows, each with probability 1/10,000, and it says the chance of the next delivery taking exactly 30 minutes is zero. That is true and useless.

A table works when outcomes can be listed: four words, six faces of a die. A delivery time can be any number in a range, and no single exact value ever repeats. Durations, distances, sizes, prices, temperatures and a neural network's weights are all like this. They are called **continuous** quantities.

So the question for this page: **how do you describe, and calculate with, the probabilities of a quantity that can take any value in a range?**

## Building the idea

### Step 1: Ask about ranges, and a curve appears

A single exact time has no probability worth having. A *range* of times does: "between 30 and 40 minutes" happened in 2,879 of the 10,000 deliveries, a share of 0.288.

So cut the time axis into bins and record the share that fell in each. That is a histogram. But the numbers depend on how wide you made the bins:

```text
bins 10.0 min wide: share in the bin at 30 = 0.288, share / width = 0.0288
bins  2.0 min wide: share in the bin at 30 = 0.065, share / width = 0.0326
```

With 10-minute bins the bin starting at 30 holds a share of 0.288. With 2-minute bins it holds 0.065. Narrower bins hold less, simply because they are narrower.

Divide each share by its bin's width and most of that dependence disappears: 0.0288 per minute and 0.0326 per minute. They are not yet equal, to each other or to the curve, for two reasons. A bin reports the average height across its whole width, and the curve is falling between 30 and 40. And 10,000 deliveries leave noise in a narrow bin. This number is a **density**: *share per unit of width*. Keep collecting data and keep narrowing the bins, and the tops of the bars settle onto a smooth curve. For these delivery times the curve's height at 30 minutes is:

```text
the curve's height at 30 min: 0.0380
```

That curve is the **probability density function**, usually shortened to **density** or PDF. It is the continuous replacement for the probability table. Everything else on this page is about reading it.

One caution before going on. The height 0.038 is **not** the probability of 30 minutes. It says that near 30 minutes, each one-minute-wide range holds about 3.8% of deliveries. Height is share *per minute*. Change the unit to hours and the same curve has a height of 2.28 there, which is no kind of probability at all.

### Step 2: Probability is area

If height is share per unit of width, then share is height times width. For a bar that is the bar's area. For a curve it is the **area under the curve** between two values.

Start with a case where the area is a rectangle. A bus comes every 10 minutes and you arrive at a random moment, so your wait is equally likely to be anything from 0 to 10 minutes. The density is flat: a height of 0.1 from 0 to 10. This is the **uniform distribution**.

- The chance of waiting between 2 and 5 minutes is a rectangle 3 wide and 0.1 high: 0.3.
- The whole area is 10 × 0.1 = 1. Something is certain to happen, so **the total area under any density is 1**. This replaces "the probabilities add up to 1".

For a curve that is not flat, do what the histogram did, with very narrow bins. Cut the range into thousands of thin strips, treat each as a rectangle (its height times its width), and add them up:

```text
bus within 10 min, P(2 < wait < 5) = 0.300
bell curve within 1, 2, 3 spreads: 0.6827 0.9545 0.9973
delivery between 20 and 30 min: 0.377   counted from the data: 0.382
whole area under the delivery curve: 1.0000
```

The first line is the rectangle. The second recovers a fact you met in [Averages, Spread and Estimates](/ai/math/spread-and-estimates/): 68%, 95% and 99.7% of a bell curve lie within one, two and three spreads. There it was found by counting 100,000 draws. Here it is an area. The third line answers a question about deliveries, and the count from the real data agrees to within half a percentage point.

Mathematics has a symbol for "the area under f between a and b, found by adding ever-thinner strips":

$$P(a < X < b) = \int_a^b f(x)\,dx$$

The ∫ is a stretched S, for "sum". The $$f(x)$$ is the height of a strip and $$dx$$ is its width. It is called an **integral**. Whenever you meet one on this track, read it as *add up height times width over thin strips*, which is exactly what the four-line `area` function in the program does. You will never need to do one with pen and paper.

### Step 3: The cumulative curve keeps a running total

Most questions are about being *below* something or *above* something. So keep a running total of the area from the far left:

$$F(x) = P(X \le x)$$

This is the **cumulative distribution function**, or **CDF**. It starts at 0, only ever rises, and ends at 1. (For a continuous quantity it makes no difference whether you write ≤ or <: a single exact value has probability zero.) The two curves are tied together: the density is the *slope* of the cumulative curve. Where values are common the running total climbs steeply, and where they are rare it is nearly flat.

```text
P(delivery <= 20 min) = 0.124
P(delivery <= 30 min) = 0.501
P(delivery <= 45 min) = 0.877
P(delivery <= 60 min) = 0.976
between 20 and 30, by subtraction: 0.377
```

Question 1 is answered: 87.7% of deliveries arrive within 45 minutes, so the promise is broken 12.3% of the time, about one order in eight.

The last line shows the CDF's convenience. The chance of landing between two values is one subtraction, F(30) − F(20) = 0.501 − 0.124 = 0.377, the same area as before with no new adding up.

### Step 4: Read it backwards for percentiles

Question 2 runs the other way. It does not give a time and ask for a share. It gives a share, 90%, and asks for the time.

So read the cumulative curve backwards: find where it reaches 0.90 and read off the time. That value is the **90th percentile**, written P90. In general the value with a share q below it is the **quantile** for q. The 50th percentile has its own name, the **median**: half of all values lie below it.

```text
P50 =  30.0 min   from the data:  29.9
P90 =  46.9 min   from the data:  46.9
P99 =  67.6 min   from the data:  67.3
```

Promise 47 minutes and you keep it nine times in ten. Promise 68 and you keep it 99 times in 100. The percentiles counted straight from the 10,000 recorded times agree.

This is why engineers quote "p95 latency" and "p99 latency". A percentile is a promise you can keep a stated share of the time, which an average is not.

### Step 5: The mean of a curve

In [Probability](/ai/math/probability/), the expected value was each outcome times its probability, added up. For a curve the probability of a thin strip is its area, so the recipe becomes: **each value, times the height there, times the strip's width, added up**.

$$\mathbb{E}[X] = \int x\,f(x)\,dx$$

The same works for anything computed *from* the value. Question 3 asks for the average number of minutes past 45. For each time x that is `max(x − 45, 0)`: zero if on time, the overshoot if late. Weight it by the curve and add:

$$\mathbb{E}[g(X)] = \int g(x)\,f(x)\,dx$$

```text
mean 31.9 min (data 31.9), spread 11.5 (data 11.4), median 30.0
expected minutes past the 45-minute promise: 1.12 (data 1.10)
```

The spread of a curve comes from the same recipe. The variance is the average of g(x) = (x − mean)², and the spread is its square root.

The average delivery takes 31.9 minutes, and the average order is 1.12 minutes late. That 1.12 is a strange-looking number, because 88% of orders are not late at all and the rest are late by nine minutes on average. An expected value is a long-run average, and it need not look like any single case.

Notice also that the mean (31.9) sits above the median (30.0). The curve has a long tail to the right: a few deliveries take 70 or 80 minutes and none take −10. Those long ones drag the average up without moving the middle. A curve like this is **skewed**, and for a skewed quantity the median describes a typical case better than the mean does.

### Step 6: A small zoo of shapes

A handful of shapes cover most of what you will meet. Each is a recipe with one or two settings, and NumPy draws from each with one call.

| Shape | Looks like | What it models | Settings |
| --- | --- | --- | --- |
| **Uniform** | flat | "anywhere in this range, no preference": a random phase, a random point | lowest, highest |
| **Normal** (bell) | symmetric hump | sums and averages of many small effects: heights, measurement error | mean, spread |
| **Exponential** | starts high, decays | the wait for something that is equally likely at any moment: the next request, the next failure | mean wait |
| **Lognormal** | hump with a long right tail | products of many small effects: durations, prices | mean and spread *of the logarithm* |
| **Triangular** | a triangle | an expert's three-point guess when there is no data | lowest, most likely, highest |
| **Beta** | a hump between 0 and 1 | an uncertain *rate*: a conversion rate, a coin's bias | two counts, a and b |
| **Student-t** | a bell with fat tails | bell-like data with more extreme values than a bell allows: daily market returns | degrees of freedom (one setting: the smaller it is, the fatter the tails; above about 30 it is nearly a bell curve) |

Two more are for counts, so they are tables and not curves, but they belong in the same toolbox. The **binomial** counts successes in n tries that each succeed with probability p (heads in 20 flips). The **Poisson** counts events in a fixed stretch of time when they arrive at a steady average rate (requests in one second).

Three of them deserve a sentence each, because later pages depend on them.

- **Lognormal.** If the logarithm of a quantity follows a bell curve, the quantity is lognormal. The delivery times on this page are `exp` of a bell curve with mean 3.4 and spread 0.35. Adding many small effects gives a bell curve (the central limit theorem). *Multiplying* many small effects adds their logs, so it gives a lognormal. That is why it fits task durations and share prices.
- **Exponential.** It has no memory. The program checks: the chance of waiting more than 5 minutes is 0.367, and the chance of waiting more than 10 *given that you have already waited 5* is 0.365. Having waited tells you nothing. The quantity is called **memoryless**, and it is the reason arrivals at a queue are modelled this way.
- **Beta.** With settings a and b its mean is a / (a + b), and its peak is at (a − 1) / (a + b − 2). Read it as "what I believe about a rate after seeing about a − 1 successes and b − 1 failures". The Bayesian pages of the Monte Carlo section are built on it.

```text
distribution              mean  median     P99  spread
uniform(0, 10)            4.99    4.99    9.90    2.88
normal(50, 10)           50.00   49.99   73.20   10.01
exponential(mean 5)       4.98    3.46   23.04    4.99
lognormal(3.4, 0.35)     31.84   29.97   67.73   11.47
triangular(2, 3, 9)       4.67    4.42    8.35    1.55
beta(8, 4)                0.67    0.68    0.92    0.13
student-t(3)             -0.00    0.00    4.53    1.77
binomial(20, 0.3)         6.00    6.00   11.00    2.05
poisson(4)                4.00    4.00    9.00    2.00
exponential: P(wait > 5) = 0.367; P(wait > 10 | already waited 5) = 0.365
```

Read across the rows. For the symmetric shapes (uniform, normal, Student-t) the mean and median agree. They also agree for these two counts, though neither is exactly symmetric. For those with a long tail to the right (exponential, lognormal, triangular) the mean is higher. The beta here has its longer tail on the left, so its mean is a little lower. And compare the last two columns of the normal and the Student-t rows: the Student-t has a spread of 1.77 yet a 99th percentile of 4.5, further out in units of its own spread than the normal's.

### Step 7: Heavy tails break the average

For most of these shapes, an average of many values settles down. [Averages, Spread and Estimates](/ai/math/spread-and-estimates/) showed its error shrinking like 1/√n.

Some quantities do not behave. Sizes of files on a disk, insurance claims, the length of outages, the wealth of people, the number of followers of an account: most values are small and a very few are enormous. The **Pareto** distribution models them. Compare a million draws from a bell curve with a million from a Pareto whose true mean is 11:

```text
first       100 values: normal average  3.24, heavy-tailed average   7.88, largest single value          193
first    10,000 values: normal average  3.01, heavy-tailed average   9.08, largest single value       15,002
first 1,000,000 values: normal average  3.00, heavy-tailed average   8.67, largest single value      871,899
the 10 largest of a million heavy-tailed values hold 17% of the total
```

The bell curve's average is right to two digits after 10,000 values. The Pareto's average is 7.9, then 9.1, then 8.7, and after a million values it is still more than 20% below the true mean of 11. It is waiting for giant values that arrive too rarely to have shown up yet, and when one does arrive it will jerk the average upward. Ten values out of a million hold 17% of the total.

A distribution like this has a **heavy tail**. The practical meaning: extreme values are rare but so large that they carry a real share of the sum. Its spread can be infinite, in which case the 1/√n rule and the error bars built on it do not hold at all. Any method that averages samples, which is nearly every method in the Monte Carlo section, has to watch for this.

## What people get wrong

- **"The height of the curve is the probability."** The height is share per unit of width. Probability is area. A density can be higher than 1: a uniform quantity between 0 and 0.5 has a height of 2.
- **"A value with probability zero cannot happen."** Every delivery took *some* exact time, and each exact time had probability zero. For a continuous quantity, zero probability belongs to single points. Only ranges can be likely or unlikely.
- **"The average is the typical value."** Only for symmetric shapes. For one with a long right tail, more than half of all cases lie below the mean. Quote the median, or a percentile.
- **"p99 is about 1% worse than the median."** It is the value that 1 case in 100 exceeds, and for a skewed quantity it can be many times the median: 68 minutes against 30 here.
- **"The integral sign means I need calculus."** It means add up thin strips. A loop does it.
- **"With enough data the average always settles."** With a heavy tail, "enough" can be more than you will ever have. The average above does settle at 11 in the end, but after a million values it is still far off. And if the tail is so heavy that the true mean is infinite, the average never settles.
- **"Real data follows a bell curve."** Sums and averages do. Durations, sizes and money usually have a long right tail, and treating them as bell-shaped hides the cases that hurt.

## Try it yourself

{% include viz.html type="distribution-explorer" %}

The upper plot is the density and the lower plot is the cumulative curve. Step through the four frames, then change things.

1. Step to the second frame. The shaded area is the share of deliveries between 20 and 30 minutes. Change **from** and **to** to 45 and 100 and press **Draw**: this is how often the 45-minute promise is broken.
2. Step to the third frame and check the same answer on the lower curve, as one subtraction.
3. On the last frame, drag **skew** upward. Watch the mean (rose) pull away from the median (amber) as the right tail lengthens.
4. Choose **Uniform**. Its density is a flat 0.1. Set from 0 and to 10: the area is 100%.
5. Choose **Beta** and set a = 2, b = 2, then a = 20, b = 20. Both peak at 0.5. The second is far narrower: more evidence, more certainty about the rate.
6. Choose **Student-t** with 3 degrees of freedom and read the area beyond 3. Then choose **Normal** and set from 3, to 8. How many times more likely is an extreme value under the heavy-tailed curve? (About 20 times.)

## Build it by hand

**What you will have at the end.** A 100-line program that answers the delivery company's three questions two ways, once from a curve by adding strips and once by counting the data, and then tours the common shapes and a heavy tail.

**Before you start.** [NumPy for This Track](/ai/math/numpy/), and the bell curve from [Averages, Spread and Estimates](/ai/math/spread-and-estimates/).

### Build 1: Area by thin strips

```python
def area(f, a: float, b: float, n: int = 20_000) -> float:
    """Area under f between a and b: add up n thin slices, each height x width."""
    width = (b - a) / n
    mids = a + (np.arange(n) + 0.5) * width
    return float(np.sum(f(mids)) * width)
```

This is the whole of integration as this site uses it. `mids` holds the middle of each of the 20,000 strips, `f(mids)` their heights, and every strip has the same `width`. It takes any function that maps an array of x values to an array of heights.

### Build 2: Three curves

```python
def uniform(x, lo=0.0, hi=10.0):
    return np.where((x >= lo) & (x <= hi), 1.0 / (hi - lo), 0.0)


def bell(x, mu=0.0, sigma=1.0):
    return np.exp(-((x - mu) ** 2) / (2 * sigma**2)) / (sigma * np.sqrt(2 * np.pi))


def lognormal(x, mu=3.4, sigma=0.35):
    """Density of exp(N(mu, sigma)): the delivery times."""
    x = np.maximum(x, 1e-12)
    return bell(np.log(x), mu, sigma) / x
```

`uniform` is flat inside its range and zero outside. `bell` is the bell curve from [Averages, Spread and Estimates](/ai/math/spread-and-estimates/), now as a formula. `(x - mu) / sigma` is the distance from the centre, counted in spreads. It is squared, so both sides fall equally. `exp` of minus half that square is 1 at the centre and almost 0 four spreads away. The divisor at the end only scales the curve so that the area under it is 1. `lognormal` is the delivery-time curve. The `/ x` at the end is there because the bell is over log-minutes and we want density per minute; you do not need to follow where it comes from, only to check in a moment that the area under it is 1.

### Build 3: The cumulative curve and its inverse

```python
def cdf(f, x: float, start: float = 0.0) -> float:
    """Share of the distribution at or below x: the area from the far left up to x."""
    return area(f, start, x)


def quantile(f, q: float, lo: float, hi: float) -> float:
    """The value with a share q below it: search for where the cumulative curve crosses q."""
    start = lo                                   # the left edge of the curve
    for _ in range(60):
        mid = (lo + hi) / 2
        if cdf(f, mid, start) < q:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2
```

`cdf` is the area from the left edge up to x. That edge, `start`, is 0 for a time, which cannot be negative. A bell curve reaches further left, so there you have to give it: `cdf(bell, 1, start=-8)` is 0.84. Without `start` the left half is missing, and you get 0.34. `quantile` takes `lo` as the left edge. It has no formula to use, so it searches: guess the midpoint, check whether the cumulative share there is below the target, and keep whichever half must contain the answer. Sixty halvings pin it down to far more digits than anyone needs. This works because a cumulative curve only ever rises.

### Build 4: From data to a density

```python
rng = np.random.default_rng(0)

# 1. 10,000 delivery times in minutes, and why a table of values fails.
times = rng.lognormal(mean=3.4, sigma=0.35, size=10_000)
print(f"distinct values: {len(np.unique(times))} of {len(times)}; exactly 30 minutes: {np.sum(times == 30.0)}")
for width in (10.0, 2.0):
    edges = np.arange(0, 100 + width, width)
    share, _ = np.histogram(times, bins=edges)
    share = share / len(times)
    k = int(30 // width)
    print(f"bins {width:4.1f} min wide: share in the bin at 30 = {share[k]:.3f}, share / width = {share[k] / width:.4f}")
print(f"the curve's height at 30 min: {float(lognormal(np.array(30.0))):.4f}")
```

`rng.lognormal` draws the 10,000 delivery times. `np.histogram` counts how many fall in each bin; dividing by the number of deliveries gives shares, and dividing by the bin width gives a density that can be compared with the curve's height.

### Build 5: Probabilities, percentiles and means

```python
# 2. Probability is area. A rectangle first, then curves, by slices.
print(f"bus within 10 min, P(2 < wait < 5) = {area(uniform, 2, 5):.3f}")
print(f"bell curve within 1, 2, 3 spreads: {area(bell, -1, 1):.4f} {area(bell, -2, 2):.4f} {area(bell, -3, 3):.4f}")
print(f"delivery between 20 and 30 min: {area(lognormal, 20, 30):.3f}   counted from the data: {np.mean((times > 20) & (times < 30)):.3f}")
print(f"whole area under the delivery curve: {area(lognormal, 0, 400):.4f}")
```

Each line answers a question with `area`, and the delivery line checks the answer against a plain count of the data. `np.mean` of a true/false array is the share that is true.

```python
# 3. The cumulative curve, and reading it backwards.
for x in (20, 30, 45, 60):
    print(f"P(delivery <= {x} min) = {cdf(lognormal, x):.3f}")
print(f"between 20 and 30, by subtraction: {cdf(lognormal, 30) - cdf(lognormal, 20):.3f}")
for q in (0.5, 0.9, 0.99):
    print(f"P{round(q * 100)} = {quantile(lognormal, q, 0, 400):5.1f} min   from the data: {np.quantile(times, q):5.1f}")
```

`np.quantile(times, q)` is the data's own percentile: sort the values and take the one a share q of the way along.

```python
# 4. The mean of a curve: every value times its share, added up.
mean = area(lambda x: x * lognormal(x), 0, 400)
var = area(lambda x: (x - mean) ** 2 * lognormal(x), 0, 400)
late_fee = area(lambda x: np.maximum(x - 45, 0) * lognormal(x), 0, 400)
print(f"mean {mean:.1f} min (data {times.mean():.1f}), spread {np.sqrt(var):.1f} (data {times.std():.1f}), median {quantile(lognormal, 0.5, 0, 400):.1f}")
print(f"expected minutes past the 45-minute promise: {late_fee:.2f} (data {np.maximum(times - 45, 0).mean():.2f})")
```

A `lambda` builds the function to integrate on the spot: `x * lognormal(x)` for the mean, the squared distance from the mean for the variance, and the overshoot past 45 minutes for the lateness.

### Build 6: The zoo and a heavy tail

```python
# 5. A small zoo. Same call shape for each: draw, then summarise.
n = 200_000
zoo = {
    "uniform(0, 10)": rng.uniform(0, 10, n),
    "normal(50, 10)": rng.normal(50, 10, n),
    "exponential(mean 5)": rng.exponential(5, n),
    "lognormal(3.4, 0.35)": rng.lognormal(3.4, 0.35, n),
    "triangular(2, 3, 9)": rng.triangular(2, 3, 9, n),
    "beta(8, 4)": rng.beta(8, 4, n),
    "student-t(3)": rng.standard_t(3, n),
    "binomial(20, 0.3)": rng.binomial(20, 0.3, n).astype(float),
    "poisson(4)": rng.poisson(4, n).astype(float),
}
print(f"{'distribution':22s} {'mean':>7s} {'median':>7s} {'P99':>7s} {'spread':>7s}")
for name, x in zoo.items():
    print(f"{name:22s} {x.mean():7.2f} {np.median(x):7.2f} {np.quantile(x, 0.99):7.2f} {x.std():7.2f}")
wait = zoo["exponential(mean 5)"]
print(f"exponential: P(wait > 5) = {np.mean(wait > 5):.3f}; P(wait > 10 | already waited 5) = {np.mean(wait > 10) / np.mean(wait > 5):.3f}")
```

Every NumPy generator call has the same form: the settings, then how many to draw. The last line tests the exponential's lack of memory with a conditional probability, a share of a share.

```python
# 6. Heavy tails: an average that will not settle.
calm = rng.normal(3, 3, 1_000_000)
wild = rng.pareto(1.1, 1_000_000) + 1     # true mean 11, but the variance is infinite
for size in (100, 10_000, 1_000_000):
    print(f"first {size:>9,} values: normal average {calm[:size].mean():5.2f}, heavy-tailed average {wild[:size].mean():6.2f}, largest single value {wild[:size].max():12,.0f}")
top = np.sort(wild)[-10:].sum() / wild.sum()
print(f"the 10 largest of a million heavy-tailed values hold {top:.0%} of the total")
```

`rng.pareto(1.1)` draws the heavy-tailed values. NumPy's version starts at 0, one unit lower than the Pareto distribution in books, so the program adds 1. (The true mean is then 11 and not 10.) Slicing the first 100, 10,000 and 1,000,000 shows the running average at three sizes.

### Check it

Run the complete program. It prints:

```text
distinct values: 10000 of 10000; exactly 30 minutes: 0
bins 10.0 min wide: share in the bin at 30 = 0.288, share / width = 0.0288
bins  2.0 min wide: share in the bin at 30 = 0.065, share / width = 0.0326
the curve's height at 30 min: 0.0380
bus within 10 min, P(2 < wait < 5) = 0.300
bell curve within 1, 2, 3 spreads: 0.6827 0.9545 0.9973
delivery between 20 and 30 min: 0.377   counted from the data: 0.382
whole area under the delivery curve: 1.0000
P(delivery <= 20 min) = 0.124
P(delivery <= 30 min) = 0.501
P(delivery <= 45 min) = 0.877
P(delivery <= 60 min) = 0.976
between 20 and 30, by subtraction: 0.377
P50 =  30.0 min   from the data:  29.9
P90 =  46.9 min   from the data:  46.9
P99 =  67.6 min   from the data:  67.3
mean 31.9 min (data 31.9), spread 11.5 (data 11.4), median 30.0
expected minutes past the 45-minute promise: 1.12 (data 1.10)
distribution              mean  median     P99  spread
uniform(0, 10)            4.99    4.99    9.90    2.88
normal(50, 10)           50.00   49.99   73.20   10.01
exponential(mean 5)       4.98    3.46   23.04    4.99
lognormal(3.4, 0.35)     31.84   29.97   67.73   11.47
triangular(2, 3, 9)       4.67    4.42    8.35    1.55
beta(8, 4)                0.67    0.68    0.92    0.13
student-t(3)             -0.00    0.00    4.53    1.77
binomial(20, 0.3)         6.00    6.00   11.00    2.05
poisson(4)                4.00    4.00    9.00    2.00
exponential: P(wait > 5) = 0.367; P(wait > 10 | already waited 5) = 0.365
first       100 values: normal average  3.24, heavy-tailed average   7.88, largest single value          193
first    10,000 values: normal average  3.01, heavy-tailed average   9.08, largest single value       15,002
first 1,000,000 values: normal average  3.00, heavy-tailed average   8.67, largest single value      871,899
the 10 largest of a million heavy-tailed values hold 17% of the total
```

- The three answers: the promise is broken 12.3% of the time (1 − 0.877), 47 minutes can be kept nine times in ten, and the average order is 1.12 minutes late.
- Where a number computed from the curve has a count from the data beside it, the two agree to within 2%. That is about the accuracy 10,000 samples give.
- The whole area under the delivery curve is 1.0000.

**Break it on purpose.** In `main`, change `area(uniform, 2, 5)` to `area(uniform, 2, 5, n=3)`. It still prints 0.300, because three strips are enough for a flat curve. Now change the bell-curve line to use `n=3` as well:

```text
bell curve within 1, 2, 3 spreads: 0.6919 0.9693 1.0138
```

Three wide strips overshoot, and the last "probability" is above 1. Strips must be thin compared with how fast the curve bends. Then remove the `/ x` from `lognormal` and look at the whole-area line: it prints 31.8568 in place of 1.0000. A curve whose area is not 1 is not a density, and every answer taken from it is wrong.

### Take it further

1. **Your turn.** A cloud function's run time is lognormal with `mean=4.6, sigma=0.5` (in milliseconds). Find its median, its P99, and the share of runs over 250 ms. *Answers: 99.5 ms, 318 ms, 3.3%.*
2. Write `sample_from(f, lo, hi, size, rng)` that draws from any density by drawing uniform numbers and passing them through `quantile`. Check it on the bell curve from −8 to 8, with 1,000 draws. (The average comes out near 0 and the spread near 1. It takes about ten seconds, because every draw adds up 60 areas of 20,000 strips each. [Sampling from Any Distribution](/ai/monte-carlo/sampling-from-distributions/) is about this trick.)
3. Draw 100,000 values from `rng.pareto(3.0)` and from `rng.pareto(1.1)` and print the running average of each, `np.cumsum(x) / np.arange(1, len(x) + 1)`, at 1,000, 10,000 and 100,000 values. Their true means are 0.5 and 10. Which one is there?
4. Show the central limit theorem with a skewed start: average 50 exponential draws, repeat 10,000 times, and compare the share within one spread of the mean with 68%.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
area(f, a, b):
    cut [a, b] into many thin strips
    return sum of f(middle of strip) * width of strip

cdf(x):                          # share at or below x
    return area(f, far left, x)

quantile(q):                     # the value with a share q below it
    search for x where cdf(x) = q

mean:        area of x * f(x)
mean of g:   area of g(x) * f(x)

P(a < X < b) = cdf(b) - cdf(a)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Distributions as curves: density, area, the cumulative curve, quantiles and heavy tails."""
import numpy as np

def area(f, a: float, b: float, n: int = 20_000) -> float:
    """Area under f between a and b: add up n thin slices, each height x width."""
    width = (b - a) / n
    mids = a + (np.arange(n) + 0.5) * width
    return float(np.sum(f(mids)) * width)

def uniform(x, lo=0.0, hi=10.0):
    return np.where((x >= lo) & (x <= hi), 1.0 / (hi - lo), 0.0)


def bell(x, mu=0.0, sigma=1.0):
    return np.exp(-((x - mu) ** 2) / (2 * sigma**2)) / (sigma * np.sqrt(2 * np.pi))


def lognormal(x, mu=3.4, sigma=0.35):
    """Density of exp(N(mu, sigma)): the delivery times."""
    x = np.maximum(x, 1e-12)
    return bell(np.log(x), mu, sigma) / x

def cdf(f, x: float, start: float = 0.0) -> float:
    """Share of the distribution at or below x: the area from the far left up to x."""
    return area(f, start, x)


def quantile(f, q: float, lo: float, hi: float) -> float:
    """The value with a share q below it: search for where the cumulative curve crosses q."""
    start = lo                                   # the left edge of the curve
    for _ in range(60):
        mid = (lo + hi) / 2
        if cdf(f, mid, start) < q:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def main() -> None:
    rng = np.random.default_rng(0)

    # 1. 10,000 delivery times in minutes, and why a table of values fails.
    times = rng.lognormal(mean=3.4, sigma=0.35, size=10_000)
    print(f"distinct values: {len(np.unique(times))} of {len(times)}; exactly 30 minutes: {np.sum(times == 30.0)}")
    for width in (10.0, 2.0):
        edges = np.arange(0, 100 + width, width)
        share, _ = np.histogram(times, bins=edges)
        share = share / len(times)
        k = int(30 // width)
        print(f"bins {width:4.1f} min wide: share in the bin at 30 = {share[k]:.3f}, share / width = {share[k] / width:.4f}")
    print(f"the curve's height at 30 min: {float(lognormal(np.array(30.0))):.4f}")

    # 2. Probability is area. A rectangle first, then curves, by slices.
    print(f"bus within 10 min, P(2 < wait < 5) = {area(uniform, 2, 5):.3f}")
    print(f"bell curve within 1, 2, 3 spreads: {area(bell, -1, 1):.4f} {area(bell, -2, 2):.4f} {area(bell, -3, 3):.4f}")
    print(f"delivery between 20 and 30 min: {area(lognormal, 20, 30):.3f}   counted from the data: {np.mean((times > 20) & (times < 30)):.3f}")
    print(f"whole area under the delivery curve: {area(lognormal, 0, 400):.4f}")

    # 3. The cumulative curve, and reading it backwards.
    for x in (20, 30, 45, 60):
        print(f"P(delivery <= {x} min) = {cdf(lognormal, x):.3f}")
    print(f"between 20 and 30, by subtraction: {cdf(lognormal, 30) - cdf(lognormal, 20):.3f}")
    for q in (0.5, 0.9, 0.99):
        print(f"P{round(q * 100)} = {quantile(lognormal, q, 0, 400):5.1f} min   from the data: {np.quantile(times, q):5.1f}")

    # 4. The mean of a curve: every value times its share, added up.
    mean = area(lambda x: x * lognormal(x), 0, 400)
    var = area(lambda x: (x - mean) ** 2 * lognormal(x), 0, 400)
    late_fee = area(lambda x: np.maximum(x - 45, 0) * lognormal(x), 0, 400)
    print(f"mean {mean:.1f} min (data {times.mean():.1f}), spread {np.sqrt(var):.1f} (data {times.std():.1f}), median {quantile(lognormal, 0.5, 0, 400):.1f}")
    print(f"expected minutes past the 45-minute promise: {late_fee:.2f} (data {np.maximum(times - 45, 0).mean():.2f})")

    # 5. A small zoo. Same call shape for each: draw, then summarise.
    n = 200_000
    zoo = {
        "uniform(0, 10)": rng.uniform(0, 10, n),
        "normal(50, 10)": rng.normal(50, 10, n),
        "exponential(mean 5)": rng.exponential(5, n),
        "lognormal(3.4, 0.35)": rng.lognormal(3.4, 0.35, n),
        "triangular(2, 3, 9)": rng.triangular(2, 3, 9, n),
        "beta(8, 4)": rng.beta(8, 4, n),
        "student-t(3)": rng.standard_t(3, n),
        "binomial(20, 0.3)": rng.binomial(20, 0.3, n).astype(float),
        "poisson(4)": rng.poisson(4, n).astype(float),
    }
    print(f"{'distribution':22s} {'mean':>7s} {'median':>7s} {'P99':>7s} {'spread':>7s}")
    for name, x in zoo.items():
        print(f"{name:22s} {x.mean():7.2f} {np.median(x):7.2f} {np.quantile(x, 0.99):7.2f} {x.std():7.2f}")
    wait = zoo["exponential(mean 5)"]
    print(f"exponential: P(wait > 5) = {np.mean(wait > 5):.3f}; P(wait > 10 | already waited 5) = {np.mean(wait > 10) / np.mean(wait > 5):.3f}")

    # 6. Heavy tails: an average that will not settle.
    calm = rng.normal(3, 3, 1_000_000)
    wild = rng.pareto(1.1, 1_000_000) + 1     # true mean 11, but the variance is infinite
    for size in (100, 10_000, 1_000_000):
        print(f"first {size:>9,} values: normal average {calm[:size].mean():5.2f}, heavy-tailed average {wild[:size].mean():6.2f}, largest single value {wild[:size].max():12,.0f}")
    top = np.sort(wild)[-10:].sum() / wild.sum()
    print(f"the 10 largest of a million heavy-tailed values hold {top:.0%} of the total")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Latency and reliability targets.** Service-level objectives are written as percentiles ("99% of requests under 300 ms") because latency is skewed and an average hides the slow tail that users feel.
- **Every simulation input.** A Monte Carlo model of a project, a queue or a portfolio starts by choosing one of these shapes for each uncertain input ([Simulating a System](/ai/monte-carlo/simulating-systems/)).
- **Neural networks.** Starting weights are drawn from a normal or uniform curve with a chosen spread ([Training in Practice](/ai/neural-networks/training-in-practice/)), and a diffusion model's noise is a bell curve.
- **Bayesian inference.** What you believe about an unknown number is a curve, and evidence reshapes it ([Bayesian Inference](/ai/monte-carlo/bayesian-inference/)).
- **Insurance, finance and capacity planning.** These live in the heavy tail: the rare huge claim, the crash, the traffic spike. Planning from the average is how they get caught out.

## Limits

- **A shape is a model.** Calling delivery times lognormal is a choice. If the real tail is heavier than the curve you picked, every percentile beyond your data is too optimistic. Check a fitted curve against the data's own percentiles, especially the high ones.
- **Strips do not scale to many variables.** One quantity needs thousands of strips. Ten quantities together would need thousands to the tenth power. That failure is the reason the Monte Carlo section exists ([How Wrong Is the Estimate](/ai/monte-carlo/error-and-sample-size/)).
- **One curve describes one quantity.** How two quantities vary *together* needs more, which is the next page: [Two Variables Together](/ai/math/joint-distributions/).

## Check yourself

<details class="check">
<summary>A density has a height of 3 at some point. Is something wrong?</summary>
<p>No. Height is share per unit of width, and it can be any non-negative number. Only the total area has to be 1. A quantity squeezed into a narrow range must have a tall curve.</p>
</details>

<details class="check">
<summary>A wait is uniform between 0 and 20 minutes. What is the chance it is between 5 and 8? What is its median?</summary>
<p>The height is 1/20 = 0.05, so the area is 3 × 0.05 = 0.15. The median splits the area in half: 10 minutes.</p>
</details>

<details class="check">
<summary>The cumulative curve reads 0.30 at 2 seconds and 0.85 at 6 seconds. What share of values lie between 2 and 6? What can you say about the P90?</summary>
<p>0.85 − 0.30 = 0.55. The curve has only reached 0.85 by 6 seconds and it never falls, so the P90 is above 6 seconds.</p>
</details>

<details class="check">
<summary>A team reports a mean response time of 120 ms and a median of 45 ms. What does the gap tell you?</summary>
<p>The distribution has a long right tail. Most requests are near 45 ms and a minority are very slow, slow enough to pull the average to nearly three times the median. Ask for the p99.</p>
</details>

<details class="check">
<summary>Why is a share price better modelled as lognormal than as normal?</summary>
<p>Prices change by percentages, which multiply: up 2%, down 1%, up 3%. Multiplying many small factors adds their logarithms, and a sum of many small effects is bell-shaped, so the <em>logarithm</em> of the price is normal. A normal price could also go below zero, which a lognormal one cannot.</p>
</details>

<details class="check">
<summary>You average 100,000 insurance claims and get 4,200. A colleague's 100,000 claims average 6,900. Neither of you made a mistake. What is going on?</summary>
<p>Claims are heavy-tailed. A handful of enormous claims carry a large share of the total, and whether they happened to fall in your sample or your colleague's moves the average a great deal. The usual 1/√n error bar does not apply.</p>
</details>
