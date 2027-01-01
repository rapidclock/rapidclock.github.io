---
title: "Bayesian Inference"
description: "Seven of ten users completed the new checkout. What is the true rate, and how sure can you be? Bayesian inference answers with a whole distribution of belief. Compute one by hand, on a grid and exactly, learn to read it, and see why most real models are handled by drawing samples: the problem the next five pages solve."
level: Intermediate
time: 25 min
math: true
prereqs:
  - /ai/math/probability/
  - /ai/math/continuous-distributions/
  - /ai/monte-carlo/sampling-from-distributions/
next:
  - /ai/monte-carlo/metropolis-hastings/
---

## The problem

You ship a new checkout flow to ten users. Seven complete a purchase. Your manager asks: what is the completion rate of the new flow?

"Seventy percent" is the obvious reply, and you know it is too confident. Ten users is very few. A flow with a true rate of 50% would produce seven or more completions out of ten about one time in six. A flow with a true rate of 85% would produce seven or fewer about as often.

The questions your manager actually cares about are different in kind: Is the rate above 50%? How likely is that? Is it better than the old flow's 21%? If we roll it out to the next 20 users, how many sales should we plan for?

Every tool so far has started from a known model and simulated forward: given the rate, what data would appear? These questions run the other way. You have the data and want the rate, and since ten observations cannot pin it down, an honest answer has to be a range of rates with a degree of belief attached to each.

So the question for this page: **how do you go from observed data to a distribution over the unknown quantity that produced it, and what do you do with that distribution once you have it?**

## Building the idea

### Step 1: Three suspects

Start small. Suppose the rate can only be one of three values: 0.3, 0.5 or 0.7. Before seeing data you have no reason to favour any, so each gets a belief of one third.

Now the data: 7 completions, 3 failures. For each candidate rate, ask how probable that exact record would be. If the rate is θ, each completion has probability θ and each failure 1 − θ, so the record's probability is

$$\theta^7 (1-\theta)^3$$

For 0.3 that is 0.3⁷ × 0.7³ = 0.000075. For 0.5 it is 0.00098. For 0.7 it is 0.0022. The rate 0.7 makes the observed data thirty times more probable than 0.3 does.

[Bayes' rule](/ai/math/probability/) says how to combine what you believed with what you saw: multiply each candidate's prior belief by the probability it gives the data, then rescale so that the three results add up to 1.

```text
likelihood of 7 in 10 at rates 0.3, 0.5, 0.7: [7.5014100e-05 9.7656250e-04 2.2235661e-03]
posterior                                  : [0.023 0.298 0.679]
```

After the data, 0.7 holds 68% of the belief, 0.5 holds 30%, and 0.3 is nearly ruled out at 2%. No candidate is certain, and the numbers say how the belief is divided.

Three names, used constantly from here on.

- The **prior** is the belief in each candidate before the data: one third each.
- The **likelihood** is the probability each candidate gives to the data that was observed.
- The **posterior** is the belief after the data: prior times likelihood, rescaled.

$$\text{posterior} \;\propto\; \text{prior} \times \text{likelihood}$$

The symbol ∝ means "proportional to": equal once the right side has been rescaled to total 1.

### Step 2: Every rate is a suspect

The rate is not restricted to three values. Let it be anything from 0 to 1. Use a thousand and one candidates, 0.000, 0.001, ..., 1.000, each with the same prior, and do exactly the same arithmetic.

The result is a curve over θ: low near 0, rising to a peak at 0.7, falling to zero at 1. That curve is the **posterior distribution**. It is the complete answer to "what is the rate?", and every other answer is read off it.

```text
7 of 10, flat prior:      mean 0.667  95% interval 0.39 to 0.89  P(rate > 0.5) = 0.886  peak at 0.70
```

**The peak** is at 0.70, the rate that best explains the data.

**The mean** is 0.667. It is below the peak because the curve is lopsided: there is more room for the rate to be much lower than 0.7 than much higher.

**The 95% interval** runs from 0.39 to 0.89. It is the central range holding 95% of the belief, called a **credible interval**. Ten users leave the rate uncertain across half of all possible values, and the curve says so plainly.

**The probability that the rate exceeds 0.5** is 0.886: the area under the curve to the right of 0.5. This is a direct answer to the manager's question, of a kind the confidence intervals of earlier pages cannot give. A confidence interval describes how a procedure behaves over many repetitions. A posterior probability is a statement about the unknown itself, given this data and this prior.

### Step 3: More data, and data in instalments

```text
70 of 100, flat prior:    mean 0.696  95% interval 0.60 to 0.78
in two batches (4 of 5, then 3 of 5): largest difference from the one-step posterior 1.7e-18
```

With 70 completions out of 100, the same observed share, the interval shrinks from (0.39, 0.89) to (0.60, 0.78). The posterior narrows as evidence accumulates, at the familiar rate of one over the square root of the sample size.

The second line settles a practical question. Suppose the first five users gave 4 completions and the next five gave 3. Update on the first batch, then use that posterior *as the prior* for the second batch. The result is identical, to seventeen decimal places, to updating once on all ten. Yesterday's posterior is today's prior. Belief can be updated as data arrives, in any order and in any batches, and it ends in the same place.

### Step 4: The prior is part of the answer

A flat prior says that before the experiment, a rate of 99% was as believable as a rate of 30%. If the last twenty checkout designs all converted between 20% and 40%, that is not what you believed. Encode the experience as a prior that is centred near 0.3 and gives little room to rates above 0.6. (It is a cautious one. It leaves half of the belief outside 20% to 40%, in case the new flow is different.)

```text
7 of 10, sceptical prior: mean 0.500  95% interval 0.29 to 0.71
700 of 1,000, sceptical prior: mean 0.696  95% interval 0.67 to 0.72
```

With 10 users, the sceptical prior pulls the posterior mean from 0.667 down to 0.500. The data said 70%, history said 30%, and with so little data the answer lands between. With 1,000 users at the same share, the mean is 0.696 and the prior has almost no effect.

This is the feature of Bayesian inference that draws the most suspicion, and it deserves a straight account.

- The prior matters when data is scarce, which is when you most need all the information you have.
- It stops mattering as data accumulates. Two analysts with different reasonable priors converge.
- It is stated openly. A flat prior is also a choice, often a poor one, and methods that do not mention a prior have assumptions of their own.
- When the conclusion depends on the prior, that is a finding: the data alone does not settle the question. Rerun with two or three defensible priors and report whether the decision changes.

### Step 5: The one case with a formula

For this model the grid was not needed. With a flat prior, the posterior curve θ⁷(1 − θ)³ belongs to a named family, the **Beta distribution**. Beta(a, b) is the curve proportional to θ^(a−1) (1 − θ)^(b−1). The rule is as simple as rules get: start at Beta(1, 1), which is flat. Add one to *a* for every success and one to *b* for every failure. After 7 and 3, the posterior is Beta(8, 4).

NumPy draws from it directly, and anything you want to know becomes an average over the draws.

```text
exact posterior Beta(8, 4), by sampling: mean 0.666  95% interval 0.39 to 0.89  P(rate > 0.5) = 0.886
```

The same mean, interval and probability as the grid gave. A prior and likelihood that combine into a posterior of the same family as the prior are called **conjugate**. A small number of such pairs exist, and they are worth using when the model fits one.

### Step 6: What a pile of samples lets you do

Having the posterior as *samples* instead of a formula turns every question into a line of code. Three examples.

**Compare two unknowns.** The old flow completed 21 of 100. The new one, on a larger test, 30 of 100. Is the new one better? Draw 200,000 believable rates for each from its own posterior and compare them pair by pair.

```text
A/B: P(B better than A) = 0.927   lift +0.088, 95% interval -0.031 to +0.206   P(lift > 0.05) = 0.736
```

In 92.7% of the paired draws the new flow's rate is higher. The lift is +8.8 points on average with a 95% interval from −3.1 to +20.6. And the chance that the lift exceeds 5 points, perhaps the threshold at which the rollout pays for itself, is 74%. The average lift has a simple formula, 31/102 − 22/102. The interval and the two chances take real work to derive. Here each of them is one line on two arrays.

**Predict.** How many of the next 20 users will complete? Take each sampled rate and simulate 20 users with it. The spread of the results contains both sources of uncertainty: not knowing the rate, and the luck of 20 coin flips. This is the **posterior predictive distribution**.

```text
next 20 users, 16 or more complete: 0.280 allowing for uncertainty in the rate; 0.238 if the rate were known to be 0.7
```

The chance of 16 or more sales is 28%. If you had treated the rate as exactly 0.7 you would have said 24%. The outcomes at both extremes are more likely than the plug-in calculation suggests, because the rate itself might be higher or lower than 0.7.

**Decide.** With samples, the expected cost of any decision is an average: for each sampled rate, compute what the decision would cost if that rate were true, and take the mean.

### Step 7: Why this leads to Monte Carlo

Everything so far involved one unknown. Real models have several. Suppose you have 20 measurements and want both the centre and the spread of the distribution they came from. (Libraries and papers call the unknowns of a model its *parameters*.) The posterior is now a surface over two unknowns, and the grid becomes a table.

First the likelihood needs a second look. In Step 1 it was a product of probabilities, one per user. A measurement is continuous, and a single exact value has probability zero ([Distributions as Curves](/ai/math/continuous-distributions/)). Use the *height* of the density there instead. For a candidate centre c and spread s, the likelihood of one measurement x is the height at x of the bell curve with that centre and spread, and the likelihood of 20 independent measurements is the product of the 20 heights. Heights are not probabilities, but only their ratios between candidates matter, and the rescaling removes the rest.

Products of many small numbers underflow, so work in logarithms, where the product becomes a sum:

$$\log(\text{prior} \times \text{likelihood}) = \log \text{prior}(c, s) + \sum_i \log \text{height}(x_i;\, c, s)$$

For a bell curve, log height = −log s − (x − c)²/(2s²), plus a constant that is the same for every candidate and can be dropped. The prior used here is flat in the centre and proportional to 1/s in the spread, which treats a doubling of the spread as equally plausible at any scale, so its log is −log s. **This is the standard way to write a model: the log prior, plus the log height (or log probability) of each data point.** With that one function the method of the next page can sample from the posterior. Gibbs sampling takes the same product apart, one unknown at a time, and Hamiltonian Monte Carlo needs its slope as well.

```text
two unknowns on a 201 x 141 grid (28,341 points): centre 5.20 (4.92 to 5.48), spread 0.62 (0.45 to 0.87)
   2 unknowns at 100 grid values each: 1e+04 points
   5 unknowns at 100 grid values each: 1e+10 points
  10 unknowns at 100 grid values each: 1e+20 points
  20 unknowns at 100 grid values each: 1e+40 points
```

For two unknowns the grid has 28,000 cells, and it works. The lines beneath are the grid's fate as unknowns are added: 10 billion cells for five unknowns, and for twenty, 10⁴⁰. A machine that filled in a billion cells a second since the universe began would have completed less than a trillionth of that table. This is the curse of dimensionality from [How Wrong Is the Estimate](/ai/monte-carlo/error-and-sample-size/) again, and useful models routinely have hundreds or thousands of unknowns.

Look at where exactly the difficulty lies. At any single setting of the unknowns you can compute prior × likelihood, the *unnormalised* posterior, with a few lines of arithmetic. What you cannot do is the rescaling. The scale factor is the sum of prior × likelihood over *every* possible setting, a number called the **evidence** or marginal likelihood, and summing over every setting is the grid.

So the position is this:

- you can compute a curve proportional to the posterior at any point you choose
- you cannot compute its total, so you cannot normalise it
- and what you need is samples from it, since Step 6 showed that samples answer every question

Earlier pages have two methods that sample from a curve known only up to a constant. [Rejection sampling](/ai/monte-carlo/sampling-from-distributions/) works and wastes all but a vanishing share of its tries beyond a few dimensions. [Importance sampling](/ai/monte-carlo/importance-sampling/) works and its weights collapse onto a handful of samples as dimensions grow. Both fail for the same reason: they propose points blindly across the whole space, and in a large space the posterior occupies almost none of it.

The method that broke this open keeps one point that is already in a believable region and moves it step by step, never leaving. That is a Markov chain, and it starts on [the next page](/ai/monte-carlo/metropolis-hastings/).

### Step 8: When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- little data, and real prior knowledge worth using
- the decision needs a probability ("how likely is B better?") or an expected cost
- many related groups to estimate at once, where each can borrow strength from the others ([Gibbs Sampling](/ai/monte-carlo/gibbs-sampling/))
- predictions should carry their uncertainty forward

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- plenty of data and a simple question: the answer will match a plain estimate with a bootstrap interval, for more work
- no defensible prior, and too little data for the choice not to matter
- the likelihood cannot be written down (though simulation-based variants exist)
- results are needed in milliseconds, and the model needs minutes of sampling

</div>
</div>

## What people get wrong

- **"The posterior tells you the true rate."** It tells you what to believe about the rate given the model, the prior and the data. If the model is wrong (users are not independent, the rate changed mid-test), the posterior is a confident answer to a different question.
- **"A flat prior is objective."** It is a specific claim, that all values are equally plausible beforehand, and it is often unreasonable. It also depends on how the unknown is written down: flat in the rate is not flat in the odds.
- **"Use the data to pick the prior, then update on the data."** That counts the data twice and produces intervals that are too narrow. The prior must come from information other than the data being analysed.
- **"A 95% credible interval and a 95% confidence interval are the same thing."** With plenty of data and a mild prior they are numerically close. They mean different things, and with little data or a strong prior they can differ widely.
- **"The most probable value is the best summary."** The peak ignores the shape. For lopsided posteriors the mean, the median and above all the interval say more.
- **"Bayesian methods need a formula for the posterior."** Only the conjugate cases have one. For all others there are approximations: a grid for one or two unknowns, a simple curve fitted to the posterior, or samples. Sampling is the most general of the three, which is why this page is in this section.

## Try it yourself

{% include viz.html type="bayes-update" %}

The dashed curve is the prior, the rose curve the likelihood, the solid curve the posterior. The data is generated from a hidden true rate.

1. Press **Observe a success** once. With one observation the posterior is already a ramp: rates near 0 have become hard to believe. Press **Observe a failure** and see it bend back.
2. Press **Observe 10 users** a few times. Watch the shaded interval narrow. The rose likelihood and the solid posterior lie on top of each other all the time: with a flat prior, the posterior is the likelihood, rescaled.
3. Press **Start over**, choose the **Sceptical** prior and observe 10 users. The posterior sits between the prior and the likelihood. Observe 100 more. Where is it now? (Almost on the likelihood. With seed 1, 77 of the 110 users completed, a share of 0.70, and the posterior mean is 0.667.)
4. Start over with the **Strong** prior and observe 10. The posterior has hardly moved. How many users does it take to overturn this prior? (This prior is Beta(30, 70), worth as much as 100 users. With seed 1 the posterior mean is 0.33 after 10 users, 0.51 after 110 and 0.68 after 1,010.)
5. Set the **True rate** to 0.5 with a flat prior and observe 100 users. What is the probability that the rate is above 0.5? Change the seed, press **Start over** and try again. (Seeds 1 to 5 give about 72%, 42%, 2%, 28% and 42%. When the true rate is exactly 0.5, chance alone decides on which side the data falls.)

## Build it by hand

**What you will have at the end.** Bayes' rule as a two-line function on a grid, applied to three candidates, a thousand, and a two-unknown model, and the same posterior by exact sampling, used to compare two rates and to predict.

**Before you start.** Bayes' rule from [Probability](/ai/math/probability/), and densities and cumulative curves from [Distributions as Curves](/ai/math/continuous-distributions/).

### Build 1: Bayes' rule on a grid

```python
def posterior_on_grid(prior: np.ndarray, likelihood: np.ndarray) -> np.ndarray:
    """Bayes' rule for a list of candidate values: multiply, then scale so the results add up to 1."""
    unnormalised = prior * likelihood
    return unnormalised / unnormalised.sum()
```

The entire method. `prior` and `likelihood` are arrays with one entry per candidate value.

```python
def coin_likelihood(theta: np.ndarray, successes: int, failures: int) -> np.ndarray:
    """How probable this exact record of successes and failures is, for each candidate rate theta."""
    return theta**successes * (1 - theta) ** failures
```

One factor per user makes a tiny number. For 7,000 completions in 10,000 it underflows to 0 at every rate, and the posterior comes out as `nan`. For large tests use the Beta distribution of Step 5, or add logarithms as in Step 7.

```python
def summarise(values: np.ndarray, weights: np.ndarray) -> tuple[float, float, float]:
    """Mean and central 95% interval of a distribution given as weights on a grid of values."""
    mean = float(np.sum(values * weights))
    running = np.cumsum(weights)
    low = float(values[np.searchsorted(running, 0.025)])
    high = float(values[np.searchsorted(running, 0.975)])
    return mean, low, high
```

`np.cumsum(weights)` is the cumulative curve on the grid. The interval's ends are the values at which it passes 2.5% and 97.5%.

### Build 2: Three candidates, then a thousand

```python
candidates = np.array([0.3, 0.5, 0.7])
prior = np.array([1 / 3, 1 / 3, 1 / 3])
likelihood = coin_likelihood(candidates, 7, 3)
print("likelihood of 7 in 10 at rates 0.3, 0.5, 0.7:", likelihood)
print("posterior                                  :", np.round(posterior_on_grid(prior, likelihood), 3))
```

```python
theta = np.linspace(0, 1, 1_001)
flat = np.ones_like(theta)
post = posterior_on_grid(flat, coin_likelihood(theta, 7, 3))
mean, low, high = summarise(theta, post)
print(f"\n7 of 10, flat prior:      mean {mean:.3f}  95% interval {low:.2f} to {high:.2f}  P(rate > 0.5) = {post[theta > 0.5].sum():.3f}  peak at {theta[post.argmax()]:.2f}")
```

```python
mean, low, high = summarise(theta, posterior_on_grid(flat, coin_likelihood(theta, 70, 30)))
print(f"70 of 100, flat prior:    mean {mean:.3f}  95% interval {low:.2f} to {high:.2f}")
first = posterior_on_grid(flat, coin_likelihood(theta, 4, 1))                 # first five users: 4 completed
then = posterior_on_grid(first, coin_likelihood(theta, 3, 2))                 # next five: 3 completed
print(f"in two batches (4 of 5, then 3 of 5): largest difference from the one-step posterior {np.abs(then - post).max():.1e}")
```

```python
sceptical = theta**2 * (1 - theta) ** 6                                       # past flows converted around 30%
for label, s, f in (("7 of 10", 7, 3), ("700 of 1,000", 700, 300)):
    mean, low, high = summarise(theta, posterior_on_grid(sceptical, coin_likelihood(theta, s, f)))
    print(f"{label}, sceptical prior: mean {mean:.3f}  95% interval {low:.2f} to {high:.2f}")
```

The sceptical prior θ²(1 − θ)⁶ is the curve Beta(3, 7), with its mean at 0.3.

### Build 3: The exact posterior, by sampling

```python
rng = np.random.default_rng(0)

draws = rng.beta(1 + 7, 1 + 3, size=200_000)
print(f"\nexact posterior Beta(8, 4), by sampling: mean {draws.mean():.3f}  95% interval {np.percentile(draws, 2.5):.2f} to {np.percentile(draws, 97.5):.2f}  P(rate > 0.5) = {np.mean(draws > 0.5):.3f}")
```

```python
rate_a = rng.beta(1 + 21, 1 + 79, size=200_000)            # old flow: 21 of 100 completed
rate_b = rng.beta(1 + 30, 1 + 70, size=200_000)            # new flow: 30 of 100 completed
lift = rate_b - rate_a
print(f"A/B: P(B better than A) = {np.mean(lift > 0):.3f}   lift {lift.mean():+.3f}, 95% interval {np.percentile(lift, 2.5):+.3f} to {np.percentile(lift, 97.5):+.3f}   P(lift > 0.05) = {np.mean(lift > 0.05):.3f}")
```

Each flow has its own posterior, Beta(1 + successes, 1 + failures). Subtracting the two arrays of draws gives draws of the lift.

```python
future = rng.binomial(20, draws)                           # for each believable rate, simulate the next 20 users
plug_in = rng.binomial(20, 0.7, size=200_000)
print(f"next 20 users, 16 or more complete: {np.mean(future >= 16):.3f} allowing for uncertainty in the rate; {np.mean(plug_in >= 16):.3f} if the rate were known to be 0.7")
```

`rng.binomial(20, draws)` simulates 20 users once for *each* sampled rate, so the uncertainty in the rate flows into the prediction.

### Build 4: Two unknowns

```python
def log_likelihood_normal(data: np.ndarray, centre: np.ndarray, spread: np.ndarray) -> np.ndarray:
    """Log-probability of the data under a bell curve, for every (centre, spread) pair on a grid."""
    squared = ((data[:, None, None] - centre[None, :, :]) ** 2).sum(axis=0)
    return -len(data) * np.log(spread) - squared / (2 * spread**2)
```

For every (centre, spread) pair on the grid, this adds up the log-probability of all 20 data points under a bell curve with that centre and spread. Logs are used because the product of 20 small probabilities would underflow.

```python
data = rng.normal(5.2, 0.6, size=20)                       # 20 measurements; centre and spread both unknown
centres = np.linspace(4.2, 6.2, 201)
spreads = np.linspace(0.2, 1.6, 141)
c, s = np.meshgrid(centres, spreads, indexing="ij")
log_post = log_likelihood_normal(data, c, s) - np.log(s)   # a prior that favours no particular scale
post2 = np.exp(log_post - log_post.max())
post2 /= post2.sum()
centre_mean, centre_low, centre_high = summarise(centres, post2.sum(axis=1))
spread_mean, spread_low, spread_high = summarise(spreads, post2.sum(axis=0))
print(f"\ntwo unknowns on a {len(centres)} x {len(spreads)} grid ({post2.size:,d} points): centre {centre_mean:.2f} ({centre_low:.2f} to {centre_high:.2f}), spread {spread_mean:.2f} ({spread_low:.2f} to {spread_high:.2f})")
for unknowns in (2, 5, 10, 20):
    print(f"  {unknowns:2d} unknowns at 100 grid values each: {100.0**unknowns:.0e} points")
```

`np.meshgrid` builds the two-dimensional grid. Subtracting the largest log-value before exponentiating keeps the numbers in range, the same device as on the importance sampling page. Summing the table along one axis gives the posterior of one unknown on its own, whatever the other is: its **marginal** distribution.

### Check it

Run the complete program. It prints:

```text
likelihood of 7 in 10 at rates 0.3, 0.5, 0.7: [7.5014100e-05 9.7656250e-04 2.2235661e-03]
posterior                                  : [0.023 0.298 0.679]

7 of 10, flat prior:      mean 0.667  95% interval 0.39 to 0.89  P(rate > 0.5) = 0.886  peak at 0.70
70 of 100, flat prior:    mean 0.696  95% interval 0.60 to 0.78
in two batches (4 of 5, then 3 of 5): largest difference from the one-step posterior 1.7e-18
7 of 10, sceptical prior: mean 0.500  95% interval 0.29 to 0.71
700 of 1,000, sceptical prior: mean 0.696  95% interval 0.67 to 0.72

exact posterior Beta(8, 4), by sampling: mean 0.666  95% interval 0.39 to 0.89  P(rate > 0.5) = 0.886
A/B: P(B better than A) = 0.927   lift +0.088, 95% interval -0.031 to +0.206   P(lift > 0.05) = 0.736
next 20 users, 16 or more complete: 0.280 allowing for uncertainty in the rate; 0.238 if the rate were known to be 0.7

two unknowns on a 201 x 141 grid (28,341 points): centre 5.20 (4.92 to 5.48), spread 0.62 (0.45 to 0.87)
   2 unknowns at 100 grid values each: 1e+04 points
   5 unknowns at 100 grid values each: 1e+10 points
  10 unknowns at 100 grid values each: 1e+20 points
  20 unknowns at 100 grid values each: 1e+40 points
```

- The three-candidate posterior matches the hand calculation: 0.023, 0.298, 0.679.
- The grid and the Beta samples agree on the mean (0.667), the interval (0.39 to 0.89) and P(rate > 0.5) (0.886).
- The two-unknown grid recovers values near those that generated the data (centre 5.2, spread 0.6).

**Break it on purpose.** Count the data twice. After the line that computes `post` in the grid experiment, add

```text
post = posterior_on_grid(post, coin_likelihood(theta, 7, 3))
```

The line becomes:

```text
7 of 10, flat prior:      mean 0.682  95% interval 0.48 to 0.85  P(rate > 0.5) = 0.960  peak at 0.70
```

The interval has narrowed from (0.39, 0.89) to (0.48, 0.85) and the probability that the rate exceeds 0.5 has risen from 89% to 96%. The model now believes it has seen 14 completions in 20. No new information arrived. (The line about the two batches changes too, to 1.1e-03, because it compares them with this spoiled `post`.) This is what happens, less visibly, whenever a prior is tuned to the data it is about to be combined with.

### Take it further

1. **Your turn.** A support team tests a new reply template. Of 40 tickets answered with it, 34 were resolved first time. The old template's long-run rate is 75%. With a flat prior, what is the posterior, and how would you compute the probability that the new template is better than 75%? *Answer: Beta(35, 7). Draw from `rng.beta(35, 7, size=...)` and take the share of draws above 0.75, about 0.92.*
2. Repeat the A/B comparison with a prior of Beta(3, 7) for both flows. Does P(B better than A) change much? Why not? *Answer: hardly, 0.919 in place of 0.927. The prior counts like 10 imaginary users against 100 real ones, and it pulls both flows towards the same 30%.*
3. Compute the posterior for 0 successes in 10 trials with a flat prior. What is the 95% upper limit on the rate, and how does it compare with the rule of three? *Answer: the posterior is Beta(1, 11), and 95% of it lies below 0.24. The rule of three says 3/10 = 0.30. It is meant for many trials: for 0 of 100 the two give 0.029 and 0.030.*
4. For the two-unknown model, plot or print the posterior probability that the spread exceeds 0.8. *Answer: about 0.06. It is the sum of `post2[:, spreads > 0.8]`.*
5. Add an outlier to the 20 measurements with `data = np.append(data, 9.0)` and compute the posterior for the centre again. Then replace the bell curve by a Student-t curve with 1 degree of freedom, whose tails are much heavier: its log height is −log s − log(1 + ((x − c)/s)²). How far does the outlier move the centre under each? *Answer: under the bell curve from 5.20 to 5.38, and the interval grows to 4.93 to 5.84. Under the heavy-tailed curve from 5.09 to 5.11, with the interval 4.84 to 5.43. A curve that allows for far points is not dragged along by one of them.*

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
posterior on a grid (one or two unknowns):
    for each candidate value:
        weight = prior(value) * likelihood(data given value)
    divide all weights by their sum

conjugate shortcut (success/failure data):
    prior Beta(a, b);  posterior Beta(a + successes, b + failures)

with samples from the posterior:
    probability of a claim  = share of samples where it holds
    interval                = percentiles of the samples
    prediction              = simulate new data once per sample

many unknowns:
    the grid is impossible; prior * likelihood can still be computed at any point
    -> draw samples with a Markov chain (next page)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Bayesian inference: turn data into a distribution over the unknown, by a grid, exactly, and by sampling."""
import numpy as np


def posterior_on_grid(prior: np.ndarray, likelihood: np.ndarray) -> np.ndarray:
    """Bayes' rule for a list of candidate values: multiply, then scale so the results add up to 1."""
    unnormalised = prior * likelihood
    return unnormalised / unnormalised.sum()


def summarise(values: np.ndarray, weights: np.ndarray) -> tuple[float, float, float]:
    """Mean and central 95% interval of a distribution given as weights on a grid of values."""
    mean = float(np.sum(values * weights))
    running = np.cumsum(weights)
    low = float(values[np.searchsorted(running, 0.025)])
    high = float(values[np.searchsorted(running, 0.975)])
    return mean, low, high


def coin_likelihood(theta: np.ndarray, successes: int, failures: int) -> np.ndarray:
    """How probable this exact record of successes and failures is, for each candidate rate theta."""
    return theta**successes * (1 - theta) ** failures


def log_likelihood_normal(data: np.ndarray, centre: np.ndarray, spread: np.ndarray) -> np.ndarray:
    """Log-probability of the data under a bell curve, for every (centre, spread) pair on a grid."""
    squared = ((data[:, None, None] - centre[None, :, :]) ** 2).sum(axis=0)
    return -len(data) * np.log(spread) - squared / (2 * spread**2)


def main() -> None:
    rng = np.random.default_rng(0)

    candidates = np.array([0.3, 0.5, 0.7])
    prior = np.array([1 / 3, 1 / 3, 1 / 3])
    likelihood = coin_likelihood(candidates, 7, 3)
    print("likelihood of 7 in 10 at rates 0.3, 0.5, 0.7:", likelihood)
    print("posterior                                  :", np.round(posterior_on_grid(prior, likelihood), 3))

    theta = np.linspace(0, 1, 1_001)
    flat = np.ones_like(theta)
    post = posterior_on_grid(flat, coin_likelihood(theta, 7, 3))
    mean, low, high = summarise(theta, post)
    print(f"\n7 of 10, flat prior:      mean {mean:.3f}  95% interval {low:.2f} to {high:.2f}  P(rate > 0.5) = {post[theta > 0.5].sum():.3f}  peak at {theta[post.argmax()]:.2f}")

    mean, low, high = summarise(theta, posterior_on_grid(flat, coin_likelihood(theta, 70, 30)))
    print(f"70 of 100, flat prior:    mean {mean:.3f}  95% interval {low:.2f} to {high:.2f}")
    first = posterior_on_grid(flat, coin_likelihood(theta, 4, 1))                 # first five users: 4 completed
    then = posterior_on_grid(first, coin_likelihood(theta, 3, 2))                 # next five: 3 completed
    print(f"in two batches (4 of 5, then 3 of 5): largest difference from the one-step posterior {np.abs(then - post).max():.1e}")

    sceptical = theta**2 * (1 - theta) ** 6                                       # past flows converted around 30%
    for label, s, f in (("7 of 10", 7, 3), ("700 of 1,000", 700, 300)):
        mean, low, high = summarise(theta, posterior_on_grid(sceptical, coin_likelihood(theta, s, f)))
        print(f"{label}, sceptical prior: mean {mean:.3f}  95% interval {low:.2f} to {high:.2f}")

    draws = rng.beta(1 + 7, 1 + 3, size=200_000)
    print(f"\nexact posterior Beta(8, 4), by sampling: mean {draws.mean():.3f}  95% interval {np.percentile(draws, 2.5):.2f} to {np.percentile(draws, 97.5):.2f}  P(rate > 0.5) = {np.mean(draws > 0.5):.3f}")

    rate_a = rng.beta(1 + 21, 1 + 79, size=200_000)            # old flow: 21 of 100 completed
    rate_b = rng.beta(1 + 30, 1 + 70, size=200_000)            # new flow: 30 of 100 completed
    lift = rate_b - rate_a
    print(f"A/B: P(B better than A) = {np.mean(lift > 0):.3f}   lift {lift.mean():+.3f}, 95% interval {np.percentile(lift, 2.5):+.3f} to {np.percentile(lift, 97.5):+.3f}   P(lift > 0.05) = {np.mean(lift > 0.05):.3f}")

    future = rng.binomial(20, draws)                           # for each believable rate, simulate the next 20 users
    plug_in = rng.binomial(20, 0.7, size=200_000)
    print(f"next 20 users, 16 or more complete: {np.mean(future >= 16):.3f} allowing for uncertainty in the rate; {np.mean(plug_in >= 16):.3f} if the rate were known to be 0.7")

    data = rng.normal(5.2, 0.6, size=20)                       # 20 measurements; centre and spread both unknown
    centres = np.linspace(4.2, 6.2, 201)
    spreads = np.linspace(0.2, 1.6, 141)
    c, s = np.meshgrid(centres, spreads, indexing="ij")
    log_post = log_likelihood_normal(data, c, s) - np.log(s)   # a prior that favours no particular scale
    post2 = np.exp(log_post - log_post.max())
    post2 /= post2.sum()
    centre_mean, centre_low, centre_high = summarise(centres, post2.sum(axis=1))
    spread_mean, spread_low, spread_high = summarise(spreads, post2.sum(axis=0))
    print(f"\ntwo unknowns on a {len(centres)} x {len(spreads)} grid ({post2.size:,d} points): centre {centre_mean:.2f} ({centre_low:.2f} to {centre_high:.2f}), spread {spread_mean:.2f} ({spread_low:.2f} to {spread_high:.2f})")
    for unknowns in (2, 5, 10, 20):
        print(f"  {unknowns:2d} unknowns at 100 grid values each: {100.0**unknowns:.0e} points")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **A/B testing.** Many experimentation platforms report "probability that B beats A" and "expected loss", computed as in Step 6.
- **Spam filtering.** The classic Bayesian filter keeps counts of how often each word appears in spam and in legitimate mail, and updates a message's spam probability word by word.
- **Election and sports forecasting.** Polls are combined with a prior from past elections and updated as new polls arrive. In the Bayesian forecasting models, the published win probabilities are posterior predictive simulations.
- **Clinical trials.** Adaptive trials update the posterior for each treatment as patients are treated and shift enrolment towards the arm that is doing better.
- **Recommendation and advertising.** Thompson sampling chooses which item to show by drawing one sample from each item's posterior and picking the largest, which balances trying uncertain options against using proven ones.
- **Machine learning.** Weight decay is the footprint of a bell-curve prior on a network's weights. Some language-model evaluations now report intervals for the difference between two models, the subject of [the third project](/ai/monte-carlo/project-comparing-models/).
- **Science.** The masses and spins of the black holes behind the first gravitational-wave detections were reported as posterior distributions, obtained by the sampling methods of the next pages.

## Limits

- **The posterior is only as good as the model.** Bayes' rule assumes the likelihood describes how the data really arises. Checking that it does, by comparing simulated data from the fitted model with the real data, is a necessary step and is treated in the third project.
- **Priors for many unknowns are hard to think about.** One rate is easy. A prior over a thousand interacting quantities has consequences nobody intended, and has to be examined by simulating from it.
- **Computation is the bottleneck.** Outside the conjugate cases and the smallest models, obtaining the posterior usually means running a sampler, for seconds to days, and then checking that the sampler worked.
- **The evidence is especially hard.** Comparing two different *models* by their evidence requires the very integral that sampling methods avoid.
- **It answers the question asked.** "Given this model, what should I believe?" is not "is this model any good?", and a tight posterior from a poor model is one of the ways to be precisely wrong.

## Check yourself

<details class="check">
<summary>You have two candidate rates, 0.2 and 0.8, with equal priors, and observe 2 successes in 3 trials. What is the posterior?</summary>
<p>Likelihoods: 0.2² × 0.8 = 0.032 and 0.8² × 0.2 = 0.128. With equal priors the posterior is proportional to these: 0.032/0.16 = 0.2 and 0.128/0.16 = 0.8.</p>
</details>

<details class="check">
<summary>With a flat prior you observe 3 successes and 1 failure. Which Beta distribution is the posterior, and what is its mean?</summary>
<p>Beta(4, 2). Its mean is a/(a + b) = 4/6 ≈ 0.667, not the observed share of 0.75: a flat prior acts like one imaginary success and one imaginary failure.</p>
</details>

<details class="check">
<summary>Two analysts use different priors and get noticeably different posteriors from the same data. What does that tell you?</summary>
<p>That the data is not yet strong enough to settle the question by itself. The honest report states both results and what further data would be needed for them to agree.</p>
</details>

<details class="check">
<summary>You have 10,000 posterior samples of a failure rate. How do you get the probability that the rate is below 1%, and a prediction of how many of the next 500 units will fail?</summary>
<p>The probability is the share of samples below 0.01. For the prediction, draw one binomial(500, rate) count for each sampled rate and look at the distribution of those counts.</p>
</details>

<details class="check">
<summary>What exactly can you compute cheaply for a model with 500 unknowns, and what can you not?</summary>
<p>At any one setting of the 500 unknowns you can compute prior × likelihood, a number proportional to the posterior there. You cannot compute the constant that normalises it, because that requires summing over all settings, and so you cannot tabulate the posterior or its averages directly.</p>
</details>

<details class="check">
<summary>Why is the posterior predictive distribution wider than the prediction made by plugging in the single best estimate of the rate?</summary>
<p>It includes two sources of variation: the randomness of future outcomes at a given rate, and uncertainty about the rate itself. Plugging in one value leaves out the second.</p>
</details>
