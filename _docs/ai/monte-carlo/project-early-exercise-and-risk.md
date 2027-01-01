---
title: "Project: Early Exercise and Risk"
description: "The second guided project takes simulation where it does not naturally go. Price an option whose holder chooses when to act, by regression across simulated paths, and reproduce the published numbers. Measure how much a portfolio could lose, with correlated assets, fat tails and options in it. Then rebuild the paths so that quasi-Monte Carlo is worth about fifty times the samples."
level: Advanced
time: 50 min
math: true
prereqs:
  - /ai/monte-carlo/project-option-pricing/
  - /ai/math/joint-distributions/
  - /ai/monte-carlo/quasi-monte-carlo/
  - /ai/monte-carlo/reinforcement-learning/
next:
  - /ai/monte-carlo/project-comparing-models/
papers:
  - longstaff-schwartz-2001
  - artzner-1999
  - caflisch-1997
---

## The problem

[The first project](/ai/monte-carlo/project-option-pricing/) priced contracts by one recipe: simulate paths forward, compute the payoff on each, average. Three things a real desk needs do not fit that recipe.

**A choice in the middle.** Most traded share options can be exercised at any time up to maturity, not only at the end. The holder now has a decision to make at every date, and the value of the contract depends on making it well. A simulated path runs forward and knows nothing about what the holder should do.

**A tail, not an average.** A risk manager does not ask what a portfolio is worth on average. They ask how much it could lose on a bad fortnight, the kind seen once in a hundred. That is a question about the far edge of a distribution, with several assets moving together.

**Too many dimensions for an even spread.** [Quasi-Monte Carlo](/ai/monte-carlo/quasi-monte-carlo/) promised far better accuracy from evenly spread points, with a warning that it works only when a few inputs carry most of the variation. A path of 52 weekly prices has 52 inputs that look equally important.

**How do you make simulation decide, measure a tail, and stay efficient in many dimensions?**

## Building the idea

### Step 1: The value of waiting

A **put** with strike 40 gives the right to sell a share for 40. An **American** option may be exercised at any time. Here it will be exercisable on a fixed list of dates, which is called **Bermudan**, and with 50 dates in a year is close to the same thing.

Suppose the share is at 34 with six months left. Exercise now and receive 6, with certainty. Or wait: the share may fall further and the put pay more, or it may recover and the put pay nothing. Two forces pull in opposite directions. Waiting keeps the chance of a bigger payoff. Exercising gets the cash now, and cash earns interest.

So at every date the holder compares two numbers.

- The **exercise value**: 40 minus the share price, known exactly.
- The **continuation value**: the expected value, discounted to now, of keeping the option and behaving optimally afterwards. Unknown.

Exercise when the first exceeds the second. The price of the option today is the continuation value at the start.

The continuation value is a *conditional expectation*: the average over all the futures that could follow from today's price ([Two Variables Together](/ai/math/joint-distributions/)). And there is the difficulty. A simulated path that passes through 34 at six months has exactly one future. One sample is not an average.

### Step 2: The exact answer on a small problem

With one share and constant volatility the problem can be solved by brute force, by the method of the one-step example in the first project, repeated. Divide the year into thousands of short steps. In each, the share moves up or down by a fixed factor, with the risk-neutral probability. This **binomial tree** has few distinct prices because an up followed by a down returns to the same price.

Start at the last date, where the option's value is its payoff. Step backwards: the value at each node is the discounted average of the two nodes it leads to, or the exercise value if that is larger. This is the same backward reasoning that solved blackjack exactly in [Monte Carlo Reinforcement Learning](/ai/monte-carlo/reinforcement-learning/).

For a share at 36, strike 40, volatility 20%, interest 6% and one year, the tree gives 4.478, against 3.844 without the right to exercise early. That right is worth 0.63.

The tree is the yardstick. It works here because there is a single share. With five shares the tree would need a five-dimensional grid, and with twenty it is impossible. Simulation does not care about dimension, if it can be made to decide.

### Step 3: Borrow the futures of nearby paths

One path through 34 has one future. But a hundred thousand paths have been simulated, and at any date many of them are *near* 34, each with its own future. The average future of the paths near a given price is an estimate of the continuation value at that price.

Averaging "nearby" paths is what regression does. At a given date, plot every path as a point: across, its share price now, and up, the cash it goes on to deliver. Fit a smooth curve through the cloud. The height of the curve at a price is the estimated continuation value there.

"Fit" has a precise meaning. Choose the numbers a, b and c that make a + b × price + c × price² as close as possible to the points, where closeness is measured by the sum of the squared vertical distances from the points to the curve. This is **least squares**, the method of [Linear Regression](/ai/ml/linear-regression/), and NumPy's `np.linalg.lstsq` does it in one call. A least-squares fit estimates the *average* height of the cloud at each price, which is exactly the conditional expectation wanted.

This is the **Longstaff–Schwartz method**, also called least-squares Monte Carlo. The whole algorithm:

1. Simulate many paths forward to maturity.
2. At the last date, each path's cash is its payoff.
3. Step back one date. Discount each path's cash by one period.
4. Among the paths where exercising now would pay something, regress that cash on a few functions of the current price, such as 1, the price and its square.
5. On each of those paths, if the exercise value exceeds the fitted curve, the path exercises: its cash becomes the exercise value, received now.
6. Repeat steps 3 to 5 back to the first date. The price is the average cash, discounted to today.

Two details matter. The regression uses only paths that are *in the money*, where exercising pays, because that is the only region where the decision arises and the curve should spend its accuracy there. And the curve is used only to *decide*. The cash carried backwards is what the path really delivers, not the curve's prediction, so errors in the fit do not compound from date to date.

### Step 4: Eight paths, by hand

Longstaff and Schwartz explained the method with eight paths and three dates, small enough to follow with a calculator. A put with strike 1.10 on a share starting at 1.00, interest 6% a period.

| path | date 1 | date 2 | date 3 |
| --- | --- | --- | --- |
| 1 | 1.09 | 1.08 | 1.34 |
| 2 | 1.16 | 1.26 | 1.54 |
| 3 | 1.22 | 1.07 | 1.03 |
| 4 | 0.93 | 0.97 | 0.92 |
| 5 | 1.11 | 1.56 | 1.52 |
| 6 | 0.76 | 0.77 | 0.90 |
| 7 | 0.92 | 0.84 | 1.01 |
| 8 | 0.88 | 1.22 | 1.34 |

**Date 3.** The payoff is 1.10 minus the price where positive: paths 3, 4, 6 and 7 pay 0.07, 0.18, 0.20 and 0.09. The rest pay nothing.

**Date 2.** Five paths are in the money: 1, 3, 4, 6 and 7, at prices 1.08, 1.07, 0.97, 0.77 and 0.84. Their date-3 cash, discounted one period by e^(−0.06) = 0.942, is 0, 0.066, 0.170, 0.188 and 0.085. Fit a parabola to those five points: waiting is worth about −1.070 + 2.983 x − 1.814 x² at price x. (The paper prints −1.813, a rounding.)

| path | price | exercise now | fitted value of waiting | decision |
| --- | --- | --- | --- | --- |
| 1 | 1.08 | 0.02 | 0.037 | wait |
| 3 | 1.07 | 0.03 | 0.046 | wait |
| 4 | 0.97 | 0.13 | 0.118 | exercise |
| 6 | 0.77 | 0.33 | 0.152 | exercise |
| 7 | 0.84 | 0.26 | 0.157 | exercise |

Paths 4, 6 and 7 now carry cash of 0.13, 0.33 and 0.26 received at date 2, in place of their date-3 payoffs.

**Date 1.** Repeat. Paths 1, 4, 6, 7 and 8 are in the money. A new parabola is fitted to their discounted cash, and paths 4, 6, 7 and 8 exercise.

**Today.** Paths 4, 6, 7 and 8 receive 0.17, 0.34, 0.18 and 0.22 at date 1, and path 3 receives 0.07 at date 3. Discount each to today and average over all eight paths.

```text
the eight-path example from Longstaff and Schwartz (2001): put, strike 1.10, three yearly dates
  fitted value of waiting at date 2: -1.070 +2.983 -1.814   (a, b, c)
  fitted value of waiting at date 1: +2.038 -3.335 +1.356
  value with early exercise 0.1144; without it 0.0564
```

The program reproduces the paper's coefficients and its answer: 0.1144 with early exercise against 0.0564 without.

### Step 5: At full size, and three ways to fool yourself

Now the real problem: 100,000 paths, 50 exercise dates.

```text
put, share at 36, strike 40, one year, exercisable on 50 dates
  no early exercise (formula):                      3.844
  with early exercise, by a price tree:             4.478
  regression rule, on the paths it was fitted to:   4.475
  regression rule, on 100,000 fresh paths:          4.472 +/- 0.009
  exercising with hindsight (cheating):             7.718
  exercising at the first date always:              3.951
```

The regression rule gives 4.472 on fresh paths, against the tree's 4.478. The paper reports 4.472 for this contract, by a slightly different recipe. The rows around it are warnings.

**Hindsight.** Letting each path exercise on its own best date gives 7.72. No holder can do that: it uses the future. Any scheme that lets a path's decision depend on that path's own future, however indirectly, inflates the price. This is called *foresight bias*.

**Judging a rule on the paths that made it.** The fitted curves have seen the futures of the paths they were fitted to, and their decisions are slightly tuned to that particular sample's luck. With 100,000 paths and three coefficients per date the effect is small. With few paths it is not. Each figure below is an average over 100 repeats, with its standard error.

```text
few paths: the same rule judged on its own paths and on fresh ones, average of 100 repeats with its standard error (tree value 4.478)
  fitted on    200 paths: on its own paths 4.638 +/- 0.022, on fresh paths 4.375 +/- 0.006
  fitted on  1,000 paths: on its own paths 4.511 +/- 0.010, on fresh paths 4.444 +/- 0.003
  fitted on 10,000 paths: on its own paths 4.473 +/- 0.003, on fresh paths 4.462 +/- 0.002
```

Fitted on 200 paths, the rule claims 4.64 on its own paths, above the true 4.478, and delivers 4.38 on fresh ones. At 1,000 paths the flattery is still there, 4.51 claimed against 4.44 delivered, three standard errors above the true price. This is [overfitting](/ai/ml/learning-from-data/), with the same cure as in machine learning: fit on one set of paths and evaluate on another.

**Reading the fresh-path number.** A rule applied to fresh paths is a rule the holder could really follow, and no rule can beat the optimal one. So the fresh-path estimate is, on average, a *lower bound* on the true price. It approaches the price from below as the rule improves. (Matching upper bounds exist and are more work. Together they bracket the price.) The last row of the first table makes the same point with a deliberately bad rule: always exercising at the first date is a rule a holder could follow, and it gives 3.95, a lower bound that is far too low.

The rule itself can be read off the fitted curves, and compared with the truth, which the tree knows.

```text
prices at which the fitted rule exercises, and the true boundary from the tree (exercise at or below it)
  date  5 of 50: fitted rule exercises from 30.59 to 33.89; true boundary 33.45
  date 15 of 50: fitted rule exercises from 28.15 to 33.92; true boundary 33.83
  date 25 of 50: fitted rule exercises from 26.43 to 33.87; true boundary 34.41
  date 35 of 50: fitted rule exercises from 25.61 to 34.22; true boundary 35.19
  date 45 of 50: fitted rule exercises from 24.91 to 34.92; true boundary 36.82
  date 49 of 50: fitted rule exercises from 22.51 to 36.53; true boundary 38.31
```

The true rule is simple: exercise when the share is at or below a threshold, which starts near 33.5 and rises towards the strike as maturity nears and waiting has less to offer. That threshold, as a curve over time, is the **exercise boundary**.

The fitted rule is visibly not that. Its upper edge sits near 34 for most of the year, up to 1.9 below the true boundary late on. And it has a lower edge that the truth does not have: a parabola bends back, so far below the boundary the fitted curve says "wait" on a put that should certainly be exercised.

Yet the rule gives almost nothing away. The 0.006 between 4.472 and 4.478 is smaller than its own standard error and proves little, but on four million fresh paths the same rule is worth 4.466, only 0.012 below the best one. Two reasons, both worth remembering. Near the boundary, exercising and waiting are worth almost the same, which is what makes it the boundary, so putting it in slightly the wrong place costs little. And few paths ever reach the region where the parabola misbehaves: between 0.4% and 1.7% of them at these dates. A rule can be visibly wrong in its details and still be worth nearly the full price.

Seen from the [reinforcement learning page](/ai/monte-carlo/reinforcement-learning/), this whole method is Monte Carlo control with a fitted function in place of a table. The state is the date and the price. The actions are exercise and wait. The fitted curve is the action value of waiting, learned from Monte Carlo returns. Finance and machine learning arrived at it in parallel.

### Step 6: Measuring risk

Change the question. A fund holds 10 million across three assets. **How much could it lose over the next ten trading days?**

No single number answers that, so the industry settled on two.

- **Value at risk** (VaR) at 99% is the loss exceeded only 1% of the time: the 99th percentile of the loss distribution.
- **Expected shortfall** (ES) at 99% is the average loss in that worst 1%: given that things have gone badly, how badly?

Both are properties of a distribution's tail, and Monte Carlo estimates them the obvious way. Simulate many ten-day scenarios, compute the loss in each, sort, and read off the percentile and the average beyond it.

The scenarios must move the assets *together*. Shares fall together in a crash, and a portfolio's risk depends on that. [Two Variables Together](/ai/math/joint-distributions/) described the link by a covariance matrix Σ. To draw scenarios with that covariance, take independent standard normals z and multiply by a matrix L chosen so that L Lᵀ = Σ. For two assets with correlation ρ this is

$$x_1 = z_1, \qquad x_2 = \rho\, z_1 + \sqrt{1 - \rho^2}\; z_2$$

The second asset is partly the first asset's shock and partly its own. For any number of assets, L comes from the **Cholesky factorisation** of Σ, one library call.

If returns were jointly normal, a portfolio of plain holdings would need none of this: its loss would be normal and its 99% VaR would be 2.326 standard deviations. (With options in it, as in Step 8, the formula fails even for normal returns.) That formula is the yardstick.

```text
10-day risk of a 10 million portfolio of three assets; spread of the 10-day result 0.448 million
  99% value at risk by formula (normal returns): 1.041
  tails    level     value at risk    expected shortfall
  normal   99.0%      1.044            1.194
  normal   99.9%      1.384            1.514
  fat      99.0%      1.192            1.657
  fat      99.9%      2.281            3.055
```

With normal returns the simulation reproduces the formula, 1.04 million. Then the fat tails. The two rows marked fat draw returns from a Student-t distribution with 4 degrees of freedom (the setting that controls how heavy its tails are: the smaller, the heavier), with the *same covariance matrix*, the same volatilities and correlations. At 99% the VaR rises by 14%. At 99.9% it rises by 65%, and the expected shortfall doubles.

That is the lesson of 2008 in one table. Two models that agree on every volatility and correlation, and differ by only 14% in the 99% VaR, disagree by a factor of two about what a really bad fortnight looks like. VaR at one level says nothing about the shape of the tail beyond it, which is why regulators moved the main market-risk measure from 99% VaR to 97.5% expected shortfall.

### Step 7: How well do you know a percentile?

A percentile far in the tail is estimated from few points.

```text
how well is the 99% value at risk known? 200 repeats, normal tails, exact value 1.041
    1,000 scenarios: spread of the estimate 0.047   (10 scenarios beyond the 99% point)
   10,000 scenarios: spread of the estimate 0.018   (100 scenarios beyond the 99% point)
  100,000 scenarios: spread of the estimate 0.005   (1,000 scenarios beyond the 99% point)
```

With 1,000 scenarios, the 99% VaR rests on the ten worst, and its standard error is about 5% of its value. Each tenfold increase in scenarios cuts the error by about √10, as always. For 99.9% and beyond, plain simulation is wasteful and [importance sampling](/ai/monte-carlo/importance-sampling/) earns its keep.

### Step 8: Options in the portfolio

The fund now sells crash insurance: 1,000 put options on the third asset, struck 15% below its current price. Each put covers 100 shares, and the asset trades at 100, so the puts cover 10 million of it, five times the fund's own 2 million holding. It collects a premium of 58,000. For small moves these puts behave like a modest extra holding of the asset, and a risk system that treats them so, the *delta-normal* method, reports this:

```text
the same portfolio after selling crash insurance: 1,000 one-month puts on asset 3, strike 85
  premium collected: 0.058 million; for small moves the puts act like 0.92 million more of asset 3
  99% value at risk, puts treated as that extra holding (formula): 1.187
  99% value at risk, puts repriced in every scenario, normal tails: 1.498   expected shortfall 1.860
  99% value at risk, puts repriced in every scenario, fat    tails: 1.844   expected shortfall 3.086
```

The shortcut says 1.19 million. Repricing the puts in every scenario says 1.50 million with normal tails and 1.84 million with fat ones, and an expected shortfall of 3.09 million.

The shortcut fails because a sold put is not a holding. Its losses *accelerate* as the asset falls: the further the fall, the faster each additional point of fall costs. A straight-line approximation fitted at today's price misses exactly the scenarios that matter. Simulation with full repricing has no such blind spot (though this one prices the puts at today's volatility, and in a crash volatility jumps up, which costs the seller more), which is why it is the standard method wherever portfolios hold options. The cost is that every scenario needs every contract revalued, and when the contracts themselves need simulation to price, the result is a simulation inside a simulation.

### Step 9: Building paths for evenly spread points

Back to efficiency. [Quasi-Monte Carlo](/ai/monte-carlo/quasi-monte-carlo/) replaces random points with evenly spread ones, and it gave two pieces of advice: put the important inputs in the first coordinates, and arrange for a few inputs to carry most of the variation.

A path of 52 weekly prices is built from 52 normal draws. Built in the usual way, week by week, the variation is spread over many draws: each one shifts all the later prices. For the average price of the year it takes the first 29 draws to gather 90% of it. The first few coordinates of the point set, the evenly spread ones, control only the first few weeks.

There is another way to build the same random walk. Draw the *end point* first: where the walk is after 52 weeks. Then the midpoint, given the start and the end. Then the quarter points, given their neighbours, and so on, filling in ever finer detail. This is the **Brownian bridge** construction. Given the walk's values W at two times, its value at a time between them is normal, centred on the straight line joining them, with a spread that is largest when the gap is widest.

$$W_t \sim \text{Normal}\!\left(\frac{(u - t)\,W_s + (t - s)\,W_u}{u - s},\;\; \frac{(t - s)(u - t)}{u - s}\right)$$

for times s < t < u. The second entry is the variance, the square of the spread. The paths have exactly the same distribution as before. What changes is which input does what. The first coordinate now decides where the path ends, the second its overall bend, and the last twenty only place single weeks inside gaps of a fortnight. For a contract that depends on the general level of the path, such as an average, nearly all the variation now sits in the first few coordinates, 94% of it in the first two.

```text
Asian call on 52 weekly prices, 1,024 paths; price from 2,000,000 random paths 5.856
  random numbers                           error 0.2532
  Halton points, path built step by step   error 0.1700, mean 5.856, worth   2.2x the paths
  Halton points, end point first (bridge)  error 0.0312, mean 5.860, worth  65.7x the paths
```

Built week by week, the evenly spread points are worth about twice as many random ones. Built end point first, the same points are worth 66 times as many. That factor comes from the spread of 200 randomly shifted copies, so it is itself an estimate: eight more batches of 200 gave between 40 and 60, and 50 when all were put together. Call it fifty times. Nothing about the contract, the model or the points changed. This is the "effective dimension" of the quasi-Monte Carlo page, lowered by rearranging the arithmetic.

### Step 10: What simulation offers here

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- early exercise with several assets or path dependence, where trees and grids cannot go
- portfolio risk with many correlated assets and non-linear contracts
- any tail measure, given enough scenarios or importance sampling
- quasi-Monte Carlo once the problem is arranged so that a few inputs dominate

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- early exercise on one asset: a tree is faster and far more accurate
- risk of a purely linear portfolio under a normal model: use the formula
- extreme percentiles from a model fitted to calm years, however many scenarios are run
- regression rules judged on the paths they were fitted to

</div>
</div>

## What people get wrong

- **"Simulation cannot price American options because it only runs forward."** It could not until the 1990s. Regression across paths supplies the missing conditional expectation.
- **"Use each path's own future to decide."** That is hindsight. It produced 7.72 for an option worth 4.48.
- **"The regression has to predict the continuation value accurately."** It has to get the *decision* right, which needs accuracy only near the boundary. Away from it, even a crude curve is on the correct side.
- **"More basis functions give a better price."** They fit the sample's noise more closely, raise the in-sample value and can lower the value on fresh paths.
- **"VaR is the most you can lose."** It is the loss exceeded 1% of the time. It says nothing about how bad that 1% is.
- **"Matching volatilities and correlations is enough."** Two models with the same covariance matrix differed by a factor of two in the far tail.
- **"Quasi-Monte Carlo fails in high dimensions."** It fails when the variation is spread across many inputs. Rearranging the construction can concentrate it.

## Try it yourself

{% include viz.html type="exercise-boundary" %}

The visual runs the regression method on a put with ten exercise dates. Each dot is one in-the-money path at the current date: across, its share price, and up, the cash it later delivers.

1. Press **Step back one date** and play the frames. Why does the cloud of dots have such a wide vertical spread? (Each dot is one future, and one future is luck. Only the average height at a price is the value of waiting.)
2. Keep stepping back. Watch the boundary on the right. Which way does it move as you go earlier in the year? (Down: 40 on the last date, then 36.5, 35.5 and 34.7. Further back it wavers around 34.5, because 2,000 paths leave noise in the curve. At date 1 the curve even lies above the red line everywhere, and nobody exercises.)
3. Step back to the first date and compare the price estimate with the tree's value. (4.481 against 4.443. With 2,000 paths the estimate moves by about 0.07 from one seed to the next.)
4. Set **Paths** to 200. Type a seed, press **Start over**, then **Back to the first date**, and repeat this for several seeds. How much does the estimate vary? Is it more often above or below the tree's value, and why? (A lot: the seeds 1 to 20 give 4.14 to 5.02. Fourteen of them lie above 4.443, because each rule is judged on the 200 paths whose luck it has learned.)
5. Set **Curve** to a straight line with 20,000 paths. How much worse is the price? What does that say about how accurate the curve needs to be? (4.413 in place of 4.448 with the parabola, less than 1%. A straight line is a poor picture of the value of waiting, but it crosses the red line near the right place, and only the crossing decides.)

## Build it by hand

**What you will have at the end.** A binomial tree for a Bermudan put, the Longstaff–Schwartz method with a separate evaluation on fresh paths, the paper's eight-path example reproduced, a portfolio risk simulator with correlated normal and fat-tailed returns and full repricing of options, and a Brownian bridge path construction driven by Halton points.

**Before you start.** Risk-neutral paths and the hedging argument from [Project: Pricing an Option](/ai/monte-carlo/project-option-pricing/), covariance matrices from [Two Variables Together](/ai/math/joint-distributions/), and Halton points with random shifts from [Quasi-Monte Carlo](/ai/monte-carlo/quasi-monte-carlo/).

### Build 1: Paths and the tree

Every later build uses these imports, which open the complete program. The functions below are handed a random generator, `rng`. Build 5 makes it.

```python
import math
from statistics import NormalDist

import numpy as np

N = NormalDist().cdf
normal_cdf = np.vectorize(N)
normal_inverse = np.vectorize(NormalDist().inv_cdf)
```

```python
def price_paths(n: int, steps: int, rng, s0: float, r: float, vol: float, years: float, z=None) -> np.ndarray:
    """Risk-neutral price paths at `steps` equally spaced dates (the starting price is not included)."""
    dt = years / steps
    z = rng.standard_normal((n, steps)) if z is None else z
    return s0 * np.exp(np.cumsum((r - 0.5 * vol ** 2) * dt + vol * math.sqrt(dt) * z, axis=1))


def european_put(s: float, k: float, r: float, vol: float, t: float) -> float:
    d1 = (math.log(s / k) + (r + 0.5 * vol ** 2) * t) / (vol * math.sqrt(t))
    return k * math.exp(-r * t) * N(-(d1 - vol * math.sqrt(t))) - s * N(-d1)
```

```python
def tree_put(s0: float, k: float, r: float, vol: float, years: float, dates: int, steps_per_date: int = 100,
             boundary: dict | None = None) -> float:
    """A put that may be exercised on `dates` equally spaced dates, by working backwards through a price tree.
    If `boundary` is given, it receives the highest price at which exercising is right, for each date."""
    steps = dates * steps_per_date
    dt = years / steps
    up = math.exp(vol * math.sqrt(dt))
    p = (math.exp(r * dt) - 1 / up) / (up - 1 / up)        # risk-neutral chance of an up move
    discount = math.exp(-r * dt)
    prices = s0 * up ** (2.0 * np.arange(steps + 1) - steps)
    value = np.maximum(k - prices, 0.0)
    for step in range(steps - 1, -1, -1):
        prices = prices[1:] / up                           # prices one step earlier
        value = discount * (p * value[1:] + (1 - p) * value[:-1])
        if step % steps_per_date == 0 and step > 0:
            if boundary is not None and (k - prices > value).any():
                boundary[step // steps_per_date] = float(prices[k - prices > value].max())
            value = np.maximum(value, k - prices)          # exercise if that is worth more than waiting
    return float(value[0])
```

The tree takes 100 small steps between each pair of exercise dates so that the price grid is fine, and allows exercise only on the dates themselves. `up` is the factor by which the price rises in one small step, chosen so that a step has the right spread, σ√dt in the logarithm. `p` is the probability of a rise that makes the share grow at the rate r on average: the q of the first project's one-step example, with interest included. `boundary`, when given, collects the highest price at which exercising beats waiting on each date.

### Build 2: The regression method

```python
def basis(prices: np.ndarray) -> np.ndarray:
    """The curve fitted at each date: a + b * price + c * price squared."""
    return np.column_stack([np.ones_like(prices), prices, prices ** 2])


def fit_exercise_rule(paths: np.ndarray, k: float, r: float, dt: float) -> tuple[list, float]:
    """Longstaff-Schwartz: work backwards, fitting the value of waiting as a curve in the current price."""
    discount = math.exp(-r * dt)
    cash = np.maximum(k - paths[:, -1], 0.0)               # value of each path's future, as seen from the last date
    rule = [None] * paths.shape[1]
    for date in range(paths.shape[1] - 2, -1, -1):
        cash = cash * discount                             # bring the future cash back one date
        price = paths[:, date]
        inside = k - price > 0                             # only paths where exercising pays anything
        if inside.sum() >= 3:
            coef, *_ = np.linalg.lstsq(basis(price[inside]), cash[inside], rcond=None)
            rule[date] = coef
            waiting = basis(price[inside]) @ coef          # estimated value of not exercising
            exercise = (k - price[inside]) > waiting
            index = np.flatnonzero(inside)[exercise]
            cash[index] = k - price[index]                 # these paths take the money now
    return rule, float(cash.mean() * discount)


def apply_exercise_rule(paths: np.ndarray, rule: list, k: float, r: float, dt: float) -> np.ndarray:
    """Follow a fitted rule forwards on paths it has never seen. Returns each path's discounted cash."""
    n, dates = paths.shape
    cash, alive = np.zeros(n), np.ones(n, dtype=bool)
    for date in range(dates):
        price = paths[:, date]
        payoff = np.maximum(k - price, 0.0)
        if date == dates - 1:
            exercise = alive & (payoff > 0)
        elif rule[date] is None:
            continue
        else:
            exercise = alive & (payoff > 0) & (payoff > basis(price) @ rule[date])
        cash[exercise] = payoff[exercise] * math.exp(-r * dt * (date + 1))
        alive &= ~exercise
    return cash
```

`np.linalg.lstsq(X, y)` returns the coefficients that make `X @ coef` as close as possible to `y` in squared error: the least-squares fit of Step 3, with one column of `X` for each of 1, the price and its square. `fit_exercise_rule` returns the fitted coefficients for every date and the in-sample value. `apply_exercise_rule` walks forward through new paths, exercising each at the first date where the rule says to.

### Build 3: Risk

```python
def correlated_returns(n: int, cov: np.ndarray, rng, tails: str = "normal", df: int = 4) -> np.ndarray:
    """Joint returns of several assets with covariance `cov`, with normal or fat tails."""
    chol = np.linalg.cholesky(cov)                         # a matrix L with L @ L.T = cov
    z = rng.standard_normal((n, len(cov))) @ chol.T
    if tails == "fat":                                     # one shared shock scales all assets together: Student-t
        scale = np.sqrt(df / rng.chisquare(df, n))
        z = z * scale[:, None] * math.sqrt((df - 2) / df)  # rescaled so the covariance is unchanged
    return z


def put_price(s: np.ndarray, k: float, vol: float, t: float) -> np.ndarray:
    """Model price of a put for an array of share prices (interest ignored over this short horizon)."""
    d1 = (np.log(s / k) + 0.5 * vol ** 2 * t) / (vol * math.sqrt(t))
    return k * normal_cdf(-(d1 - vol * math.sqrt(t))) - s * normal_cdf(-d1)


def value_at_risk(losses: np.ndarray, level: float) -> tuple[float, float]:
    """The loss exceeded with probability 1 - level, and the average loss beyond it (expected shortfall)."""
    var = float(np.quantile(losses, level))
    return var, float(losses[losses >= var].mean())
```

For the fat-tailed case, every asset's return in a scenario is multiplied by one shared random factor. In most scenarios the factor is near 1. Occasionally it is 3 or 4, and everything moves violently together, which is how crises behave. (Keep `df` above 2. At 2 the variance is infinite, and the rescaling turns every return into 0.)

A return here is a simple return: −10% takes an asset from 100 to 90, and a holding of 2 million loses 0.2 million. The puts are repriced at that new price, so the holdings and the options see the same scenario.

### Build 4: The bridge

```python
def halton(count: int, dimensions: int) -> np.ndarray:
    """The first `count` Halton points: one radical-inverse sequence per dimension, each in its own prime base."""
    primes = [p for p in range(2, 400) if all(p % q for q in range(2, int(p ** 0.5) + 1))][:dimensions]
    points = np.zeros((count, dimensions))
    for d, base in enumerate(primes):
        index, scale = np.arange(1, count + 1), 1.0 / base
        while index.any():
            points[:, d] += scale * (index % base)
            index, scale = index // base, scale / base
    return points


def bridge_weights(steps: int) -> list[tuple[int, int, int, float, float, float]]:
    """The order in which a Brownian bridge fills in a path: the end first, then midpoints of ever smaller gaps."""
    plan, gaps = [], [(0, steps)]
    while gaps:
        left, right = gaps.pop(0)
        mid = (left + right) // 2
        if mid in (left, right):
            continue
        a, b = (right - mid) / (right - left), (mid - left) / (right - left)
        plan.append((left, mid, right, a, b, math.sqrt((mid - left) * (right - mid) / (right - left))))
        gaps += [(left, mid), (mid, right)]
    return plan


def walk_from_normals(z: np.ndarray, use_bridge: bool) -> np.ndarray:
    """Turn normals into a random walk W at times 1..steps: step by step, or end-point first."""
    steps = z.shape[1]
    if not use_bridge:
        return np.cumsum(z, axis=1)
    w = np.zeros((z.shape[0], steps + 1))
    w[:, steps] = math.sqrt(steps) * z[:, 0]               # the first, best-spread coordinate sets the end point
    for j, (left, mid, right, a, b, sd) in enumerate(bridge_weights(steps), start=1):
        w[:, mid] = a * w[:, left] + b * w[:, right] + sd * z[:, j]
    return w[:, 1:]
```

### Build 5: Run it

```python
rng = np.random.default_rng(0)


eight = np.array([[1.09, 1.08, 1.34], [1.16, 1.26, 1.54], [1.22, 1.07, 1.03], [0.93, 0.97, 0.92],
                  [1.11, 1.56, 1.52], [0.76, 0.77, 0.90], [0.92, 0.84, 1.01], [0.88, 1.22, 1.34]])
rule, value = fit_exercise_rule(eight, 1.10, 0.06, 1.0)
print("the eight-path example from Longstaff and Schwartz (2001): put, strike 1.10, three yearly dates")
print("  fitted value of waiting at date 2: " + " ".join(f"{c:+.3f}" for c in rule[1]) + "   (a, b, c)")
print("  fitted value of waiting at date 1: " + " ".join(f"{c:+.3f}" for c in rule[0]))
european = (np.maximum(1.10 - eight[:, -1], 0) * math.exp(-0.18)).mean()
print(f"  value with early exercise {value:.4f}; without it {european:.4f}")
```

```python
s0, k, r, vol, years, dates = 36.0, 40.0, 0.06, 0.20, 1.0, 50
dt = years / dates
print()
print("put, share at 36, strike 40, one year, exercisable on 50 dates")
print(f"  no early exercise (formula):                      {european_put(s0, k, r, vol, years):.3f}")
print(f"  with early exercise, by a price tree:             {tree_put(s0, k, r, vol, years, dates):.3f}")
training = price_paths(100_000, dates, rng, s0, r, vol, years)
rule, in_sample = fit_exercise_rule(training, k, r, dt)
fresh = price_paths(100_000, dates, rng, s0, r, vol, years)
cash = apply_exercise_rule(fresh, rule, k, r, dt)
print(f"  regression rule, on the paths it was fitted to:   {in_sample:.3f}")
print(f"  regression rule, on 100,000 fresh paths:          {cash.mean():.3f} +/- {cash.std() / math.sqrt(len(cash)):.3f}")
discounts = np.exp(-r * dt * np.arange(1, dates + 1))
hindsight = (np.maximum(k - fresh, 0.0) * discounts).max(axis=1)
print(f"  exercising with hindsight (cheating):             {hindsight.mean():.3f}")
immediate = np.maximum(k - fresh[:, 0], 0) * discounts[0]
print(f"  exercising at the first date always:              {immediate.mean():.3f}")
```

```python
print()
print("few paths: the same rule judged on its own paths and on fresh ones, average of 100 repeats with its standard error (tree value 4.478)")
for n in (200, 1_000, 10_000):
    own, new = [], []
    for _ in range(100):
        small_rule, own_value = fit_exercise_rule(price_paths(n, dates, rng, s0, r, vol, years), k, r, dt)
        own.append(own_value)
        new.append(apply_exercise_rule(price_paths(20_000, dates, rng, s0, r, vol, years), small_rule, k, r, dt).mean())
    print(f"  fitted on {n:>6,} paths: on its own paths {np.mean(own):.3f} +/- {np.std(own) / 10:.3f}, on fresh paths {np.mean(new):.3f} +/- {np.std(new) / 10:.3f}")
```

```python
print()
true_boundary: dict = {}
tree_put(s0, k, r, vol, years, dates, boundary=true_boundary)
print("prices at which the fitted rule exercises, and the true boundary from the tree (exercise at or below it)")
grid = np.linspace(15, 40, 2501)
for date in (5, 15, 25, 35, 45, 49):
    chosen = grid[(k - grid) > basis(grid) @ rule[date - 1]]
    print(f"  date {date:>2} of 50: fitted rule exercises from {chosen.min():.2f} to {chosen.max():.2f}; true boundary {true_boundary[date]:.2f}")
```

```python
print()
holdings = np.array([5.0, 3.0, 2.0])                   # millions held in three assets
daily_vol = np.array([0.012, 0.020, 0.028])
corr = np.array([[1.0, 0.6, 0.3], [0.6, 1.0, 0.5], [0.3, 0.5, 1.0]])
cov = np.outer(daily_vol, daily_vol) * corr * 10       # covariance of 10-day returns
portfolio_sd = math.sqrt(holdings @ cov @ holdings)
z99 = NormalDist().inv_cdf(0.99)
print(f"10-day risk of a 10 million portfolio of three assets; spread of the 10-day result {portfolio_sd:.3f} million")
print(f"  99% value at risk by formula (normal returns): {z99 * portfolio_sd:.3f}")
print("  tails    level     value at risk    expected shortfall")
n = 1_000_000
for tails in ("normal", "fat"):
    losses = -(correlated_returns(n, cov, rng, tails) @ holdings)
    for level in (0.99, 0.999):
        var, es = value_at_risk(losses, level)
        print(f"  {tails:<8} {level:.1%}     {var:6.3f}           {es:6.3f}")
```

```python
print()
print("how well is the 99% value at risk known? 200 repeats, normal tails, exact value "
      f"{z99 * portfolio_sd:.3f}")
for n in (1_000, 10_000, 100_000):
    estimates = [value_at_risk(-(correlated_returns(n, cov, rng) @ holdings), 0.99)[0] for _ in range(200)]
    print(f"  {n:>7,} scenarios: spread of the estimate {np.std(estimates):.3f}   ({n // 100:,} scenarios beyond the 99% point)")
```

```python
print()
puts, strike, vol3 = 1_000, 85.0, 0.028 * math.sqrt(252)            # each put covers 100 shares of asset 3, now at 100
shares = puts * 100 / 1e6                                           # in millions of shares
premium = put_price(np.array([100.0]), strike, vol3, 21 / 252)[0]
slope = (put_price(np.array([100.5]), strike, vol3, 21 / 252)[0] - put_price(np.array([99.5]), strike, vol3, 21 / 252)[0])
print(f"the same portfolio after selling crash insurance: {puts:,} one-month puts on asset 3, strike {strike:.0f}")
print(f"  premium collected: {premium * shares:.3f} million; for small moves the puts act like {-slope * shares * 100:.2f} million more of asset 3")
as_holding = holdings + np.array([0.0, 0.0, -slope * shares * 100])
print(f"  99% value at risk, puts treated as that extra holding (formula): {z99 * math.sqrt(as_holding @ cov @ as_holding):.3f}")
for tails in ("normal", "fat"):
    returns = correlated_returns(400_000, cov, rng, tails)
    asset3 = 100.0 * np.maximum(1 + returns[:, 2], 0.01)            # a return of -10% takes the price from 100 to 90
    puts_later = put_price(asset3, strike, vol3, 11 / 252)          # reprice with 11 trading days left
    losses = -(returns @ holdings) + shares * (puts_later - premium)
    var, es = value_at_risk(losses, 0.99)
    print(f"  99% value at risk, puts repriced in every scenario, {tails:<6} tails: {var:.3f}   expected shortfall {es:.3f}")
```

```python
print()
steps, n, repeats = 52, 1024, 200
s0, k, r, vol = 100.0, 100.0, 0.05, 0.20
dt = 1.0 / steps
def asian_payoffs(w):
    times = dt * np.arange(1, steps + 1)
    prices = s0 * np.exp((r - 0.5 * vol ** 2) * times + vol * math.sqrt(dt) * w)
    return math.exp(-r) * np.maximum(prices.mean(axis=1) - k, 0.0)
big_sample = np.concatenate([asian_payoffs(np.cumsum(rng.standard_normal((250_000, steps)), axis=1)) for _ in range(8)])   # in 8 pieces, to save memory
random_error = big_sample.std() / math.sqrt(n)
points = halton(n, steps)
results = {"Halton points, path built step by step": [], "Halton points, end point first (bridge)": []}
for _ in range(repeats):
    z = normal_inverse((points + rng.random(steps)) % 1.0)          # a random shift keeps the estimate unbiased
    results["Halton points, path built step by step"].append(asian_payoffs(walk_from_normals(z, False)).mean())
    results["Halton points, end point first (bridge)"].append(asian_payoffs(walk_from_normals(z, True)).mean())
print(f"Asian call on 52 weekly prices, {n:,} paths; price from 2,000,000 random paths {big_sample.mean():.3f}")
print(f"  {'random numbers':<40} error {random_error:.4f}")
for name, values in results.items():
    print(f"  {name:<40} error {np.std(values):.4f}, mean {np.mean(values):.3f}, worth {(random_error / np.std(values)) ** 2:5.1f}x the paths")
```

### Check it

Run the complete program. It takes about half a minute and prints:

```text
the eight-path example from Longstaff and Schwartz (2001): put, strike 1.10, three yearly dates
  fitted value of waiting at date 2: -1.070 +2.983 -1.814   (a, b, c)
  fitted value of waiting at date 1: +2.038 -3.335 +1.356
  value with early exercise 0.1144; without it 0.0564

put, share at 36, strike 40, one year, exercisable on 50 dates
  no early exercise (formula):                      3.844
  with early exercise, by a price tree:             4.478
  regression rule, on the paths it was fitted to:   4.475
  regression rule, on 100,000 fresh paths:          4.472 +/- 0.009
  exercising with hindsight (cheating):             7.718
  exercising at the first date always:              3.951

few paths: the same rule judged on its own paths and on fresh ones, average of 100 repeats with its standard error (tree value 4.478)
  fitted on    200 paths: on its own paths 4.638 +/- 0.022, on fresh paths 4.375 +/- 0.006
  fitted on  1,000 paths: on its own paths 4.511 +/- 0.010, on fresh paths 4.444 +/- 0.003
  fitted on 10,000 paths: on its own paths 4.473 +/- 0.003, on fresh paths 4.462 +/- 0.002

prices at which the fitted rule exercises, and the true boundary from the tree (exercise at or below it)
  date  5 of 50: fitted rule exercises from 30.59 to 33.89; true boundary 33.45
  date 15 of 50: fitted rule exercises from 28.15 to 33.92; true boundary 33.83
  date 25 of 50: fitted rule exercises from 26.43 to 33.87; true boundary 34.41
  date 35 of 50: fitted rule exercises from 25.61 to 34.22; true boundary 35.19
  date 45 of 50: fitted rule exercises from 24.91 to 34.92; true boundary 36.82
  date 49 of 50: fitted rule exercises from 22.51 to 36.53; true boundary 38.31

10-day risk of a 10 million portfolio of three assets; spread of the 10-day result 0.448 million
  99% value at risk by formula (normal returns): 1.041
  tails    level     value at risk    expected shortfall
  normal   99.0%      1.044            1.194
  normal   99.9%      1.384            1.514
  fat      99.0%      1.192            1.657
  fat      99.9%      2.281            3.055

how well is the 99% value at risk known? 200 repeats, normal tails, exact value 1.041
    1,000 scenarios: spread of the estimate 0.047   (10 scenarios beyond the 99% point)
   10,000 scenarios: spread of the estimate 0.018   (100 scenarios beyond the 99% point)
  100,000 scenarios: spread of the estimate 0.005   (1,000 scenarios beyond the 99% point)

the same portfolio after selling crash insurance: 1,000 one-month puts on asset 3, strike 85
  premium collected: 0.058 million; for small moves the puts act like 0.92 million more of asset 3
  99% value at risk, puts treated as that extra holding (formula): 1.187
  99% value at risk, puts repriced in every scenario, normal tails: 1.498   expected shortfall 1.860
  99% value at risk, puts repriced in every scenario, fat    tails: 1.844   expected shortfall 3.086

Asian call on 52 weekly prices, 1,024 paths; price from 2,000,000 random paths 5.856
  random numbers                           error 0.2532
  Halton points, path built step by step   error 0.1700, mean 5.856, worth   2.2x the paths
  Halton points, end point first (bridge)  error 0.0312, mean 5.860, worth  65.7x the paths
```

- The eight-path example gives 0.1144, the figure in the paper.
- The fresh-path estimate is within two standard errors of the tree's 4.478, and below it.
- With normal tails the simulated 99% VaR matches the formula.
- Both Halton estimates have means close to the reference price. Only their errors differ.

**Break it on purpose.** In `fit_exercise_rule`, decide with each path's own future: replace `waiting = basis(price[inside]) @ coef` with `waiting = cash[inside]`. On its own paths the method now reports 7.715, a spectacular price. Applied to fresh paths, the rule it fitted along the way is worth 3.882, barely more than the 3.844 of never exercising early. The in-sample figure is the hindsight number from the table. Looking at each path's future made the decisions perfect and the fitted rule useless, since the regressions were then fed cash flows that no real rule could produce. Only the fresh-path evaluation reveals it. (The program then stops with a ValueError in the table of boundaries: at date 5 the broken rule exercises at no price at all, so there is no lowest one to print.)

### Take it further

1. **Your turn.** You are asked to price a one-year option to sell the *cheaper* of two shares for 40, exercisable monthly. The shares start at 38 and 42, with volatilities 25% and 20% and correlation 0.5. Say why a tree is awkward, what the state is, what you would regress on, and how you would report the answer. *Answer: the state has two prices, so a tree needs a two-dimensional grid, and the method would not extend to five shares at all. Simulate correlated paths for both shares with a Cholesky factor. The exercise value is 40 minus the lower of the two prices. Regress the discounted future cash, on in-the-money paths, on functions of both prices: a constant, each price, their squares, their product, and the lower price itself, which is what the payoff depends on. Fit on one set of paths and report the value on a fresh set, with its standard error, as a lower bound.*
2. Add the exercise value itself and its square to the basis. Does the fresh-path value improve? (Not by a hair. On in-the-money paths 40 − price is made of 1 and the price, and its square of 1, the price and its square, so the curve is the same one. A new shape does help: with the price cubed the rule is worth 4.475 in place of 4.466 on four million fresh paths.)
3. Price the same put with 10, 50 and 250 exercise dates, by tree and by regression. How much is each additional exercise right worth? (By tree 4.443, 4.478 and 4.485. The first 40 extra dates add 0.035, the next 200 only 0.007. The regression comes out slightly lower each time, and with its error of ±0.009 it cannot show the second step.)
4. Estimate the 99.9% VaR of the three-asset portfolio by importance sampling: shift the mean of the normal draws along the direction that loses most, and weight. (Exact for normal tails: 1.383. Shift by 3.09 in that direction, sort the losses from the worst down, and add up weight / n until you reach 0.1%. With 10,000 draws the spread is 0.002 in place of 0.04. Divide by n, not by the sum of the weights: that brings the 0.04 back.)
5. Replace the simulated scenarios with the bootstrap: resample 250 historical ten-day return vectors that you generate once from the fat-tailed model. This is *historical simulation*, the most widely used risk method. How does its 99% VaR vary between samples of history? (Enormously: from 0.83 to 1.77 in 19 histories out of 20, around a true 1.19. However often you resample, the answer is the third-worst of the 250 vectors.)
6. Use the bridge with the control variate from the first project. Do the gains multiply? (No. The control alone gains a factor of about 1,300, the bridge alone 50, both together about 8,000 and not 65,000. What the control leaves over is no longer governed by the first few inputs.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
early exercise by regression (Longstaff-Schwartz)
    simulate paths to maturity;  cash = payoff at the last date
    for each earlier date, going backwards:
        cash = cash * one-period discount
        on paths where exercising now pays:
            fit   cash ~ a + b * price + c * price^2
            where (exercise value > fitted value):  cash = exercise value
    price = average(cash), discounted to today
    then: apply the fitted rule to fresh paths and report that value

risk
    L = Cholesky factor of the covariance matrix
    scenario returns = (independent normals) @ L^T      [times a shared heavy-tailed factor for fat tails]
    loss = -(change in value of every position, options repriced)
    VaR = percentile of losses;   ES = average of losses beyond it

Brownian bridge
    W[end] = sqrt(T) * z[0]
    for each gap, widest first:
        W[mid] = weighted average of W[left], W[right] + sd * next z
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Early exercise by regression on simulated paths, portfolio risk by simulation, and paths built for quasi-Monte Carlo."""
import math
from statistics import NormalDist

import numpy as np

N = NormalDist().cdf
normal_cdf = np.vectorize(N)
normal_inverse = np.vectorize(NormalDist().inv_cdf)

def price_paths(n: int, steps: int, rng, s0: float, r: float, vol: float, years: float, z=None) -> np.ndarray:
    """Risk-neutral price paths at `steps` equally spaced dates (the starting price is not included)."""
    dt = years / steps
    z = rng.standard_normal((n, steps)) if z is None else z
    return s0 * np.exp(np.cumsum((r - 0.5 * vol ** 2) * dt + vol * math.sqrt(dt) * z, axis=1))


def european_put(s: float, k: float, r: float, vol: float, t: float) -> float:
    d1 = (math.log(s / k) + (r + 0.5 * vol ** 2) * t) / (vol * math.sqrt(t))
    return k * math.exp(-r * t) * N(-(d1 - vol * math.sqrt(t))) - s * N(-d1)

def tree_put(s0: float, k: float, r: float, vol: float, years: float, dates: int, steps_per_date: int = 100,
             boundary: dict | None = None) -> float:
    """A put that may be exercised on `dates` equally spaced dates, by working backwards through a price tree.
    If `boundary` is given, it receives the highest price at which exercising is right, for each date."""
    steps = dates * steps_per_date
    dt = years / steps
    up = math.exp(vol * math.sqrt(dt))
    p = (math.exp(r * dt) - 1 / up) / (up - 1 / up)        # risk-neutral chance of an up move
    discount = math.exp(-r * dt)
    prices = s0 * up ** (2.0 * np.arange(steps + 1) - steps)
    value = np.maximum(k - prices, 0.0)
    for step in range(steps - 1, -1, -1):
        prices = prices[1:] / up                           # prices one step earlier
        value = discount * (p * value[1:] + (1 - p) * value[:-1])
        if step % steps_per_date == 0 and step > 0:
            if boundary is not None and (k - prices > value).any():
                boundary[step // steps_per_date] = float(prices[k - prices > value].max())
            value = np.maximum(value, k - prices)          # exercise if that is worth more than waiting
    return float(value[0])

def basis(prices: np.ndarray) -> np.ndarray:
    """The curve fitted at each date: a + b * price + c * price squared."""
    return np.column_stack([np.ones_like(prices), prices, prices ** 2])


def fit_exercise_rule(paths: np.ndarray, k: float, r: float, dt: float) -> tuple[list, float]:
    """Longstaff-Schwartz: work backwards, fitting the value of waiting as a curve in the current price."""
    discount = math.exp(-r * dt)
    cash = np.maximum(k - paths[:, -1], 0.0)               # value of each path's future, as seen from the last date
    rule = [None] * paths.shape[1]
    for date in range(paths.shape[1] - 2, -1, -1):
        cash = cash * discount                             # bring the future cash back one date
        price = paths[:, date]
        inside = k - price > 0                             # only paths where exercising pays anything
        if inside.sum() >= 3:
            coef, *_ = np.linalg.lstsq(basis(price[inside]), cash[inside], rcond=None)
            rule[date] = coef
            waiting = basis(price[inside]) @ coef          # estimated value of not exercising
            exercise = (k - price[inside]) > waiting
            index = np.flatnonzero(inside)[exercise]
            cash[index] = k - price[index]                 # these paths take the money now
    return rule, float(cash.mean() * discount)


def apply_exercise_rule(paths: np.ndarray, rule: list, k: float, r: float, dt: float) -> np.ndarray:
    """Follow a fitted rule forwards on paths it has never seen. Returns each path's discounted cash."""
    n, dates = paths.shape
    cash, alive = np.zeros(n), np.ones(n, dtype=bool)
    for date in range(dates):
        price = paths[:, date]
        payoff = np.maximum(k - price, 0.0)
        if date == dates - 1:
            exercise = alive & (payoff > 0)
        elif rule[date] is None:
            continue
        else:
            exercise = alive & (payoff > 0) & (payoff > basis(price) @ rule[date])
        cash[exercise] = payoff[exercise] * math.exp(-r * dt * (date + 1))
        alive &= ~exercise
    return cash

def correlated_returns(n: int, cov: np.ndarray, rng, tails: str = "normal", df: int = 4) -> np.ndarray:
    """Joint returns of several assets with covariance `cov`, with normal or fat tails."""
    chol = np.linalg.cholesky(cov)                         # a matrix L with L @ L.T = cov
    z = rng.standard_normal((n, len(cov))) @ chol.T
    if tails == "fat":                                     # one shared shock scales all assets together: Student-t
        scale = np.sqrt(df / rng.chisquare(df, n))
        z = z * scale[:, None] * math.sqrt((df - 2) / df)  # rescaled so the covariance is unchanged
    return z


def put_price(s: np.ndarray, k: float, vol: float, t: float) -> np.ndarray:
    """Model price of a put for an array of share prices (interest ignored over this short horizon)."""
    d1 = (np.log(s / k) + 0.5 * vol ** 2 * t) / (vol * math.sqrt(t))
    return k * normal_cdf(-(d1 - vol * math.sqrt(t))) - s * normal_cdf(-d1)


def value_at_risk(losses: np.ndarray, level: float) -> tuple[float, float]:
    """The loss exceeded with probability 1 - level, and the average loss beyond it (expected shortfall)."""
    var = float(np.quantile(losses, level))
    return var, float(losses[losses >= var].mean())

def halton(count: int, dimensions: int) -> np.ndarray:
    """The first `count` Halton points: one radical-inverse sequence per dimension, each in its own prime base."""
    primes = [p for p in range(2, 400) if all(p % q for q in range(2, int(p ** 0.5) + 1))][:dimensions]
    points = np.zeros((count, dimensions))
    for d, base in enumerate(primes):
        index, scale = np.arange(1, count + 1), 1.0 / base
        while index.any():
            points[:, d] += scale * (index % base)
            index, scale = index // base, scale / base
    return points


def bridge_weights(steps: int) -> list[tuple[int, int, int, float, float, float]]:
    """The order in which a Brownian bridge fills in a path: the end first, then midpoints of ever smaller gaps."""
    plan, gaps = [], [(0, steps)]
    while gaps:
        left, right = gaps.pop(0)
        mid = (left + right) // 2
        if mid in (left, right):
            continue
        a, b = (right - mid) / (right - left), (mid - left) / (right - left)
        plan.append((left, mid, right, a, b, math.sqrt((mid - left) * (right - mid) / (right - left))))
        gaps += [(left, mid), (mid, right)]
    return plan


def walk_from_normals(z: np.ndarray, use_bridge: bool) -> np.ndarray:
    """Turn normals into a random walk W at times 1..steps: step by step, or end-point first."""
    steps = z.shape[1]
    if not use_bridge:
        return np.cumsum(z, axis=1)
    w = np.zeros((z.shape[0], steps + 1))
    w[:, steps] = math.sqrt(steps) * z[:, 0]               # the first, best-spread coordinate sets the end point
    for j, (left, mid, right, a, b, sd) in enumerate(bridge_weights(steps), start=1):
        w[:, mid] = a * w[:, left] + b * w[:, right] + sd * z[:, j]
    return w[:, 1:]


def main() -> None:
    rng = np.random.default_rng(0)

    eight = np.array([[1.09, 1.08, 1.34], [1.16, 1.26, 1.54], [1.22, 1.07, 1.03], [0.93, 0.97, 0.92],
                      [1.11, 1.56, 1.52], [0.76, 0.77, 0.90], [0.92, 0.84, 1.01], [0.88, 1.22, 1.34]])
    rule, value = fit_exercise_rule(eight, 1.10, 0.06, 1.0)
    print("the eight-path example from Longstaff and Schwartz (2001): put, strike 1.10, three yearly dates")
    print("  fitted value of waiting at date 2: " + " ".join(f"{c:+.3f}" for c in rule[1]) + "   (a, b, c)")
    print("  fitted value of waiting at date 1: " + " ".join(f"{c:+.3f}" for c in rule[0]))
    european = (np.maximum(1.10 - eight[:, -1], 0) * math.exp(-0.18)).mean()
    print(f"  value with early exercise {value:.4f}; without it {european:.4f}")

    s0, k, r, vol, years, dates = 36.0, 40.0, 0.06, 0.20, 1.0, 50
    dt = years / dates
    print()
    print("put, share at 36, strike 40, one year, exercisable on 50 dates")
    print(f"  no early exercise (formula):                      {european_put(s0, k, r, vol, years):.3f}")
    print(f"  with early exercise, by a price tree:             {tree_put(s0, k, r, vol, years, dates):.3f}")
    training = price_paths(100_000, dates, rng, s0, r, vol, years)
    rule, in_sample = fit_exercise_rule(training, k, r, dt)
    fresh = price_paths(100_000, dates, rng, s0, r, vol, years)
    cash = apply_exercise_rule(fresh, rule, k, r, dt)
    print(f"  regression rule, on the paths it was fitted to:   {in_sample:.3f}")
    print(f"  regression rule, on 100,000 fresh paths:          {cash.mean():.3f} +/- {cash.std() / math.sqrt(len(cash)):.3f}")
    discounts = np.exp(-r * dt * np.arange(1, dates + 1))
    hindsight = (np.maximum(k - fresh, 0.0) * discounts).max(axis=1)
    print(f"  exercising with hindsight (cheating):             {hindsight.mean():.3f}")
    immediate = np.maximum(k - fresh[:, 0], 0) * discounts[0]
    print(f"  exercising at the first date always:              {immediate.mean():.3f}")

    print()
    print("few paths: the same rule judged on its own paths and on fresh ones, average of 100 repeats with its standard error (tree value 4.478)")
    for n in (200, 1_000, 10_000):
        own, new = [], []
        for _ in range(100):
            small_rule, own_value = fit_exercise_rule(price_paths(n, dates, rng, s0, r, vol, years), k, r, dt)
            own.append(own_value)
            new.append(apply_exercise_rule(price_paths(20_000, dates, rng, s0, r, vol, years), small_rule, k, r, dt).mean())
        print(f"  fitted on {n:>6,} paths: on its own paths {np.mean(own):.3f} +/- {np.std(own) / 10:.3f}, on fresh paths {np.mean(new):.3f} +/- {np.std(new) / 10:.3f}")

    print()
    true_boundary: dict = {}
    tree_put(s0, k, r, vol, years, dates, boundary=true_boundary)
    print("prices at which the fitted rule exercises, and the true boundary from the tree (exercise at or below it)")
    grid = np.linspace(15, 40, 2501)
    for date in (5, 15, 25, 35, 45, 49):
        chosen = grid[(k - grid) > basis(grid) @ rule[date - 1]]
        print(f"  date {date:>2} of 50: fitted rule exercises from {chosen.min():.2f} to {chosen.max():.2f}; true boundary {true_boundary[date]:.2f}")

    print()
    holdings = np.array([5.0, 3.0, 2.0])                   # millions held in three assets
    daily_vol = np.array([0.012, 0.020, 0.028])
    corr = np.array([[1.0, 0.6, 0.3], [0.6, 1.0, 0.5], [0.3, 0.5, 1.0]])
    cov = np.outer(daily_vol, daily_vol) * corr * 10       # covariance of 10-day returns
    portfolio_sd = math.sqrt(holdings @ cov @ holdings)
    z99 = NormalDist().inv_cdf(0.99)
    print(f"10-day risk of a 10 million portfolio of three assets; spread of the 10-day result {portfolio_sd:.3f} million")
    print(f"  99% value at risk by formula (normal returns): {z99 * portfolio_sd:.3f}")
    print("  tails    level     value at risk    expected shortfall")
    n = 1_000_000
    for tails in ("normal", "fat"):
        losses = -(correlated_returns(n, cov, rng, tails) @ holdings)
        for level in (0.99, 0.999):
            var, es = value_at_risk(losses, level)
            print(f"  {tails:<8} {level:.1%}     {var:6.3f}           {es:6.3f}")

    print()
    print("how well is the 99% value at risk known? 200 repeats, normal tails, exact value "
          f"{z99 * portfolio_sd:.3f}")
    for n in (1_000, 10_000, 100_000):
        estimates = [value_at_risk(-(correlated_returns(n, cov, rng) @ holdings), 0.99)[0] for _ in range(200)]
        print(f"  {n:>7,} scenarios: spread of the estimate {np.std(estimates):.3f}   ({n // 100:,} scenarios beyond the 99% point)")

    print()
    puts, strike, vol3 = 1_000, 85.0, 0.028 * math.sqrt(252)            # each put covers 100 shares of asset 3, now at 100
    shares = puts * 100 / 1e6                                           # in millions of shares
    premium = put_price(np.array([100.0]), strike, vol3, 21 / 252)[0]
    slope = (put_price(np.array([100.5]), strike, vol3, 21 / 252)[0] - put_price(np.array([99.5]), strike, vol3, 21 / 252)[0])
    print(f"the same portfolio after selling crash insurance: {puts:,} one-month puts on asset 3, strike {strike:.0f}")
    print(f"  premium collected: {premium * shares:.3f} million; for small moves the puts act like {-slope * shares * 100:.2f} million more of asset 3")
    as_holding = holdings + np.array([0.0, 0.0, -slope * shares * 100])
    print(f"  99% value at risk, puts treated as that extra holding (formula): {z99 * math.sqrt(as_holding @ cov @ as_holding):.3f}")
    for tails in ("normal", "fat"):
        returns = correlated_returns(400_000, cov, rng, tails)
        asset3 = 100.0 * np.maximum(1 + returns[:, 2], 0.01)            # a return of -10% takes the price from 100 to 90
        puts_later = put_price(asset3, strike, vol3, 11 / 252)          # reprice with 11 trading days left
        losses = -(returns @ holdings) + shares * (puts_later - premium)
        var, es = value_at_risk(losses, 0.99)
        print(f"  99% value at risk, puts repriced in every scenario, {tails:<6} tails: {var:.3f}   expected shortfall {es:.3f}")

    print()
    steps, n, repeats = 52, 1024, 200
    s0, k, r, vol = 100.0, 100.0, 0.05, 0.20
    dt = 1.0 / steps
    def asian_payoffs(w):
        times = dt * np.arange(1, steps + 1)
        prices = s0 * np.exp((r - 0.5 * vol ** 2) * times + vol * math.sqrt(dt) * w)
        return math.exp(-r) * np.maximum(prices.mean(axis=1) - k, 0.0)
    big_sample = np.concatenate([asian_payoffs(np.cumsum(rng.standard_normal((250_000, steps)), axis=1)) for _ in range(8)])   # in 8 pieces, to save memory
    random_error = big_sample.std() / math.sqrt(n)
    points = halton(n, steps)
    results = {"Halton points, path built step by step": [], "Halton points, end point first (bridge)": []}
    for _ in range(repeats):
        z = normal_inverse((points + rng.random(steps)) % 1.0)          # a random shift keeps the estimate unbiased
        results["Halton points, path built step by step"].append(asian_payoffs(walk_from_normals(z, False)).mean())
        results["Halton points, end point first (bridge)"].append(asian_payoffs(walk_from_normals(z, True)).mean())
    print(f"Asian call on 52 weekly prices, {n:,} paths; price from 2,000,000 random paths {big_sample.mean():.3f}")
    print(f"  {'random numbers':<40} error {random_error:.4f}")
    for name, values in results.items():
        print(f"  {name:<40} error {np.std(values):.4f}, mean {np.mean(values):.3f}, worth {(random_error / np.std(values)) ** 2:5.1f}x the paths")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Equity and interest-rate desks.** Callable bonds, Bermudan swaptions and convertible bonds all contain a right to act early and depend on many market variables. Least-squares Monte Carlo is the standard method when the model has several factors. With one or two, trees and grids are still used.
- **Energy.** A gas storage facility or a power plant is a chain of daily decisions, inject or withdraw, run or idle, valued as an early-exercise problem by the same regression.
- **Bank regulation.** Under the Basel market-risk standard now being phased in, a bank whose own model has been approved holds capital against its expected shortfall at 97.5%, usually computed by simulation. Every bank must also compute a standard charge, from the sensitivities of its positions.
- **Insurance.** The European Solvency II rules require the capital to survive a 1-in-200 year, a 99.5% VaR. Insurers with their own approved models estimate it by simulating the whole balance sheet.
- **Reinforcement learning.** Fitted value methods for sequential decisions are the same algorithm, with a neural network in place of the parabola.

### The papers

{% include paper.html id="longstaff-schwartz-2001" %}

{% include paper.html id="artzner-1999" %}

{% include paper.html id="caflisch-1997" %}

## Limits

- **The basis is a choice.** With several assets the number of sensible basis functions grows quickly, and a poor choice gives a poor rule with no warning except a low fresh-path value. Neural networks are now used in its place for high-dimensional problems.
- **A lower bound is not a price.** How far below the truth the fresh-path estimate sits is unknown without an upper bound.
- **Tail estimates inherit the model's tail.** The fat-tailed model here was a choice. The difference between it and the normal model is far larger than any sampling error, and nothing in the simulation says which is right.
- **History is short.** Correlations are estimated from calm periods and rise sharply in crises, when they matter.
- **Nested simulation is expensive.** Repricing complex contracts inside each risk scenario multiplies the cost, and is a main driver of computing budgets in banks.
- **This is a teaching model, and nothing here is investment advice.**

## Check yourself

<details class="check">
<summary>At an exercise date, which two quantities does the holder compare, and which one is hard to compute?</summary>
<p>The exercise value, known from the current price, and the continuation value, the expected discounted value of keeping the option. The second is a conditional expectation over all futures from the current price, and one simulated path supplies only one future.</p>
</details>

<details class="check">
<summary>How does regression across paths estimate the continuation value?</summary>
<p>At a given date, each path contributes a point: its current price and the cash it later delivers. A curve fitted through those points gives the average later cash as a function of price, pooling the futures of paths with similar prices.</p>
</details>

<details class="check">
<summary>In the eight-path example at date 2, path 4 has price 0.97 and the fitted value of waiting is 0.118. What does it do, and what cash does it carry back?</summary>
<p>Exercising pays 1.10 − 0.97 = 0.13, which is more than 0.118, so it exercises. It carries back 0.13 received at date 2, replacing the 0.18 it would have received at date 3.</p>
</details>

<details class="check">
<summary>Why must the rule be evaluated on fresh paths, and what kind of bound does that give?</summary>
<p>The fitted curves have seen the futures of the paths they were fitted to, which biases the in-sample value upwards, badly so with few paths. On fresh paths the rule is one a holder could really follow, and no such rule beats the optimum, so the result is a lower bound on the true price.</p>
</details>

<details class="check">
<summary>A portfolio's 99% VaR is 1.0 million under two models. Its 99% expected shortfall is 1.2 million under one and 1.7 million under the other. What differs?</summary>
<p>The shape of the tail beyond the 99th percentile. Both models agree on where the worst 1% begins. They disagree on how bad it is on average once you are in it.</p>
</details>

<details class="check">
<summary>Why did treating the sold puts as an extra holding understate the risk?</summary>
<p>A holding loses in proportion to the fall. A sold put loses faster and faster as the asset falls further. The straight-line approximation is right for small moves and wrong for the large falls that determine the tail.</p>
</details>

<details class="check">
<summary>What does the Brownian bridge change about a simulated path, and what does it leave unchanged?</summary>
<p>It leaves the distribution of the path unchanged. It changes which input controls what: the first input sets the end point, the next the midpoint, and later inputs only fine detail. For evenly spread points, whose first coordinates are the best spread, this concentrates the variation where the points are most even.</p>
</details>
