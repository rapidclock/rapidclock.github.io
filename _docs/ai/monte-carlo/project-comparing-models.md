---
title: "Project: Comparing Two Models"
description: "The third guided project answers the question every machine-learning team asks weekly: model B scored higher than model A, so is it better? Use the bootstrap and a permutation test on the overall score, see why category breakdowns mislead, build a hierarchical Bayesian model that shares strength between categories, sample it with HMC, run the diagnostics, check the model against the data, and turn the posterior into a decision."
level: Advanced
time: 45 min
math: true
prereqs:
  - /ai/monte-carlo/bootstrap/
  - /ai/monte-carlo/bayesian-inference/
  - /ai/monte-carlo/mcmc-diagnostics/
  - /ai/monte-carlo/hamiltonian-monte-carlo/
next:
  - /ai/monte-carlo/choosing-a-method/
papers:
  - miller-2024
  - efron-morris-1977
---

## The problem

Your team has a production language model, A, and a candidate to replace it, B. You run both on your benchmark: 600 questions in 12 categories. A gets 63.0% right. B gets 67.0%.

A colleague says four points is a clear win, ship it. Another says the benchmark is too small to tell. A third has looked at the breakdown: B is 32 points better at logic puzzles and 13 points *worse* at medicine, and you serve a lot of medical questions.

Each of them is reading something real in the data, and all three could be wrong. **Is B better? By how much? Where? And how sure are you of each of those?**

This project answers with the tools of the whole section, in order of increasing power: the standard error, the bootstrap, a permutation test, a Bayesian model sampled by Markov chain Monte Carlo, the diagnostics, and a check of the model against the data. The benchmark is simulated, so the truth is known and every method can be marked against it.

## Building the idea

### Step 1: The data

```text
600 questions: model A 63.0% correct, model B 67.0% correct, difference +4.0%
both right 290, both wrong 110, only A right 88, only B right 112
```

Because both models answered the *same* questions, each question falls into one of four boxes. Both models were right on 290 and both wrong on 110. Those 400 questions say nothing about which model is better. All the information on the comparison is in the 200 questions that **split** the models: B alone was right on 112, A alone on 88.

So the four-point gap is really this: of 200 questions that tell the models apart, B won 112. A fair coin tossed 200 times gives 112 or more heads about 5% of the time.

### Step 2: An error bar on the difference

Start with what [The Bootstrap](/ai/monte-carlo/bootstrap/) taught: resample the questions with replacement, recompute the difference, repeat, and look at the spread.

```text
  bootstrap, separate resamples   : standard error 2.72%, 95% interval -1.3% to +9.3%, share of resamples with B ahead 92.3%
  bootstrap, same questions for both: standard error 2.36%, 95% interval -0.5% to +8.7%, share of resamples with B ahead 95.2%
  sign-flip test: a gap this large by chance, if the models were equal: p = 0.104
```

The first line resamples the two models' results separately, as though they had been tested on different questions. The second resamples questions and keeps each question's pair of results together. Pairing gives the smaller error, 2.4 points against 2.7, because a question that is hard for A is usually hard for B, and that shared difficulty cancels in the difference.

The paired interval runs from −0.5 to +8.7 points. It includes zero, barely. In 95% of the resamples B is ahead. Strictly that is a share of resamples, not a probability that B is better, a difference that [Bayesian Inference](/ai/monte-carlo/bayesian-inference/) explained. Here the two agree: a Bayesian analysis of 112 wins in 200 with a flat prior gives a probability of 0.955 that B's true share is above a half.

The third line is the [permutation test](/ai/monte-carlo/bootstrap/) for paired data. If the two models were interchangeable, then on each split question it would be a toss-up which model was the one that got it right. Flip those signs at random many times and see how often the gap is as large as the one observed: about one time in ten.

So far: B is probably better, the plausible size of the gap runs from nothing to nine points, and a result like this would turn up by chance about one time in ten if the models were equal. That is honest, and already more than "four points, ship it".

### Step 3: The breakdown, and why it misleads

Now the colleague with the table.

```text
category        questions   A       B     difference   only B right : only A right
arithmetic        120      84%    82%       -2%          14 : 16
algebra           100      42%    44%       +2%          20 : 18
geometry           80      71%    69%       -3%          11 : 13
Python             60      57%    63%       +7%          13 : 9 
SQL                50      60%    68%       +8%          13 : 9 
logic puzzles      40      52%    85%      +32%          14 : 1 
reading            40      35%    48%      +12%          11 : 6 
summaries          30      70%    73%       +3%           6 : 5 
translation        30      73%    67%       -7%           3 : 5 
science            20      85%    80%       -5%           2 : 3 
law                15      60%    87%      +27%           4 : 0 
medicine           15      67%    53%      -13%           1 : 3 
```

Logic puzzles: +32 points. Law: +27. Medicine: −13. It is tempting to write a report about B's strength in reasoning and its weakness in medicine.

Look at the last column. Medicine has 15 questions, of which four split the models, 1 to 3. The whole "13-point regression" is two questions. Law's +27 points is four questions out of four.

There is a second trap, worse than small samples. Twelve categories give twelve chances for something to look striking. Run the experiment where nothing is going on: two *identical* models, same benchmark design, two thousand times.

```text
2,000 benchmarks on which the two models are truly identical
  the overall difference is 'significant' (p < 0.05) in 4.0% of them
  at least one of the 12 categories is 'significant' in 25.1% of them
```

The overall comparison raises a false alarm 4% of the time, as a 5% test should. But in a quarter of those benchmarks, at least one category shows a "significant" difference between two identical models. Anyone who scans a breakdown for the interesting rows will find some, whatever the truth.

The usual quick fix is to demand much stronger evidence from each category: p below 0.05/12 in place of 0.05, which is called the Bonferroni correction. It keeps the chance of even one false alarm below 5%. It does not bring it to zero: logic puzzles, at 14 to 1, passes with p = 0.001, and Step 7 shows how little was behind it. It also gives no estimates, and it has no way to use the small categories at all.

What is needed is a way to estimate every category's difference that uses the small categories without being fooled by them.

### Step 4: Three ways to treat the categories

**No pooling.** Estimate each category from its own questions alone. This is the table above. Large categories are fine and small ones are noise.

**Complete pooling.** Ignore the categories and report one number, B's overall edge. Stable, and blind to any real difference between categories.

**Partial pooling.** Suppose each category has its own true edge, and that these true edges are themselves drawn from some common distribution, with an average μ and a spread τ. If τ is small, the categories are much alike and each one's estimate should lean heavily on the others. If τ is large, they differ and each should stand on its own data. *Let the data say what τ is.*

That third option is a **hierarchical model**, the kind [Gibbs Sampling](/ai/monte-carlo/gibbs-sampling/) fitted to the eight schools. Each category's estimate is pulled towards the overall average, and the pull is strongest where the category has least data of its own. The pulling is called **shrinkage**.

Written out, with δ for a category's edge in log odds. The odds of an event with probability p are p/(1 − p), and the **log odds** are the logarithm of that, a number that can be anything from very negative to very positive. The **sigmoid**, 1/(1 + e^(−x)), turns log odds back into a probability: 0 is 50%, 0.25 is 56%, 0.5 is 62%, 1 is 73% and 2 is 88%.

```text
in category c, B wins each split question with probability  sigmoid(delta_c)
delta_c  ~  Normal(mu, tau)            each category's edge comes from a common distribution
mu       ~  Normal(0, 1)               prior: the average edge is probably modest
tau      ~  HalfNormal(0.5)            prior: categories probably differ by less than a log-odds unit
```

The first line is the likelihood, and it uses only the split questions. An edge of 0 means B wins half of the split questions, and +0.25 means 56%. HalfNormal(0.5) is a bell curve centred on 0 with spread 0.5, keeping only the positive half, since a spread cannot be negative.

There are 14 unknowns: μ, τ and twelve δ's. A grid over all 14 is out of the question, there is no formula, and this is exactly the situation [Bayesian Inference](/ai/monte-carlo/bayesian-inference/) said leads to Monte Carlo.

### Step 5: Sample it, and check the sampler

Two preparations from [Hamiltonian Monte Carlo](/ai/monte-carlo/hamiltonian-monte-carlo/). Sample log τ in place of τ, so that every unknown ranges over all real numbers. And write each δ as μ + τ × η with η a standard normal, the *non-centred* form that removed the funnel on that page. The gradient of the log posterior is a few lines of calculus, given in the build.

Then run four chains from scattered starting points, and before looking at any answer, run the checks from [Is the Chain Working?](/ai/monte-carlo/mcmc-diagnostics/). For comparison, a random-walk Metropolis sampler gets the same amount of computing, with its step tuned to accept about 30% of its moves, inside the band the Metropolis page recommended.

```text
sampling the hierarchical model: 4 chains, 2,000 draws each, the same number of posterior evaluations
  HMC          worst R-hat 1.001; effective draws: smallest 2,505, for mu 8,261, for log tau 2,505; moves accepted, per chain: 94%, 93%, 93%, 93%
  random walk  worst R-hat 1.016; effective draws: smallest 319, for mu 1,533, for log tau 319; moves accepted, per chain: 30%, 29%, 28%, 30%
```

HMC passes: R-hat is 1.001, under the 1.01 threshold, and the least well sampled unknown has 2,505 effective draws, well over 400. It accepts 93% of its moves in every chain, so no chain is stuck. (The 8,261 for μ is more than the 8,000 draws stored. That is the antithetic effect from the HMC page, not an error.)

The random walk fails both tests on the same budget, with R-hat 1.016 and 319 effective draws for log τ, an eighth of HMC's. Its answers might be roughly right, and you would have no grounds for saying so.

**What a failed run looks like.** This posterior has a trap that the diagnostics are there to catch. In `hmc`, start the chains further out: change `rng.normal(0, 0.5, ...)` to `rng.normal(0, 1.5, ...)`. Two of the four chains now start with a large τ, where the slopes are too steep for this step size. Every move they propose is rejected, and they never leave their starting points: the output shows acceptance of 0%, 93%, 93% and 0%. R-hat is 5.9. And the effective sample size still prints 2,480, because it measures the wandering inside each chain. A chain that never moves shows no wandering, and its 2,000 identical draws are still counted like any others: the two chains that do move are worth 1,240 between them. Three lessons. Look at R-hat first: an effective sample size means nothing until R-hat has passed. Look at the acceptance of each chain, not the average. And when R-hat is far above 1, look for a chain that never moved before suspecting anything subtler. Libraries avoid this trap by adapting the step size during warm-up, which this sampler does not do.

**The same model in a library.** In practice you would not write the sampler. This is the whole model in PyMC, run here with PyMC 6.5.

```text
import pymc as pm
import arviz as az

with pm.Model():
    mu = pm.Normal("mu", 0, 1)
    tau = pm.HalfNormal("tau", 0.5)
    eta = pm.Normal("eta", 0, 1, shape=12)                 # non-centred, as above
    delta = pm.Deterministic("delta", mu + tau * eta)
    pm.Binomial("wins", n=pairs, p=pm.math.sigmoid(delta), observed=wins)
    draws = pm.sample(chains=4, target_accept=0.9)         # NUTS, with warm-up that adapts the step size

print(az.summary(draws, var_names=["mu", "tau"]))
print(int(draws["sample_stats"]["diverging"].sum()), "divergences")
```

```text
      mean     sd eti89_lb eti89_ub ess_bulk ess_tail r_hat mcse_mean mcse_sd
mu   0.261  0.189    -0.03     0.57     2511     1967  1.00    0.0038  0.0039
tau   0.33  0.226    0.037     0.74     1286     1951  1.00    0.0061  0.0035
0 divergences
```

Every column is something this section built. `mean` and `sd` describe the posterior. `eti89` is an interval holding the middle 89% of the draws, this library's default level. `ess_bulk` and `ess_tail` are effective sample sizes for the centre and for the tails, `r_hat` is R-hat, and `mcse_mean` is the Monte Carlo standard error of the mean. `target_accept` is the request for a smaller step that the HMC page used against divergences, and the last line counts them. The answers agree with the hand-written sampler's below: 0.26 for μ and about 0.34 for τ.

### Step 6: The answers

```text
overall edge of B, in log odds (true value used to make the data: 0.15)
  mu: mean +0.258, 90% interval -0.051 to +0.571, P(mu > 0) = 0.921
  tau (spread between categories; true 0.25): mean 0.344, 90% interval 0.036 to 0.755
  on a question that splits the two models, B is the one that is right 56.4% of the time
  P(B is better in a new, unseen category) = 0.781
```

Read the lines one at a time.

**μ, the average edge across categories.** The posterior mean is +0.26 log odds, with a 90% interval from −0.05 to +0.57, and the probability that it is positive is 0.92. (The value used to generate the data was 0.15, inside the interval.)

**τ, how much categories differ.** Poorly determined, as it must be from twelve categories: anywhere from 0.04 to 0.76.

**In plain terms.** On a question that splits the models, B is the one that is right about 56% of the time.

**A new category.** If you deploy on a kind of question the benchmark does not cover, the probability that B is better there is 0.78. That is lower than 0.92, because a new category has its own edge, drawn from a distribution whose spread is itself uncertain.

Three different probabilities have now appeared for "B is better": 95% of bootstrap resamples, 0.92 for μ, 0.78 for a new category. They answer three different questions.

| question | answer | from |
| --- | --- | --- |
| On this mix of questions, is B's accuracy higher? | about 95% | paired bootstrap |
| Averaged over categories like these, is B's edge positive? | 0.92 | posterior of μ |
| On a new category, will B be better? | 0.78 | posterior predictive |

Which one matters depends on what you will do with the model. Much confusion in comparing models comes from answering the first question and announcing the third.

### Step 7: The categories, shrunk

```text
category          split      raw     model's estimate (90% interval)    P(B better)    truth
arithmetic        14 : 16   -0.13     +0.09   (-0.38 to +0.50)          0.67        +0.08
algebra           20 : 18   +0.10     +0.19   (-0.23 to +0.56)          0.79        -0.02
geometry          11 : 13   -0.16     +0.10   (-0.42 to +0.54)          0.67        -0.11
Python            13 : 9    +0.35     +0.30   (-0.16 to +0.79)          0.87        +0.05
SQL               13 : 9    +0.35     +0.30   (-0.16 to +0.81)          0.87        +0.27
logic puzzles     14 : 1    +2.27     +0.73   (+0.10 to +1.69)          0.98        +0.09
reading           11 : 6    +0.57     +0.37   (-0.08 to +0.92)          0.91        +0.39
summaries          6 : 5    +0.17     +0.24   (-0.31 to +0.77)          0.79        +0.10
translation        3 : 5    -0.45     +0.10   (-0.59 to +0.65)          0.67        +0.16
science            2 : 3    -0.34     +0.16   (-0.52 to +0.74)          0.72        +0.54
law                4 : 0    +2.20     +0.48   (-0.10 to +1.37)          0.91        +0.29
medicine           1 : 3    -0.85     +0.10   (-0.69 to +0.70)          0.68        +0.02
typical error against the truth: raw 0.935, one number for every category (+0.24) 0.197, model 0.252; true value inside the model's 90% interval in 11 of 12 categories
```

Logic puzzles went from a raw +2.27 to +0.73. The model does not believe that one category has an edge ten times the others' on the strength of fifteen questions. It still thinks B is better there, with probability 0.98, but by far less than the raw figure.

Here even that is wrong, and it is worth seeing why. The true value was +0.09, and 14 wins in 15 from an edge that small is a run of luck with odds of about one in a thousand. With twelve categories, something that unlucky turns up in about one benchmark in a hundred, and no method can see through it. On real data you would have no truth column, and the right reading of this row would be "probably a real edge, much smaller than it looks". The model's intervals are honest on average, not every time.

Law's 4 to 0 became +0.48 against a truth of +0.29. And medicine, the feared regression, went from −0.85 to +0.10 with a 68% probability that B is *better*. The truth was +0.02. There was never a regression in medicine.

The last line is the test that only a simulation allows. Against the true values, the raw estimates are off by 0.94 on average and the model's by 0.25. The model's 90% intervals contain the truth in 11 of 12 categories. (The miss is logic puzzles, where the data were so extreme that even the shrunk interval sits just above the truth. A 90% interval should miss about one time in ten.)

The same line scores the complete pooling of Step 4: one number, +0.24, for every category. It is off by 0.20, slightly *better* than the model. That is not a fluke of this benchmark. Over 120 other benchmarks drawn from the same generator, the typical errors were 0.62 for the raw estimates, 0.27 for one number everywhere and 0.26 for the model. The model beat the raw estimates every time and beat pooling about two times in three. With true edges this alike and categories this small, pooling and the model are about equally accurate. So what the model adds is not accuracy over pooling. It adds an interval for each category, a probability for each, and the ability to let a category stand apart when its data insist, which complete pooling can never do.

Shrinkage is not a trick for making results look tidy. It gives a smaller total error across the categories taken together, which is the surprising result Charles Stein proved in the 1950s. It does not promise to improve every single one: algebra, geometry and summaries, whose raw figures happened to land near the truth, were all moved away from it.

### Step 8: Does the model fit?

A posterior is only as good as its model. [Bayesian Inference](/ai/monte-carlo/bayesian-inference/) introduced the posterior predictive distribution: what the fitted model expects new data to look like. A **posterior predictive check** uses it to test the model: generate fake data from the fitted model and see whether the real data look like it.

The feature to check is the one the hierarchical structure is supposed to capture: how much B's win share varies across categories.

```text
posterior predictive check: spread of B's share of split questions across categories, observed 0.178
  hierarchical model:   replicated data gives 0.144 on average; as spread out as observed in 16% of replications
  one edge everywhere:  replicated data gives 0.128 on average; as spread out as observed in 6% of replications
```

The observed spread is 0.178. Data generated from the hierarchical model have a spread at least that large 16% of the time, so the real data are unremarkable under the model. Under a model with one edge for every category, only 6% of replications are as spread out: that model struggles to explain why the categories look so different, mostly because of logic puzzles. Neither figure is damning. The check supports the richer model, mildly.

### Step 9: The decision

What should the team do?

- **B is probably better overall**, with probability 0.92 to 0.95 depending on the question, by an amount that could be anywhere from zero to nine points.
- **There is no evidence of a regression in any category.** Every category's probability that B is better is above one half. For medicine that is not an all-clear. Its interval, −0.69 to +0.70, has room for a real loss as well as a real gain, and four split questions cannot tell the two apart. If you serve a lot of medical questions, test more of them before you ship.
- **The raw figures for law and medicine are noise. Logic puzzles is probably a real edge, far smaller than the raw +32 points.** Report it with its interval, and test it on more questions before relying on it.
- **If the decision needs more certainty, the benchmark is too small**, and the calculation from [How Wrong Is the Estimate](/ai/monte-carlo/error-and-sample-size/) says by how much. The comparison rests on 200 split questions with B winning 56%. The standard error of that share is √(0.25/200) = 3.5 points, and the gap from 50% is 6 points, 1.7 standard errors. For 3 standard errors the benchmark needs about (3/1.7)² ≈ 3 times as many questions, if the true share is the observed 56%. Treat that as a minimum. An observed edge that has just caught your eye is more often an overestimate than an underestimate.

That is a decision memo a team can act on, and nothing in it is "four points, ship it".

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- **Paired bootstrap, permutation test:** one overall comparison, no model wanted, an answer in seconds
- **Hierarchical model:** many groups of unequal size, small groups you still need an estimate for, predictions for new groups, and a posterior to feed a decision

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- **Bootstrap by category:** small categories, and any search through categories for the interesting ones
- **Hierarchical model:** two or three groups (τ cannot be estimated), groups that are not comparable in kind, or no time to check the sampler and the fit

</div>
</div>

## What people get wrong

- **"Four points on 600 questions is obviously significant."** The comparison rests on the 200 questions that split the models, and 112 against 88 is within reach of chance.
- **"Treat the two scores as independent."** They were measured on the same questions. Ignoring the pairing throws away accuracy, and with strongly correlated models it throws away most of it.
- **"The category breakdown shows where B is better."** With twelve categories, identical models show a "significant" category a quarter of the time.
- **"Shrinkage biases the estimates."** Each one is biased towards the average, and the set as a whole is closer to the truth, here by a factor of nearly four, and typically by more than two.
- **"P(B is better) is one number."** It depends on whether you mean on this benchmark, on average across categories, or on something new.
- **"The sampler ran, so the posterior is right."** The random walk ran too. Only the diagnostics distinguish the two.
- **"A p-value of 0.10 means B is no better."** It means the evidence is modest. The best estimate is still that B is ahead.

## Try it yourself

{% include viz.html type="partial-pooling" %}

The twelve categories of this project. Grey dots are the raw estimates with a bar of one standard error each way. Blue dots are the pooled estimates. The slider sets τ, the assumed spread of true edges between categories, which the full model estimated from the data to be about 0.34. The visual holds τ fixed at the slider's value and replaces each category's evidence by a bell curve around its raw estimate. That quick approximation pulls lopsided categories too hard: at τ = 0.34 it puts logic puzzles at +0.46, where the full model says +0.73.

1. Press **Sweep from no pooling to complete pooling** and watch. Which categories move first and furthest? Which hardly move? (Law moves first: at τ = 2 it already stands at +1.52 in place of +2.20. Law and logic puzzles also move furthest, by about two units. Algebra and summaries hardly move, because their raw values lie close to the average.)
2. Set τ to 0, then to 2. Describe each in a sentence. (At 0 all twelve share one estimate, +0.16: complete pooling. At 2 most stand almost at their raw values, close to no pooling. Only the five with the widest grey bars are still pulled, law the most.)
3. Find logic puzzles and arithmetic. Their raw estimates are far apart. Why does one move so much more than the other? (At τ = 0.34 logic puzzles goes from +2.27 to +0.46, arithmetic from −0.13 to +0.03. Logic puzzles starts much further from the average. Its raw value is also less certain, with a grey bar more than twice as wide, because it has half as many split questions and all but one went the same way. So it gives up 86% of its distance to the average, and arithmetic 53%.)
4. Switch **True values** to shown. With τ at 0.34, are the blue dots or the grey dots closer to the green ticks? Read the two errors under the picture. (The blue dots: a typical error of 0.19 against 0.93. Blue is closer in nine of the twelve rows. Algebra, geometry and, by a hair, summaries are the exceptions.)
5. With the truth shown, move the slider to find the τ with the smallest pooled error. Is it near the true spread of 0.25? Is the error at τ = 0 better or worse than the raw error, and what does that tell you about this data? (The smallest error is 0.17, for any τ from 0.1 to 0.24, so the true spread is close to the best setting. At τ = 0 it is 0.18, far better than the raw 0.93. The true edges are so alike, and the categories so small, that ignoring the differences costs almost nothing, while trusting each category alone costs a great deal.)

## Build it by hand

**What you will have at the end.** A simulated benchmark with known truth, paired and unpaired bootstrap intervals, a sign-flip permutation test, an experiment measuring false alarms in category breakdowns, a hierarchical model with its gradient, HMC and random-walk samplers run side by side with R-hat and effective sample size, shrunk category estimates scored against the truth, and a posterior predictive check.

**Before you start.** The bootstrap and the permutation test from [The Bootstrap](/ai/monte-carlo/bootstrap/), priors and posteriors from [Bayesian Inference](/ai/monte-carlo/bayesian-inference/), the leapfrog sampler from [Hamiltonian Monte Carlo](/ai/monte-carlo/hamiltonian-monte-carlo/), and R-hat and effective sample size from [Is the Chain Working?](/ai/monte-carlo/mcmc-diagnostics/).

### Build 1: A benchmark with a known truth

Every later build uses these lines, which open the complete program. Build 7 makes the random generator and the data.

```python
import math

import numpy as np

CATEGORIES = ["arithmetic", "algebra", "geometry", "Python", "SQL", "logic puzzles",
              "reading", "summaries", "translation", "science", "law", "medicine"]
SIZES = [120, 100, 80, 60, 50, 40, 40, 30, 30, 20, 15, 15]
```

```python
def make_benchmark(seed: int = 3, edge: float = 0.15, edge_spread: float = 0.25):
    """A simulated benchmark with a known truth: two models answer the same 600 questions in 12 categories."""
    rng = np.random.default_rng(seed)
    base = rng.normal(1.0, 0.6, 12)                        # how easy each category is for model A (log odds)
    advantage = rng.normal(edge, edge_spread, 12)          # model B's true edge in each category (log odds)
    category = np.repeat(np.arange(12), SIZES)
    difficulty = rng.normal(0.0, 1.0, 600)                 # some questions are hard for everyone
    p_a = 1 / (1 + np.exp(-(base[category] - difficulty)))
    p_b = 1 / (1 + np.exp(-(base[category] + advantage[category] - difficulty)))
    return category, rng.random(600) < p_a, rng.random(600) < p_b, advantage
```

Each category has its own base difficulty and its own true edge for B, drawn around +0.15 with a spread of 0.25. Each question has a difficulty of its own that affects both models, which is what makes their results correlated.

B's edge is added to its log odds of answering correctly. A line of algebra shows that the log odds of B being the winner of a *split* question are then exactly that edge, whatever the question's difficulty: P(only B right) / P(only A right) = [p_b(1 − p_a)] / [p_a(1 − p_b)] = e^edge. That is why the model's δ, which is about split questions, can be marked against `advantage`.

### Build 2: Resampling

```python
def bootstrap_difference(a: np.ndarray, b: np.ndarray, rng, paired: bool, rounds: int = 10_000) -> np.ndarray:
    """Accuracy of B minus accuracy of A, on resampled sets of questions."""
    n = len(a)
    pick_a = rng.integers(0, n, (rounds, n))
    pick_b = pick_a if paired else rng.integers(0, n, (rounds, n))      # paired: the same questions for both
    return b[pick_b].mean(axis=1) - a[pick_a].mean(axis=1)


def sign_flip_test(a: np.ndarray, b: np.ndarray, rng, rounds: int = 100_000) -> float:
    """If the models were interchangeable, each question's difference could have had either sign."""
    diff = b.astype(float) - a.astype(float)
    discordant = diff[diff != 0]
    flips = rng.choice([-1.0, 1.0], (rounds, len(discordant)))
    as_large = np.sum(np.abs((flips * discordant).sum(axis=1)) >= abs(discordant.sum()))
    return float((as_large + 1) / (rounds + 1))             # the real signs count as one of the flips, so p is never 0
```

### Build 3: False alarms

```python
def sign_test(wins: int, losses: int) -> float:
    """Exact two-sided p-value for `wins` out of wins + losses fair coin tosses."""
    m, k = wins + losses, min(wins, losses)
    return min(1.0, 2 * sum(math.comb(m, i) for i in range(k + 1)) / 2 ** m) if m else 1.0


def false_alarms(benchmarks: int) -> tuple[float, float]:
    """Two identical models on many simulated benchmarks: how often does a test call them different?"""
    overall = any_category = 0
    for seed in range(benchmarks):
        category, a, b, _ = make_benchmark(seed + 1000, edge=0.0, edge_spread=0.0)
        overall += sign_test(int(np.sum(~a & b)), int(np.sum(a & ~b))) < 0.05
        any_category += any(sign_test(int(np.sum(~a & b & (category == c))), int(np.sum(a & ~b & (category == c)))) < 0.05
                            for c in range(12))
    return overall / benchmarks, any_category / benchmarks
```

### Build 4: The model

```python
def log_posterior(q: np.ndarray, wins: np.ndarray, pairs: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Log posterior and its gradient, for several chains at once. Each row of q is (mu, log tau, eta_1..eta_C).

    Model: in category c, B wins each split question with probability sigmoid(delta_c);
    delta_c = mu + tau * eta_c, eta_c ~ Normal(0, 1); mu ~ Normal(0, 1); tau ~ HalfNormal(0.5).
    """
    mu, log_tau, eta = q[:, 0], q[:, 1], q[:, 2:]
    tau = np.exp(log_tau)
    delta = mu[:, None] + tau[:, None] * eta
    p = 1 / (1 + np.exp(-delta))
    log_lik = (wins * delta - pairs * np.log1p(np.exp(delta))).sum(axis=1)
    log_prior = -0.5 * mu ** 2 - 0.5 * (tau / 0.5) ** 2 + log_tau - 0.5 * (eta ** 2).sum(axis=1)
    slope = wins - pairs * p                               # d log-likelihood / d delta_c
    grad = np.column_stack([slope.sum(axis=1) - mu,
                            (slope * tau[:, None] * eta).sum(axis=1) - 4 * tau ** 2 + 1,
                            slope * tau[:, None] - eta])
    return log_lik + log_prior, grad
```

With δ = μ + τη, the log-likelihood's slope with respect to each δ is (B's wins) − (split questions) × sigmoid(δ). The chain rule passes that to μ (sum over categories), to each η (times τ), and to log τ (times τη, summed). The priors add −μ for μ, −η for each η, and −4τ² + 1 for log τ: the half-normal prior with scale 0.5 gives −τ²/0.25, and the change of variable to log τ adds 1.

### Build 5: Two samplers

```python
def hmc(wins, pairs, draws: int, warmup: int, rng, chains: int = 4, step: float = 0.12, leaps: int = 16):
    """Hamiltonian Monte Carlo, all chains advanced together. Returns draws of shape (chains, draws, dim), and each chain's acceptance rate."""
    dim = 2 + len(wins)
    q = rng.normal(0, 0.5, (chains, dim))                  # scattered starts, but not so far out that a chain cannot move
    logp, grad = log_posterior(q, wins, pairs)
    out, accepted = np.zeros((chains, draws, dim)), np.zeros(chains)
    for it in range(warmup + draws):
        p = rng.standard_normal((chains, dim))
        q_new, grad_new = q.copy(), grad.copy()
        p_new = p + 0.5 * step * grad_new
        for leap in range(leaps):
            q_new = q_new + step * p_new
            logp_new, grad_new = log_posterior(q_new, wins, pairs)
            p_new = p_new + (0.5 if leap == leaps - 1 else 1.0) * step * grad_new
        log_accept = (logp_new - 0.5 * (p_new ** 2).sum(axis=1)) - (logp - 0.5 * (p ** 2).sum(axis=1))
        accept = np.log(rng.random(chains)) < log_accept
        q[accept], logp[accept], grad[accept] = q_new[accept], logp_new[accept], grad_new[accept]
        accepted += accept
        if it >= warmup:
            out[:, it - warmup] = q
    return out, accepted / (warmup + draws)


def random_walk(wins, pairs, draws: int, warmup: int, rng, chains: int = 4, step: float = 0.3, thin: int = 16):
    """Random-walk Metropolis given the same number of posterior evaluations: `thin` steps per stored draw."""
    dim = 2 + len(wins)
    q = rng.normal(0, 0.5, (chains, dim))
    logp, _ = log_posterior(q, wins, pairs)
    out, accepted = np.zeros((chains, draws, dim)), np.zeros(chains)
    for it in range((warmup + draws) * thin):
        q_new = q + step * rng.standard_normal((chains, dim))
        logp_new, _ = log_posterior(q_new, wins, pairs)
        accept = np.log(rng.random(chains)) < logp_new - logp
        q[accept], logp[accept] = q_new[accept], logp_new[accept]
        accepted += accept
        if it >= warmup * thin and it % thin == 0:
            out[:, it // thin - warmup] = q
    return out, accepted / ((warmup + draws) * thin)
```

All four chains are advanced together as rows of one array, which is why `log_posterior` works on a batch. Both samplers also return the share of moves each chain accepted. The starting points are drawn with a spread of 0.5, and that is a compromise. The checklist asks for starts spread wider than the posterior. Here that holds for μ, whose posterior spread is 0.19. It does not hold for log τ and the η's, whose spread is about 1. From further out, this sampler's fixed step can leave a chain unable to move (Step 5 shows what happens).

### Build 6: Diagnostics

```python
def split_rhat(x: np.ndarray) -> float:
    """x has shape (chains, draws). Compare the halves of every chain with one another."""
    half = x.shape[1] // 2
    parts = np.concatenate([x[:, :half], x[:, half:2 * half]])
    within = parts.var(axis=1, ddof=1).mean()
    between = half * parts.mean(axis=1).var(ddof=1)
    return float(math.sqrt(((half - 1) / half * within + between / half) / within))


def effective_size(x: np.ndarray) -> float:
    """Effective number of independent draws, from the autocorrelation averaged over chains."""
    chains, n = x.shape
    centred = x - x.mean(axis=1, keepdims=True)
    var = centred.var(axis=1).mean()
    total, lag = 0.0, 0
    while lag < n - 1:                                  # lags in pairs (0 and 1, 2 and 3, ...) until a pair is negative
        pair = sum((centred[:, :n - k] * centred[:, k:]).mean() / var for k in (lag, lag + 1))
        if pair < 0:
            break
        total += pair
        lag += 2
    tau = max(2 * total - 1, 1 / np.log10(chains * n))  # tau = 1 + 2 * (lags 1, 2, ...); the floor caps the answer
    return chains * n / tau
```

### Build 7: Run it

```python
rng = np.random.default_rng(0)
category, a, b, truth = make_benchmark()
n = len(a)

diff = b.mean() - a.mean()
print(f"{n} questions: model A {a.mean():.1%} correct, model B {b.mean():.1%} correct, difference {diff:+.1%}")
print(f"both right {np.sum(a & b)}, both wrong {np.sum(~a & ~b)}, only A right {np.sum(a & ~b)}, only B right {np.sum(~a & b)}")
for paired in (False, True):
    boot = bootstrap_difference(a, b, rng, paired)
    low, high = np.quantile(boot, [0.025, 0.975])
    print(f"  bootstrap, {'same questions for both' if paired else 'separate resamples   '}: standard error {boot.std():.2%},"
          f" 95% interval {low:+.1%} to {high:+.1%}, share of resamples with B ahead {np.mean(boot > 0):.1%}")
print(f"  sign-flip test: a gap this large by chance, if the models were equal: p = {sign_flip_test(a, b, rng):.3f}")
```

```python
wins = np.array([np.sum(~a & b & (category == c)) for c in range(12)])        # only B right
losses = np.array([np.sum(a & ~b & (category == c)) for c in range(12)])      # only A right
pairs = wins + losses
print()
print("category        questions   A       B     difference   only B right : only A right")
for c, name in enumerate(CATEGORIES):
    m = category == c
    print(f"{name:<14} {m.sum():>6}     {a[m].mean():>4.0%}   {b[m].mean():>4.0%}     {b[m].mean() - a[m].mean():>+5.0%}          {wins[c]:>2} : {losses[c]:<2}")
```

```python
overall_rate, category_rate = false_alarms(2000)
print()
print("2,000 benchmarks on which the two models are truly identical")
print(f"  the overall difference is 'significant' (p < 0.05) in {overall_rate:.1%} of them")
print(f"  at least one of the 12 categories is 'significant' in {category_rate:.1%} of them")
```

```python
print()
print("sampling the hierarchical model: 4 chains, 2,000 draws each, the same number of posterior evaluations")
runs = {"HMC": hmc(wins, pairs, 2000, 500, rng), "random walk": random_walk(wins, pairs, 2000, 500, rng)}
draws = {name: run[0] for name, run in runs.items()}
for name, (d, accepted) in runs.items():
    rhat = max(split_rhat(d[:, :, j]) for j in range(d.shape[2]))
    ess = [effective_size(d[:, :, j]) for j in range(d.shape[2])]
    print(f"  {name:<12} worst R-hat {rhat:.3f}; effective draws: smallest {min(ess):,.0f}, for mu {ess[0]:,.0f}, for log tau {ess[1]:,.0f};"
          f" moves accepted, per chain: {', '.join(f'{x:.0%}' for x in accepted)}")
```

```python
sample = draws["HMC"].reshape(-1, 14)
mu, tau = sample[:, 0], np.exp(sample[:, 1])
delta = mu[:, None] + tau[:, None] * sample[:, 2:]
print()
print("overall edge of B, in log odds (true value used to make the data: 0.15)")
print(f"  mu: mean {mu.mean():+.3f}, 90% interval {np.quantile(mu, 0.05):+.3f} to {np.quantile(mu, 0.95):+.3f}, P(mu > 0) = {np.mean(mu > 0):.3f}")
print(f"  tau (spread between categories; true 0.25): mean {tau.mean():.3f}, 90% interval {np.quantile(tau, 0.05):.3f} to {np.quantile(tau, 0.95):.3f}")
print(f"  on a question that splits the two models, B is the one that is right {np.mean(1 / (1 + np.exp(-mu))):.1%} of the time")
new = mu + tau * rng.standard_normal(len(mu))
print(f"  P(B is better in a new, unseen category) = {np.mean(new > 0):.3f}")
```

```python
raw = np.log((wins + 0.5) / (losses + 0.5))
print()
print("category          split      raw     model's estimate (90% interval)    P(B better)    truth")
for c, name in enumerate(CATEGORIES):
    low, high = np.quantile(delta[:, c], [0.05, 0.95])
    print(f"{name:<14} {wins[c]:>5} : {losses[c]:<3}  {raw[c]:+.2f}     {delta[:, c].mean():+.2f}   ({low:+.2f} to {high:+.2f})          "
          f"{np.mean(delta[:, c] > 0):.2f}        {truth[c]:+.2f}")
estimate = delta.mean(axis=0)
inside = np.sum((np.quantile(delta, 0.05, axis=0) < truth) & (truth < np.quantile(delta, 0.95, axis=0)))
pooled = math.log(wins.sum() / losses.sum())           # complete pooling: one edge for every category
print(f"typical error against the truth: raw {np.sqrt(np.mean((raw - truth) ** 2)):.3f}, one number for every category ({pooled:+.2f}) {np.sqrt(np.mean((pooled - truth) ** 2)):.3f},"
      f" model {np.sqrt(np.mean((estimate - truth) ** 2)):.3f}; true value inside the model's 90% interval in {inside} of 12 categories")
```

```python
print()
def spread_of_shares(w, m):
    return np.std((w + 0.5) / (m + 1.0))
observed = spread_of_shares(wins, pairs)
pick = rng.integers(0, len(delta), 4000)
replicated = rng.binomial(pairs, 1 / (1 + np.exp(-delta[pick])))
hier = np.array([spread_of_shares(w, pairs) for w in replicated])
same = np.array([spread_of_shares(w, pairs) for w in rng.binomial(pairs, wins.sum() / pairs.sum(), (4000, 12))])
print(f"posterior predictive check: spread of B's share of split questions across categories, observed {observed:.3f}")
print(f"  hierarchical model:   replicated data gives {hier.mean():.3f} on average; as spread out as observed in {np.mean(hier >= observed):.0%} of replications")
print(f"  one edge everywhere:  replicated data gives {same.mean():.3f} on average; as spread out as observed in {np.mean(same >= observed):.0%} of replications")
```

### Check it

Run the complete program. It prints:

```text
600 questions: model A 63.0% correct, model B 67.0% correct, difference +4.0%
both right 290, both wrong 110, only A right 88, only B right 112
  bootstrap, separate resamples   : standard error 2.72%, 95% interval -1.3% to +9.3%, share of resamples with B ahead 92.3%
  bootstrap, same questions for both: standard error 2.36%, 95% interval -0.5% to +8.7%, share of resamples with B ahead 95.2%
  sign-flip test: a gap this large by chance, if the models were equal: p = 0.104

category        questions   A       B     difference   only B right : only A right
arithmetic        120      84%    82%       -2%          14 : 16
algebra           100      42%    44%       +2%          20 : 18
geometry           80      71%    69%       -3%          11 : 13
Python             60      57%    63%       +7%          13 : 9 
SQL                50      60%    68%       +8%          13 : 9 
logic puzzles      40      52%    85%      +32%          14 : 1 
reading            40      35%    48%      +12%          11 : 6 
summaries          30      70%    73%       +3%           6 : 5 
translation        30      73%    67%       -7%           3 : 5 
science            20      85%    80%       -5%           2 : 3 
law                15      60%    87%      +27%           4 : 0 
medicine           15      67%    53%      -13%           1 : 3 

2,000 benchmarks on which the two models are truly identical
  the overall difference is 'significant' (p < 0.05) in 4.0% of them
  at least one of the 12 categories is 'significant' in 25.1% of them

sampling the hierarchical model: 4 chains, 2,000 draws each, the same number of posterior evaluations
  HMC          worst R-hat 1.001; effective draws: smallest 2,505, for mu 8,261, for log tau 2,505; moves accepted, per chain: 94%, 93%, 93%, 93%
  random walk  worst R-hat 1.016; effective draws: smallest 319, for mu 1,533, for log tau 319; moves accepted, per chain: 30%, 29%, 28%, 30%

overall edge of B, in log odds (true value used to make the data: 0.15)
  mu: mean +0.258, 90% interval -0.051 to +0.571, P(mu > 0) = 0.921
  tau (spread between categories; true 0.25): mean 0.344, 90% interval 0.036 to 0.755
  on a question that splits the two models, B is the one that is right 56.4% of the time
  P(B is better in a new, unseen category) = 0.781

category          split      raw     model's estimate (90% interval)    P(B better)    truth
arithmetic        14 : 16   -0.13     +0.09   (-0.38 to +0.50)          0.67        +0.08
algebra           20 : 18   +0.10     +0.19   (-0.23 to +0.56)          0.79        -0.02
geometry          11 : 13   -0.16     +0.10   (-0.42 to +0.54)          0.67        -0.11
Python            13 : 9    +0.35     +0.30   (-0.16 to +0.79)          0.87        +0.05
SQL               13 : 9    +0.35     +0.30   (-0.16 to +0.81)          0.87        +0.27
logic puzzles     14 : 1    +2.27     +0.73   (+0.10 to +1.69)          0.98        +0.09
reading           11 : 6    +0.57     +0.37   (-0.08 to +0.92)          0.91        +0.39
summaries          6 : 5    +0.17     +0.24   (-0.31 to +0.77)          0.79        +0.10
translation        3 : 5    -0.45     +0.10   (-0.59 to +0.65)          0.67        +0.16
science            2 : 3    -0.34     +0.16   (-0.52 to +0.74)          0.72        +0.54
law                4 : 0    +2.20     +0.48   (-0.10 to +1.37)          0.91        +0.29
medicine           1 : 3    -0.85     +0.10   (-0.69 to +0.70)          0.68        +0.02
typical error against the truth: raw 0.935, one number for every category (+0.24) 0.197, model 0.252; true value inside the model's 90% interval in 11 of 12 categories

posterior predictive check: spread of B's share of split questions across categories, observed 0.178
  hierarchical model:   replicated data gives 0.144 on average; as spread out as observed in 16% of replications
  one edge everywhere:  replicated data gives 0.128 on average; as spread out as observed in 6% of replications
```

- The paired bootstrap's standard error is smaller than the unpaired one.
- HMC's worst R-hat is below 1.01 and its smallest effective sample size is above 400.
- The model's estimates are closer to the truth than the raw ones.

**Break it on purpose.** Skip the diagnostics and take your answers from the random walk: in `main`, change `sample = draws["HMC"].reshape(-1, 14)` to `sample = draws["random walk"].reshape(-1, 14)`. Nothing fails. The numbers come out plausible and near the others: μ is +0.261 against +0.258, and τ is 0.338 against 0.344. That is the danger: this sampler had an R-hat of 1.016 and 319 effective draws for log τ, so its interval for τ, the quantity that decides how much every category is shrunk, rests on the equivalent of 319 independent samples spread over four chains that have not fully agreed. On this run it happens to be close. Nothing in its output tells you that, and on a harder posterior the same procedure would give confident wrong answers. The diagnostics are the only thing standing between you and that.

### Take it further

1. **Your turn.** An A/B test of a new checkout page ran in 9 countries. Overall, the new page converts 4.1% against 3.9%. In one small country it converts 2.0% against 3.5%, and the country manager wants it rolled back there. What would you tell them, and what analysis would you run? *Answer: with nine countries, one alarming result in a small one is expected by chance even if the page is equally good everywhere. Fit a hierarchical model: each country has its own lift, drawn from a common distribution, with a binomial likelihood for each arm. Report the shrunk estimate and interval for that country, and the probability that its lift is negative. If that probability is modest, there is no evidence for a rollback. If a regression there would be costly, collect more data in that country before deciding.*
2. Rerun with a benchmark of 2,400 questions: multiply every category size by four, and write 2,400 for the three 600s in `make_benchmark`. How do the three probabilities of Step 6 change? (B is ahead in 99.9% of the paired resamples, μ is positive with probability 0.96, and B is better in a new category with probability 0.77. The first is close to certainty, because it concerns this mix of questions only. The second rises less, because twelve categories are still twelve. The third stays where it was: more questions do not make categories more alike.)
3. Make one category truly different: set its true edge to −0.8. Does the model shrink it away? How large must the category be before the model lets it stand apart? (Take medicine: `advantage[11] = -0.8` after the line that draws `advantage`. With its 15 questions it splits 1 to 3 as before, and the estimate stays at +0.10: shrunk away completely. One run depends on luck. Over 200 benchmarks the model's estimate for medicine averaged −0.02 with 15 questions, −0.32 with 60, −0.51 with 120 and −0.71 with 480. The probability that B is better there fell below 5% in 2%, 16%, 56% and 100% of them. It takes more than a hundred questions, about fifty of them split.)
4. Replace the half-normal prior on τ with a much wider one, scale 5. What happens to the estimate for logic puzzles, and why? (Change the gradient too: −4τ² becomes −τ²/25. The estimate rises from +0.73 to +0.96. The wider prior lets larger values of τ in, its mean goes from 0.34 to 0.49, and the larger τ is, the less a category is pulled.)
5. Write the model in the centred form, sampling each δ directly, and run HMC with the same settings. Compare the diagnostics for log τ. (Each δ brings a factor 1/τ, so the log posterior gains −12 log τ. Acceptance falls from 93% to about 50%, and NumPy warns of overflows. log τ has about 100 effective draws in place of 2,505, and its R-hat is 1.07. No draw of τ is below 0.13, although a fifth of the posterior lies there, so its mean is 0.40 in place of 0.34. The chains cannot enter the neck of the funnel.)
6. Add a third model, C, and compare all three. What is the probability that each is the best? (Take a C that is in truth as good as B: in `make_benchmark`, add `c = np.random.default_rng(1).random(600) < p_b` and return it too. It scores 66.0%. Resample the questions for all three together and count which has the highest accuracy, a tie as a half: A in 2% of the resamples, B in 65%, C in 33%. B's lead over A is what it was, and its chance of being the best has fallen from 95%, because it has an equal.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
overall
    paired bootstrap: resample questions, keep each question's two results together
    sign-flip test:   on questions that split the models, flip which model won at random

hierarchical model, per category c with wins[c] of pairs[c] split questions
    wins[c] ~ Binomial(pairs[c], sigmoid(delta[c]))
    delta[c] = mu + tau * eta[c],   eta[c] ~ Normal(0, 1)
    mu ~ Normal(0, 1),   tau ~ HalfNormal(0.5)

sample (mu, log tau, eta) with HMC, 4 chains
check:  R-hat < 1.01 and effective draws > 400 for every unknown
report: P(mu > 0);  each delta[c] with an interval;  P(delta_new > 0), delta_new = mu + tau * Normal(0, 1)
check the model: simulate data from posterior draws, compare a summary with the real data
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Is model B better than model A? Bootstrap, a permutation test, and a hierarchical Bayesian model sampled by HMC."""
import math

import numpy as np

CATEGORIES = ["arithmetic", "algebra", "geometry", "Python", "SQL", "logic puzzles",
              "reading", "summaries", "translation", "science", "law", "medicine"]
SIZES = [120, 100, 80, 60, 50, 40, 40, 30, 30, 20, 15, 15]

def make_benchmark(seed: int = 3, edge: float = 0.15, edge_spread: float = 0.25):
    """A simulated benchmark with a known truth: two models answer the same 600 questions in 12 categories."""
    rng = np.random.default_rng(seed)
    base = rng.normal(1.0, 0.6, 12)                        # how easy each category is for model A (log odds)
    advantage = rng.normal(edge, edge_spread, 12)          # model B's true edge in each category (log odds)
    category = np.repeat(np.arange(12), SIZES)
    difficulty = rng.normal(0.0, 1.0, 600)                 # some questions are hard for everyone
    p_a = 1 / (1 + np.exp(-(base[category] - difficulty)))
    p_b = 1 / (1 + np.exp(-(base[category] + advantage[category] - difficulty)))
    return category, rng.random(600) < p_a, rng.random(600) < p_b, advantage

def bootstrap_difference(a: np.ndarray, b: np.ndarray, rng, paired: bool, rounds: int = 10_000) -> np.ndarray:
    """Accuracy of B minus accuracy of A, on resampled sets of questions."""
    n = len(a)
    pick_a = rng.integers(0, n, (rounds, n))
    pick_b = pick_a if paired else rng.integers(0, n, (rounds, n))      # paired: the same questions for both
    return b[pick_b].mean(axis=1) - a[pick_a].mean(axis=1)


def sign_flip_test(a: np.ndarray, b: np.ndarray, rng, rounds: int = 100_000) -> float:
    """If the models were interchangeable, each question's difference could have had either sign."""
    diff = b.astype(float) - a.astype(float)
    discordant = diff[diff != 0]
    flips = rng.choice([-1.0, 1.0], (rounds, len(discordant)))
    as_large = np.sum(np.abs((flips * discordant).sum(axis=1)) >= abs(discordant.sum()))
    return float((as_large + 1) / (rounds + 1))             # the real signs count as one of the flips, so p is never 0

def sign_test(wins: int, losses: int) -> float:
    """Exact two-sided p-value for `wins` out of wins + losses fair coin tosses."""
    m, k = wins + losses, min(wins, losses)
    return min(1.0, 2 * sum(math.comb(m, i) for i in range(k + 1)) / 2 ** m) if m else 1.0


def false_alarms(benchmarks: int) -> tuple[float, float]:
    """Two identical models on many simulated benchmarks: how often does a test call them different?"""
    overall = any_category = 0
    for seed in range(benchmarks):
        category, a, b, _ = make_benchmark(seed + 1000, edge=0.0, edge_spread=0.0)
        overall += sign_test(int(np.sum(~a & b)), int(np.sum(a & ~b))) < 0.05
        any_category += any(sign_test(int(np.sum(~a & b & (category == c))), int(np.sum(a & ~b & (category == c)))) < 0.05
                            for c in range(12))
    return overall / benchmarks, any_category / benchmarks

def log_posterior(q: np.ndarray, wins: np.ndarray, pairs: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Log posterior and its gradient, for several chains at once. Each row of q is (mu, log tau, eta_1..eta_C).

    Model: in category c, B wins each split question with probability sigmoid(delta_c);
    delta_c = mu + tau * eta_c, eta_c ~ Normal(0, 1); mu ~ Normal(0, 1); tau ~ HalfNormal(0.5).
    """
    mu, log_tau, eta = q[:, 0], q[:, 1], q[:, 2:]
    tau = np.exp(log_tau)
    delta = mu[:, None] + tau[:, None] * eta
    p = 1 / (1 + np.exp(-delta))
    log_lik = (wins * delta - pairs * np.log1p(np.exp(delta))).sum(axis=1)
    log_prior = -0.5 * mu ** 2 - 0.5 * (tau / 0.5) ** 2 + log_tau - 0.5 * (eta ** 2).sum(axis=1)
    slope = wins - pairs * p                               # d log-likelihood / d delta_c
    grad = np.column_stack([slope.sum(axis=1) - mu,
                            (slope * tau[:, None] * eta).sum(axis=1) - 4 * tau ** 2 + 1,
                            slope * tau[:, None] - eta])
    return log_lik + log_prior, grad

def hmc(wins, pairs, draws: int, warmup: int, rng, chains: int = 4, step: float = 0.12, leaps: int = 16):
    """Hamiltonian Monte Carlo, all chains advanced together. Returns draws of shape (chains, draws, dim), and each chain's acceptance rate."""
    dim = 2 + len(wins)
    q = rng.normal(0, 0.5, (chains, dim))                  # scattered starts, but not so far out that a chain cannot move
    logp, grad = log_posterior(q, wins, pairs)
    out, accepted = np.zeros((chains, draws, dim)), np.zeros(chains)
    for it in range(warmup + draws):
        p = rng.standard_normal((chains, dim))
        q_new, grad_new = q.copy(), grad.copy()
        p_new = p + 0.5 * step * grad_new
        for leap in range(leaps):
            q_new = q_new + step * p_new
            logp_new, grad_new = log_posterior(q_new, wins, pairs)
            p_new = p_new + (0.5 if leap == leaps - 1 else 1.0) * step * grad_new
        log_accept = (logp_new - 0.5 * (p_new ** 2).sum(axis=1)) - (logp - 0.5 * (p ** 2).sum(axis=1))
        accept = np.log(rng.random(chains)) < log_accept
        q[accept], logp[accept], grad[accept] = q_new[accept], logp_new[accept], grad_new[accept]
        accepted += accept
        if it >= warmup:
            out[:, it - warmup] = q
    return out, accepted / (warmup + draws)


def random_walk(wins, pairs, draws: int, warmup: int, rng, chains: int = 4, step: float = 0.3, thin: int = 16):
    """Random-walk Metropolis given the same number of posterior evaluations: `thin` steps per stored draw."""
    dim = 2 + len(wins)
    q = rng.normal(0, 0.5, (chains, dim))
    logp, _ = log_posterior(q, wins, pairs)
    out, accepted = np.zeros((chains, draws, dim)), np.zeros(chains)
    for it in range((warmup + draws) * thin):
        q_new = q + step * rng.standard_normal((chains, dim))
        logp_new, _ = log_posterior(q_new, wins, pairs)
        accept = np.log(rng.random(chains)) < logp_new - logp
        q[accept], logp[accept] = q_new[accept], logp_new[accept]
        accepted += accept
        if it >= warmup * thin and it % thin == 0:
            out[:, it // thin - warmup] = q
    return out, accepted / ((warmup + draws) * thin)

def split_rhat(x: np.ndarray) -> float:
    """x has shape (chains, draws). Compare the halves of every chain with one another."""
    half = x.shape[1] // 2
    parts = np.concatenate([x[:, :half], x[:, half:2 * half]])
    within = parts.var(axis=1, ddof=1).mean()
    between = half * parts.mean(axis=1).var(ddof=1)
    return float(math.sqrt(((half - 1) / half * within + between / half) / within))


def effective_size(x: np.ndarray) -> float:
    """Effective number of independent draws, from the autocorrelation averaged over chains."""
    chains, n = x.shape
    centred = x - x.mean(axis=1, keepdims=True)
    var = centred.var(axis=1).mean()
    total, lag = 0.0, 0
    while lag < n - 1:                                  # lags in pairs (0 and 1, 2 and 3, ...) until a pair is negative
        pair = sum((centred[:, :n - k] * centred[:, k:]).mean() / var for k in (lag, lag + 1))
        if pair < 0:
            break
        total += pair
        lag += 2
    tau = max(2 * total - 1, 1 / np.log10(chains * n))  # tau = 1 + 2 * (lags 1, 2, ...); the floor caps the answer
    return chains * n / tau


def main() -> None:
    rng = np.random.default_rng(0)
    category, a, b, truth = make_benchmark()
    n = len(a)

    diff = b.mean() - a.mean()
    print(f"{n} questions: model A {a.mean():.1%} correct, model B {b.mean():.1%} correct, difference {diff:+.1%}")
    print(f"both right {np.sum(a & b)}, both wrong {np.sum(~a & ~b)}, only A right {np.sum(a & ~b)}, only B right {np.sum(~a & b)}")
    for paired in (False, True):
        boot = bootstrap_difference(a, b, rng, paired)
        low, high = np.quantile(boot, [0.025, 0.975])
        print(f"  bootstrap, {'same questions for both' if paired else 'separate resamples   '}: standard error {boot.std():.2%},"
              f" 95% interval {low:+.1%} to {high:+.1%}, share of resamples with B ahead {np.mean(boot > 0):.1%}")
    print(f"  sign-flip test: a gap this large by chance, if the models were equal: p = {sign_flip_test(a, b, rng):.3f}")

    wins = np.array([np.sum(~a & b & (category == c)) for c in range(12)])        # only B right
    losses = np.array([np.sum(a & ~b & (category == c)) for c in range(12)])      # only A right
    pairs = wins + losses
    print()
    print("category        questions   A       B     difference   only B right : only A right")
    for c, name in enumerate(CATEGORIES):
        m = category == c
        print(f"{name:<14} {m.sum():>6}     {a[m].mean():>4.0%}   {b[m].mean():>4.0%}     {b[m].mean() - a[m].mean():>+5.0%}          {wins[c]:>2} : {losses[c]:<2}")

    overall_rate, category_rate = false_alarms(2000)
    print()
    print("2,000 benchmarks on which the two models are truly identical")
    print(f"  the overall difference is 'significant' (p < 0.05) in {overall_rate:.1%} of them")
    print(f"  at least one of the 12 categories is 'significant' in {category_rate:.1%} of them")

    print()
    print("sampling the hierarchical model: 4 chains, 2,000 draws each, the same number of posterior evaluations")
    runs = {"HMC": hmc(wins, pairs, 2000, 500, rng), "random walk": random_walk(wins, pairs, 2000, 500, rng)}
    draws = {name: run[0] for name, run in runs.items()}
    for name, (d, accepted) in runs.items():
        rhat = max(split_rhat(d[:, :, j]) for j in range(d.shape[2]))
        ess = [effective_size(d[:, :, j]) for j in range(d.shape[2])]
        print(f"  {name:<12} worst R-hat {rhat:.3f}; effective draws: smallest {min(ess):,.0f}, for mu {ess[0]:,.0f}, for log tau {ess[1]:,.0f};"
              f" moves accepted, per chain: {', '.join(f'{x:.0%}' for x in accepted)}")

    sample = draws["HMC"].reshape(-1, 14)
    mu, tau = sample[:, 0], np.exp(sample[:, 1])
    delta = mu[:, None] + tau[:, None] * sample[:, 2:]
    print()
    print("overall edge of B, in log odds (true value used to make the data: 0.15)")
    print(f"  mu: mean {mu.mean():+.3f}, 90% interval {np.quantile(mu, 0.05):+.3f} to {np.quantile(mu, 0.95):+.3f}, P(mu > 0) = {np.mean(mu > 0):.3f}")
    print(f"  tau (spread between categories; true 0.25): mean {tau.mean():.3f}, 90% interval {np.quantile(tau, 0.05):.3f} to {np.quantile(tau, 0.95):.3f}")
    print(f"  on a question that splits the two models, B is the one that is right {np.mean(1 / (1 + np.exp(-mu))):.1%} of the time")
    new = mu + tau * rng.standard_normal(len(mu))
    print(f"  P(B is better in a new, unseen category) = {np.mean(new > 0):.3f}")

    raw = np.log((wins + 0.5) / (losses + 0.5))
    print()
    print("category          split      raw     model's estimate (90% interval)    P(B better)    truth")
    for c, name in enumerate(CATEGORIES):
        low, high = np.quantile(delta[:, c], [0.05, 0.95])
        print(f"{name:<14} {wins[c]:>5} : {losses[c]:<3}  {raw[c]:+.2f}     {delta[:, c].mean():+.2f}   ({low:+.2f} to {high:+.2f})          "
              f"{np.mean(delta[:, c] > 0):.2f}        {truth[c]:+.2f}")
    estimate = delta.mean(axis=0)
    inside = np.sum((np.quantile(delta, 0.05, axis=0) < truth) & (truth < np.quantile(delta, 0.95, axis=0)))
    pooled = math.log(wins.sum() / losses.sum())           # complete pooling: one edge for every category
    print(f"typical error against the truth: raw {np.sqrt(np.mean((raw - truth) ** 2)):.3f}, one number for every category ({pooled:+.2f}) {np.sqrt(np.mean((pooled - truth) ** 2)):.3f},"
          f" model {np.sqrt(np.mean((estimate - truth) ** 2)):.3f}; true value inside the model's 90% interval in {inside} of 12 categories")

    print()
    def spread_of_shares(w, m):
        return np.std((w + 0.5) / (m + 1.0))
    observed = spread_of_shares(wins, pairs)
    pick = rng.integers(0, len(delta), 4000)
    replicated = rng.binomial(pairs, 1 / (1 + np.exp(-delta[pick])))
    hier = np.array([spread_of_shares(w, pairs) for w in replicated])
    same = np.array([spread_of_shares(w, pairs) for w in rng.binomial(pairs, wins.sum() / pairs.sum(), (4000, 12))])
    print(f"posterior predictive check: spread of B's share of split questions across categories, observed {observed:.3f}")
    print(f"  hierarchical model:   replicated data gives {hier.mean():.3f} on average; as spread out as observed in {np.mean(hier >= observed):.0%} of replications")
    print(f"  one edge everywhere:  replicated data gives {same.mean():.3f} on average; as spread out as observed in {np.mean(same >= observed):.0%} of replications")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Language-model evaluation.** Reporting standard errors, pairing by question, and accounting for groups of related questions are now recommended practice for benchmark results ([Evaluating LLMs](/ai/llms/evaluating-llms/)).
- **A/B testing.** Experiment platforms use hierarchical models to estimate effects by country, device or customer segment without chasing noise in the small segments.
- **Medicine.** A meta-analysis combines trials of the same treatment by exactly this model, with trials in place of categories. (The eight-schools example has the same shape, with coaching programmes in place of trials.)
- **Sport.** A player's early-season average is a poor predictor of the rest of the season. The same average shrunk towards the league mean is a much better one, the example that made shrinkage famous.
- **Polling.** Estimates for small regions and demographic groups come from hierarchical models fitted to national surveys.

### The papers

{% include paper.html id="miller-2024" %}

{% include paper.html id="efron-morris-1977" %}

## Limits

- **The model assumes categories are alike in kind.** Shrinking medicine towards an average of arithmetic and translation is sensible only if you believe they are draws from one population of tasks. A category you know to be different should be modelled as different.
- **Twelve groups tell you little about τ.** Its interval ran from 0.04 to 0.76, and with few groups the prior on τ has real influence. Report it, and try another.
- **Questions within a category are treated as independent.** If they come in clusters, such as several questions about one passage, the effective sample is smaller than the count.
- **A benchmark measures the benchmark.** None of this addresses whether the questions represent what users ask.
- **The truth was available here.** On real data there are no green ticks, and the posterior predictive check and the diagnostics are all you have.

## Check yourself

<details class="check">
<summary>Both models answered 600 questions. Why does the comparison rest on only 200 of them?</summary>
<p>On 400 questions the models were both right or both wrong, which says nothing about which is better. Only the 200 questions where exactly one model was right distinguish them: 112 for B and 88 for A.</p>
</details>

<details class="check">
<summary>Why is the paired bootstrap's standard error smaller than the unpaired one?</summary>
<p>A question that is hard for one model tends to be hard for the other. Keeping each question's two results together lets that shared difficulty cancel in the difference. Resampling the models separately treats it as independent noise in each score.</p>
</details>

<details class="check">
<summary>Two identical models are compared on 12 categories at p &lt; 0.05. Roughly how often does at least one category look significant, and why?</summary>
<p>About a quarter of the time in the simulation. Each category is a separate chance of a false alarm, and twelve chances add up. With tests that raise a false alarm in exactly 5% of cases it would be 1 − 0.95¹² = 46%. It is lower here because a test on a few whole questions cannot hit 5% exactly and stays below it: 2% to 3% in most categories, and 1% in law and medicine, where five split questions or fewer can never be significant.</p>
</details>

<details class="check">
<summary>What does τ control in the hierarchical model, and what happens at its extremes?</summary>
<p>The spread of true edges between categories. At τ = 0 all categories share one edge and every estimate equals the average: complete pooling. As τ grows, each category's estimate approaches its raw value: no pooling. The model estimates τ from the data and pools accordingly.</p>
</details>

<details class="check">
<summary>Logic puzzles split 14 to 1 and the model's estimate was +0.73 against a raw +2.27. Why so much shrinkage?</summary>
<p>Fifteen split questions carry little information, and the other eleven categories suggest that edges are small and similar. An edge of +2.27 would be wildly out of line with them, so the model attributes most of it to luck. The true value was +0.09.</p>
</details>

<details class="check">
<summary>Why is the probability that B is better in a new category (0.78) lower than the probability that μ is positive (0.92)?</summary>
<p>A new category has its own edge, drawn from a distribution centred on μ with spread τ. Even if the average edge is positive, an individual category can fall below zero. The prediction adds that category-to-category variation to the uncertainty about μ.</p>
</details>

<details class="check">
<summary>What would have gone wrong had the team used the random-walk sampler's output without checking it?</summary>
<p>Possibly nothing visible. Its R-hat of 1.016 and 319 effective draws mean the chains had not fully agreed and the estimates were based on few effective samples, so its intervals could be wrong, with no sign of it in the output. The diagnostics are the only warning.</p>
</details>
