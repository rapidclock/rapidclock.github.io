---
title: "Project: Pricing an Option"
description: "The first of three guided projects. Price a financial contract by simulating the future: model a share price, find out which average is the right one by hedging, check your simulation against the Black–Scholes formula, then price a contract no formula covers, cut the number of paths needed a thousandfold with a control variate, compute a sensitivity three ways, and see what happens when the model is wrong."
level: Advanced
time: 45 min
math: true
prereqs:
  - /ai/monte-carlo/error-and-sample-size/
  - /ai/monte-carlo/simulating-processes/
  - /ai/monte-carlo/variance-reduction/
  - /ai/monte-carlo/monte-carlo-gradients/
next:
  - /ai/monte-carlo/project-early-exercise-and-risk/
papers:
  - black-scholes-1973
  - boyle-1977
  - kemna-vorst-1990
---

## The problem

A share costs 100 today. Someone offers you a contract: one year from now you may buy one share from them for 100, if you wish. If the share is at 130 by then, you buy at 100, sell at 130 and keep 30. If it is at 80, you do nothing. You cannot lose.

A contract that cannot lose is worth something. **How much should you pay for it today?**

This is an **option**, and pricing options is one of the largest industrial uses of Monte Carlo. Banks run these simulations around the clock on thousands of machines. The answer has the shape this section began with, an average over possible futures, and every tool from the earlier pages is needed to get it right: the error bar, the simulated process, variance reduction, gradients. There is also one idea that is new, and surprising. The obvious average is the wrong one.

No knowledge of finance is assumed. Every term is explained as it comes up.

## Building the idea

### Step 1: The contract

The contract above is a **call option**. Its vocabulary:

- The **strike** K is the agreed price, here 100.
- The **maturity** T is when the choice is made, here one year.
- The **payoff** is what it is worth at maturity. If the share price then is S, the payoff is S − K when that is positive and zero otherwise, written max(S − K, 0).

A **European** option can be used only at maturity. That is a name for the type and has nothing to do with geography. The right to *sell* at the strike is a **put**, with payoff max(K − S, 0): insurance against a fall.

The payoff is a simple function of one unknown, the share price in a year. So the price of the contract must be some kind of average of the payoff over the possible values of that price. Two things are needed: a model for the future price, and a decision about which average.

### Step 2: A model for the price

[Simulating Processes over Time](/ai/monte-carlo/simulating-processes/) stepped a quantity forward as trend plus noise. The standard model of a share price applies that recipe to the *logarithm* of the price, and then takes the exponential. Each period the log price changes by a small trend plus random noise. Working in logs keeps the price positive and makes the moves proportional: a 1% move is equally likely at any price level.

Over a time T the model gives

$$S_T = S_0 \,\exp\!\Big(\big(\mu - \tfrac{1}{2}\sigma^2\big)\,T + \sigma\sqrt{T}\;Z\Big), \qquad Z \sim \text{Normal}(0, 1)$$

- μ is the **expected growth rate** of the share, say 8% a year.
- σ is the **volatility**: the standard deviation of a year's **log return**, which is the change in the logarithm of the price over that year. Say 20%.
- Z is a standard normal draw. One draw gives one possible future.

This model is called **geometric Brownian motion**. The term −½σ² is there so that the *average* price grows at exactly μ. The exponential of a symmetric quantity is not symmetric: gains compound more than losses, which pulls the average above the middle value. In numbers: for a standard normal Z, the average of e^(σZ) is e^(σ²/2), not 1. With σ = 0.2 that is 1.0202. Subtracting ½σ² in the exponent cancels exactly that factor, so the average price is S₀e^(μT).

```text
share at 100, expected growth 8% a year, volatility 20%: price after one year, 1,000,000 simulations
  average 108.35 (theory 108.33); middle value 106.20; 5th to 95th percentile 76.4 to 147.6
```

The average is 108.3, matching 100 × e^0.08. The middle value is lower, 106.2, and the range is wide and lopsided: a typical year ends anywhere from 76 to 148.

### Step 3: Money later is worth less than money now

A payoff arrives in a year. 100 placed in a safe account at the **risk-free rate** r, say 5%, becomes 100 × e^0.05 = 105.13 in a year. (That is interest added continuously, the convention in this field. Added once a year it would give 105.) So 105.13 in a year is worth 100 today, and any amount in a year is worth that amount times e^(−rT) today. This is **discounting**, and e^(−rT) = 0.951 is the discount factor.

### Step 4: Which average? The idea that makes it finance

The natural guess: simulate the share with its real expected growth of 8%, average the payoff, discount. The million simulated years of Step 2 give

```text
  discounted average payoff of the call in that world: 12.50 +/- 0.016 (Step 4: this is not its price)
```

about 12.5. (Worked out exactly, it is 12.47.)

It is the wrong price, and the reason is one of the great ideas of the twentieth century. Take a world with one step and two outcomes, and no interest, so that the arithmetic can be done by hand.

```text
share today: 100        up:   share 120, call pays 20
                        down: share  90, call pays  0
```

Suppose you *sold* this call and want no risk. You can cancel the risk with a position in the share itself, which is called a **hedge**. Hold *a* shares and borrow *b*. To match the call in both outcomes you need

- up: 120a − b = 20
- down: 90a − b = 0

Subtract the second from the first: 30a = 20, so a = ⅔, and then b = 60. The ⅔ is the call's range (20 − 0) over the share's range (120 − 90). So buy ⅔ of a share, borrowing 60 towards it.

- If the share goes up, your ⅔ share is worth 80. Repay 60, leaving 20. Exactly what you owe on the call.
- If it goes down, your ⅔ share is worth 60. Repay 60, leaving 0. Exactly what you owe.

The position matches the call in both outcomes. It cost ⅔ × 100 − 60 = **6.67** to set up. So the call is worth 6.67: anyone charging more can be undercut by someone who builds it for 6.67, and anyone charging less is giving money away.

Now look at what did not appear in that argument: the probability that the share goes up. It could be 50% or 90%. The price is 6.67 regardless, because the hedge works in both outcomes.

There is still an average hiding here. Ask what probability q of "up" would make the share's *expected* price equal to today's price, 100, which is what a safe account would give with no interest: 120q + 90(1 − q) = 100, so q = ⅓. Under that probability the expected payoff of the call is ⅓ × 20 = 6.67. The same number.

This holds in general and is called **risk-neutral pricing**:

> The price of a contract that can be hedged is its expected payoff, discounted at the risk-free rate, computed in an imaginary world where the share grows at the risk-free rate.

So to price by simulation, replace μ by r in the model of Step 2, and average. The imaginary world is a calculating device. It is not a forecast that shares will grow at 5%. The real growth rate drops out of the price because the hedge removes the exposure to it.

### Step 5: Simulate, and check against the formula

For this one contract the average can be worked out with calculus. The result is the **Black–Scholes formula**, which the program includes as a yardstick.

$$C = S_0\,N(d_1) - K e^{-rT} N(d_2), \qquad d_1 = \frac{\ln(S_0/K) + (r + \tfrac12\sigma^2)T}{\sigma\sqrt{T}}, \qquad d_2 = d_1 - \sigma\sqrt{T}$$

N is the cumulative distribution of the standard normal: N(x) is the probability that a standard normal draw is below x. The two pieces can be read. N(d₂) is the probability, in the risk-neutral world, that the share ends above the strike, 0.560 here, so the second term is the discounted strike you pay times the chance of paying it. N(d₁) is the delta of Step 6, 0.637 here. You do not need to derive the formula. You need it as a number to test against.

With S₀ = 100, K = 100, r = 5%, σ = 20% and T = 1 it gives 10.4506.

The simulation: draw Z, compute the final price with growth r, take the payoff, discount, average. Report the standard error, as on every page since [How Wrong Is the Estimate](/ai/monte-carlo/error-and-sample-size/).

```text
European call, strike 100, one year: exact price 10.4506
     paths    estimate    standard error    estimate - exact
     1,000     10.3919      0.4818          -0.0587
    10,000     10.4699      0.1467          +0.0193
   100,000     10.4066      0.0465          -0.0440
 1,000,000     10.4450      0.0147          -0.0056
```

Each row's estimate is within about one or two standard errors of the exact price, and the standard error falls by √10 per row. A million paths give the price to about a cent and a half.

### Step 6: Test the strange claim

Step 4 claimed that the seller of a call can remove the risk by trading the share, at a cost equal to the model price, whatever the share's real growth. That is a testable claim about a process, and simulation can test it.

Sell one call for 10.45, the **premium**: the price the buyer pays for the contract. Buy the number of shares the formula says, its **delta**, here 0.637: the amount by which the call's value moves when the share moves by 1. As the share price changes, delta changes, so adjust the holding at regular intervals, financing every trade from a cash account that earns r. At maturity pay what the call owes. Simulate this with the share really growing at 15% a year, and again with it falling at 5%.

```text
selling the call at the exact price and hedging it: profit or loss per contract, 20,000 simulated years
the share's real growth    rebalanced    average, with its standard error    spread
        +15%                monthly     -0.065 +/- 0.013                   1.840
        +15%                weekly      -0.013 +/- 0.006                   0.910
        +15%                daily       +0.002 +/- 0.003                   0.418
        -5%                monthly     -0.083 +/- 0.014                   1.935
        -5%                weekly      -0.004 +/- 0.007                   0.963
        -5%                daily       -0.006 +/- 0.003                   0.434
        +15%                never       -8.047 +/- 0.141                   19.956
```

Without hedging, the seller's result has a spread of 20 and an average loss of 8 when the share grows at 15%. With daily hedging the spread is 0.4 and the average is zero, in both the rising and the falling world. The real growth rate has dropped out, as claimed. The premium of 10.45 was exactly the cost of manufacturing the payoff.

The spread roughly halves each time the trading frequency is roughly quadrupled (monthly 1.84, weekly 0.91, daily 0.42). It reaches zero only with continuous trading, which is the idealisation behind the formula.

Read the standard errors too. The monthly rows show an average loss of about 0.07, five standard errors from zero. It is real, and small: between trades the hedge is stale, and a little of the share's real growth leaks in. It shrinks with the gap between trades, and by daily trading it cannot be told from zero.

### Step 7: A contract with no formula

Simulation earns its place where formulas stop. An **Asian option** pays on the *average* of the share price over the year, here the twelve month-end prices: max(average − K, 0). Companies that buy fuel or foreign currency every month use these, because their real exposure is to the average price.

The average of several log-normal prices has no convenient distribution, and no exact formula for this price exists. The simulation hardly changes: generate each path month by month, average its twelve prices, take the payoff.

```text
Asian call on the average of 12 monthly prices, 100,000 paths
  plain              6.1619 +/- 0.0269    paths saved: a factor of 1.0
```

6.16, with a standard error of 0.027 from 100,000 paths. It is cheaper than the European call's 10.45 because an average moves less than a final price.

### Step 8: A thousand times fewer paths

A trading desk, the team in a bank that quotes and manages one kind of contract, reprices thousands of contracts every few minutes and cannot afford a hundred thousand paths each. [Variance Reduction](/ai/monte-carlo/variance-reduction/) offered two tools.

**Antithetic pairs.** For each path driven by shocks Z, run a mirror path driven by −Z, and average the two payoffs. High paths are paired with low ones and part of the noise cancels.

**A control variate.** That page's advice was to find a quantity that tracks your output closely and whose true mean is known. Here one exists. Replace the arithmetic average (add and divide) by the *geometric* average (multiply and take the root). The geometric average of log-normal prices is itself log-normal, so a call on it has an exact formula, of the kind found by Kemna and Vorst in 1990. And on any one path the two averages are almost equal. So simulate both payoffs on the same paths, see how far the geometric one's sample mean landed from its known true price, and correct the arithmetic one by that error.

```text
Asian call on the average of 12 monthly prices, 100,000 paths
  plain              6.1619 +/- 0.0269    paths saved: a factor of 1.0
  antithetic pairs   6.1516 +/- 0.0132    paths saved: a factor of 2.1
  control variate    6.1579 +/- 0.0008    paths saved: a factor of 1,254.0
  correlation between the payoff and its control: 0.99960
  exact price of the geometric-average call used as the control: 5.9402
```

The two payoffs have correlation 0.9996. The control variate brings the standard error from 0.027 to 0.0008, the equivalent of 1,254 times as many paths. A price that needed 100,000 paths needs 80. Antithetic pairs manage a factor of 2.

### Step 9: Sensitivities

A trader needs more than the price. To hedge, as in Step 6, they need delta: the derivative of the price with respect to today's share price. The derivatives of a price are known as the **Greeks**, and computing them is a large share of the workload. Delta is a gradient of an expectation, and [Gradients Through Randomness](/ai/monte-carlo/monte-carlo-gradients/) gave three ways to estimate one.

```text
delta of the European call: exact 0.6368; 100,000 paths
  bump both ways, fresh random numbers     0.6707 +/- 0.0330
  bump both ways, common random numbers    0.6407 +/- 0.0018
  pathwise (reparameterisation)            0.6408 +/- 0.0018
  likelihood ratio (score function)        0.6390 +/- 0.0047
```

- **Bump and revalue** is the finite difference: price at 101 and at 99 and take the slope. With fresh random numbers for each it is useless here, ± 0.033 on a value of 0.64. With common random numbers the two prices share their noise, and the error falls to 0.0018.
- **Pathwise** is reparameterisation. The final price is S₀ times a factor that does not depend on S₀, so the payoff's derivative on each path is known: final price / S₀ when the option pays, zero otherwise.
- **Likelihood ratio** is the score function: the payoff times the derivative of the log-density of the final price. It is noisier, and it is the one that still works when the payoff has a jump, where the pathwise method fails.

Production systems compute hundreds of Greeks at once by backpropagating through the whole simulation, the pathwise method by another name. Finance calls it adjoint algorithmic differentiation.

### Step 10: When the model is wrong

Everything so far is exact *given the model*. The model says log returns are normal and volatility is constant. Real markets have crashes, which the normal curve treats as nearly impossible.

Keep the overall volatility at 20% and move some of it into occasional sudden jumps: on average one a year, each typically a fall of about 10%, give or take 15%.

```text
same overall volatility, with and without sudden jumps; 2,000,000 simulations each
  spread of the yearly log return: smooth 0.200, with jumps 0.200
  chance of losing more than 40%:  smooth 0.3374%, with jumps 1.6432%
  contract                         smooth model    with jumps
  call, strike 100                   10.459          10.119
  put, strike 100                     5.569           5.237
  put, strike 70 (crash insurance)    0.125           0.394
```

The two models have identical overall volatility. An ordinary at-the-money call, one whose strike equals today's price, changes by 3%. A put with strike 70, which pays only in a crash, is worth three times as much with jumps, because deep falls are far more likely: a fall of more than 40% is five times as likely.

One honest footnote to Step 4. A jump cannot be hedged by trading the share, because it happens between trades however often you trade. So with jumps the price is no longer forced by a hedge. The figures here rest on a convention, that jump risk earns no extra reward, and a real market may charge more for crash insurance than this.

The Monte Carlo error bar says nothing about this. It measures the sampling error of the average under the model you simulated, and is silent about whether the model is right. Each of these prices has a standard error of a cent or less. The difference between the models is the larger risk by far, and no amount of paths reduces it. In practice, models are **calibrated**: their settings are chosen so that they reproduce the market prices of simple options, and are then used to price the complicated ones consistently with those.

### Step 11: Where simulation fits in pricing

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- payoffs that depend on the whole path: averages, barriers (contracts that switch on or off if the price touches a level), lookbacks (contracts that pay on the highest or lowest price reached)
- many underlying assets at once, where grid methods die of dimension
- complicated models: jumps, changing volatility, many risk factors
- portfolio-level quantities across thousands of contracts
- anything where the payoff is easy to compute on a path and hard to integrate

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- contracts with a formula: use the formula, and use simulation to test it
- one or two risk factors: grid and tree methods are faster and more accurate
- early exercise, where the holder chooses when to act, without the extra machinery of the [next project](/ai/monte-carlo/project-early-exercise-and-risk/)
- very rare payoffs without [importance sampling](/ai/monte-carlo/importance-sampling/)

</div>
</div>

## What people get wrong

- **"The price is the expected payoff."** It is the expected payoff in the risk-neutral world, where the share grows at the risk-free rate. Using the real expected growth gives a price at which you can be exploited.
- **"A share with better prospects has more valuable call options."** Higher expected growth does not change the price, because it is hedged away. Higher *volatility* does.
- **"Risk-neutral means investors do not care about risk."** It is a calculating device that follows from hedging. Real investors' attitude to risk is already contained in today's share price.
- **"A tiny standard error means the price is accurate."** It means the average under your model is accurate. Model error is separate and usually larger.
- **"More paths is the way to more accuracy."** A control variate that follows the payoff closely can be worth a thousand times the paths, as in Step 8, and costs a few lines.
- **"Simulation is the general method, so use it for everything."** For a plain European call the formula is exact and instant. Simulate what has no formula, and keep the formula as your test.

## Try it yourself

{% include viz.html type="option-paths" %}

Each line is one simulated year of month-end prices. Green paths pay: the European call pays if the path ends above the strike, the Asian call if its average is above it. The right-hand scale shows the running estimate of the price with a bar of two standard errors each way, and for the European call the exact price as a green line.

1. Press **One path** ten times. For each, say before reading the caption whether the contract pays. (With seed 1 nine of the ten do. That is luck: in the long run it is 56%. So the estimate stands at 18.80, far above the exact 10.45, and its error bar is long.)
2. Press **Start over**, **100 paths**, then **10,000 paths**. How does the error bar change? Does it cover the exact price? (From ±3.01 to ±0.30, a tenth for a hundred times the paths. The bar is now shorter than the dot on it, so read the number. Both bars cover 10.45.)
3. Raise the **Volatility** to 40% and run 10,000 paths. What happens to the price, and why does a contract that cannot lose gain from more uncertainty? (It rises from 10.45 to 18.02. Larger rises pay more, and larger falls still cost nothing. Fewer paths pay, 47% in place of 56%, but those pay far more.)
4. Put the **Volatility** back to 20%, set the **Strike** to 130 and run 10,000 paths. What share of paths pay anything? What happens to the size of the error bar relative to the price? (About 12% pay. The bar is ±0.13 on a price of 1.64, which is 8%. At strike 100 it was 3%. The fewer paths carry the answer, the noisier it is.)
5. Switch the **Contract** to the Asian call with the same settings. Is it cheaper or dearer than the European call? Why? (Much cheaper: 0.17 in place of 1.64, and at strike 100 6.14 in place of 10.45. An average of twelve prices moves less than the last of them, so it seldom gets far above the strike.)

## Build it by hand

**What you will have at the end.** A path simulator, the Black–Scholes and geometric-Asian formulas as yardsticks, a Monte Carlo pricer with error bars, a hedging simulator that tests risk-neutral pricing, an Asian option priced with antithetic pairs and a control variate, delta by four estimators, and a jump model that shows model risk.

**Before you start.** The stepping recipe from [Simulating Processes over Time](/ai/monte-carlo/simulating-processes/), control variates from [Variance Reduction](/ai/monte-carlo/variance-reduction/), and the three gradient estimators from [Gradients Through Randomness](/ai/monte-carlo/monte-carlo-gradients/).

### Build 1: The price model

Every later build uses these imports and constants, which open the complete program.

```python
import math
from statistics import NormalDist

import numpy as np

N = NormalDist().cdf
normal_cdf = np.vectorize(N)                               # the same function, for arrays
S0, STRIKE, RATE, VOL, YEARS = 100.0, 100.0, 0.05, 0.20, 1.0
```

The functions below are handed a random generator, `rng`. Build 7 makes it, together with the discount factor.

```python
def price_paths(n: int, steps: int, rng, drift: float = RATE, vol: float = VOL, years: float = YEARS,
                s0: float = S0, z: np.ndarray | None = None) -> np.ndarray:
    """Simulated prices at `steps` equally spaced dates: a random walk in the logarithm of the price."""
    dt = years / steps
    z = rng.standard_normal((n, steps)) if z is None else z
    log_steps = (drift - 0.5 * vol ** 2) * dt + vol * math.sqrt(dt) * z
    return s0 * np.exp(np.cumsum(log_steps, axis=1))


def mean_and_error(values: np.ndarray) -> tuple[float, float]:
    return float(values.mean()), float(values.std(ddof=1) / math.sqrt(len(values)))
```

For this model the step from one date to the next is exact whatever its length, so twelve monthly steps are enough for a contract that looks only at month-end prices. Models with changing volatility need many small steps.

### Build 2: The yardsticks

```python
def black_scholes(s: float, k: float, r: float, vol: float, t: float) -> tuple[float, float]:
    """Exact price and delta of a European call under the model."""
    d1 = (math.log(s / k) + (r + 0.5 * vol ** 2) * t) / (vol * math.sqrt(t))
    d2 = d1 - vol * math.sqrt(t)
    return s * N(d1) - k * math.exp(-r * t) * N(d2), N(d1)


def geometric_asian(s: float, k: float, r: float, vol: float, t: float, m: int) -> float:
    """Exact price of a call on the geometric average of the price at m equally spaced dates."""
    mean = math.log(s) + (r - 0.5 * vol ** 2) * t * (m + 1) / (2 * m)      # of the log of the geometric average
    var = vol ** 2 * t * (m + 1) * (2 * m + 1) / (6 * m ** 2)
    sd = math.sqrt(var)
    d1 = (mean - math.log(k) + var) / sd
    return math.exp(-r * t) * (math.exp(mean + 0.5 * var) * N(d1) - k * N(d1 - sd))
```

`N` is the standard normal cumulative distribution: N(x) is the probability that a standard normal draw is below x.

Where the geometric-average formula comes from, in two lines. The log of the geometric average is the plain average of the m log prices, and an average of jointly normal quantities is normal. Its mean is ln S₀ + (r − ½σ²)T(m + 1)/(2m), because the dates are T/m, 2T/m, …, T and their average is T(m + 1)/(2m). Its variance is σ²T(m + 1)(2m + 1)/(6m²), because the log prices at two dates share all the randomness up to the earlier one. With a normal log, the call's price follows as in Black–Scholes.

### Build 3: The hedging test

```python
def hedging_result(n: int, rebalances: int, real_drift: float, rng) -> tuple[float, float]:
    """Sell one call at the model price, hedge it by trading the share, and report the final profit or loss."""
    dt = YEARS / rebalances
    prices = price_paths(n, rebalances, rng, drift=real_drift)
    premium, delta = black_scholes(S0, STRIKE, RATE, VOL, YEARS)
    shares = np.full(n, delta)
    cash = np.full(n, premium - delta * S0)                # received the premium, paid for the shares
    for i in range(rebalances - 1):
        s = prices[:, i]
        remaining = YEARS - (i + 1) * dt
        d1 = (np.log(s / STRIKE) + (RATE + 0.5 * VOL ** 2) * remaining) / (VOL * math.sqrt(remaining))
        new_shares = normal_cdf(d1)                        # the model's delta for the time that is left
        cash = cash * math.exp(RATE * dt) - (new_shares - shares) * s
        shares = new_shares
    final = prices[:, -1]
    result = cash * math.exp(RATE * dt) + shares * final - np.maximum(final - STRIKE, 0.0)
    return float(result.mean()), float(result.std())
```

The seller's books hold a number of shares and a cash balance. At each rebalancing date the cash earns interest, the model gives a new delta for the time remaining, and the difference in shares is bought or sold at the current price.

### Build 4: The Asian option, three ways

```python
def asian_call(n: int, m: int, rng) -> dict[str, tuple[float, float]]:
    """A call on the average of m monthly prices, three ways."""
    discount = math.exp(-RATE * YEARS)
    z = rng.standard_normal((n, m))
    paths = price_paths(n, m, rng, z=z)
    payoff = discount * np.maximum(paths.mean(axis=1) - STRIKE, 0.0)

    mirrored = price_paths(n, m, rng, z=-z)                # antithetic: the same shocks with the sign flipped
    pair = 0.5 * (payoff + discount * np.maximum(mirrored.mean(axis=1) - STRIKE, 0.0))

    geometric = np.exp(np.log(paths).mean(axis=1))        # control: the geometric average, whose price is known
    control = discount * np.maximum(geometric - STRIKE, 0.0)
    beta = np.cov(payoff, control)[0, 1] / control.var(ddof=1)
    adjusted = payoff - beta * (control - geometric_asian(S0, STRIKE, RATE, VOL, YEARS, m))
    return {"plain": mean_and_error(payoff), "antithetic pairs": mean_and_error(pair),
            "control variate": mean_and_error(adjusted),
            "_correlation": (float(np.corrcoef(payoff, control)[0, 1]), 0.0)}
```

`beta` is the control-variate coefficient, the slope of the arithmetic payoff against the geometric one, estimated from the same paths.

### Build 5: Delta

```python
def call_delta(n: int, rng) -> dict[str, tuple[float, float]]:
    """Sensitivity of the call's price to the share price today, four ways."""
    discount = math.exp(-RATE * YEARS)
    z = rng.standard_normal((n, 1))
    final = price_paths(n, 1, rng, z=z)[:, 0]
    payoff = discount * np.maximum(final - STRIKE, 0.0)
    h = 1.0
    up_same = discount * np.maximum(price_paths(n, 1, rng, s0=S0 + h, z=z)[:, 0] - STRIKE, 0.0)
    down_same = discount * np.maximum(price_paths(n, 1, rng, s0=S0 - h, z=z)[:, 0] - STRIKE, 0.0)
    up_fresh = discount * np.maximum(price_paths(n, 1, rng, s0=S0 + h)[:, 0] - STRIKE, 0.0)
    down_fresh = discount * np.maximum(price_paths(n, 1, rng, s0=S0 - h)[:, 0] - STRIKE, 0.0)
    fresh = (up_fresh.mean() - down_fresh.mean()) / (2 * h)
    fresh_error = math.sqrt(up_fresh.var() / n + down_fresh.var() / n) / (2 * h)
    return {
        "bump both ways, fresh random numbers": (float(fresh), fresh_error),
        "bump both ways, common random numbers": mean_and_error((up_same - down_same) / (2 * h)),
        "pathwise (reparameterisation)": mean_and_error(discount * (final > STRIKE) * final / S0),
        "likelihood ratio (score function)": mean_and_error(payoff * z[:, 0] / (S0 * VOL * math.sqrt(YEARS))),
    }
```

### Build 6: Jumps

```python
def jump_prices(n: int, rng, rate: float = 1.0, jump_mean: float = -0.10, jump_sd: float = 0.15) -> np.ndarray:
    """Prices after one year when occasional sudden jumps are added, keeping the same overall volatility."""
    calm_var = VOL ** 2 - rate * (jump_mean ** 2 + jump_sd ** 2)           # total variance of the log return stays VOL^2
    compensate = rate * (math.exp(jump_mean + 0.5 * jump_sd ** 2) - 1)      # keeps the average growth at the risk-free rate
    count = rng.poisson(rate * YEARS, n)
    jumps = jump_mean * count + jump_sd * np.sqrt(count) * rng.standard_normal(n)
    log_return = (RATE - compensate - 0.5 * calm_var) * YEARS + math.sqrt(calm_var * YEARS) * rng.standard_normal(n) + jumps
    return S0 * np.exp(log_return)
```

The number of jumps in a year is a Poisson draw. Each jump multiplies the price by the exponential of a normal draw. `calm_var` shrinks the ordinary volatility so that the total stays at 20%, and `compensate` adjusts the trend so that the average growth is still the risk-free rate.

### Build 7: Run it

```python
rng = np.random.default_rng(0)
discount = math.exp(-RATE * YEARS)


final = price_paths(1_000_000, 1, rng, drift=0.08)[:, 0]
print("share at 100, expected growth 8% a year, volatility 20%: price after one year, 1,000,000 simulations")
print(f"  average {final.mean():.2f} (theory {S0 * math.exp(0.08):.2f}); middle value {np.median(final):.2f};"
      f" 5th to 95th percentile {np.quantile(final, 0.05):.1f} to {np.quantile(final, 0.95):.1f}")
naive, naive_error = mean_and_error(discount * np.maximum(final - STRIKE, 0.0))
print(f"  discounted average payoff of the call in that world: {naive:.2f} +/- {naive_error:.3f} (Step 4: this is not its price)")
```

```python
exact, exact_delta = black_scholes(S0, STRIKE, RATE, VOL, YEARS)
print()
print(f"European call, strike 100, one year: exact price {exact:.4f}")
print("     paths    estimate    standard error    estimate - exact")
for n in (1_000, 10_000, 100_000, 1_000_000):
    final = price_paths(n, 1, rng)[:, 0]
    est, err = mean_and_error(discount * np.maximum(final - STRIKE, 0.0))
    print(f"{n:>10,}    {est:8.4f}    {err:8.4f}          {est - exact:+.4f}")
```

```python
print()
print("selling the call at the exact price and hedging it: profit or loss per contract, 20,000 simulated years")
print("the share's real growth    rebalanced    average, with its standard error    spread")
for real_drift in (0.15, -0.05):
    for rebalances, name in ((12, "monthly"), (52, "weekly"), (252, "daily")):
        avg, spread = hedging_result(20_000, rebalances, real_drift, rng)
        print(f"        {real_drift:+.0%}                {name:<10}  {avg:+.3f} +/- {spread / math.sqrt(20_000):.3f}                   {spread:.3f}")
final = price_paths(20_000, 1, rng, drift=0.15)[:, 0]
unhedged = exact * math.exp(RATE * YEARS) - np.maximum(final - STRIKE, 0.0)
print(f"        +15%                never       {unhedged.mean():+.3f} +/- {unhedged.std() / math.sqrt(20_000):.3f}                   {unhedged.std():.3f}")
```

```python
print()
print("Asian call on the average of 12 monthly prices, 100,000 paths")
results = asian_call(100_000, 12, rng)
base = results["plain"][1]
for name, (est, err) in results.items():
    if not name.startswith("_"):
        cost = 2 if name == "antithetic pairs" else 1          # a pair costs two paths
        print(f"  {name:<18} {est:.4f} +/- {err:.4f}    paths saved: a factor of {(base / err) ** 2 / cost:,.1f}")
print(f"  correlation between the payoff and its control: {results['_correlation'][0]:.5f}")
print(f"  exact price of the geometric-average call used as the control: {geometric_asian(S0, STRIKE, RATE, VOL, YEARS, 12):.4f}")
```

```python
print()
print(f"delta of the European call: exact {exact_delta:.4f}; 100,000 paths")
for name, (est, err) in call_delta(100_000, rng).items():
    print(f"  {name:<40} {est:.4f} +/- {err:.4f}")
```

```python
print()
print("same overall volatility, with and without sudden jumps; 2,000,000 simulations each")
smooth = price_paths(2_000_000, 1, rng)[:, 0]
jumpy = jump_prices(2_000_000, rng)
print(f"  spread of the yearly log return: smooth {np.log(smooth / S0).std():.3f}, with jumps {np.log(jumpy / S0).std():.3f}")
print(f"  chance of losing more than 40%:  smooth {np.mean(smooth < 60):.4%}, with jumps {np.mean(jumpy < 60):.4%}")
print("  contract                         smooth model    with jumps")
for name, payoff in (("call, strike 100", lambda s: np.maximum(s - 100, 0)), ("put, strike 100", lambda s: np.maximum(100 - s, 0)),
                     ("put, strike 70 (crash insurance)", lambda s: np.maximum(70 - s, 0))):
    print(f"  {name:<32} {discount * payoff(smooth).mean():8.3f}        {discount * payoff(jumpy).mean():8.3f}")
```

### Check it

Run the complete program. It prints:

```text
share at 100, expected growth 8% a year, volatility 20%: price after one year, 1,000,000 simulations
  average 108.35 (theory 108.33); middle value 106.20; 5th to 95th percentile 76.4 to 147.6
  discounted average payoff of the call in that world: 12.50 +/- 0.016 (Step 4: this is not its price)

European call, strike 100, one year: exact price 10.4506
     paths    estimate    standard error    estimate - exact
     1,000     10.3919      0.4818          -0.0587
    10,000     10.4699      0.1467          +0.0193
   100,000     10.4066      0.0465          -0.0440
 1,000,000     10.4450      0.0147          -0.0056

selling the call at the exact price and hedging it: profit or loss per contract, 20,000 simulated years
the share's real growth    rebalanced    average, with its standard error    spread
        +15%                monthly     -0.065 +/- 0.013                   1.840
        +15%                weekly      -0.013 +/- 0.006                   0.910
        +15%                daily       +0.002 +/- 0.003                   0.418
        -5%                monthly     -0.083 +/- 0.014                   1.935
        -5%                weekly      -0.004 +/- 0.007                   0.963
        -5%                daily       -0.006 +/- 0.003                   0.434
        +15%                never       -8.047 +/- 0.141                   19.956

Asian call on the average of 12 monthly prices, 100,000 paths
  plain              6.1619 +/- 0.0269    paths saved: a factor of 1.0
  antithetic pairs   6.1516 +/- 0.0132    paths saved: a factor of 2.1
  control variate    6.1579 +/- 0.0008    paths saved: a factor of 1,254.0
  correlation between the payoff and its control: 0.99960
  exact price of the geometric-average call used as the control: 5.9402

delta of the European call: exact 0.6368; 100,000 paths
  bump both ways, fresh random numbers     0.6707 +/- 0.0330
  bump both ways, common random numbers    0.6407 +/- 0.0018
  pathwise (reparameterisation)            0.6408 +/- 0.0018
  likelihood ratio (score function)        0.6390 +/- 0.0047

same overall volatility, with and without sudden jumps; 2,000,000 simulations each
  spread of the yearly log return: smooth 0.200, with jumps 0.200
  chance of losing more than 40%:  smooth 0.3374%, with jumps 1.6432%
  contract                         smooth model    with jumps
  call, strike 100                   10.459          10.119
  put, strike 100                     5.569           5.237
  put, strike 70 (crash insurance)    0.125           0.394
```

- The European estimates bracket 10.4506 within about two standard errors.
- The daily-hedged result averages zero under both growth rates.
- The control variate's standard error is more than thirty times smaller than the plain estimate's.
- Three of the four delta estimates agree with 0.6368 to two decimal places.

**Break it on purpose.** Price the European call with the share's real growth: in `main`, in the loop that prints the European table, change `price_paths(n, 1, rng)` to `price_paths(n, 1, rng, drift=0.08)`. A million paths give 12.47 with a standard error of 0.016. The simulation is working perfectly and the error bar is tiny. The answer is wrong by 2.02, more than a hundred standard errors, and the hedging table says what that mistake costs: anyone can manufacture this contract for 10.45, so a buyer at 12.47 hands the seller 2.02 for nothing. The error bar cannot see this mistake, because it measures noise and not which average you chose. One extra line can. Price the share itself on the same paths: `discount * final.mean()` must come out at today's 100, and here it is 103.05 with a standard error of 0.02. This is called a **martingale test**. Run it on every pricing simulation.

### Take it further

1. **Your turn.** A company will buy 1,000 barrels of oil at the end of each of the next six months and wants to cap its average cost at 80 a barrel. Oil is at 78 with volatility 35%, and the risk-free rate is 4%. Describe the contract that does this, how you would price it, what you would use as a control variate, and one way the model could mislead you. *Answer: an Asian call on the average of six month-end prices, strike 80, maturity half a year, bought on 6,000 barrels. Simulate six monthly steps with growth 4% and volatility 35%, average the six prices, take max(average − 80, 0), discount at 4% for half a year. Use the geometric-average call with the same strike as the control, with m = 6 and T = 0.5 in its formula. Oil prices jump on supply shocks and their volatility changes over time, so a constant-volatility model will underprice protection against a spike. (Commodity desks also use a growth rate derived from futures prices in place of r, a refinement of the same risk-neutral idea.)*
2. Verify **put-call parity** by simulation: the price of a call minus the price of a put with the same strike equals S₀ − K e^(−rT). Why does this hold whatever the model? (The difference is 4.88. On every path the call pays S − K more than the put, because one of the two pays nothing. So it is the price of the share less the discounted strike, in any model that gets the price of the share right. The table with jumps agrees: 10.119 − 5.237 = 4.882.)
3. Price a **barrier option**: a call that becomes worthless if the share ever closes below 85 on any of 252 trading days. Then price it with only 12 monthly checks, every 21st day of the same paths. Why do the answers differ? (About 10.03 with 252 checks and 10.24 with 12. Watched at every moment it would be 9.95. Between two checks a path can fall below 85 and come back unseen, so 12 checks knock out 28% of the paths and 252 checks 35%. With separate paths for the two prices, the noise of ±0.05 in each can hide the difference.)
4. Add the delta of the Asian option by the pathwise method. (0.595, ± 0.002 with 100,000 paths. On a path that pays it is the discount factor times average / S₀, on the others zero.)
5. In the hedging test, use a volatility of 20% to compute delta while the simulated share really has 30%. What happens to the seller's average result? This is what "selling volatility too cheaply" means. (A loss of about 3.9 per contract, in the rising world and in the falling one. At 30% the contract costs 14.23 to make, and it was sold for 10.45. With daily trades the seller loses in practically every year.)
6. Use [importance sampling](/ai/monte-carlo/importance-sampling/) to price the strike-70 put in the smooth model with 10,000 paths, by shifting the mean of Z downwards. (A shift of −2 puts the average draw at the strike. Each payoff is then multiplied by the weight e^(2Z + 2). The standard error falls from 0.010 to 0.0014, which would take fifty times the paths. The exact price is 0.1262.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
price of a contract by Monte Carlo
    for each of n paths:
        simulate the share price at the dates the contract looks at,
            log price steps = (r - vol^2 / 2) * dt + vol * sqrt(dt) * Z     (growth r, not the real growth)
        payoff = the contract's rule applied to the path
        value  = exp(-r * T) * payoff
    price = average of values;   error = their standard deviation / sqrt(n)

control variate
    control = discounted payoff of a similar contract with a known price, on the same paths
    beta    = covariance(value, control) / variance(control)
    price   = average of [ value - beta * (control - known price) ]

delta (pathwise)
    average of exp(-r * T) * [payoff is positive] * final price / starting price
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Pricing options by simulation: a European call, a hedging test, an Asian option with a control variate, and a Greek."""
import math
from statistics import NormalDist

import numpy as np

N = NormalDist().cdf
normal_cdf = np.vectorize(N)                               # the same function, for arrays
S0, STRIKE, RATE, VOL, YEARS = 100.0, 100.0, 0.05, 0.20, 1.0

def price_paths(n: int, steps: int, rng, drift: float = RATE, vol: float = VOL, years: float = YEARS,
                s0: float = S0, z: np.ndarray | None = None) -> np.ndarray:
    """Simulated prices at `steps` equally spaced dates: a random walk in the logarithm of the price."""
    dt = years / steps
    z = rng.standard_normal((n, steps)) if z is None else z
    log_steps = (drift - 0.5 * vol ** 2) * dt + vol * math.sqrt(dt) * z
    return s0 * np.exp(np.cumsum(log_steps, axis=1))


def mean_and_error(values: np.ndarray) -> tuple[float, float]:
    return float(values.mean()), float(values.std(ddof=1) / math.sqrt(len(values)))

def black_scholes(s: float, k: float, r: float, vol: float, t: float) -> tuple[float, float]:
    """Exact price and delta of a European call under the model."""
    d1 = (math.log(s / k) + (r + 0.5 * vol ** 2) * t) / (vol * math.sqrt(t))
    d2 = d1 - vol * math.sqrt(t)
    return s * N(d1) - k * math.exp(-r * t) * N(d2), N(d1)


def geometric_asian(s: float, k: float, r: float, vol: float, t: float, m: int) -> float:
    """Exact price of a call on the geometric average of the price at m equally spaced dates."""
    mean = math.log(s) + (r - 0.5 * vol ** 2) * t * (m + 1) / (2 * m)      # of the log of the geometric average
    var = vol ** 2 * t * (m + 1) * (2 * m + 1) / (6 * m ** 2)
    sd = math.sqrt(var)
    d1 = (mean - math.log(k) + var) / sd
    return math.exp(-r * t) * (math.exp(mean + 0.5 * var) * N(d1) - k * N(d1 - sd))

def hedging_result(n: int, rebalances: int, real_drift: float, rng) -> tuple[float, float]:
    """Sell one call at the model price, hedge it by trading the share, and report the final profit or loss."""
    dt = YEARS / rebalances
    prices = price_paths(n, rebalances, rng, drift=real_drift)
    premium, delta = black_scholes(S0, STRIKE, RATE, VOL, YEARS)
    shares = np.full(n, delta)
    cash = np.full(n, premium - delta * S0)                # received the premium, paid for the shares
    for i in range(rebalances - 1):
        s = prices[:, i]
        remaining = YEARS - (i + 1) * dt
        d1 = (np.log(s / STRIKE) + (RATE + 0.5 * VOL ** 2) * remaining) / (VOL * math.sqrt(remaining))
        new_shares = normal_cdf(d1)                        # the model's delta for the time that is left
        cash = cash * math.exp(RATE * dt) - (new_shares - shares) * s
        shares = new_shares
    final = prices[:, -1]
    result = cash * math.exp(RATE * dt) + shares * final - np.maximum(final - STRIKE, 0.0)
    return float(result.mean()), float(result.std())


def asian_call(n: int, m: int, rng) -> dict[str, tuple[float, float]]:
    """A call on the average of m monthly prices, three ways."""
    discount = math.exp(-RATE * YEARS)
    z = rng.standard_normal((n, m))
    paths = price_paths(n, m, rng, z=z)
    payoff = discount * np.maximum(paths.mean(axis=1) - STRIKE, 0.0)

    mirrored = price_paths(n, m, rng, z=-z)                # antithetic: the same shocks with the sign flipped
    pair = 0.5 * (payoff + discount * np.maximum(mirrored.mean(axis=1) - STRIKE, 0.0))

    geometric = np.exp(np.log(paths).mean(axis=1))        # control: the geometric average, whose price is known
    control = discount * np.maximum(geometric - STRIKE, 0.0)
    beta = np.cov(payoff, control)[0, 1] / control.var(ddof=1)
    adjusted = payoff - beta * (control - geometric_asian(S0, STRIKE, RATE, VOL, YEARS, m))
    return {"plain": mean_and_error(payoff), "antithetic pairs": mean_and_error(pair),
            "control variate": mean_and_error(adjusted),
            "_correlation": (float(np.corrcoef(payoff, control)[0, 1]), 0.0)}

def call_delta(n: int, rng) -> dict[str, tuple[float, float]]:
    """Sensitivity of the call's price to the share price today, four ways."""
    discount = math.exp(-RATE * YEARS)
    z = rng.standard_normal((n, 1))
    final = price_paths(n, 1, rng, z=z)[:, 0]
    payoff = discount * np.maximum(final - STRIKE, 0.0)
    h = 1.0
    up_same = discount * np.maximum(price_paths(n, 1, rng, s0=S0 + h, z=z)[:, 0] - STRIKE, 0.0)
    down_same = discount * np.maximum(price_paths(n, 1, rng, s0=S0 - h, z=z)[:, 0] - STRIKE, 0.0)
    up_fresh = discount * np.maximum(price_paths(n, 1, rng, s0=S0 + h)[:, 0] - STRIKE, 0.0)
    down_fresh = discount * np.maximum(price_paths(n, 1, rng, s0=S0 - h)[:, 0] - STRIKE, 0.0)
    fresh = (up_fresh.mean() - down_fresh.mean()) / (2 * h)
    fresh_error = math.sqrt(up_fresh.var() / n + down_fresh.var() / n) / (2 * h)
    return {
        "bump both ways, fresh random numbers": (float(fresh), fresh_error),
        "bump both ways, common random numbers": mean_and_error((up_same - down_same) / (2 * h)),
        "pathwise (reparameterisation)": mean_and_error(discount * (final > STRIKE) * final / S0),
        "likelihood ratio (score function)": mean_and_error(payoff * z[:, 0] / (S0 * VOL * math.sqrt(YEARS))),
    }

def jump_prices(n: int, rng, rate: float = 1.0, jump_mean: float = -0.10, jump_sd: float = 0.15) -> np.ndarray:
    """Prices after one year when occasional sudden jumps are added, keeping the same overall volatility."""
    calm_var = VOL ** 2 - rate * (jump_mean ** 2 + jump_sd ** 2)           # total variance of the log return stays VOL^2
    compensate = rate * (math.exp(jump_mean + 0.5 * jump_sd ** 2) - 1)      # keeps the average growth at the risk-free rate
    count = rng.poisson(rate * YEARS, n)
    jumps = jump_mean * count + jump_sd * np.sqrt(count) * rng.standard_normal(n)
    log_return = (RATE - compensate - 0.5 * calm_var) * YEARS + math.sqrt(calm_var * YEARS) * rng.standard_normal(n) + jumps
    return S0 * np.exp(log_return)


def main() -> None:
    rng = np.random.default_rng(0)
    discount = math.exp(-RATE * YEARS)

    final = price_paths(1_000_000, 1, rng, drift=0.08)[:, 0]
    print("share at 100, expected growth 8% a year, volatility 20%: price after one year, 1,000,000 simulations")
    print(f"  average {final.mean():.2f} (theory {S0 * math.exp(0.08):.2f}); middle value {np.median(final):.2f};"
          f" 5th to 95th percentile {np.quantile(final, 0.05):.1f} to {np.quantile(final, 0.95):.1f}")
    naive, naive_error = mean_and_error(discount * np.maximum(final - STRIKE, 0.0))
    print(f"  discounted average payoff of the call in that world: {naive:.2f} +/- {naive_error:.3f} (Step 4: this is not its price)")

    exact, exact_delta = black_scholes(S0, STRIKE, RATE, VOL, YEARS)
    print()
    print(f"European call, strike 100, one year: exact price {exact:.4f}")
    print("     paths    estimate    standard error    estimate - exact")
    for n in (1_000, 10_000, 100_000, 1_000_000):
        final = price_paths(n, 1, rng)[:, 0]
        est, err = mean_and_error(discount * np.maximum(final - STRIKE, 0.0))
        print(f"{n:>10,}    {est:8.4f}    {err:8.4f}          {est - exact:+.4f}")

    print()
    print("selling the call at the exact price and hedging it: profit or loss per contract, 20,000 simulated years")
    print("the share's real growth    rebalanced    average, with its standard error    spread")
    for real_drift in (0.15, -0.05):
        for rebalances, name in ((12, "monthly"), (52, "weekly"), (252, "daily")):
            avg, spread = hedging_result(20_000, rebalances, real_drift, rng)
            print(f"        {real_drift:+.0%}                {name:<10}  {avg:+.3f} +/- {spread / math.sqrt(20_000):.3f}                   {spread:.3f}")
    final = price_paths(20_000, 1, rng, drift=0.15)[:, 0]
    unhedged = exact * math.exp(RATE * YEARS) - np.maximum(final - STRIKE, 0.0)
    print(f"        +15%                never       {unhedged.mean():+.3f} +/- {unhedged.std() / math.sqrt(20_000):.3f}                   {unhedged.std():.3f}")

    print()
    print("Asian call on the average of 12 monthly prices, 100,000 paths")
    results = asian_call(100_000, 12, rng)
    base = results["plain"][1]
    for name, (est, err) in results.items():
        if not name.startswith("_"):
            cost = 2 if name == "antithetic pairs" else 1          # a pair costs two paths
            print(f"  {name:<18} {est:.4f} +/- {err:.4f}    paths saved: a factor of {(base / err) ** 2 / cost:,.1f}")
    print(f"  correlation between the payoff and its control: {results['_correlation'][0]:.5f}")
    print(f"  exact price of the geometric-average call used as the control: {geometric_asian(S0, STRIKE, RATE, VOL, YEARS, 12):.4f}")

    print()
    print(f"delta of the European call: exact {exact_delta:.4f}; 100,000 paths")
    for name, (est, err) in call_delta(100_000, rng).items():
        print(f"  {name:<40} {est:.4f} +/- {err:.4f}")

    print()
    print("same overall volatility, with and without sudden jumps; 2,000,000 simulations each")
    smooth = price_paths(2_000_000, 1, rng)[:, 0]
    jumpy = jump_prices(2_000_000, rng)
    print(f"  spread of the yearly log return: smooth {np.log(smooth / S0).std():.3f}, with jumps {np.log(jumpy / S0).std():.3f}")
    print(f"  chance of losing more than 40%:  smooth {np.mean(smooth < 60):.4%}, with jumps {np.mean(jumpy < 60):.4%}")
    print("  contract                         smooth model    with jumps")
    for name, payoff in (("call, strike 100", lambda s: np.maximum(s - 100, 0)), ("put, strike 100", lambda s: np.maximum(100 - s, 0)),
                         ("put, strike 70 (crash insurance)", lambda s: np.maximum(70 - s, 0))):
        print(f"  {name:<32} {discount * payoff(smooth).mean():8.3f}        {discount * payoff(jumpy).mean():8.3f}")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Derivatives desks.** Path-dependent and multi-asset contracts are priced by simulation, and their Greeks by adjoint differentiation of the same simulation, usually on GPUs.
- **Counterparty risk.** Banks simulate every contract they hold with a counterparty over its remaining life, thousands of scenarios across hundreds of dates, to price the chance that the counterparty defaults while owing them money. These valuation adjustments are among the largest Monte Carlo computations run anywhere.
- **Insurance.** Variable annuities carry guarantees that are long-dated options on investment funds, and are valued and hedged by the same methods.
- **Corporate finance.** "Real options", such as the right to expand a mine or abandon a project, are valued as options on an uncertain cash flow.
- **Employee stock options.** Accounting standards require companies to report their cost, and awards that depend on a target for the share price, or on beating the shares of rivals, are valued by simulation.

### The papers

{% include paper.html id="black-scholes-1973" %}

{% include paper.html id="boyle-1977" %}

{% include paper.html id="kemna-vorst-1990" %}

For a full treatment, Paul Glasserman's book *Monte Carlo Methods in Financial Engineering* (2003) is the standard reference and covers every technique in this project and the next.

## Limits

- **The model is the main source of error.** Constant volatility and normal log returns are convenient and false. Real desks use models with changing volatility and jumps, calibrated to market prices.
- **Hedging is imperfect.** Trading is not continuous, it costs money, and in a crash the share cannot be traded at the price the model assumes. The price is the cost of the hedge only to the extent the hedge can be carried out.
- **Convergence is slow without help.** One more digit costs a hundred times the paths. Variance reduction and [quasi-Monte Carlo](/ai/monte-carlo/quasi-monte-carlo/) are part of every serious pricer.
- **Early exercise does not fit.** An option the holder may use at any time needs a decision at every date, which a single forward simulation cannot make. That is the next project.
- **This is a teaching model.** It leaves out dividends, transaction costs, funding and credit, each of which moves real prices. Nothing here is investment advice.

## Check yourself

<details class="check">
<summary>A call has strike 50. What does it pay if the share ends at 62? At 45?</summary>
<p>12, and nothing. The payoff is max(S − K, 0): the holder buys at 50 only when that is below the market price.</p>
</details>

<details class="check">
<summary>A share is at 50 and will be at 60 or 45 in one period, with no interest. What is a call with strike 50 worth?</summary>
<p>The risk-neutral probability q of the rise solves 60q + 45(1 − q) = 50, so q = 1/3. The call pays 10 on the rise, so it is worth 10/3 = 3.33. Check by hedging: hold a shares and borrow b, with 60a − b = 10 and 45a − b = 0, so a = 2/3 and b = 30. That position (shares worth 40 or 30, less the 30 owed) pays 10 or 0 and costs 33.33 − 30 = 3.33.</p>
</details>

<details class="check">
<summary>Why does the share's real expected growth not affect the option's price?</summary>
<p>Because the option's payoff can be reproduced by trading the share and cash, at a cost that does not depend on the probabilities of the outcomes. The price must equal that cost. The hedging table shows it: the hedged result is zero whether the share grows at 15% or falls at 5%.</p>
</details>

<details class="check">
<summary>Why is the geometric-average Asian call such a good control variate for the arithmetic one?</summary>
<p>On every path the two averages are nearly equal, so the payoffs have a correlation of 0.9996, and the geometric one has an exact formula. The error of its simulated mean, which is known exactly, predicts almost all of the error in the arithmetic one's.</p>
</details>

<details class="check">
<summary>The bump-and-revalue delta had an error of 0.033 with fresh random numbers and 0.0018 with common ones. Why?</summary>
<p>With fresh numbers the two prices have independent sampling errors, and their difference is divided by a small bump. With common numbers both prices are computed on the same paths, their errors are almost identical and cancel in the difference, leaving only the effect of the bump.</p>
</details>

<details class="check">
<summary>A simulated price has a standard error of 0.01. What does that tell you, and what does it not?</summary>
<p>That the average under the simulated model is known to about 0.01. It says nothing about whether the model is right. With jumps of the same overall volatility, the crash-insurance put was worth three times as much.</p>
</details>
