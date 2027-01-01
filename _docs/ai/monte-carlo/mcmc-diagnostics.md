---
title: "Is the Chain Working?"
description: "A Markov chain sampler always returns numbers, and wrong numbers look exactly like right ones. Learn the four checks every run needs: read the trace, measure how correlated the draws are, put an error bar on the estimate, and compare several chains with R-hat. Compute each by hand, and learn what none of them can see."
level: Intermediate
time: 25 min
math: true
prereqs:
  - /ai/monte-carlo/metropolis-hastings/
  - /ai/math/joint-distributions/
  - /ai/monte-carlo/simulating-processes/
  - /ai/monte-carlo/error-and-sample-size/
next:
  - /ai/monte-carlo/gibbs-sampling/
papers:
  - gelman-1992
  - vehtari-2021
---

## The problem

Here are three results from the sampler on the last page. Each is the mean of 8,000 values.

| run | estimate |
| --- | --- |
| A | 0.669 |
| B | 0.736 |
| C | 0.150 |

One is right to two decimal places. One is off by 0.07 because the chain had not moved far enough. One is wrong by a factor of nearly three because the chain missed more than a third of the distribution. From the estimates alone you cannot tell which is which. None of the runs raised an error. Each printed a tidy number.

With plain Monte Carlo, independent draws came with a guarantee: the error shrinks like 1/√N, and the standard error measures it. A Markov chain gives up that guarantee in exchange for being able to sample at all. Its draws are correlated, it starts somewhere arbitrary, and the theorem that says it converges holds only as the number of steps goes to infinity.

So the question for this page: **how do you tell, from a sampler's output alone, whether the run can be trusted and how accurate its answers are?**

## Building the idea

### Step 1: Look at the trace

The first check costs nothing. Plot the chain's value against the step number. This is a **trace plot**.

- A healthy chain looks like noise around a level: a fuzzy horizontal band, with no visible trend and no long flat stretches. People call it a "hairy caterpillar".
- A chain that is **drifting**, upward or downward over the whole run, has not finished arriving.
- A chain that **wanders slowly**, in long smooth waves, is moving in steps too small to cover the distribution.
- A chain with **flat stretches** is rejecting most of its proposals.

The trace catches gross problems in a second. It cannot measure anything, and a chain that is stuck in one region looks healthy. The remaining steps supply numbers.

### Step 2: How correlated are the draws?

Take a healthy chain: the coin posterior with a step of 0.3. Each value is the previous one or a nudge away from it, so neighbouring values are alike. Measure how alike with the **autocorrelation**: the [correlation](/ai/math/joint-distributions/) between the chain and a copy of itself shifted by k steps.

```text
autocorrelation at lags 1, 2, 5, 10, 20: 0.63 0.40 0.11 0.03 0.00
```

Values one step apart have a correlation of 0.63. Five steps apart, 0.11. By twenty steps the chain has forgotten where it was.

Now add up the damage. If the autocorrelations at lags 1, 2, 3, ... are ρ₁, ρ₂, ρ₃, ..., then the chain's mean has the variance that N/τ independent draws would have, where

$$\tau = 1 + 2(\rho_1 + \rho_2 + \rho_3 + \cdots)$$

The formula comes from the rule for the variance of a sum in [Two Variables Together](/ai/math/joint-distributions/): every pair of draws k steps apart adds twice its covariance. τ is the **autocorrelation time**: the number of steps the chain needs to produce the equivalent of one independent draw. The **effective sample size** is

$$\text{ESS} = \frac{N}{\tau}$$

```text
20,000 steps are worth 4,127 independent draws: one per 4.8 steps
```

Twenty thousand steps are worth about four thousand independent draws. This chain is five times less efficient than independent sampling would be, which for a Markov chain is very good.

This is the same question the effective sample size of [Importance Sampling](/ai/monte-carlo/importance-sampling/) answered: how many independent, equally weighted draws is this sample worth? There it was computed from weights, and here from autocorrelation. One more thing follows from the formula. If neighbouring draws are *negatively* correlated, τ is below 1 and the ESS exceeds N. The sampler of the page after next produces such draws.

One practical wrinkle: autocorrelations at large lags are nearly all noise, and adding thousands of noisy terms would wreck the sum. The standard fix, due to Charles Geyer, is to add the lags in pairs (0 and 1, then 2 and 3, and so on, where lag 0 is the chain's correlation with itself, which is 1) and stop at the first pair whose sum is negative.

### Step 3: An error bar for the estimate

With the effective sample size in hand, the standard error formula from [How Wrong Is the Estimate](/ai/monte-carlo/error-and-sample-size/) works again, with ESS in place of N:

$$\text{MCSE} = \frac{\text{standard deviation of the draws}}{\sqrt{\text{ESS}}}$$

This is the **Monte Carlo standard error**: how far the chain's estimate of the posterior mean is likely to be from the true posterior mean.

```text
posterior mean 0.6671, Monte Carlo standard error 0.0020 (ignoring the correlation it would be 0.0009)
```

The estimate is 0.6671 ± 0.0020. Had you ignored the correlation and divided by √N, you would have claimed ± 0.0009 and been overconfident by a factor of two.

Is the formula honest? Test it the usual way, by repetition.

```text
check on 400 separate chains of 5,000: their means really vary by 0.0037; the error bar claimed, on average, 0.0040
```

Four hundred separate chains produce means that really vary by 0.0037. The error bar computed from inside a single chain claims 0.0040 on average. One chain can estimate its own error, when it is healthy.

Do not confuse the two kinds of uncertainty. The **posterior standard deviation** (here 0.13) says how uncertain you are about the unknown rate, given ten data points. More sampling will not change it. The **MCSE** (0.002) says how accurately the sampler has computed the posterior mean. More sampling shrinks it. Once the MCSE is a few percent of the posterior standard deviation, further sampling is wasted effort: an ESS of 400 already gives an MCSE of 5% of the posterior standard deviation.

### Step 4: One chain cannot see what it has missed

Everything so far was computed from inside one chain, and so describes only the region that chain has visited. Consider a target with two narrow peaks, at 0.15 and 0.85, and a sampler whose steps are too short to cross the valley. A chain that starts near 0.15 stays there. Its trace is a perfect caterpillar. Its autocorrelations die quickly. Its ESS is large and its error bar is tiny. It is missing 37.5% of the distribution, and its estimate of the mean is 0.15 when the truth is 0.41.

The only defence is a second opinion. **Run several chains from starting points spread widely across the plausible range.** If the sampler works, all of them reach the same distribution and become indistinguishable. If they settle in different places, something is wrong, and now you can see it.

The comparison is made by a number called **R-hat** (written R̂), introduced by Andrew Gelman and Donald Rubin in 1992. The logic uses only variances.

- **Within-chain variance, W.** Compute the variance of each chain separately, and average. This is how wide each chain thinks the distribution is.
- **Between-chain variance.** Compute each chain's mean, and take the variance of those means. This is how much the chains disagree about where the distribution is.
- **Pooled variance.** W plus the between-chain variance: how wide the distribution looks when all chains are thrown together.

$$\hat{R} = \sqrt{\frac{\text{pooled variance}}{W}}$$

If the chains agree, their means are nearly equal, the between-chain variance is negligible, and R̂ is 1. If they sit in different places, the pooled spread is larger than any single chain's and R̂ exceeds 1. An R̂ of 1.5 says the pooled distribution is 50% wider than a typical chain believes: each chain has seen only part of it.

One refinement is universal. Cut every chain in half and treat the halves as separate chains. This is **split R-hat**, and it also catches a single chain that is still drifting, because its first half and second half then disagree.

### Step 5: Four situations

Four chains, 3,000 steps each, the first 1,000 discarded.

```text
healthy (step 0.3)                 R-hat  1.00  rank R-hat  1.00  ESS  1,586 of 8,000  mean 0.669 +/- 0.006  (truth 0.667)
step too small (0.01)              R-hat  1.25  rank R-hat  1.25  ESS     34 of 8,000  mean 0.736 +/- 0.034  (truth 0.667)
two peaks, starts spread out       R-hat 12.68  rank R-hat  1.74  ESS  1,762 of 8,000  mean 0.500 +/- 0.017  (truth 0.412)
two peaks, all started at 0.15     R-hat  1.00  rank R-hat  1.00  ESS  1,778 of 8,000  mean 0.150 +/- 0.001  (truth 0.412)
```

The ± in this table is two Monte Carlo standard errors.

**Healthy.** R̂ is 1.00, the ESS is about 1,600 and the estimate is within its error bar of the truth. This is run A.

**Step too small.** R̂ is 1.25 and the ESS is 34 out of 8,000 draws. The four chains have not yet travelled from their starting points to a common distribution, and the estimate, 0.736, is off by more than its claimed error. This is run B. Both numbers flag it.

**Two peaks, starts spread out.** R̂ is 12.7. Two chains settled on each peak, and the spread between them dwarfs the spread within any one. The estimate is wrong, and you know it. Notice that the ESS column says 1,762, which looks fine: it is computed inside each chain and cannot see the disagreement. That is why **R̂ is read first**, and the ESS is believed only when R̂ passes. (Libraries use a combined formula for ESS that collapses when the chains disagree.) The rank version of R̂, explained in the next step, reads 1.74 where the plain version reads 12.7: converting to ranks squeezes two far-apart peaks onto one bell curve, so it cannot grow as large. Both are far above 1.01, which is all that matters.

**Two peaks, all chains started at 0.15.** R̂ is 1.00, the ESS is 1,778, the error bar is ± 0.001, and the estimate is 0.150 against a truth of 0.41. This is run C. **Every diagnostic passes and the answer is wrong.** All four chains made the same mistake, so they agree. The diagnostics compare chains with each other. They have no access to the truth.

That last row is the most important fact on the page. Diagnostics can prove that a run has failed. They cannot prove that it has succeeded. Spreading the starting points widely is what gives them the chance to catch a missed region, and it is not optional.

### Step 6: The thresholds, old and new

How close to 1 must R̂ be? For decades the rule of thumb was 1.1. Watch what that rule accepts, on a slow chain run for increasing lengths.

```text
steps kept   R-hat   ESS    (step 0.02, starts spread out)
       500    1.68     27
     2,000    1.05     40
    10,000    1.04    190
    40,000    1.01    803
```

At 2,000 steps R̂ is 1.05, comfortably under 1.1, and the effective sample size is 40. A run that passes the old rule is worth forty draws. Only the last row also meets the limits below: its R̂ is 1.006, rounded to 1.01 in the table.

The current standard comes from a 2021 paper by Vehtari, Gelman, Simpson, Carpenter and Bürkner, and it is what Stan reports by default, as does ArviZ, the diagnostics library used with PyMC and NumPyro:

- at least **four chains**, from dispersed starts
- **R̂ below 1.01**
- **effective sample size above 400** (100 per chain)

The paper also changed how R̂ is computed. Before the calculation, every draw is replaced by its rank among all the draws, converted to a bell-curve score. This is **rank normalisation**, and it stops a few extreme values in a heavy-tailed posterior from dominating the variances. It is the "rank R-hat" column above. R̂ compares means, so it does not see chains with the same centre and different widths. Libraries therefore compute it a second time, on each draw's distance from the median, and report the larger of the two values (Exercise 2). Libraries report two effective sample sizes, **bulk ESS** for the centre of the distribution and **tail ESS** for the 5% and 95% points, since a chain can know the centre well and the ends of the interval badly.

### Step 7: Thinning does not help

A persistent habit is to keep only every tenth draw, "to remove the autocorrelation". It does remove autocorrelation. It also throws away nine tenths of the information.

```text
error of the mean over 400 chains: all 5,000 values 0.0037; every tenth value 0.0057
```

Across 400 chains, the mean of all 5,000 values has an error of 0.0037. The mean of every tenth value has an error of 0.0057. Correlated draws are worth less than independent ones, but they are not worth nothing, and discarding them never makes an estimate better.

Thin only for a practical reason: the draws do not fit in memory, or each one feeds an expensive later computation. Then thin to roughly one draw per autocorrelation time.

### Step 8: The checklist

For every run of a Markov chain sampler:

1. **Run at least four chains** from starting points spread wider than you believe the posterior to be.
2. **Discard the warm-up.** Half of each chain is a safe default.
3. **Look at the traces** overlaid on one plot. The chains should be impossible to tell apart.
4. **Check R̂ < 1.01 for every unknown**, not just the one you care about. One unconverged unknown can mean the whole chain is in the wrong place.
5. **Check ESS > 400**, bulk and tail.
6. **Report the MCSE** with any number you quote, and do not print more digits than it supports.
7. **Test the sampler on a problem with a known answer** before trusting it on one without.

If a check fails, more steps is the first remedy and often the wrong one. An R̂ that will not come down usually means the *model* has a problem: unknowns the data cannot pin down, a posterior with several peaks, or a geometry the sampler cannot handle. The fix is then a better parameterisation or a better sampler, the subject of the next two pages.

## What people get wrong

- **"R-hat is 1.00, so the chains have converged."** It means the chains agree with each other. If they all missed the same region, they agree about the wrong answer.
- **"One long chain is as good as four shorter ones."** For the effective sample size, yes. For detecting a missed peak or a sampler that depends on its start, one chain gives no evidence at all.
- **"The effective sample size is the number of draws."** It is the number of draws divided by the autocorrelation time, and it can be a hundred times smaller.
- **"Thinning improves the estimate."** It reduces storage. The estimate from all draws is always at least as accurate.
- **"R-hat below 1.1 is fine."** That threshold became customary in the 1990s and passes runs with a few dozen effective draws. Use 1.01.
- **"The posterior standard deviation is the error of my estimate."** It is your uncertainty about the unknown. The sampler's own error is the MCSE, and it is the one that more sampling reduces.

## Try it yourself

{% include viz.html type="chain-diagnostics" %}

Four chains in four colours, on one target. On the right, each chain's mean (dot) and spread (bar): R-hat compares the gaps between the dots with the lengths of the bars.

1. With the **Healthy** situation, press **Run 200 steps** a few times, then **Run 2,000 steps**. Watch R-hat fall towards 1.00 and the four bars line up.
2. Choose **Steps far too small** and run 2,000 steps. The traces are smooth wandering lines. How many thousand steps does it take for both checks to pass? (With seed 3, 54,000 steps per chain, which is 27 presses. Half of them are discarded.)
3. Choose **Two peaks, chains started apart** and run 2,000 steps. Look at the bars on the right. Will more steps fix it? (No. The valley between the peaks is practically empty, no chain crosses it, and R-hat stays near 12.7.)
4. Choose **Two peaks, chains started together** and run 2,000 steps. Read the diagnostics, then read the estimate against the truth. (R-hat is 1.007 and the effective sample size 1,010, so both pass. The estimate is 0.151 and the truth 0.412.)
5. Go back to **Healthy** and set **Warm-up** to **Keep everything**. Run 200 steps. What does keeping the first steps do to R-hat, and why? (Next to nothing: with seed 3 it is 1.017 in place of 1.015. With a step of 0.3 these chains reach the bulk within ten steps, so there is hardly anything to discard. A warm-up matters for chains that are slow or start far away, like the one that started at 30 on the last page.)

## Build it by hand

**What you will have at the end.** A sampler that runs many chains at once, and functions for autocorrelation, effective sample size, split R-hat and rank normalisation, tested on four situations including one that fools them.

**Before you start.** The Metropolis sampler from [the last page](/ai/monte-carlo/metropolis-hastings/), and correlation from [Two Variables Together](/ai/math/joint-distributions/).

### Build 1: Many chains at once

```python
def run_chains(log_target, starts, step: float, steps: int, rng: np.random.Generator) -> np.ndarray:
    """Random-walk Metropolis for several chains at once. Returns an array of shape (chains, steps)."""
    x = np.array(starts, dtype=float)
    log_p = log_target(x)
    out = np.empty((len(x), steps))
    for t in range(steps):
        proposal = x + step * rng.normal(size=x.shape)
        log_p_new = log_target(proposal)
        accept = np.log(rng.random(x.shape)) < log_p_new - log_p
        x = np.where(accept, proposal, x)
        log_p = np.where(accept, log_p_new, log_p)
        out[:, t] = x
    return out
```

The same algorithm as before, with the current values of all chains held in one array so that each step is a few NumPy operations. `np.where(accept, proposal, x)` moves the chains whose proposals were accepted and leaves the rest.

```python
def log_coin(theta: np.ndarray) -> np.ndarray:
    """Log of theta^7 (1 - theta)^3, the coin posterior. Mean 2/3."""
    inside = (theta > 0) & (theta < 1)
    safe = np.where(inside, theta, 0.5)
    return np.where(inside, 7 * np.log(safe) + 3 * np.log(1 - safe), -np.inf)


def log_two_peaks(x: np.ndarray) -> np.ndarray:
    """Two narrow bell curves at 0.15 and 0.85, the first holding 62.5% of the probability. Mean 0.4125."""
    return np.logaddexp(-0.5 * ((x - 0.15) / 0.03) ** 2, np.log(0.6) - 0.5 * ((x - 0.85) / 0.03) ** 2)
```

`np.logaddexp(a, b)` computes log(eᵃ + eᵇ) without overflow: the log of a sum of two bell curves.

### Build 2: Autocorrelation and effective sample size

```python
def autocorrelation(x: np.ndarray, lag: int) -> float:
    """Correlation between the chain and itself shifted by `lag` steps."""
    centred = x - x.mean()
    return float(centred[: len(x) - lag] @ centred[lag:] / (centred @ centred))


def effective_size(x: np.ndarray) -> float:
    """Chain length over autocorrelation time. Lags are added in pairs (0 and 1, 2 and 3, ...) until a pair is negative."""
    total, lag = 0.0, 0
    while lag + 1 < len(x):
        pair = autocorrelation(x, lag) + autocorrelation(x, lag + 1)
        if pair < 0:
            break
        total += pair
        lag += 2
    tau = max(2 * total - 1, 1 / np.log10(len(x)))      # tau = 1 + 2 * (lags 1, 2, ...); the floor caps the answer at n log10(n)
    return len(x) / tau
```

```python
rng = np.random.default_rng(0)

chain = run_chains(log_coin, [0.5], 0.3, 20_000, rng)[0]
print("autocorrelation at lags 1, 2, 5, 10, 20:", " ".join(f"{autocorrelation(chain, k):.2f}" for k in (1, 2, 5, 10, 20)))
ess = effective_size(chain)
print(f"20,000 steps are worth {ess:,.0f} independent draws: one per {len(chain) / ess:.1f} steps")
print(f"posterior mean {chain.mean():.4f}, Monte Carlo standard error {chain.std(ddof=1) / np.sqrt(ess):.4f} (ignoring the correlation it would be {chain.std(ddof=1) / np.sqrt(len(chain)):.4f})")
```

```python
many = run_chains(log_coin, np.full(400, 0.6), 0.3, 6_000, rng)[:, 1_000:]
claimed = np.mean([chain.std(ddof=1) / np.sqrt(effective_size(chain)) for chain in many[:100]])
print(f"check on 400 separate chains of 5,000: their means really vary by {many.mean(axis=1).std(ddof=1):.4f}; the error bar claimed, on average, {claimed:.4f}")
```

### Build 3: R-hat

```python
from statistics import NormalDist


def split_rhat(chains: np.ndarray) -> float:
    """Compare the spread between chain halves with the spread inside them. Near 1.00 when they agree."""
    half = chains.shape[1] // 2
    parts = np.concatenate([chains[:, :half], chains[:, half : 2 * half]])      # each chain becomes two
    within = parts.var(axis=1, ddof=1).mean()
    between = parts.mean(axis=1).var(ddof=1)
    pooled = (half - 1) / half * within + between
    return float(np.sqrt(pooled / within))


def rank_normalise(chains: np.ndarray) -> np.ndarray:
    """Replace every value by its rank among all values, mapped onto a standard bell curve."""
    _, place, counts = np.unique(chains.ravel(), return_inverse=True, return_counts=True)
    ranks = (np.cumsum(counts) - (counts - 1) / 2)[place]      # equal values share the average of their ranks
    scores = [NormalDist().inv_cdf((r - 0.375) / (chains.size + 0.25)) for r in ranks]
    return np.array(scores).reshape(chains.shape)
```

`parts` has twice as many rows as `chains`: each chain's first and second half. The pooled variance follows Gelman and Rubin's formula, which weights the within-chain part by (n − 1)/n. `np.unique` lists the distinct values in order, how often each occurs, and the place of every draw in that list. The running total of the counts is the rank. Equal values share the average of their ranks, because otherwise the order of the chains would decide. `NormalDist().inv_cdf` turns a rank's share into the bell-curve value with that share below it.

### Build 4: Four situations

```python
def report(label: str, chains: np.ndarray, truth: float) -> None:
    """One line of diagnostics for a set of chains: R-hat, effective size, the estimate and its error bar."""
    ess = sum(effective_size(chain) for chain in chains)
    mcse = chains.std(ddof=1) / np.sqrt(ess)
    print(f"{label:34s} R-hat {split_rhat(chains):5.2f}  rank R-hat {split_rhat(rank_normalise(chains)):5.2f}  ESS {ess:6,.0f} of {chains.size:,d}  mean {chains.mean():.3f} +/- {2 * mcse:.3f}  (truth {truth:.3f})")
```

```python
spread_starts = [0.05, 0.35, 0.65, 0.95]
print()
report("healthy (step 0.3)", run_chains(log_coin, spread_starts, 0.3, 3_000, rng)[:, 1_000:], 2 / 3)
report("step too small (0.01)", run_chains(log_coin, spread_starts, 0.01, 3_000, rng)[:, 1_000:], 2 / 3)
report("two peaks, starts spread out", run_chains(log_two_peaks, spread_starts, 0.05, 3_000, rng)[:, 1_000:], 0.4125)
report("two peaks, all started at 0.15", run_chains(log_two_peaks, [0.15, 0.15, 0.15, 0.15], 0.05, 3_000, rng)[:, 1_000:], 0.4125)
```

```python
full = many.mean(axis=1)
thinned = many[:, ::10].mean(axis=1)
print(f"\nerror of the mean over 400 chains: all 5,000 values {np.sqrt(np.mean((full - 2 / 3) ** 2)):.4f}; every tenth value {np.sqrt(np.mean((thinned - 2 / 3) ** 2)):.4f}")
```

```python
print("\nsteps kept   R-hat   ESS    (step 0.02, starts spread out)")
slow = run_chains(log_coin, spread_starts, 0.02, 41_000, rng)[:, 1_000:]
for kept in (500, 2_000, 10_000, 40_000):
    part = slow[:, :kept]
    print(f"{kept:10,d}   {split_rhat(part):5.2f}  {sum(effective_size(c) for c in part):5,.0f}")
```

### Check it

Run the complete program. It prints:

```text
autocorrelation at lags 1, 2, 5, 10, 20: 0.63 0.40 0.11 0.03 0.00
20,000 steps are worth 4,127 independent draws: one per 4.8 steps
posterior mean 0.6671, Monte Carlo standard error 0.0020 (ignoring the correlation it would be 0.0009)
check on 400 separate chains of 5,000: their means really vary by 0.0037; the error bar claimed, on average, 0.0040

healthy (step 0.3)                 R-hat  1.00  rank R-hat  1.00  ESS  1,586 of 8,000  mean 0.669 +/- 0.006  (truth 0.667)
step too small (0.01)              R-hat  1.25  rank R-hat  1.25  ESS     34 of 8,000  mean 0.736 +/- 0.034  (truth 0.667)
two peaks, starts spread out       R-hat 12.68  rank R-hat  1.74  ESS  1,762 of 8,000  mean 0.500 +/- 0.017  (truth 0.412)
two peaks, all started at 0.15     R-hat  1.00  rank R-hat  1.00  ESS  1,778 of 8,000  mean 0.150 +/- 0.001  (truth 0.412)

error of the mean over 400 chains: all 5,000 values 0.0037; every tenth value 0.0057

steps kept   R-hat   ESS    (step 0.02, starts spread out)
       500    1.68     27
     2,000    1.05     40
    10,000    1.04    190
    40,000    1.01    803
```

- The claimed error bar (0.0040) is close to the real variation between chains (0.0037).
- R-hat is 1.00 for the healthy run and well above 1.01 for the two failing runs with spread starts.
- The last scenario passes every check with the wrong answer. That is the expected result.

**Break it on purpose.** In `split_rhat`, remove the splitting: replace the line that builds `parts` with `parts = chains`. Then test it on a single-chain-like failure, four chains that all drift together:

```text
drift = np.linspace(0, 1, 2000) + rng.normal(0, 0.05, size=(4, 2000))
```

The unsplit version reports 1.00, because the four chains have identical means. The split version reports 2.02, because every chain's first half disagrees with its second.

### Take it further

1. **Your turn.** A colleague reports a posterior mean of 12.4 with posterior standard deviation 3.0, from one chain of 10,000 draws with autocorrelation time 250. What is the effective sample size and the MCSE, and what would you ask for before believing the 12.4? *Answer: ESS = 10,000/250 = 40, MCSE = 3.0/√40 ≈ 0.47, so the mean is known only to about ±1. Ask for at least four chains from dispersed starts, R-hat, and a run ten times longer or a better sampler.*
2. Implement the folded R-hat: apply `split_rhat` to the absolute distance of each draw from the overall median. Build four chains with equal means and different spreads, and show that plain R-hat misses it and folded R-hat does not. *Answer: for independent draws around 0 with spreads 1, 1, 1 and 3, 2,000 per chain, plain R-hat is 1.00 and folded R-hat about 1.23.*
3. Plot (or print) the ranks of each chain's draws as a histogram with 20 bins. For the healthy run each chain's histogram should be flat. What do they look like for the small-step run? *Answer: with ranks among all 8,000 draws, 100 are expected in each bin of each chain. In the healthy run the counts lie between about 70 and 135. In the small-step run they go from 0 to about 300, and each chain piles up in a different part.*
4. Compute the ESS for the estimate of P(rate > 0.5) instead of the mean, by applying `effective_size` to the 0/1 indicator. Is it the same? *Answer: for the chain of Build 2 nearly, about 4,500 against 4,127. For the rarer P(rate < 0.3) it is about 7,800. Every quantity has its own ESS.*
5. Write the combined ESS that libraries use, which replaces each chain's autocorrelation with one computed from the pooled variance, and check that it collapses in the two-peak scenario. The combined autocorrelation at lag k is 1 − (W − C_k) / pooled, where C_k is the covariance of a chain with itself shifted by k steps, averaged over the chains. Add it in pairs as before, and divide the number of all draws by τ. *Answer: it falls from 1,762 to 2, the number of peaks. For the healthy run it stays near 1,550.*

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
run 4+ chains from dispersed starts; discard warm-up

autocorrelation(k) = correlation(chain[t], chain[t + k])
tau  = 1 + 2 * sum of autocorrelations      # sum in pairs; stop when a pair is negative
ESS  = N / tau
MCSE = sd(draws) / sqrt(ESS)

split each chain in half -> 2m chains of length n
W      = average of the within-chain variances
B_n    = variance of the chain means
R_hat  = sqrt( ((n-1)/n * W + B_n) / W )

accept the run only if R_hat < 1.01 and ESS > 400 for every unknown
(and remember: agreement is not proof)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Checking a Markov chain sampler: autocorrelation, effective sample size, error bars and R-hat across chains."""
from statistics import NormalDist

import numpy as np


def run_chains(log_target, starts, step: float, steps: int, rng: np.random.Generator) -> np.ndarray:
    """Random-walk Metropolis for several chains at once. Returns an array of shape (chains, steps)."""
    x = np.array(starts, dtype=float)
    log_p = log_target(x)
    out = np.empty((len(x), steps))
    for t in range(steps):
        proposal = x + step * rng.normal(size=x.shape)
        log_p_new = log_target(proposal)
        accept = np.log(rng.random(x.shape)) < log_p_new - log_p
        x = np.where(accept, proposal, x)
        log_p = np.where(accept, log_p_new, log_p)
        out[:, t] = x
    return out


def log_coin(theta: np.ndarray) -> np.ndarray:
    """Log of theta^7 (1 - theta)^3, the coin posterior. Mean 2/3."""
    inside = (theta > 0) & (theta < 1)
    safe = np.where(inside, theta, 0.5)
    return np.where(inside, 7 * np.log(safe) + 3 * np.log(1 - safe), -np.inf)


def log_two_peaks(x: np.ndarray) -> np.ndarray:
    """Two narrow bell curves at 0.15 and 0.85, the first holding 62.5% of the probability. Mean 0.4125."""
    return np.logaddexp(-0.5 * ((x - 0.15) / 0.03) ** 2, np.log(0.6) - 0.5 * ((x - 0.85) / 0.03) ** 2)


def autocorrelation(x: np.ndarray, lag: int) -> float:
    """Correlation between the chain and itself shifted by `lag` steps."""
    centred = x - x.mean()
    return float(centred[: len(x) - lag] @ centred[lag:] / (centred @ centred))


def effective_size(x: np.ndarray) -> float:
    """Chain length over autocorrelation time. Lags are added in pairs (0 and 1, 2 and 3, ...) until a pair is negative."""
    total, lag = 0.0, 0
    while lag + 1 < len(x):
        pair = autocorrelation(x, lag) + autocorrelation(x, lag + 1)
        if pair < 0:
            break
        total += pair
        lag += 2
    tau = max(2 * total - 1, 1 / np.log10(len(x)))      # tau = 1 + 2 * (lags 1, 2, ...); the floor caps the answer at n log10(n)
    return len(x) / tau


def split_rhat(chains: np.ndarray) -> float:
    """Compare the spread between chain halves with the spread inside them. Near 1.00 when they agree."""
    half = chains.shape[1] // 2
    parts = np.concatenate([chains[:, :half], chains[:, half : 2 * half]])      # each chain becomes two
    within = parts.var(axis=1, ddof=1).mean()
    between = parts.mean(axis=1).var(ddof=1)
    pooled = (half - 1) / half * within + between
    return float(np.sqrt(pooled / within))


def rank_normalise(chains: np.ndarray) -> np.ndarray:
    """Replace every value by its rank among all values, mapped onto a standard bell curve."""
    _, place, counts = np.unique(chains.ravel(), return_inverse=True, return_counts=True)
    ranks = (np.cumsum(counts) - (counts - 1) / 2)[place]      # equal values share the average of their ranks
    scores = [NormalDist().inv_cdf((r - 0.375) / (chains.size + 0.25)) for r in ranks]
    return np.array(scores).reshape(chains.shape)


def report(label: str, chains: np.ndarray, truth: float) -> None:
    """One line of diagnostics for a set of chains: R-hat, effective size, the estimate and its error bar."""
    ess = sum(effective_size(chain) for chain in chains)
    mcse = chains.std(ddof=1) / np.sqrt(ess)
    print(f"{label:34s} R-hat {split_rhat(chains):5.2f}  rank R-hat {split_rhat(rank_normalise(chains)):5.2f}  ESS {ess:6,.0f} of {chains.size:,d}  mean {chains.mean():.3f} +/- {2 * mcse:.3f}  (truth {truth:.3f})")


def main() -> None:
    rng = np.random.default_rng(0)

    chain = run_chains(log_coin, [0.5], 0.3, 20_000, rng)[0]
    print("autocorrelation at lags 1, 2, 5, 10, 20:", " ".join(f"{autocorrelation(chain, k):.2f}" for k in (1, 2, 5, 10, 20)))
    ess = effective_size(chain)
    print(f"20,000 steps are worth {ess:,.0f} independent draws: one per {len(chain) / ess:.1f} steps")
    print(f"posterior mean {chain.mean():.4f}, Monte Carlo standard error {chain.std(ddof=1) / np.sqrt(ess):.4f} (ignoring the correlation it would be {chain.std(ddof=1) / np.sqrt(len(chain)):.4f})")

    many = run_chains(log_coin, np.full(400, 0.6), 0.3, 6_000, rng)[:, 1_000:]
    claimed = np.mean([chain.std(ddof=1) / np.sqrt(effective_size(chain)) for chain in many[:100]])
    print(f"check on 400 separate chains of 5,000: their means really vary by {many.mean(axis=1).std(ddof=1):.4f}; the error bar claimed, on average, {claimed:.4f}")

    spread_starts = [0.05, 0.35, 0.65, 0.95]
    print()
    report("healthy (step 0.3)", run_chains(log_coin, spread_starts, 0.3, 3_000, rng)[:, 1_000:], 2 / 3)
    report("step too small (0.01)", run_chains(log_coin, spread_starts, 0.01, 3_000, rng)[:, 1_000:], 2 / 3)
    report("two peaks, starts spread out", run_chains(log_two_peaks, spread_starts, 0.05, 3_000, rng)[:, 1_000:], 0.4125)
    report("two peaks, all started at 0.15", run_chains(log_two_peaks, [0.15, 0.15, 0.15, 0.15], 0.05, 3_000, rng)[:, 1_000:], 0.4125)

    full = many.mean(axis=1)
    thinned = many[:, ::10].mean(axis=1)
    print(f"\nerror of the mean over 400 chains: all 5,000 values {np.sqrt(np.mean((full - 2 / 3) ** 2)):.4f}; every tenth value {np.sqrt(np.mean((thinned - 2 / 3) ** 2)):.4f}")

    print("\nsteps kept   R-hat   ESS    (step 0.02, starts spread out)")
    slow = run_chains(log_coin, spread_starts, 0.02, 41_000, rng)[:, 1_000:]
    for kept in (500, 2_000, 10_000, 40_000):
        part = slow[:, :kept]
        print(f"{kept:10,d}   {split_rhat(part):5.2f}  {sum(effective_size(c) for c in part):5,.0f}")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Every probabilistic programming library.** Stan prints rank-normalised R-hat, bulk ESS and tail ESS for every unknown. PyMC warns when R-hat or ESS misses its threshold. ArviZ, the Python diagnostics library, computes all three for PyMC and NumPyro runs (`az.summary`). NumPyro's own `print_summary` still shows the older split R-hat and a single effective sample size.
- **Published Bayesian analyses.** Journals in statistics, epidemiology, ecology and psychology expect R-hat and ESS to be reported, and reviewers ask for them.
- **Physics simulations.** Lattice and molecular simulations report the integrated autocorrelation time of each measured quantity, and run lengths are planned in units of it.
- **Queueing and operations simulations.** The same effective-sample-size reasoning corrects error bars for any correlated output series, as in [Simulating Processes over Time](/ai/monte-carlo/simulating-processes/), where batch means did the job.
- **Model evaluation.** When a Bayesian model is used to compare language models across benchmarks, the comparison is only as good as the chains behind it, and the same checks apply.

### The papers

{% include paper.html id="gelman-1992" %}

{% include paper.html id="vehtari-2021" %}

## Limits

- **No diagnostic can prove convergence.** Each detects a specific kind of failure. A region no chain has entered leaves no trace in any of them.
- **Dispersed starts are hard in high dimensions.** "Wider than the posterior" is easy to say for one unknown. For a thousand, starting points drawn from a broad distribution may all be equally and similarly far from a narrow second peak.
- **ESS is itself an estimate**, and an unreliable one when it is small. An ESS reported as 30 might really be 10 or 60. This is one reason the threshold is as high as 400.
- **Different quantities have different ESS.** The mean may be well estimated when a tail probability or a variance is not. Check the one you are going to report.
- **Diagnostics check the sampler, not the model.** A perfectly converged chain samples exactly the posterior of the model you wrote, which may still be the wrong model.

## Check yourself

<details class="check">
<summary>A chain of 40,000 draws has an autocorrelation time of 80 and a standard deviation of 2.0. What are its effective sample size and Monte Carlo standard error?</summary>
<p>ESS = 40,000 / 80 = 500. MCSE = 2.0 / √500 ≈ 0.09.</p>
</details>

<details class="check">
<summary>Four chains have within-chain variances averaging 1.0, and their means are 0.0, 0.1, −0.1 and 3.0. Without computing it exactly, what will R-hat look like and why?</summary>
<p>Far above 1. The variance of the four means is about 2.3, so the pooled variance is about 3.3 against a within-chain variance of 1.0, giving R-hat near 1.8. One chain is somewhere the other three are not.</p>
</details>

<details class="check">
<summary>R-hat is 1.00 and ESS is 3,000. Name a way the answer can still be wrong.</summary>
<p>All chains may be in the same one of several peaks, for instance because they were started close together or because the missed peak is hard to find from anywhere. They agree with each other and none represents the whole distribution. The model itself may also be wrong.</p>
</details>

<details class="check">
<summary>Why split each chain in half before computing R-hat?</summary>
<p>To detect a problem within a chain. If a chain is still drifting, its first half and second half have different means, and treating the halves as separate chains makes that show up as between-chain variance.</p>
</details>

<details class="check">
<summary>Your posterior standard deviation is 4.0 and your MCSE is 0.1. You double the length of the run. What happens to each?</summary>
<p>The posterior standard deviation stays about 4.0: it reflects the data and the model. The MCSE falls by a factor of √2 to about 0.07: it reflects the sampling.</p>
</details>

<details class="check">
<summary>Someone thins a chain of 100,000 draws to 10,000 "to get independent samples". What have they gained and lost?</summary>
<p>They gained smaller storage and draws that are closer to independent. They lost accuracy: the estimate from all 100,000 correlated draws has a smaller error than the estimate from the 10,000 kept.</p>
</details>
