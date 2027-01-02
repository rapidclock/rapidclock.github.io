---
title: "Gibbs Sampling"
description: "A posterior with ten unknowns is hard. The distribution of one unknown with the other nine held fixed is usually easy. Gibbs sampling cycles through the unknowns, drawing each from that easy distribution, with nothing to tune and nothing rejected. Build it for two variables, then fit a real hierarchical model and watch small groups borrow strength from large ones."
level: Intermediate
time: 30 min
math: true
prereqs:
  - /ai/monte-carlo/metropolis-hastings/
  - /ai/monte-carlo/mcmc-diagnostics/
  - /ai/math/joint-distributions/
next:
  - /ai/monte-carlo/hamiltonian-monte-carlo/
papers:
  - geman-1984
  - gelfand-1990
---

## The problem

Eight schools each ran a randomised experiment on a short coaching programme of its own for the same university entrance exam. Each reports its programme's estimated effect, in exam points, with a standard error.

| school | A | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| estimated effect | 28 | 8 | −3 | 7 | −1 | 1 | 18 | 12 |
| standard error | 15 | 10 | 16 | 11 | 9 | 11 | 10 | 18 |

This is a real data set, analysed by Donald Rubin in 1981, and it is a standard first example in Bayesian software manuals. Its structure is the one you meet whenever the same thing is measured in several places: an A/B test run in eight countries, a model evaluated on eight benchmarks, error rates from eight data centres.

What is the true effect in school A? There are two obvious answers and both are bad.

- **Treat each school alone.** School A's effect is 28 ± 15. But the experiments are small, the eight estimates scatter from −3 to 28, and much of that scatter must be noise. The largest of eight noisy numbers is almost certainly an overestimate.
- **Pool them.** Assume one common effect and average: 7.7 ± 4.1. But each school had a programme of its own, and some real variation is likely.

The honest model sits between. Each school has its own true effect θⱼ. The eight true effects are themselves drawn from a common distribution with an unknown mean μ and an unknown spread τ. If τ is near zero the schools are alike and pooling is right. If τ is large they are unrelated and each stands alone. The data should decide.

That model has ten unknowns: eight θ's, μ and τ. A grid over ten unknowns is impossible. Random-walk Metropolis would work, slowly, after tuning a ten-dimensional step. But look at any one unknown with the other nine held fixed, and the problem becomes trivial.

So the question for this page: **can you sample a posterior with many unknowns by only ever solving one-unknown problems?**

## Building the idea

### Step 1: Two variables, one at a time

Start with the smallest case: two variables, x and y, each a standard bell curve, with correlation 0.8. (You can sample this pair directly, as [Sampling from Any Distribution](/ai/monte-carlo/sampling-from-distributions/) showed. That makes it a good test.)

[Two Variables Together](/ai/math/joint-distributions/) worked out what one of them looks like when the other is known: slice the cloud at a fixed y, and the x values in the slice form a bell curve centred at 0.8 × y with spread √(1 − 0.8²) = 0.6. This is the **conditional distribution** of x given y.

Here is the whole algorithm.

1. Hold y fixed. Draw a new x from the distribution of x given y.
2. Hold the new x fixed. Draw a new y from the distribution of y given x.
3. Record the point. Repeat.

This is **Gibbs sampling**. One pass through all the variables is a **sweep**. The conditional distribution of one unknown given all the others is called its **full conditional**.

```text
first four points: [[0.08, -0.02], [0.37, 0.36], [-0.03, 0.19], [0.93, 1.32]]
means [-0.001 -0.004]  spreads [0.999 0.997]  correlation 0.799  (target 0, 1 and 0.8)
```

After 50,000 sweeps the means are 0, the spreads are 1 and the correlation is 0.799. The chain moved only parallel to the axes, never diagonally, and still reproduced a diagonal distribution.

Compare with Metropolis. There is **no proposal to design, no step size to tune, and no rejection**: every draw is a move. All the knowledge of the target is carried by the conditional distributions.

### Step 2: Why it works

A short argument, in three parts.

Suppose the current point (x, y) is already a draw from the target. Then y on its own is a draw from the target's distribution of y. Now replace x with a fresh draw from the distribution of x given that y. The new pair is "a y from the right distribution, with an x from the right distribution given that y", which is precisely a draw from the joint target. So the target is left unchanged by an x-update, and by the same argument by a y-update. A distribution that a chain's steps leave unchanged is its [stationary distribution](/ai/math/markov-chains/).

There is also a second way to see it, which ties Gibbs to the previous page. A Gibbs update is a Metropolis-Hastings step whose proposal is the full conditional. Work out the acceptance ratio with Hastings' correction and every factor cancels: the ratio is exactly 1. **Gibbs sampling is Metropolis-Hastings with a proposal so well matched to the target that it is always accepted.**

### Step 3: The weakness is correlation

```text
correlation   worth per 1,000 sweeps
      0.000        999
      0.500        596
      0.900        105
      0.990          8
      0.999          1
```

With no correlation, every sweep is an independent draw: 1,000 per 1,000. At a correlation of 0.9, a thousand sweeps are worth 105. At 0.99, eight. At 0.999, one.

The picture explains it. A strongly correlated target is a long, thin diagonal ridge. Gibbs moves only horizontally and vertically. From a point on the ridge, a horizontal move can go only as far as the ridge is wide before leaving it, and the conditional distribution knows this: its spread is √(1 − ρ²), which is 0.14 at ρ = 0.99. So the chain shuffles along the ridge in tiny axis-parallel steps.

This is the same disease that slows random-walk Metropolis: small steps along a long ridge. For Gibbs the diagnosis reads: **when unknowns are strongly related in the posterior, updating them one at a time is slow.** The cures:

- **Blocking.** Update strongly related unknowns together, drawing them jointly from their distribution given the rest.
- **Reparameterising.** Rewrite the model in terms of quantities that are less related. Sampling x and (y − 0.99x) instead of x and y removes the ridge.
- **A sampler that moves diagonally**, which is the next page.

### Step 4: The model for the schools

Now the real problem. Write the model as a story of how the data arose, top down.

1. There is an overall mean effect μ and a between-school spread τ. (This τ has nothing to do with the autocorrelation time of the last page, which used the same letter.) Before seeing data, any value of μ and any positive τ is considered equally plausible.
2. Each school's true effect θⱼ is drawn from a bell curve with mean μ and spread τ.
3. Each school's measured effect yⱼ is its true effect plus experimental noise: a draw from a bell curve with mean θⱼ and spread σⱼ, the standard error it reported.

A model with this layered shape, where the unknowns of each group are themselves drawn from a distribution with unknowns of its own, is a **hierarchical model**. μ and τ are called **hyperparameters**.

The joint posterior of the ten unknowns is not a distribution that anyone can draw from directly. The full conditionals are another matter.

**How to find a full conditional.** Write down everything the model multiplies together. Here that is the prior (flat, so a constant), eight bell-curve heights for the θⱼ around μ with spread τ, and eight bell-curve heights for the yⱼ around θⱼ with spread σⱼ. That product is proportional to the joint posterior of all ten unknowns, by the recipe at the end of [Bayesian Inference](/ai/monte-carlo/bayesian-inference/), Step 7. For the conditional of one unknown, treat every other symbol as a fixed number and keep only the factors that contain the unknown. Everything else is a constant, which the rescaling removes. Then see whether what is left is a curve you recognise. If it is, draw from it. If not, Step 5.

**Each θⱼ, given μ and τ.** Two sources of information bear on school j's true effect: its own measurement, yⱼ ± σⱼ, and the population it belongs to, μ ± τ. The best combination of two noisy estimates of the same quantity weights each by its **precision**, which is 1 over its variance:

$$\text{mean} = \frac{y_j/\sigma_j^2 + \mu/\tau^2}{1/\sigma_j^2 + 1/\tau^2}, \qquad \text{variance} = \frac{1}{1/\sigma_j^2 + 1/\tau^2}$$

The recipe gives the same thing. Two factors contain θⱼ: exp(−(yⱼ − θⱼ)²/2σⱼ²) from the measurement and exp(−(θⱼ − μ)²/2τ²) from the population. Multiplied together, their exponents add up to a quadratic in θⱼ, and e to the power of a quadratic is a bell curve. Collecting the terms in θⱼ² and in θⱼ gives the precision (the sum of the two precisions) and the mean above.

So the conditional distribution of θⱼ is a bell curve with that mean and variance. Read the formula as a tug of war. A school with a precise measurement (small σⱼ) stays near its own data. A school with a noisy one is pulled towards μ. If τ is small, meaning the schools are alike, everyone is pulled hard.

**μ, given the θ's and τ.** If you knew the eight true effects, μ would be the mean of a population from which you hold eight samples: a bell curve centred on their average, with spread τ/√8.

**τ, given the θ's and μ.** If you knew the true effects and μ, the spread τ is whatever makes the eight deviations θⱼ − μ look typical. Only the eight heights of the θⱼ around μ contain τ. Each is (1/τ) exp(−(θⱼ − μ)²/2τ²), and the product of the eight is τ⁻⁸ exp(−Σ(θⱼ − μ)² / 2τ²). That is τ's conditional density, up to a constant. It is not a bell curve, and the program does not try to draw from it directly.

### Step 5: When one conditional is awkward

The escape is simple, and it is what makes Gibbs sampling practical. For any unknown whose full conditional cannot be sampled directly, take **one Metropolis-Hastings step** on that unknown alone, targeting its conditional. The other unknowns get exact draws. The combination is called **Metropolis-within-Gibbs**, and it is valid for the same reason Gibbs is: each update, exact or Metropolis, leaves the target unchanged.

For τ the program uses the multiplying proposal and Hastings' correction from the last page, since τ must be positive.

So a sweep is: eight bell-curve draws for the θ's, one for μ, one Metropolis step for τ. A one-dimensional Metropolis step is easy to tune and any reasonable step size works.

### Step 6: The answer

Four chains from dispersed starts, 11,000 sweeps each, the first 1,000 discarded.

```text
all schools pooled: 7.7 +/- 4.1
school   measured      posterior mean (sd)   exact mean
   A       28 +/- 15      11.2 (8.0)           11.4
   B        8 +/- 10       8.0 (6.1)            7.9
   C       -3 +/- 16       6.4 (7.6)            6.1
   D        7 +/- 11       7.8 (6.4)            7.6
   E       -1 +/-  9       5.5 (6.3)            5.1
   F        1 +/- 11       6.4 (6.6)            6.1
   G       18 +/- 10      10.5 (6.6)           10.7
   H       12 +/- 18       8.5 (7.7)            8.5
overall mean mu:  8.0 (5.0)   exact 7.9
spread tau:       6.1 (5.6)   exact 6.6   median 4.6
```

The last column is the exact posterior mean, which for this particular model can be computed on a grid by a trick: with the θ's removed by algebra, only μ and τ remain. The sampler matches it.

Look at school A. Its measurement was 28. Its posterior mean is 11. The model has concluded that most of A's apparent advantage was luck, for two reasons that you can read off the table: A's measurement is imprecise (± 15), and the other seven schools suggest that true effects cluster around 8 with a modest spread. School C, measured at −3, is pulled *up* to 6. Each estimate moves towards the common mean, by more when its own data is weak.

This is called **shrinkage** or **partial pooling**, and it is the reason hierarchical models are used. Each school's estimate **borrows strength** from the others. The posterior standard deviations (6 to 8) are much smaller than the original standard errors (9 to 18), because each school is now informed by eight experiments instead of one.

Nobody set the amount of shrinkage. It was learned, through τ, from how much the eight measurements disagree compared with their standard errors. The posterior for τ has mean 6 and standard deviation 6: the data cannot tell whether the schools differ a little or not at all, and the answer for each school averages over that uncertainty.

Now check the run, as the last page said you must.

```text
largest R-hat 1.005; smallest effective sample size 632 (for tau) of 40,000 draws
```

R̂ is below 1.01 for every unknown and the smallest effective sample size is above 400. But look at which unknown is slowest: τ, with an effective sample size of 632 from 40,000 draws, an autocorrelation time of about 60 sweeps. Its estimate, 6.1, is two Monte Carlo standard errors from the exact 6.6. One reason is Step 3 in disguise. When τ is small, the θ's are drawn tightly around μ. When the θ's are tightly clustered, the conditional for τ says it is small. The chain gets stuck in "everything close together" for long stretches. τ and the θ's are strongly dependent in the posterior, and Gibbs updates them separately. The other reason is the Metropolis step, which only nudges τ or leaves it where it was. With an exact draw in its place (exercise 2) an independent draw of τ costs about 20 sweeps.

Finally, the questions that samples make easy.

```text
P(school A has the largest true effect) = 0.24   P(A's effect exceeds 28) = 0.040   P(A's effect is positive) = 0.96
```

School A had the highest measurement. The probability that it truly has the largest effect is 24%: better than the 12.5% of a blind guess, and far from certain. The probability that its true effect is as large as the 28 it reported is 4%.

### Step 7: Where the idea goes

**Collapsing.** If some unknowns can be removed by algebra, as the θ's were for the grid, remove them and sample only the rest. Fewer unknowns means less dependence and faster mixing. The standard sampler for topic models works this way.

**Data augmentation.** Sometimes *adding* unknowns makes every conditional easy. If data are missing, treat the missing values as unknowns: given them the model is simple, and given the model they are easy to draw. Mixture models do the same with the unknown label of each observation.

**Slice sampling.** A general way to draw from an awkward one-dimensional conditional with no tuning. From the current point, draw a height uniformly between zero and the curve. Then draw the new point uniformly from the "slice": the set of points where the curve is above that height. Found by stepping outward until the curve drops below the height on both sides, this needs only the ability to evaluate the curve. The JAGS software uses it for every conditional it does not recognise.

**Software.** BUGS and the later JAGS, which reads the same model language, let you write a model as the story in Step 4. They work out the conditionals and build a Gibbs sampler automatically. Since about 2012 most new work has moved to Stan, PyMC and NumPyro, which use Hamiltonian Monte Carlo instead. In those libraries the whole of this page's model and sampler is this:

```text
import pymc as pm

with pm.Model():
    mu = pm.Normal("mu", 0, 50)                       # wide priors standing in for "anything is plausible"
    tau = pm.HalfNormal("tau", 50)
    theta = pm.Normal("theta", mu, tau, shape=8)
    pm.Normal("measured", theta, sigma, observed=y)
    draws = pm.sample()                               # several chains, warm-up, diagnostics
```

`HalfNormal` is a bell curve folded at zero, so that only positive values are possible. Run as written, this listing warns about *divergences*. The next page explains what they are and shows the one-line change that removes them.

You will use a library for real work. The point of building the sampler by hand is to know what the library is doing, what its warnings mean, and what to change when it struggles.

### Step 8: When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- models whose full conditionals are standard distributions: hierarchical bell-curve models, mixtures, missing data
- discrete unknowns (labels, on/off switches, topics), which samplers that need slopes cannot handle
- models with local structure, such as a grid of pixels where each depends only on its neighbours
- combined with other samplers: Gibbs for the discrete part, something else for the rest

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- strongly correlated unknowns, unless they can be blocked or reparameterised
- hierarchical models with little data per group, where the group effects and their spread are tightly coupled
- models with no convenient conditionals, where every update would be a Metropolis step anyway
- smooth posteriors in hundreds of dimensions: Hamiltonian Monte Carlo is far more efficient

</div>
</div>

## What people get wrong

- **"Gibbs sampling has no tuning, so it has no failure modes."** It fails by mixing slowly when unknowns are dependent, and nothing in the algorithm warns you. The diagnostics from the last page apply in full.
- **"Each sweep gives an independent sample."** Only when the unknowns are independent in the posterior. Otherwise consecutive sweeps are correlated, sometimes extremely.
- **"Update all the unknowns from their conditionals at once, in parallel."** Each update must use the *latest* values of the others. Updating everything simultaneously from the old values is a different chain, and it need not converge to the target.
- **"Shrinkage is a bias I should correct."** Each school's estimate is deliberately pulled towards the mean, and as a set the shrunken estimates are closer to the truth than the raw ones. The raw extremes are the ones that are systematically wrong.
- **"A hierarchical model assumes the groups are similar."** It assumes they are drawn from a common distribution and *estimates* how similar they are. If the data show large differences, τ is large and little shrinkage happens.
- **"The conditionals must be derived by hand."** They can be, and for standard models they are tabulated. Software derives them automatically, and Metropolis-within-Gibbs or slice sampling handles the rest.

## Try it yourself

{% include viz.html type="gibbs-steps" %}

The ellipses outline the target. The dashed line is the slice being sampled, and the amber curve on it is the target along that line.

1. Press **One update** several times. Each press moves the point horizontally or vertically. Read the caption for the centre and spread of each conditional and check one by hand.
2. Press **Run 2,000 sweeps**. The green points fill the ellipses, and the histogram of x matches its curve although x was never sampled from that curve directly.
3. Set **Correlation** to 0 and run 100 sweeps. What do the recent moves look like now, and what does the panel say about sweeps per independent draw? (Long lines in both directions, because the new x no longer depends on y. One sweep gives one independent draw.)
4. Set **Correlation** to 0.99 and press **One update** a few times. How long is each move compared with the length of the ridge? Run 2,000 sweeps and look at the trace. (Most moves after the first are 0.3 long or less, on a ridge more than 5 long. The trace drifts in slow waves, and one independent draw costs 99.5 sweeps.)
5. At 0.99, the chain starts far off the ridge. How many updates does it take to reach it? Reaching the target is fast here. What is slow? (One update: x jumps from −2.6 to about 2.5, the middle of the ridge at that height. Travelling along the ridge is slow.)

## Build it by hand

**What you will have at the end.** A two-variable Gibbs sampler, a ten-unknown sampler for a hierarchical model with one Metropolis step inside it, convergence checks on four chains, and an exact answer to test against.

**Before you start.** Conditional distributions and correlation from [Two Variables Together](/ai/math/joint-distributions/), Hastings' correction from [Metropolis-Hastings](/ai/monte-carlo/metropolis-hastings/), and R-hat and effective sample size from [Is the Chain Working?](/ai/monte-carlo/mcmc-diagnostics/).

### Build 1: Two variables

```python
def gibbs_pair(rho: float, sweeps: int, rng: np.random.Generator, start=(0.0, 0.0)) -> np.ndarray:
    """Sample two standard bell-curve variables with correlation rho, one coordinate at a time."""
    x, y = start
    spread = np.sqrt(1 - rho**2)
    out = np.empty((sweeps, 2))
    for t in range(sweeps):
        x = rng.normal(rho * y, spread)               # x given y
        y = rng.normal(rho * x, spread)               # y given the new x
        out[t] = x, y
    return out
```

Note that the y-update uses the x that was just drawn, not the x from the previous sweep.

```python
rng = np.random.default_rng(0)

chain = gibbs_pair(0.8, 50_000, rng)
print("first four points:", np.round(chain[:4], 2).tolist())
print(f"means {chain.mean(axis=0).round(3)}  spreads {chain.std(axis=0).round(3)}  correlation {np.corrcoef(chain.T)[0, 1]:.3f}  (target 0, 1 and 0.8)")
```

### Build 2: The cost of correlation

```python
def effective_size(x: np.ndarray) -> float:
    """Chain length over autocorrelation time. Lags are added in pairs (0 and 1, 2 and 3, ...) until a pair is negative."""
    centred = x - x.mean()
    denom = centred @ centred
    n = len(x)
    total, lag = 0.0, 0
    while lag + 1 < n:
        pair = (centred[: n - lag] @ centred[lag:] + centred[: n - lag - 1] @ centred[lag + 1 :]) / denom
        if pair < 0:
            break
        total += pair
        lag += 2
    tau = max(2 * total - 1, 1 / np.log10(n))            # tau = 1 + 2 * (lags 1, 2, ...); the floor caps the answer at n log10(n)
    return n / tau


def split_rhat(chains: np.ndarray) -> float:
    """Between-chain against within-chain spread, with every chain cut in half. Near 1.00 when chains agree."""
    half = chains.shape[1] // 2
    parts = np.concatenate([chains[:, :half], chains[:, half : 2 * half]])
    within = parts.var(axis=1, ddof=1).mean()
    return float(np.sqrt(((half - 1) / half * within + parts.mean(axis=1).var(ddof=1)) / within))
```

These are the two checks from the last page, written compactly.

```python
print("\ncorrelation   worth per 1,000 sweeps")
for rho in (0.0, 0.5, 0.9, 0.99, 0.999):
    print(f"{rho:11.3f}   {effective_size(gibbs_pair(rho, 100_000, rng)[:, 0]) / 100:8.0f}")
```

### Build 3: The hierarchical sampler

```python
def gibbs_schools(y: np.ndarray, sigma: np.ndarray, sweeps: int, chains: int, rng: np.random.Generator) -> dict:
    """Gibbs sampler for the hierarchical model: y_j ~ N(theta_j, sigma_j), theta_j ~ N(mu, tau)."""
    groups = len(y)
    mu = rng.uniform(-10, 30, size=chains)            # dispersed starting points
    tau = rng.uniform(1, 30, size=chains)
    draws = {"theta": np.empty((chains, sweeps, groups)), "mu": np.empty((chains, sweeps)), "tau": np.empty((chains, sweeps))}
    for t in range(sweeps):
        # 1. Each group's effect, given mu and tau: a precision-weighted blend of its own data and the group mean.
        precision = 1 / sigma**2 + 1 / tau[:, None] ** 2
        blend = (y / sigma**2 + mu[:, None] / tau[:, None] ** 2) / precision
        theta = rng.normal(blend, 1 / np.sqrt(precision))
        # 2. The overall mean, given the effects and tau: the average of the effects, give or take.
        mu = rng.normal(theta.mean(axis=1), tau / np.sqrt(groups))
        # 3. The spread between groups, given the effects and mu: no neat formula here, so one Metropolis step.
        squares = ((theta - mu[:, None]) ** 2).sum(axis=1)
        log_density = lambda s: -groups * np.log(s) - squares / (2 * s**2)
        proposal = tau * np.exp(0.8 * rng.normal(size=chains))
        log_ratio = log_density(proposal) - log_density(tau) + np.log(proposal / tau)      # Hastings' correction
        tau = np.where(np.log(rng.random(chains)) < log_ratio, proposal, tau)
        draws["theta"][:, t], draws["mu"][:, t], draws["tau"][:, t] = theta, mu, tau
    return draws
```

All four chains are advanced together: `mu` and `tau` hold one value per chain and `theta` has a row per chain. `tau[:, None]` turns the list of τ's into a column so that it combines with the eight schools along each row. The three numbered comments are the three full conditionals of Step 4. The last update is the Metropolis step for τ, with its Hastings correction.

### Build 4: The exact answer, and the run

```python
def grid_schools(y: np.ndarray, sigma: np.ndarray) -> tuple[float, float, np.ndarray]:
    """Exact posterior means by a grid over (mu, tau), with the group effects worked out by algebra."""
    mu, tau = np.meshgrid(np.linspace(-30, 50, 801), np.linspace(0.01, 80, 1_600), indexing="ij")
    total = sigma[:, None, None] ** 2 + tau**2                       # variance of y_j around mu, effects averaged out
    log_post = (-0.5 * np.log(total) - (y[:, None, None] - mu) ** 2 / (2 * total)).sum(axis=0)
    weight = np.exp(log_post - log_post.max())
    weight /= weight.sum()
    precision = 1 / sigma[:, None, None] ** 2 + 1 / tau**2
    theta_mean = ((y[:, None, None] / sigma[:, None, None] ** 2 + mu / tau**2) / precision * weight).sum(axis=(1, 2))
    return float((mu * weight).sum()), float((tau * weight).sum()), theta_mean
```

With the θ's averaged out, each measurement is a draw from a bell curve around μ with variance σⱼ² + τ²: noise from the experiment plus real variation between schools. That leaves two unknowns, which a grid can handle. The posterior mean of each θⱼ is then its conditional mean from Step 4, averaged over the grid.

```python
y = np.array([28.0, 8, -3, 7, -1, 1, 18, 12])                   # estimated effect in each school
sigma = np.array([15.0, 10, 16, 11, 9, 11, 10, 18])             # standard error of each estimate
pooled = np.sum(y / sigma**2) / np.sum(1 / sigma**2)
print(f"\nall schools pooled: {pooled:.1f} +/- {1 / np.sqrt(np.sum(1 / sigma**2)):.1f}")
draws = gibbs_schools(y, sigma, 11_000, 4, rng)
kept = {name: values[:, 1_000:] for name, values in draws.items()}
theta = kept["theta"].reshape(-1, len(y))
grid_mu, grid_tau, grid_theta = grid_schools(y, sigma)
print("school   measured      posterior mean (sd)   exact mean")
for j in range(len(y)):
    print(f"   {'ABCDEFGH'[j]}     {y[j]:4.0f} +/- {sigma[j]:2.0f}     {theta[:, j].mean():5.1f} ({theta[:, j].std():.1f})          {grid_theta[j]:5.1f}")
print(f"overall mean mu:  {kept['mu'].mean():.1f} ({kept['mu'].std():.1f})   exact {grid_mu:.1f}")
print(f"spread tau:       {kept['tau'].mean():.1f} ({kept['tau'].std():.1f})   exact {grid_tau:.1f}   median {np.median(kept['tau']):.1f}")
```

```python
names = [("mu", kept["mu"]), ("tau", kept["tau"])] + [(f"theta {'ABCDEFGH'[j]}", kept["theta"][:, :, j]) for j in range(len(y))]
worst_rhat = max(split_rhat(values) for _, values in names)
least = min((sum(effective_size(c) for c in values), name) for name, values in names)
print(f"largest R-hat {worst_rhat:.3f}; smallest effective sample size {least[0]:,.0f} (for {least[1]}) of {kept['mu'].size:,d} draws")
```

```python
best = np.bincount(theta.argmax(axis=1), minlength=len(y)) / len(theta)
print(f"P(school A has the largest true effect) = {best[0]:.2f}   P(A's effect exceeds 28) = {np.mean(theta[:, 0] > 28):.3f}   P(A's effect is positive) = {np.mean(theta[:, 0] > 0):.2f}")
```

### Check it

Run the complete program. It prints:

```text
first four points: [[0.08, -0.02], [0.37, 0.36], [-0.03, 0.19], [0.93, 1.32]]
means [-0.001 -0.004]  spreads [0.999 0.997]  correlation 0.799  (target 0, 1 and 0.8)

correlation   worth per 1,000 sweeps
      0.000        999
      0.500        596
      0.900        105
      0.990          8
      0.999          1

all schools pooled: 7.7 +/- 4.1
school   measured      posterior mean (sd)   exact mean
   A       28 +/- 15      11.2 (8.0)           11.4
   B        8 +/- 10       8.0 (6.1)            7.9
   C       -3 +/- 16       6.4 (7.6)            6.1
   D        7 +/- 11       7.8 (6.4)            7.6
   E       -1 +/-  9       5.5 (6.3)            5.1
   F        1 +/- 11       6.4 (6.6)            6.1
   G       18 +/- 10      10.5 (6.6)           10.7
   H       12 +/- 18       8.5 (7.7)            8.5
overall mean mu:  8.0 (5.0)   exact 7.9
spread tau:       6.1 (5.6)   exact 6.6   median 4.6
largest R-hat 1.005; smallest effective sample size 632 (for tau) of 40,000 draws
P(school A has the largest true effect) = 0.24   P(A's effect exceeds 28) = 0.040   P(A's effect is positive) = 0.96
```

- The two-variable sampler recovers means 0, spreads 1 and correlation 0.8.
- The effective size per 1,000 sweeps falls as (1 − ρ²)/(1 + ρ²): about 105 at 0.9 and 10 at 0.99. (The run measured 8 at 0.99. At that correlation the measurement is itself noisy.)
- Every school's posterior mean is within a few tenths of the exact value.

**Break it on purpose.** In `gibbs_schools`, remove the Hastings correction: delete `+ np.log(proposal / tau)` from the line that computes `log_ratio`. Run it again. The output fills with overflow warnings and the table reads:

```text
   A       28 +/- 15       inf (nan)           11.4
spread tau:       0.1 (0.9)   exact 6.6   median 0.0
```

τ has collapsed to zero and taken everything with it. Without the correction, the chain targets τ's conditional *divided by τ*, which is what you would get from a prior proportional to 1/τ. Under that prior the posterior has infinite mass at τ = 0, so there is no proper distribution to converge to: τ drifts down, the θ's are drawn ever closer to μ, which makes still smaller values of τ look right, and the chain never returns. One missing term in one conditional destroyed every unknown, because they are all linked. Here the failure is loud. With a slightly different model it would have been a quiet bias, which is why the sampler was tested against an exact answer first.

### Take it further

1. **Your turn.** You run the same A/B test in five countries and get lifts of 4.0, 1.5, −0.5, 2.5 and 9.0 percentage points, with standard errors 2.0, 1.0, 1.5, 1.0 and 4.0. Before running anything: which country's estimate will move most, and in which direction? Then run `gibbs_schools` and check. *Answer: the last country. Its measurement is the most extreme and the least precise, so it is pulled furthest, down towards the others. The posterior mean for it is about 4, less than half of the measured 9.0.*
2. Replace the Metropolis step for τ with an exact draw: τ² given the rest is Σ(θⱼ − μ)² divided by a chi-square draw with 7 degrees of freedom (`rng.chisquare(7)`). Does τ mix faster? *Answer: yes. Its effective sample size rises from about 800 to about 2,100 of 40,000 draws (single runs differ by a quarter). The dependence between τ and the θ's remains, so it is still far from 40,000.*
3. Reparameterise: write θⱼ = μ + τ × ηⱼ and sample the η's instead of the θ's (their conditionals change). Compare the effective sample size of τ. This is the **non-centred** form, which the next page returns to. *Answer: ηⱼ has precision 1 + τ²/σⱼ² and mean τ(yⱼ − μ)/σⱼ² divided by that precision. μ is the average of the yⱼ − τηⱼ, weighted by 1/σⱼ², with variance 1/Σ(1/σⱼ²). The log conditional of τ is −Σ(yⱼ − μ − τηⱼ)²/(2σⱼ²) for τ > 0. With the same Metropolis step for τ the effective sample size is about 2,600 of 40,000, three times as much. The answers for τ and the θ's stay the same.*
4. Write a slice sampler for the conditional of τ and use it in place of the Metropolis step. *Answer: the same posterior, and an effective sample size of about 1,800 of 40,000 draws, not far from the 2,100 of the exact draw in exercise 2.*
5. Build a Gibbs sampler for a 20 × 20 grid of ±1 pixels in which neighbours prefer to agree, and use it to clean up a noisy black-and-white image. This is the application the method was invented for. *Answer: give a picture the unnormalised probability e^(J × (sum of xᵢxⱼ over neighbours) + h × (sum of xᵢ × seenᵢ)). Then P(pixel = +1 given the rest) = 1/(1 + e^(−2(J × sum of its neighbours + h × seen))). For a filled 10 × 10 square with 15% of all pixels flipped, take J = 1 and h = ½ log(0.85/0.15) = 0.87, run 200 sweeps and give each pixel the value that it had most often: of 51 to 62 wrong pixels, 0 to 5 are left.*

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
start with any values for all unknowns
repeat for each sweep:
    for each unknown u in turn:
        if p(u | all the others) is a known distribution:
            u = draw from it                            # always accepted
        else:
            take one Metropolis-Hastings step on u,     # Metropolis-within-Gibbs
            targeting p(u | all the others)
    record all unknowns

hierarchical bell-curve model, one sweep:
    theta_j ~ Normal(precision-weighted blend of y_j and mu)   for each group
    mu      ~ Normal(mean of theta, tau / sqrt(groups))
    tau     : one Metropolis step

run several chains; check R-hat and effective sample size for every unknown
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Gibbs sampling: update one unknown at a time from its distribution given all the others."""
import numpy as np


def gibbs_pair(rho: float, sweeps: int, rng: np.random.Generator, start=(0.0, 0.0)) -> np.ndarray:
    """Sample two standard bell-curve variables with correlation rho, one coordinate at a time."""
    x, y = start
    spread = np.sqrt(1 - rho**2)
    out = np.empty((sweeps, 2))
    for t in range(sweeps):
        x = rng.normal(rho * y, spread)               # x given y
        y = rng.normal(rho * x, spread)               # y given the new x
        out[t] = x, y
    return out


def effective_size(x: np.ndarray) -> float:
    """Chain length over autocorrelation time. Lags are added in pairs (0 and 1, 2 and 3, ...) until a pair is negative."""
    centred = x - x.mean()
    denom = centred @ centred
    n = len(x)
    total, lag = 0.0, 0
    while lag + 1 < n:
        pair = (centred[: n - lag] @ centred[lag:] + centred[: n - lag - 1] @ centred[lag + 1 :]) / denom
        if pair < 0:
            break
        total += pair
        lag += 2
    tau = max(2 * total - 1, 1 / np.log10(n))            # tau = 1 + 2 * (lags 1, 2, ...); the floor caps the answer at n log10(n)
    return n / tau


def split_rhat(chains: np.ndarray) -> float:
    """Between-chain against within-chain spread, with every chain cut in half. Near 1.00 when chains agree."""
    half = chains.shape[1] // 2
    parts = np.concatenate([chains[:, :half], chains[:, half : 2 * half]])
    within = parts.var(axis=1, ddof=1).mean()
    return float(np.sqrt(((half - 1) / half * within + parts.mean(axis=1).var(ddof=1)) / within))


def gibbs_schools(y: np.ndarray, sigma: np.ndarray, sweeps: int, chains: int, rng: np.random.Generator) -> dict:
    """Gibbs sampler for the hierarchical model: y_j ~ N(theta_j, sigma_j), theta_j ~ N(mu, tau)."""
    groups = len(y)
    mu = rng.uniform(-10, 30, size=chains)            # dispersed starting points
    tau = rng.uniform(1, 30, size=chains)
    draws = {"theta": np.empty((chains, sweeps, groups)), "mu": np.empty((chains, sweeps)), "tau": np.empty((chains, sweeps))}
    for t in range(sweeps):
        # 1. Each group's effect, given mu and tau: a precision-weighted blend of its own data and the group mean.
        precision = 1 / sigma**2 + 1 / tau[:, None] ** 2
        blend = (y / sigma**2 + mu[:, None] / tau[:, None] ** 2) / precision
        theta = rng.normal(blend, 1 / np.sqrt(precision))
        # 2. The overall mean, given the effects and tau: the average of the effects, give or take.
        mu = rng.normal(theta.mean(axis=1), tau / np.sqrt(groups))
        # 3. The spread between groups, given the effects and mu: no neat formula here, so one Metropolis step.
        squares = ((theta - mu[:, None]) ** 2).sum(axis=1)
        log_density = lambda s: -groups * np.log(s) - squares / (2 * s**2)
        proposal = tau * np.exp(0.8 * rng.normal(size=chains))
        log_ratio = log_density(proposal) - log_density(tau) + np.log(proposal / tau)      # Hastings' correction
        tau = np.where(np.log(rng.random(chains)) < log_ratio, proposal, tau)
        draws["theta"][:, t], draws["mu"][:, t], draws["tau"][:, t] = theta, mu, tau
    return draws


def grid_schools(y: np.ndarray, sigma: np.ndarray) -> tuple[float, float, np.ndarray]:
    """Exact posterior means by a grid over (mu, tau), with the group effects worked out by algebra."""
    mu, tau = np.meshgrid(np.linspace(-30, 50, 801), np.linspace(0.01, 80, 1_600), indexing="ij")
    total = sigma[:, None, None] ** 2 + tau**2                       # variance of y_j around mu, effects averaged out
    log_post = (-0.5 * np.log(total) - (y[:, None, None] - mu) ** 2 / (2 * total)).sum(axis=0)
    weight = np.exp(log_post - log_post.max())
    weight /= weight.sum()
    precision = 1 / sigma[:, None, None] ** 2 + 1 / tau**2
    theta_mean = ((y[:, None, None] / sigma[:, None, None] ** 2 + mu / tau**2) / precision * weight).sum(axis=(1, 2))
    return float((mu * weight).sum()), float((tau * weight).sum()), theta_mean


def main() -> None:
    rng = np.random.default_rng(0)

    chain = gibbs_pair(0.8, 50_000, rng)
    print("first four points:", np.round(chain[:4], 2).tolist())
    print(f"means {chain.mean(axis=0).round(3)}  spreads {chain.std(axis=0).round(3)}  correlation {np.corrcoef(chain.T)[0, 1]:.3f}  (target 0, 1 and 0.8)")

    print("\ncorrelation   worth per 1,000 sweeps")
    for rho in (0.0, 0.5, 0.9, 0.99, 0.999):
        print(f"{rho:11.3f}   {effective_size(gibbs_pair(rho, 100_000, rng)[:, 0]) / 100:8.0f}")

    y = np.array([28.0, 8, -3, 7, -1, 1, 18, 12])                   # estimated effect in each school
    sigma = np.array([15.0, 10, 16, 11, 9, 11, 10, 18])             # standard error of each estimate
    pooled = np.sum(y / sigma**2) / np.sum(1 / sigma**2)
    print(f"\nall schools pooled: {pooled:.1f} +/- {1 / np.sqrt(np.sum(1 / sigma**2)):.1f}")
    draws = gibbs_schools(y, sigma, 11_000, 4, rng)
    kept = {name: values[:, 1_000:] for name, values in draws.items()}
    theta = kept["theta"].reshape(-1, len(y))
    grid_mu, grid_tau, grid_theta = grid_schools(y, sigma)
    print("school   measured      posterior mean (sd)   exact mean")
    for j in range(len(y)):
        print(f"   {'ABCDEFGH'[j]}     {y[j]:4.0f} +/- {sigma[j]:2.0f}     {theta[:, j].mean():5.1f} ({theta[:, j].std():.1f})          {grid_theta[j]:5.1f}")
    print(f"overall mean mu:  {kept['mu'].mean():.1f} ({kept['mu'].std():.1f})   exact {grid_mu:.1f}")
    print(f"spread tau:       {kept['tau'].mean():.1f} ({kept['tau'].std():.1f})   exact {grid_tau:.1f}   median {np.median(kept['tau']):.1f}")

    names = [("mu", kept["mu"]), ("tau", kept["tau"])] + [(f"theta {'ABCDEFGH'[j]}", kept["theta"][:, :, j]) for j in range(len(y))]
    worst_rhat = max(split_rhat(values) for _, values in names)
    least = min((sum(effective_size(c) for c in values), name) for name, values in names)
    print(f"largest R-hat {worst_rhat:.3f}; smallest effective sample size {least[0]:,.0f} (for {least[1]}) of {kept['mu'].size:,d} draws")

    best = np.bincount(theta.argmax(axis=1), minlength=len(y)) / len(theta)
    print(f"P(school A has the largest true effect) = {best[0]:.2f}   P(A's effect exceeds 28) = {np.mean(theta[:, 0] > 28):.3f}   P(A's effect is positive) = {np.mean(theta[:, 0] > 0):.2f}")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Topic models.** Latent Dirichlet allocation, which discovers the topics in a collection of documents, is often fitted by a collapsed Gibbs sampler that reassigns one word's topic at a time. (scikit-learn and Gensim fit it by optimisation instead, with variational inference.)
- **Image analysis.** The original application: each pixel is redrawn given its neighbours, for denoising and segmentation. The restricted Boltzmann machines from which the deep belief networks of 2006 were built were trained with a few sweeps of Gibbs sampling per update.
- **Missing data.** Multiple imputation, the standard treatment of missing values in surveys and clinical trials, cycles through the variables and redraws each one's missing entries given the others.
- **Hierarchical models in applied science.** Clinical trials across hospitals, test scores across schools, species across sites, small-area estimates from national surveys. BUGS and JAGS made these routine in the 1990s and 2000s.
- **Genetics.** Inferring population structure and ancestry from genotypes, as in the widely used STRUCTURE program, by alternately assigning individuals to populations and re-estimating each population's gene frequencies.
- **Masked language models.** Repeatedly masking one token and resampling it given the rest of the sentence is a Gibbs-style sampler, and was studied as a way to generate text from BERT-like models.

### The papers

{% include paper.html id="geman-1984" %}

{% include paper.html id="gelfand-1990" %}

## Limits

- **Dependence between unknowns slows it without limit.** The autocorrelation time grows like 1/(1 − ρ²), and hierarchical models with weakly informed groups produce exactly this dependence between group effects and their spread.
- **It moves along the axes of your parameterisation.** The same posterior written in different coordinates can mix a hundred times faster or slower. Finding good coordinates is a skill.
- **Several separated peaks defeat it**, as they defeat every local sampler: moving between peaks one coordinate at a time requires passing through improbable intermediate states.
- **Conditionals must be available or cheap.** When every conditional needs a Metropolis step, the method keeps its coordinate-wise slowness and loses its main advantage.
- **Cost per sweep grows with the number of unknowns**, and with dependence the number of sweeps grows too. For large smooth models, samplers that move all unknowns together using slopes scale far better.

## Check yourself

<details class="check">
<summary>x and y are standard bell curves with correlation 0.6, and the current point is (x, y) = (1.0, 2.0). Describe the next Gibbs update of x.</summary>
<p>Hold y at 2.0. Draw x from a bell curve with mean 0.6 × 2.0 = 1.2 and spread √(1 − 0.36) = 0.8. The draw is always accepted.</p>
</details>

<details class="check">
<summary>A school's measurement is 20 with standard error 10. Given μ = 8 and τ = 5, what is the mean of its full conditional?</summary>
<p>Precisions are 1/100 = 0.01 for the data and 1/25 = 0.04 for the population. The mean is (20 × 0.01 + 8 × 0.04) / 0.05 = 0.52 / 0.05 = 10.4. The population is four times as precise as the measurement, so the estimate lands four fifths of the way towards μ.</p>
</details>

<details class="check">
<summary>Why is a Gibbs update never rejected?</summary>
<p>It is a Metropolis-Hastings step whose proposal is the exact conditional distribution of that unknown. The target ratio and Hastings' correction cancel, so the acceptance probability is 1.</p>
</details>

<details class="check">
<summary>A Gibbs sampler for two unknowns has an effective sample size of 12 per 1,000 sweeps. What does that tell you about the posterior, and name two remedies.</summary>
<p>The two unknowns are strongly correlated in the posterior (around 0.99), so axis-parallel moves are tiny. Remedies: update the two together as a block; reparameterise so that the new unknowns are nearly independent; or use a sampler that moves in all directions at once.</p>
</details>

<details class="check">
<summary>One unknown's full conditional is not a standard distribution. What do you do?</summary>
<p>Update it with a single Metropolis-Hastings step (or a slice-sampling step) that targets its conditional, and keep the exact draws for the others. Each kind of update leaves the target unchanged, so the combination is valid.</p>
</details>

<details class="check">
<summary>In the schools model, what would the posterior means look like if τ were known to be 0, and if τ were known to be enormous?</summary>
<p>With τ = 0 all schools share one effect, and every posterior mean is the pooled estimate, 7.7. With τ enormous the population carries no information, and each posterior mean is the school's own measurement. The hierarchical model averages over the values of τ the data support, which lands in between.</p>
</details>
