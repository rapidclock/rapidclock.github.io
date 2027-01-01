---
title: "Metropolis-Hastings"
description: "You can compute a curve proportional to the distribution you want at any single point, and nothing else. Metropolis-Hastings turns that into samples: a random walk that proposes a move, compares two heights, and accepts or stays. Build it for five states, prove it right with one multiplication, then run it on real posteriors and learn to tune it."
level: Intermediate
time: 30 min
math: true
prereqs:
  - /ai/math/markov-chains/
  - /ai/monte-carlo/bayesian-inference/
  - /ai/monte-carlo/sampling-from-distributions/
next:
  - /ai/monte-carlo/mcmc-diagnostics/
papers:
  - metropolis-1953
  - hastings-1970
---

## The problem

The [last page](/ai/monte-carlo/bayesian-inference/) ended in a corner. For any model worth fitting:

- At any one setting of the unknowns, you can compute prior × likelihood: a number *proportional to* the posterior there.
- You cannot compute the constant that turns those numbers into probabilities, because it is a sum over every possible setting.
- You want samples from the posterior, because samples answer every question.

The samplers you already have do not get out of this corner. Inverse transform needs the cumulative curve, which needs the constant. Rejection sampling and importance sampling need only heights, but both propose points blindly, and in a space of many dimensions a blind proposal almost never lands where the posterior is.

The same corner appears outside statistics. In physics, the probability of an arrangement of molecules is proportional to a known function of its energy, and the constant is a sum over all arrangements. That is where this page's method was invented, in 1953.

So the question for this page: **given only a function that returns a height proportional to the target density at any point you ask about, how do you produce samples from the target?**

## Building the idea

### Step 1: Design a chain backwards

The [Markov Chains](/ai/math/markov-chains/) page went from a transition table to its stationary distribution: where the chain spends its time in the long run. This page goes the other way. You are given the long-run distribution you want, and you have to invent a chain that has it. Sampling by walking such a chain is called **Markov chain Monte Carlo**, or **MCMC**, and it is the subject of this page and the three after it.

Start with the smallest example that shows everything. Five states in a row, with target weights

| state | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| weight | 1 | 2 | 4 | 2 | 1 |

The weights are *unnormalised*. They sum to 10, so the target probabilities are 0.1, 0.2, 0.4, 0.2, 0.1, but pretend you cannot do that sum. The chain must be built from weights alone.

Here is the rule, called the **Metropolis algorithm**. From the current state:

1. **Propose** a neighbour: left or right, a fair coin flip. This is the **proposal**.
2. **Compare** weights. Compute the ratio: weight of the proposed state divided by weight of the current state.
3. **Decide.** If the ratio is 1 or more, move. If it is less than 1, move with probability equal to the ratio. Otherwise stay where you are. A proposal off either end is refused.

Uphill moves are always taken. Downhill moves are taken sometimes, more rarely the steeper the drop. From state 2 (weight 4), a proposal to state 3 (weight 2) has ratio 0.5 and is accepted half the time.

The chance of accepting, min(1, ratio), is the **acceptance probability**.

### Step 2: Check that it works

Because the example is small, the whole chain can be written as a transition matrix and tested with the tools from the Markov Chains page.

```text
transition matrix of the Metropolis chain:
[[0.5  0.5  0.   0.   0.  ]
 [0.25 0.25 0.5  0.   0.  ]
 [0.   0.25 0.5  0.25 0.  ]
 [0.   0.   0.5  0.25 0.25]
 [0.   0.   0.   0.5  0.5 ]]
```

Read row 2: from the peak, move left with probability 0.25 (proposed half the time, accepted half the time), right with 0.25, and stay with 0.5.

```text
after 200 steps from state 0: [0.1 0.2 0.4 0.2 0.1]   target: [0.1 0.2 0.4 0.2 0.1]
flow 1->2: 0.100   flow 2->1: 0.100
share of 100,000 steps in each state: [0.098 0.197 0.4   0.203 0.101]
```

Pushing a distribution through the matrix 200 times, from a start in state 0, lands exactly on the target. A simulated walk of 100,000 steps spends 9.8%, 19.7%, 40.0%, 20.3% and 10.1% of its time in the five states. The chain was built from ratios of weights, never from the total, and its long-run behaviour is the normalised target.

**Why it works** is one line of arithmetic, using [detailed balance](/ai/math/markov-chains/): if the flow of probability from A to B equals the flow from B to A for every pair, the distribution is stationary. Take states 1 and 2, with target probabilities π₁ = 0.2 and π₂ = 0.4.

- Flow from 1 to 2: π₁ × (proposed, ½) × (accepted, 1 because uphill) = 0.2 × 0.5 × 1 = 0.1
- Flow from 2 to 1: π₂ × (proposed, ½) × (accepted, 2/4) = 0.4 × 0.5 × 0.5 = 0.1

They match, and the program's output confirms it. They always will: for any pair, the flow from the lower state is π_low × ½, and the flow from the higher state is π_high × ½ × (π_low / π_high) = π_low × ½. The acceptance rule was chosen to make the higher state give back exactly what it receives.

Balance makes the target stationary. For the chain to *converge* to it from any start, the proposal must also be able to reach every part of the target eventually, the first of the two conditions on the [Markov Chains](/ai/math/markov-chains/) page.

Notice where the constant went. The acceptance ratio is π₂/π₁, and whatever unknown constant divides both cancels. **The algorithm needs only ratios of heights**, which is exactly what you have.

### Step 3: Rejections are part of the sample

One detail causes more bugs than any other. When a proposal is rejected, the chain stays put, and **the current state is recorded again**. Staying is a step.

```text
counting only the accepted moves    : [0.082 0.246 0.333 0.254 0.086]  (wrong)
```

Counting only the accepted moves gives 33% at the peak instead of 40%, and 25% on its neighbours instead of 20%. The chain's long stays at the peak *are* how it expresses that the peak is more probable. Throw away the repeats and the peak is flattened.

### Step 4: From five states to a continuous unknown

For a continuous unknown, replace "left or right" with "add a random nudge", and weights with heights of the unnormalised density.

1. Propose θ′ = θ + step × (a draw from the standard bell curve).
2. Ratio = f(θ′) / f(θ), where f is the unnormalised target.
3. Accept with probability min(1, ratio). Otherwise stay, and record θ again.

This is **random-walk Metropolis**. The detailed-balance argument carries over unchanged, because the bell-curve nudge is symmetric: the chance of proposing θ′ from θ equals the chance of proposing θ from θ′.

Try it on the posterior from the last page: 7 successes and 3 failures with a flat prior, f(θ) = θ⁷(1 − θ)³. The exact answer is known, Beta(8, 4), with mean 0.667, 95% interval (0.39, 0.89) and an 88.6% chance that the rate exceeds 0.5. The sampler is told none of that. It gets f.

```text
coin posterior by Metropolis: mean 0.665  95% interval 0.39 to 0.89  P(rate > 0.5) = 0.883  accepted 46%
first ten values: [0.617 0.607 0.568 0.568 0.568 0.542 0.736 0.736 0.736 0.611]
```

The mean, the interval and the probability match. The first ten values show the texture of the output: 0.568 three times in a row, where two proposals were rejected, then a move, then 0.736 three times.

Two practical points are already in the code.

- **Work in logs.** Real posteriors are products of thousands of small numbers and underflow to zero. Compute log f, and accept when log(u) < log f(θ′) − log f(θ), where u is uniform on (0, 1).
- **Impossible values are simply rejected.** A proposal outside (0, 1) has height zero, a ratio of zero, and is never accepted. No special handling of the boundary is needed.

The output of a Metropolis sampler is *not* a set of independent draws. Each value is the previous one or close to it. They are **correlated**, as the waiting times in [the queue simulation](/ai/monte-carlo/simulating-processes/) were, and for the same reason their error bars cannot be computed by the usual formula. 50,000 steps are worth fewer than 50,000 independent draws. How many fewer depends, more than anything, on the step size.

### Step 5: The step size

```text
 step   accepted   worth per 1,000 steps   mean
 0.01       98%              1            0.678
 0.05       88%             28            0.665
 0.30       46%            228            0.667
 1.00       16%            112            0.667
 5.00        3%             17            0.664
```

"Worth per 1,000 steps" is the number of *independent* draws that would give the same accuracy as 1,000 steps of the chain: its **effective sample size**. The program estimates it from batch means, and the next page treats it properly.

- **Step 0.01: accepted 98%, worth 1 in 1,000.** Almost every proposal is accepted because it barely moves, so the ratio is nearly 1. The chain creeps. After 200,000 steps the mean is still visibly off.
- **Step 5: accepted 3%, worth 17 in 1,000.** Almost every proposal lands outside (0, 1) or far into a tail, and is rejected. The chain sits on one value for dozens of steps.
- **Step 0.3: accepted 46%, worth 228 in 1,000.** Large enough to cross the distribution in a few moves, small enough to be accepted about half the time.

High acceptance is not the goal. The goal is movement, and the acceptance rate is a dial that tells you whether the step is in the right range.

The theory, due to Gelman, Roberts and Gilks in 1996 and 1997, gives targets for random-walk proposals on bell-shaped targets: about **44% acceptance for one unknown, falling to about 23% for many**. The optimum is flat. Anything from roughly 20% to 50% is close to the best, so tune coarsely: run a few hundred steps, and if acceptance is above 50% double the step, below 15% halve it. Do this *before* the run whose samples you keep. A step size that keeps adapting to the chain's history breaks the Markov property, and the samples can then follow the wrong distribution. Adaptive samplers avoid that by changing the step less and less.

### Step 6: Burn-in

The chain's stationary distribution is the target, but the chain starts wherever you put it, and its early values remember the start.

```text
started at 30: mean of all 2,000 values +0.44; first reaches 2 at step 74; mean after dropping 500 -0.08
```

Started at 30 on a standard bell curve (whose mass lies between −3 and 3), the chain takes 74 steps to walk in. Averaging all 2,000 values gives a mean of +0.44 for a distribution whose mean is 0. Dropping the first 500 gives −0.08.

The discarded stretch is called **burn-in**, or warm-up. Its length is a judgment: long enough that the chain has clearly arrived and is moving around the same region as it will for the rest of the run. Judging that is the subject of [the next page](/ai/monte-carlo/mcmc-diagnostics/). A sensible starting point makes it shorter: begin near where the posterior is expected to be, not in a far corner.

### Step 7: A real model, with two unknowns

The coin had one unknown, and a grid would have done. Here is the model the grid was straining at by the end of the last page: 20 measurements from a bell curve whose centre and spread are both unknown.

Nothing in the sampler changes. All it needs is a function that returns the log of prior × likelihood at any (centre, spread), written by the recipe of [Bayesian Inference](/ai/monte-carlo/bayesian-inference/), Step 7: the log prior, plus the log height of each measurement. The function is six lines, and it is in Build 5. Start the chain at a deliberately poor guess, centre 4 and spread 2, take 60,000 steps of size 0.25, and drop the first 5,000.

```text
two unknowns by Metropolis: centre 5.21 (4.93 to 5.48), spread 0.62 (0.45 to 0.87)   accepted 26%
the grid on the last page:  centre 5.20 (4.92 to 5.48), spread 0.62 (0.45 to 0.87)
```

The chain agrees with the grid to within 0.01. With two unknowns that is no saving, since the grid needed fewer evaluations. The difference is what comes next. Ten unknowns would need 10²⁰ grid cells. The chain needs a longer function and nothing else.

Two details matter. The function returns −∞ for a spread of zero or less, so a proposal outside the possible range has a ratio of zero and is refused. And the step size was tuned as in Step 5, until about a quarter of proposals were accepted.

**This is the pattern for every model: write one function for the log of prior × likelihood, hand it to a sampler, check the chain.**

### Step 8: More unknowns, and the price

Nothing in the algorithm depends on the number of unknowns. With ten unknowns, θ is a list of ten numbers, the nudge is ten bell-curve draws, and the ratio is computed as before. The program's `metropolis` function is the same code for 1 and for 50 dimensions.

What changes is the efficiency.

```text
 dims   step   accepted   worth per 1,000 steps
    1   2.38       45%          165
    2   1.68       36%          108
   10   0.75       26%           26
   50   0.34       24%            8
```

Each row uses the best step for its dimension, 2.38/√d. In 50 dimensions the step must shrink to 0.34, a seventh of its one-dimensional value, and 1,000 steps are worth 8 independent draws instead of 165. (The last column is rough. An estimate from 50 batches is easily off by a fifth, and far longer runs give 227, 137, 31 and 7. The step 2.38/√d is for a bell curve of spread 1. For your own target, multiply it by the target's spread.)

The reason is geometric. A random nudge in 50 dimensions changes all 50 coordinates at once, and it is nearly certain to push at least some of them towards lower density. To keep the ratio from collapsing, every coordinate's nudge must be small. The chain then explores by a slow random walk, and the cost of an independent draw grows in proportion to the number of unknowns.

It gets worse if the unknowns are strongly related, so that the posterior is a long thin diagonal ridge. Then no round proposal has a good size. As small as the ridge is narrow, it takes a very long time to travel the length. Larger, it nearly always lands beside the ridge and is rejected.

This is still a vast improvement on the grid, whose cost grew exponentially. But it explains why the next pages exist. [Gibbs sampling](/ai/monte-carlo/gibbs-sampling/) updates one unknown at a time, using the structure of the model. [Hamiltonian Monte Carlo](/ai/monte-carlo/hamiltonian-monte-carlo/) uses the slope of the density to propose long moves that are still accepted.

### Step 9: Lopsided proposals, and Hastings' correction

The balance argument in Step 2 used the fact that the proposal was symmetric. Sometimes a lopsided proposal is the natural one. For a quantity that must be positive, such as a spread or a rate, it is convenient to propose by *multiplying*: x′ = x × e^(step × noise). The proposal never goes negative, and its size scales with x.

But it is not symmetric. From 1, a typical proposal lands somewhere between 0.5 and 2. From 2, it lands between 1 and 4. Moves upward are spread thinly over a wide range and moves downward are concentrated, so a jump from 1 to 2 is proposed less densely than the jump from 2 back to 1. Run plain Metropolis with this proposal and the chain is pulled towards small values.

The fix, published by W. K. Hastings in 1970, multiplies the ratio by a correction:

$$\text{ratio} = \frac{f(x')}{f(x)} \times \frac{q(x \mid x')}{q(x' \mid x)}$$

where q(b | a) is the density of proposing b from a. The second fraction is the chance of proposing the way back divided by the chance of proposing the way there. If the proposal makes a move easy to propose, the correction makes it harder to accept, by exactly the same factor. For the multiplying proposal the correction works out to x′/x. (On a logarithmic scale this proposal is symmetric. Converting back to the ordinary scale stretches it where values are large and squeezes it where they are small: the density of landing on x′ carries a factor 1/x′, the density of the way back carries 1/x, and their ratio is x′/x.)

Where x′/x comes from. The proposal draws log x′ from a bell curve centred on log x, and on the log scale the way there and the way back are equally likely. But q is a density per unit of x, not per unit of log x. Near x′, a small stretch of width w on the log scale covers a stretch about x′ × w long in x, so the same probability is spread x′ times thinner. So q(x′ | x) is the symmetric part divided by x′, q(x | x′) is the same symmetric part divided by x, and their ratio is x′/x. The same factor appears whenever a quantity is handled on a transformed scale: a density in terms of log τ is the density in terms of τ, multiplied by τ.

The corrected rule balances for the same reason as before. Write r for the corrected ratio. The flow from x to x′ is f(x) q(x′ | x) min(1, r), and the flow back is f(x′) q(x | x′) min(1, 1/r). If r is below 1 the first is f(x) q(x′ | x) r, which is f(x′) q(x | x′), which is the second.

With it, the rule is the **Metropolis-Hastings algorithm**. Test it on a target whose mean is known to be exactly 3.

```text
multiplying proposal, without the correction: mean 1.981 (truth 3)
multiplying proposal, with the correction: mean 2.995 (truth 3)
```

Without the correction the chain reports a mean of 1.98, off by a third, and nothing in its output looks wrong. With the correction it reports 3.00. For a symmetric proposal the two q's are equal, the correction is 1, and Metropolis-Hastings is Metropolis.

### Step 10: When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- the target is known only up to a constant, and its height is cheap to compute
- a handful to a few dozen unknowns
- no slopes available: the model is a black box, has discrete parts, or is not smooth
- a quick first sampler to check a model, or a reference to test a faster sampler against

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- hundreds of continuous unknowns with slopes available: Hamiltonian Monte Carlo is far more efficient
- several separated peaks: the walk stays on the one it finds first
- the target can be sampled directly: independent draws are always better
- each evaluation of the height takes minutes, since tens of thousands are needed

</div>
</div>

## What people get wrong

- **"Rejected proposals are thrown away."** The proposal is. The current value is recorded again. Dropping repeats biases the sample towards low-density regions.
- **"A high acceptance rate means the sampler is working well."** A 98% acceptance rate usually means the steps are too small to go anywhere. Aim for roughly 20% to 50% with random-walk proposals.
- **"The samples are independent."** Consecutive values are strongly correlated. The chain's worth is its effective sample size, not its length.
- **"After burn-in, the chain has converged, so the answer is right."** Burn-in removes the memory of the start. It does not guarantee the chain has seen the whole distribution, and a chain stuck on one of two peaks looks perfectly healthy.
- **"Metropolis finds the most probable value."** It is a sampler, not an optimiser. It spends time everywhere in proportion to probability, and that is its purpose. (Turned into an optimiser, it becomes [simulated annealing](/ai/monte-carlo/simulated-annealing/).)
- **"Any proposal works with the plain ratio."** Only symmetric ones. A lopsided proposal without Hastings' correction converges to the wrong distribution with no warning.

## Try it yourself

{% include viz.html type="metropolis" %}

The curve is the target. The teal bars are every value the chain has recorded. The lower plot is the **trace**: the chain's value at each step.

1. Press **One step** several times. Find an uphill proposal (always accepted), a downhill one that is accepted, and one that is rejected. When one is rejected, check that the step count still goes up.
2. Press **Run 5,000 steps**. The chain started at 0.04, far from the bulk. Can you see the burn-in at the left edge of the trace? (Only as one short stroke: with this step size the chain reaches the bulk within ten steps.)
3. Set **Step size** to 0.01 and run 5,000 steps. Compare the trace with the one before, and look at the acceptance rate and the histogram. Then try 1.0. (At 0.01 the chain accepts 97%, the climb away from the start fills the first quarter of the trace, and the histogram is lumpy. At 1.0 it accepts 15%.)
4. Choose **Two bumps, close together** with step 0.3 and run 5,000 steps. Does the chain visit both? Now reduce the step to 0.03 and start over. (It visits both, and with 0.3 it changes sides all the time. With 0.03 it stays on one side for hundreds of steps, so the two groups of bars come out uneven.)
5. Choose **Two bumps, far apart** with step 0.05 and run 5,000 steps, several times. The histogram looks tidy and the trace looks healthy. What is wrong, and what in the panels gives it away? What step size fixes it, and at what cost? (The chain has never seen the second bump. Its mean is 0.15 where the true mean is 0.413, and on a real problem you do not know the true mean. A step of about 0.7, the distance between the bumps, fixes it. More than nine proposals in ten are then rejected.)

## Build it by hand

**What you will have at the end.** The Metropolis chain for five states as an explicit matrix, a general random-walk sampler that works in any number of dimensions, a lopsided-proposal sampler with and without Hastings' correction, and the posterior of a model with two unknowns.

**Before you start.** Transition matrices, stationary distributions and detailed balance from [Markov Chains](/ai/math/markov-chains/), and the unnormalised posterior from [Bayesian Inference](/ai/monte-carlo/bayesian-inference/).

### Build 1: The five-state chain as a matrix

```python
def metropolis_matrix(weights: np.ndarray) -> np.ndarray:
    """Transition matrix of the Metropolis rule on states in a row: propose a neighbour, accept by the weight ratio."""
    n = len(weights)
    matrix = np.zeros((n, n))
    for i in range(n):
        for j in (i - 1, i + 1):
            if 0 <= j < n:
                matrix[i, j] = 0.5 * min(1.0, weights[j] / weights[i])
        matrix[i, i] = 1.0 - matrix[i].sum()            # rejected proposals, and proposals off the end, stay put
    return matrix
```

Each off-diagonal entry is (chance of proposing) × (chance of accepting). The diagonal collects everything else: rejections and proposals off the end.

```python
rng = np.random.default_rng(0)
np.set_printoptions(precision=3, suppress=True)

weights = np.array([1.0, 2.0, 4.0, 2.0, 1.0])                  # the target, known only up to scale
matrix = metropolis_matrix(weights)
print("transition matrix of the Metropolis chain:")
print(matrix)
distribution = np.array([1.0, 0, 0, 0, 0])
for _ in range(200):
    distribution = distribution @ matrix
print("after 200 steps from state 0:", distribution, "  target:", weights / weights.sum())
target = weights / weights.sum()
print(f"flow 1->2: {target[1] * matrix[1, 2]:.3f}   flow 2->1: {target[2] * matrix[2, 1]:.3f}")
state, visits, arrivals = 0, np.zeros(5), np.zeros(5)
for u, v in rng.random((100_000, 2)):
    j = state + (1 if u < 0.5 else -1)
    if 0 <= j < 5 and v < weights[j] / weights[state]:
        state = j
        arrivals[state] += 1
    visits[state] += 1
print("share of 100,000 steps in each state:", visits / visits.sum())
print("counting only the accepted moves    :", arrivals / arrivals.sum(), " (wrong)")
```

The loop at the end is the same chain run as a walk. `visits` counts every step. `arrivals` counts only accepted moves, to show the mistake.

### Build 2: The sampler

```python
def metropolis(log_target, start, step: float, steps: int, rng: np.random.Generator) -> tuple[np.ndarray, float]:
    """Random-walk Metropolis. log_target returns the log of a curve proportional to the target density."""
    x = np.atleast_1d(np.asarray(start, dtype=float))
    log_p = log_target(x)
    noise = rng.normal(size=(steps, len(x)))
    log_u = np.log(rng.random(steps))
    chain = np.empty((steps, len(x)))
    accepted = 0
    for t in range(steps):
        proposal = x + step * noise[t]
        log_p_new = log_target(proposal)
        if log_u[t] < log_p_new - log_p:                # accept with probability min(1, ratio)
            x, log_p = proposal, log_p_new
            accepted += 1
        chain[t] = x                                    # a rejection records the current point again
    return chain, accepted / steps
```

The function never mentions the dimension. `np.atleast_1d` turns a single starting number into an array with one entry, so one unknown and fifty are handled alike. `log_p` is carried along so that the target is evaluated once per step, not twice. The comparison `log_u[t] < log_p_new - log_p` is "accept with probability min(1, ratio)" in logs: when the ratio exceeds 1 the right side is positive, and log u is always negative.

```python
import math


def log_coin(theta: np.ndarray) -> float:
    """Log of theta^7 (1 - theta)^3: the unnormalised posterior for 7 successes and 3 failures."""
    t = theta[0]
    if not 0.0 < t < 1.0:
        return -math.inf                                # outside the possible range the curve is zero
    return 7 * math.log(t) + 3 * math.log(1 - t)


def log_bell(x: np.ndarray) -> float:
    """Log of a standard bell curve in any number of dimensions, up to a constant."""
    return -0.5 * float(x @ x)
```

Returning minus infinity for an impossible value makes the comparison false, so the proposal is rejected.

```python
chain, rate = metropolis(log_coin, 0.5, 0.3, 50_000, rng)
theta = chain[:, 0]
print(f"\ncoin posterior by Metropolis: mean {theta.mean():.3f}  95% interval {np.percentile(theta, 2.5):.2f} to {np.percentile(theta, 97.5):.2f}  P(rate > 0.5) = {np.mean(theta > 0.5):.3f}  accepted {rate:.0%}")
print(f"first ten values: {np.round(theta[:10], 3)}")
```

### Build 3: Measure and tune

```python
def effective_size(values: np.ndarray, batches: int = 50) -> float:
    """How many independent draws the correlated values are worth, estimated from batch means."""
    size = len(values) // batches
    means = values[: size * batches].reshape(batches, size).mean(axis=1)
    return len(values) * values.var() / (size * means.var(ddof=1))
```

Split the chain into 50 batches. If the values were independent, the batch means would vary by the chain's variance divided by the batch size. They vary by more, and the ratio says how many steps make one independent draw.

```python
print("\n step   accepted   worth per 1,000 steps   mean")
for step in (0.01, 0.05, 0.3, 1.0, 5.0):
    chain, rate = metropolis(log_coin, 0.5, step, 200_000, rng)
    print(f"{step:5.2f}   {rate:7.0%}   {effective_size(chain[:, 0]) / 200:12.0f}            {chain[:, 0].mean():.3f}")
```

```python
chain, _ = metropolis(log_bell, [30.0], 1.0, 2_000, rng)
print(f"\nstarted at 30: mean of all 2,000 values {chain.mean():+.2f}; first reaches 2 at step {int(np.argmax(chain[:, 0] < 2))}; mean after dropping 500 {chain[500:].mean():+.2f}")
```

```python
print("\n dims   step   accepted   worth per 1,000 steps")
for dims in (1, 2, 10, 50):
    step = 2.38 / math.sqrt(dims)
    chain, rate = metropolis(log_bell, np.zeros(dims), step, 200_000, rng)
    print(f"{dims:5d}   {step:.2f}   {rate:7.0%}   {effective_size(chain[:, 0]) / 200:10.0f}")
```

### Build 4: Hastings' correction

```python
def log_walk(log_target, start: float, step: float, steps: int, rng: np.random.Generator, correct: bool) -> np.ndarray:
    """Propose by multiplying by a random factor. The proposal is lopsided, so the rule needs Hastings' correction."""
    x, chain = start, np.empty(steps)
    for t in range(steps):
        proposal = x * math.exp(step * rng.normal())
        log_ratio = log_target(proposal) - log_target(x)
        if correct:
            log_ratio += math.log(proposal / x)         # q(back) / q(there) = proposal / x for this proposal
        if math.log(rng.random()) < log_ratio:
            x = proposal
        chain[t] = x
    return chain
```

```python
log_gamma3 = lambda x: 2 * math.log(x) - x                     # x^2 e^-x: the true mean is exactly 3
print()
for correct in (False, True):
    chain = log_walk(log_gamma3, 1.0, 0.8, 100_000, rng, correct)
    print(f"multiplying proposal, {'with' if correct else 'without'} the correction: mean {chain.mean():.3f} (truth 3)")
```

### Build 5: A model with two unknowns

```python
MEASUREMENTS = np.array([5.87, 5.13, 5.02, 5.17, 5.67, 4.74, 4.70, 4.17, 4.98, 5.67,
                         5.78, 4.42, 4.70, 6.31, 4.59, 5.23, 5.65, 6.26, 4.87, 5.14])   # the 20 measurements of the last page


def log_measurements(unknowns: np.ndarray) -> float:
    """Log prior plus log likelihood for measurements from a bell curve whose centre and spread are both unknown."""
    centre, spread = unknowns
    if spread <= 0:
        return -math.inf                                # an impossible spread: the curve is zero there
    log_prior = -math.log(spread)                       # flat in the centre, 1/spread in the spread
    log_heights = -math.log(spread) - (MEASUREMENTS - centre) ** 2 / (2 * spread**2)
    return log_prior + float(log_heights.sum())
```

`log_heights` is the log of the bell curve's height at each measurement, with the constant −½ log 2π left out because it is the same for every candidate. The prior adds one more −log spread.

```python
chain, rate = metropolis(log_measurements, [4.0, 2.0], 0.25, 60_000, rng)
centre, spread = chain[5_000:].T                               # drop the burn-in
low, high = np.percentile(chain[5_000:], [2.5, 97.5], axis=0)
print(f"\ntwo unknowns by Metropolis: centre {centre.mean():.2f} ({low[0]:.2f} to {high[0]:.2f}), spread {spread.mean():.2f} ({low[1]:.2f} to {high[1]:.2f})   accepted {rate:.0%}")
print("the grid on the last page:  centre 5.20 (4.92 to 5.48), spread 0.62 (0.45 to 0.87)")
```

### Check it

Run the complete program. It prints:

```text
transition matrix of the Metropolis chain:
[[0.5  0.5  0.   0.   0.  ]
 [0.25 0.25 0.5  0.   0.  ]
 [0.   0.25 0.5  0.25 0.  ]
 [0.   0.   0.5  0.25 0.25]
 [0.   0.   0.   0.5  0.5 ]]
after 200 steps from state 0: [0.1 0.2 0.4 0.2 0.1]   target: [0.1 0.2 0.4 0.2 0.1]
flow 1->2: 0.100   flow 2->1: 0.100
share of 100,000 steps in each state: [0.098 0.197 0.4   0.203 0.101]
counting only the accepted moves    : [0.082 0.246 0.333 0.254 0.086]  (wrong)

coin posterior by Metropolis: mean 0.665  95% interval 0.39 to 0.89  P(rate > 0.5) = 0.883  accepted 46%
first ten values: [0.617 0.607 0.568 0.568 0.568 0.542 0.736 0.736 0.736 0.611]

 step   accepted   worth per 1,000 steps   mean
 0.01       98%              1            0.678
 0.05       88%             28            0.665
 0.30       46%            228            0.667
 1.00       16%            112            0.667
 5.00        3%             17            0.664

started at 30: mean of all 2,000 values +0.44; first reaches 2 at step 74; mean after dropping 500 -0.08

 dims   step   accepted   worth per 1,000 steps
    1   2.38       45%          165
    2   1.68       36%          108
   10   0.75       26%           26
   50   0.34       24%            8

multiplying proposal, without the correction: mean 1.981 (truth 3)
multiplying proposal, with the correction: mean 2.995 (truth 3)

two unknowns by Metropolis: centre 5.21 (4.93 to 5.48), spread 0.62 (0.45 to 0.87)   accepted 26%
the grid on the last page:  centre 5.20 (4.92 to 5.48), spread 0.62 (0.45 to 0.87)
```

- The matrix's long-run distribution equals the weights divided by 10, and the two flows are both 0.100.
- The coin posterior matches Beta(8, 4): mean 0.667, interval 0.39 to 0.89, P(rate > 0.5) = 0.886.
- The corrected multiplying proposal gives a mean near 3.

**Break it on purpose.** In `metropolis`, delete the line `chain[t] = x`, write `chain[accepted - 1] = x` inside the `if`, after `accepted += 1`, and return `chain[:accepted]` in place of `chain`. Now a value is recorded only when a proposal is accepted. For the coin posterior with step 2.0 and 200,000 steps, the mean changes from 0.667 to about 0.657 and the 95% interval widens from (0.39, 0.89) to (0.36, 0.90). The numbers are plausible, so nothing warns you. Only a test against a known answer shows it, which is why every sampler on these pages is first run on a target with one.

### Take it further

1. **Your turn.** A server's time between failures is modelled as exponential with an unknown rate λ per day. You observe five gaps: 2.1, 0.4, 3.3, 1.2 and 0.9 days (total 7.9). With a prior proportional to 1/λ, the unnormalised posterior is λ⁴ e^(−7.9λ). (The height of the exponential density at a gap t is λe^(−λt). Multiply the five heights and the prior.) Write its log, sample it with the multiplying proposal and Hastings' correction, and report the posterior mean of λ. *Answer: log f = 4 log λ − 7.9λ. This curve has a known exact mean, 5/7.9 ≈ 0.63 failures per day, and the sampler should agree to two digits.*
2. In `log_measurements`, replace the prior on the spread with a flat one (set `log_prior = 0.0`). How far do the answers move with 20 measurements? Keep only the first 5 measurements and compare the two priors again. *Answer: with 20, the spread goes from 0.62 (0.45 to 0.87) to 0.64 (0.46 to 0.91). With 5, it goes from 0.47 (0.22 to 1.1) to 0.60 (0.24 to 1.6). The fewer the measurements, the more the prior decides.*
3. Sample a two-dimensional bell curve with correlation ρ = 0.99 between its coordinates x and y. Its log height is −(x² − 2ρxy + y²) / (2(1 − ρ²)). Tune the step for about 25% acceptance. What is the effective sample size per 1,000 steps? *Answer: with a step of 0.45 about 6, where two unrelated coordinates give 137. On such a ridge the targets of Step 5 are not the best: a step of 2, accepted 5% of the time, gives 13.*
4. Write an **independence sampler**: propose from a fixed distribution, ignoring the current point. What is Hastings' correction? What happens when the proposal has lighter tails than the target? *Answer: the correction is q(x)/q(x′), so the ratio compares the importance weights f/q of the two points. Take the standard bell curve as the target. With a proposal of spread 2, 59% are accepted and the spread comes out as 1.00. With a proposal of spread 0.5 the weight grows without limit in the tails, and the chain sticks there: about 200 steps when it has landed at 2, about 6,000 at 2.5.*
5. Add the tuning rule from Step 5 as a warm-up phase, and check how close to 2.38/√d the adapted step lands on a bell curve. *Answer: within a factor of two or so, because the rule stops anywhere between 15% and 50%. In one dimension a start at 0.01 ends at 2.56, and a start at 10 ends at 5.*

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
x = starting point
repeat for each step:
    x_new = draw from proposal q(. | x)          # random walk: x + step * noise
    ratio = f(x_new) / f(x)                      # f: unnormalised target
            * q(x | x_new) / q(x_new | x)        # Hastings' correction; 1 if q is symmetric
    with probability min(1, ratio):
        x = x_new
    record x                                     # whether or not it moved

discard the first stretch (burn-in)
tune the step so 20% to 50% of proposals are accepted
in practice: compare log(uniform) with the difference of log f
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Metropolis-Hastings: a random walk that visits each value in proportion to a curve known only up to a constant."""
import math

import numpy as np


def metropolis_matrix(weights: np.ndarray) -> np.ndarray:
    """Transition matrix of the Metropolis rule on states in a row: propose a neighbour, accept by the weight ratio."""
    n = len(weights)
    matrix = np.zeros((n, n))
    for i in range(n):
        for j in (i - 1, i + 1):
            if 0 <= j < n:
                matrix[i, j] = 0.5 * min(1.0, weights[j] / weights[i])
        matrix[i, i] = 1.0 - matrix[i].sum()            # rejected proposals, and proposals off the end, stay put
    return matrix


def metropolis(log_target, start, step: float, steps: int, rng: np.random.Generator) -> tuple[np.ndarray, float]:
    """Random-walk Metropolis. log_target returns the log of a curve proportional to the target density."""
    x = np.atleast_1d(np.asarray(start, dtype=float))
    log_p = log_target(x)
    noise = rng.normal(size=(steps, len(x)))
    log_u = np.log(rng.random(steps))
    chain = np.empty((steps, len(x)))
    accepted = 0
    for t in range(steps):
        proposal = x + step * noise[t]
        log_p_new = log_target(proposal)
        if log_u[t] < log_p_new - log_p:                # accept with probability min(1, ratio)
            x, log_p = proposal, log_p_new
            accepted += 1
        chain[t] = x                                    # a rejection records the current point again
    return chain, accepted / steps


def effective_size(values: np.ndarray, batches: int = 50) -> float:
    """How many independent draws the correlated values are worth, estimated from batch means."""
    size = len(values) // batches
    means = values[: size * batches].reshape(batches, size).mean(axis=1)
    return len(values) * values.var() / (size * means.var(ddof=1))


def log_coin(theta: np.ndarray) -> float:
    """Log of theta^7 (1 - theta)^3: the unnormalised posterior for 7 successes and 3 failures."""
    t = theta[0]
    if not 0.0 < t < 1.0:
        return -math.inf                                # outside the possible range the curve is zero
    return 7 * math.log(t) + 3 * math.log(1 - t)


def log_bell(x: np.ndarray) -> float:
    """Log of a standard bell curve in any number of dimensions, up to a constant."""
    return -0.5 * float(x @ x)


MEASUREMENTS = np.array([5.87, 5.13, 5.02, 5.17, 5.67, 4.74, 4.70, 4.17, 4.98, 5.67,
                         5.78, 4.42, 4.70, 6.31, 4.59, 5.23, 5.65, 6.26, 4.87, 5.14])   # the 20 measurements of the last page


def log_measurements(unknowns: np.ndarray) -> float:
    """Log prior plus log likelihood for measurements from a bell curve whose centre and spread are both unknown."""
    centre, spread = unknowns
    if spread <= 0:
        return -math.inf                                # an impossible spread: the curve is zero there
    log_prior = -math.log(spread)                       # flat in the centre, 1/spread in the spread
    log_heights = -math.log(spread) - (MEASUREMENTS - centre) ** 2 / (2 * spread**2)
    return log_prior + float(log_heights.sum())


def log_walk(log_target, start: float, step: float, steps: int, rng: np.random.Generator, correct: bool) -> np.ndarray:
    """Propose by multiplying by a random factor. The proposal is lopsided, so the rule needs Hastings' correction."""
    x, chain = start, np.empty(steps)
    for t in range(steps):
        proposal = x * math.exp(step * rng.normal())
        log_ratio = log_target(proposal) - log_target(x)
        if correct:
            log_ratio += math.log(proposal / x)         # q(back) / q(there) = proposal / x for this proposal
        if math.log(rng.random()) < log_ratio:
            x = proposal
        chain[t] = x
    return chain


def main() -> None:
    rng = np.random.default_rng(0)
    np.set_printoptions(precision=3, suppress=True)

    weights = np.array([1.0, 2.0, 4.0, 2.0, 1.0])                  # the target, known only up to scale
    matrix = metropolis_matrix(weights)
    print("transition matrix of the Metropolis chain:")
    print(matrix)
    distribution = np.array([1.0, 0, 0, 0, 0])
    for _ in range(200):
        distribution = distribution @ matrix
    print("after 200 steps from state 0:", distribution, "  target:", weights / weights.sum())
    target = weights / weights.sum()
    print(f"flow 1->2: {target[1] * matrix[1, 2]:.3f}   flow 2->1: {target[2] * matrix[2, 1]:.3f}")
    state, visits, arrivals = 0, np.zeros(5), np.zeros(5)
    for u, v in rng.random((100_000, 2)):
        j = state + (1 if u < 0.5 else -1)
        if 0 <= j < 5 and v < weights[j] / weights[state]:
            state = j
            arrivals[state] += 1
        visits[state] += 1
    print("share of 100,000 steps in each state:", visits / visits.sum())
    print("counting only the accepted moves    :", arrivals / arrivals.sum(), " (wrong)")

    chain, rate = metropolis(log_coin, 0.5, 0.3, 50_000, rng)
    theta = chain[:, 0]
    print(f"\ncoin posterior by Metropolis: mean {theta.mean():.3f}  95% interval {np.percentile(theta, 2.5):.2f} to {np.percentile(theta, 97.5):.2f}  P(rate > 0.5) = {np.mean(theta > 0.5):.3f}  accepted {rate:.0%}")
    print(f"first ten values: {np.round(theta[:10], 3)}")

    print("\n step   accepted   worth per 1,000 steps   mean")
    for step in (0.01, 0.05, 0.3, 1.0, 5.0):
        chain, rate = metropolis(log_coin, 0.5, step, 200_000, rng)
        print(f"{step:5.2f}   {rate:7.0%}   {effective_size(chain[:, 0]) / 200:12.0f}            {chain[:, 0].mean():.3f}")

    chain, _ = metropolis(log_bell, [30.0], 1.0, 2_000, rng)
    print(f"\nstarted at 30: mean of all 2,000 values {chain.mean():+.2f}; first reaches 2 at step {int(np.argmax(chain[:, 0] < 2))}; mean after dropping 500 {chain[500:].mean():+.2f}")

    print("\n dims   step   accepted   worth per 1,000 steps")
    for dims in (1, 2, 10, 50):
        step = 2.38 / math.sqrt(dims)
        chain, rate = metropolis(log_bell, np.zeros(dims), step, 200_000, rng)
        print(f"{dims:5d}   {step:.2f}   {rate:7.0%}   {effective_size(chain[:, 0]) / 200:10.0f}")

    log_gamma3 = lambda x: 2 * math.log(x) - x                     # x^2 e^-x: the true mean is exactly 3
    print()
    for correct in (False, True):
        chain = log_walk(log_gamma3, 1.0, 0.8, 100_000, rng, correct)
        print(f"multiplying proposal, {'with' if correct else 'without'} the correction: mean {chain.mean():.3f} (truth 3)")

    chain, rate = metropolis(log_measurements, [4.0, 2.0], 0.25, 60_000, rng)
    centre, spread = chain[5_000:].T                               # drop the burn-in
    low, high = np.percentile(chain[5_000:], [2.5, 97.5], axis=0)
    print(f"\ntwo unknowns by Metropolis: centre {centre.mean():.2f} ({low[0]:.2f} to {high[0]:.2f}), spread {spread.mean():.2f} ({low[1]:.2f} to {high[1]:.2f})   accepted {rate:.0%}")
    print("the grid on the last page:  centre 5.20 (4.92 to 5.48), spread 0.62 (0.45 to 0.87)")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Statistical physics and chemistry.** The original use, and still a main one: sampling arrangements of atoms, spins or molecules in proportion to their Boltzmann weight to compute pressures, phase transitions and binding energies.
- **Bayesian statistics.** Any posterior can be sampled this way, which is what turned Bayesian inference from a philosophy with a few solvable cases into a general tool around 1990.
- **Astronomy and cosmology.** The parameters of the universe from the cosmic microwave background, and the orbits of exoplanets from wobbling starlight, are routinely reported from Metropolis-family samplers.
- **Phylogenetics.** Family trees of species and of virus lineages are sampled with Metropolis-Hastings moves that rearrange branches, since a tree has no slope to follow.
- **Inside other samplers.** Hamiltonian Monte Carlo ends each trajectory with a Metropolis accept-or-reject step. Gibbs samplers use a Metropolis step for any unknown they cannot draw directly. Particle filters use them to restore diversity.
- **Language models.** Research systems that sample text under hard constraints, or that sample from energy-based models, use Metropolis-Hastings corrections to make an approximate sampler exact.

### The papers

{% include paper.html id="metropolis-1953" %}

{% include paper.html id="hastings-1970" %}

## Limits

- **Convergence is guaranteed only in the limit.** The theorem says the chain's distribution approaches the target as steps go to infinity. It says nothing about whether 50,000 steps were enough, and no test can prove they were.
- **Separated peaks defeat it.** To get from one peak to another the chain must cross a region of very low density, and a random walk almost never does. The sample then describes one peak, confidently.
- **Random walks are slow.** Covering a distance of L with steps of size s takes about (L/s)² steps. In many dimensions, and on narrow ridges, s must be small.
- **Tuning is manual and target-specific.** The right step differs between problems and between directions in the same problem. Adaptive versions exist and bring their own conditions.
- **The output needs checking every time.** A wrong answer from a Metropolis sampler looks like a right one. The next page is about how to check.

## Check yourself

<details class="check">
<summary>The chain is at a point where the unnormalised density is 0.8, and proposes a point where it is 0.2. The proposal is symmetric. What happens?</summary>
<p>The ratio is 0.25. Draw a uniform number: if it is below 0.25 the chain moves, otherwise it stays and the current point is recorded again. So the move is accepted a quarter of the time.</p>
</details>

<details class="check">
<summary>Why does the algorithm not need the normalising constant?</summary>
<p>It only ever uses the ratio of the target at two points. The constant divides both the top and the bottom and cancels.</p>
</details>

<details class="check">
<summary>Your sampler accepts 97% of its proposals. What does that suggest, and what do you do?</summary>
<p>The step is far too small: proposals barely differ from the current point, so they are nearly always accepted, and the chain moves slowly. Increase the step until acceptance is somewhere between 20% and 50%.</p>
</details>

<details class="check">
<summary>For the five-state chain with weights 1, 2, 4, 2, 1, what is the probability of moving from state 3 to state 4 in one step, and from state 4 to state 3?</summary>
<p>From 3 to 4: proposed with probability ½, accepted with probability 1/2, so 0.25. From 4 to 3: proposed with ½, uphill so always accepted, 0.5. The flows balance: 0.2 × 0.25 = 0.1 × 0.5.</p>
</details>

<details class="check">
<summary>A colleague samples a positive quantity by proposing x′ = x × e^(noise) and uses the plain Metropolis ratio. The results look reasonable. What is wrong?</summary>
<p>The proposal is not symmetric, so the chain converges to the wrong distribution: the target divided by x, which is biased towards small values. The ratio must be multiplied by Hastings' correction, x′/x.</p>
</details>

<details class="check">
<summary>Why does random-walk Metropolis get less efficient as the number of unknowns grows, even with the best step size?</summary>
<p>A proposal moves every coordinate at once, and with many coordinates some of them almost surely move to lower density. To keep a reasonable acceptance rate the step in each coordinate must shrink like 1/√d, so the chain needs on the order of d times as many steps to produce an independent draw.</p>
</details>
