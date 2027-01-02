---
title: "Gradients Through Randomness"
description: "Gradient descent needs a slope, and a random draw has none. Three ways to get the slope of an average by sampling: finite differences, the score-function trick behind REINFORCE and policy gradients, and reparameterisation behind variational autoencoders. Build all three, measure their noise, and use them to train a policy from a checker's verdict and to fit a posterior by optimisation."
level: Advanced
time: 35 min
math: true
prereqs:
  - /ai/math/derivatives-and-gradients/
  - /ai/math/gradient-descent/
  - /ai/math/softmax-and-likelihood/
  - /ai/math/entropy-and-cross-entropy/
  - /ai/monte-carlo/variance-reduction/
  - /ai/monte-carlo/reinforcement-learning/
next:
  - /ai/monte-carlo/project-option-pricing/
papers:
  - williams-1992
  - kingma-2013
  - mohamed-2020
  - guo-2025
---

## The problem

Most pages so far estimated a number: an area, a price, a posterior mean, the value of a move. This page is about *improving* one. Simulated annealing and the last page did that too, by trying changes and by comparing averages. What is new here is a slope that says which way to go.

A system makes random choices governed by some adjustable numbers θ, and gets a result. A policy picks an action and gets a reward. A language model samples a reply and a checker marks it right or wrong. An approximate posterior proposes a parameter value and the data says how plausible it is. In each case the goal is to adjust θ so that the **average** result gets better:

$$J(\theta) = \mathbb{E}_{x \sim p_\theta}\big[f(x)\big]$$

Read it as: draw x from a distribution that depends on θ, score it with f, and average. [Gradient descent](/ai/math/gradient-descent/) would improve J if it had the gradient of J with respect to θ. Two things stand in the way. The average cannot be computed, only sampled. And the sampling step itself is in the way: θ changes the *probabilities* of outcomes, and an outcome that has been drawn is a fixed thing with no slope. Nudge θ slightly and the sampled token is the same token, until suddenly it is a different one.

**How do you get the gradient of an average, with respect to the parameters of the distribution being averaged over, from samples alone?**

## Building the idea

### Step 1: A case small enough to know the answer

Three outcomes, A, B and C, with rewards 1, 2 and 5. A policy holds three scores θ, turned into probabilities by [softmax](/ai/math/softmax-and-likelihood/). With all scores equal, each outcome has probability 1/3 and the expected reward is (1 + 2 + 5)/3 = 2.667.

With three outcomes the expected reward is a sum of three terms, and its gradient can be written down exactly. For a softmax it is

$$\frac{\partial J}{\partial \theta_i} = p_i\,(f_i - J)$$

Raising the score of an outcome helps in proportion to how much better than average that outcome is. For C: ⅓ × (5 − 2.667) = +0.778.

This exact answer is the yardstick. In real problems the outcomes are all possible replies, or all possible games, and the sum cannot be written out. Everything below must work from samples.

### Step 2: The obvious way, and why it fails

A slope is rise over run. Estimate J by sampling at θ + h and at θ − h, subtract, and divide by 2h. This is a **finite difference**.

It works poorly. Each estimate of J carries sampling noise, the two noises are independent, and their difference is divided by a small number. The noise in the slope is the noise in J multiplied by roughly 1/h.

[Variance Reduction](/ai/monte-carlo/variance-reduction/) had the remedy for comparing two noisy systems: **common random numbers**. Use the same random draws for both. Most samples then give the same outcome on both sides and cancel exactly, and only the samples whose outcome changes contribute.

```text
spread of 1,000 estimates of the third component (exact +0.778), 200 samples each
  finite difference, independent draws: mean +0.758, spread 1.183
  finite difference, common draws:      mean +0.764, spread 0.316
  score function:                       mean +0.783, spread 0.135
```

Common random numbers cut the spread nearly fourfold. The third line is the method of the next step, better again from the same number of samples.

Finite differences have a worse problem than noise. Each parameter needs its own pair of runs. Three scores need six runs. A network with a hundred million weights needs two hundred million, for one gradient step. The method is used as it stands only for a handful of parameters, such as the sensitivities of a financial product. Its descendants perturb every parameter at once in a random direction (simultaneous perturbation, evolution strategies). They need only two runs per estimate, at the price of noise that grows with the number of parameters.

### Step 3: The score-function trick

Write the average as a sum over outcomes, and differentiate.

$$\nabla_\theta J = \nabla_\theta \sum_x p_\theta(x)\, f(x) = \sum_x \nabla_\theta\, p_\theta(x)\; f(x)$$

This is a sum, and it is not an average under p, so it cannot be sampled as it stands. One identity fixes that. The derivative of a logarithm is ∇ log p = ∇p / p, so ∇p = p ∇ log p. Substitute:

$$\nabla_\theta J = \sum_x p_\theta(x)\; f(x)\, \nabla_\theta \log p_\theta(x) = \mathbb{E}_{x \sim p_\theta}\Big[\, f(x)\, \nabla_\theta \log p_\theta(x) \Big]$$

Now it is an average under p, and an average can be estimated by sampling: draw outcomes, compute f(x) ∇ log p(x) for each, and take the mean. This is the **score-function estimator**. The gradient of the log-probability is called the *score*, which gives the method its name. In reinforcement learning it is called **REINFORCE**, and in statistics the likelihood-ratio method.

It reads sensibly. ∇ log p(x) is the direction in parameter space that makes x more likely. The estimator says: for each outcome you drew, move in the direction that makes it more likely, by an amount proportional to how good it was. Good outcomes get reinforced more than bad ones.

For a softmax, ∇ log p(x) with respect to the scores is a one-hot vector for x, minus the probabilities ([Softmax and Likelihood](/ai/math/softmax-and-likelihood/)). By hand, with equal probabilities: suppose the draw is C, reward 5. The contribution is 5 × ([0, 0, 1] − [⅓, ⅓, ⅓]) = [−1.67, −1.67, +3.33]. A draw of A contributes 1 × [+0.67, −0.33, −0.33]. Averaged over many draws:

```text
three outcomes with rewards 1, 2, 5 and equal probabilities
expected reward: 2.667
exact gradient:            -0.556  -0.222  +0.778
score function, 100,000:   -0.558  -0.220  +0.778
```

Three things make this the workhorse it is.

- **One set of samples gives the whole gradient**, for every parameter at once, however many there are.
- **f is a black box.** Only its value is used, never its derivative. It can be a game result, a human rating, a test suite, anything.
- **The outcomes can be discrete.** Tokens, moves and actions are all fine.

### Step 4: Baselines

The estimator is unbiased, and its noise can be terrible. Add 100 to every reward. The problem has not changed: C is still best by the same margins, and the exact gradient is identical. The estimator, though, now multiplies every draw's direction by a number near 100. Every outcome drawn is pushed up hard, and the gradient is the small difference left over after enormous pushes mostly cancel.

The fix is to subtract a constant b, the **baseline**, from the reward:

$$\nabla_\theta J = \mathbb{E}\Big[\,\big(f(x) - b\big)\, \nabla_\theta \log p_\theta(x) \Big]$$

This changes nothing on average, because the score has mean zero: Σ p ∇ log p = Σ ∇p = ∇ Σ p = ∇ 1 = 0. Subtracting b times something with mean zero leaves the mean alone and can remove most of the variance. That is a [control variate](/ai/monte-carlo/variance-reduction/), in the form in which the whole of policy-gradient reinforcement learning depends on it.

The natural choice for b is the average reward. Then f(x) − b, called the **advantage**, is positive for better-than-average outcomes and negative for worse ones, and the update reads: make better-than-average outcomes more likely and worse-than-average ones less likely.

```text
the same problem with 100 added to every reward (the gradient is unchanged)
  score function, no baseline:          mean +1.007, spread 3.447
  score function, baseline = average:   mean +0.777, spread 0.042
```

With the shifted rewards the spread falls from 3.4 to 0.04, a factor of about 80 in spread and several thousand in variance. The first line's mean of +1.007 looks wrong and is not: with a spread of 3.4, the average of 1,000 estimates still has a standard error of 0.11.

In reinforcement learning the baseline is usually a learned estimate of the value of the current state, the quantity the [last page](/ai/monte-carlo/reinforcement-learning/) learned by averaging returns. A method with a policy trained by this gradient and a value function as its baseline is called **actor-critic**.

### Step 5: Training from a verdict

Now use it. A model must emit a sequence of 6 tokens from a vocabulary of 4. A checker knows the right sequence and returns a score. The model never sees the right answer or any gradient from the checker. This is the situation of a language model being trained on a task where only the final answer can be marked.

The policy is a table of scores for each position. Each step it samples one sequence, gets the score, and applies the score-function update with a running-average baseline. For a sequence, log p is the sum of the log-probabilities of its tokens, so every token's score is nudged by the same advantage.

```text
learning a 6-token sequence from a checker's score, one sampled sequence per step
probability of emitting the target sequence
step     partial credit    partial credit    all-or-nothing
         with baseline     no baseline       with baseline
   0     0.0002            0.0002            0.0002
 100     0.8448            0.0015            0.0002
 200     0.9304            0.0000            0.0002
 300     0.9540            0.0000            0.0002
 400     0.9680            0.0000            0.0002
 500     0.9742            0.0000            0.0002
all-or-nothing with 32 sequences per step, after 1,000 steps (32,000 sequences): 0.9710
partial credit, 20 fresh runs of each: how many end with the target more likely than not
  with baseline, step size 2.0, 500 steps    20 of 20
  no baseline,   step size 2.0, 500 steps     0 of 20
  no baseline,   step size 0.2, 5,000 steps  18 of 20
```

Three lessons in one table.

**With partial credit and a baseline it learns fast.** The checker reports the fraction of positions that are right. After 100 sampled sequences the probability of emitting the target has gone from 1 in 4,096 to 84%. That run was fairly lucky. Over 4,000 others the middle value at that point was about 75%, and one run in four was still below about 20%. After 500 sequences 99 in 100 were above 95%.

**Without a baseline, at this step size, it fails.** No reward is negative, so no sampled sequence is ever made less likely, however poor it was. With a large step the policy talks itself into a sequence that its early draws happened to favour, most often one with four of the six positions right. After about 100 steps one sequence has a probability above 90%, and from then on hardly anything else is sampled. The last three lines repeat the experiment twenty times: with the baseline all 20 runs succeed, and without it none do.

The estimator has not become wrong. It is still unbiased, and the last line shows it: with a step ten times smaller and ten times as many steps, 18 of the 20 runs without a baseline learn the task. That is what a baseline buys in practice. Lower variance allows larger safe steps, and larger steps mean fewer samples, here about ten times fewer. Larger batches help in the same way, because the comparison between samples in a batch does some of the baseline's job.

**With all-or-nothing reward there is nothing to learn from.** The checker returns 1 only for a fully correct sequence. Until the policy emits the exact target by chance, at odds of 1 in 4,096, every reward is 0 and every update is zero. Five hundred samples contain a success only about one time in nine. With 32 sequences per step a success turns up once in 128 steps at first, and one success changes little: it lifts the chance of the target from 0.00024 to 0.00032. But each one makes the next more likely. In the run above the chance is 0.0003 after 400 steps, 0.002 after 800 and 0.97 after 1,000 (print `big_batch` to see it). This is the **sparse reward** problem, and it is why practical systems work so hard to give partial credit, to start from a model that already succeeds sometimes, and to sample many attempts per problem.

**From one verdict to a whole episode.** This task has one reward at the end and a policy with no state. Blackjack on the [last page](/ai/monte-carlo/reinforcement-learning/) had several decisions, each made in a state, and an environment (the cards) that the learner had no model of. Two facts carry the estimator over.

First, no model is needed. The probability of a whole episode is a product: the policy's probability for each choice it made, times the environment's probability for each card it dealt. So log p of the episode is a sum of the policy's log-probabilities plus terms for the cards. The card terms do not contain θ, so their gradient is zero and they drop out. Only the policy's own choices are differentiated.

Second, an action cannot change what happened before it. So each choice is weighted by the return *from that point on*, written G_t, minus a baseline for the state it was made in:

$$\nabla_\theta J = \mathbb{E}\Big[\,\sum_t \big(G_t - b(s_t)\big)\, \nabla_\theta \log \pi_\theta(a_t \mid s_t) \Big]$$

Here π_θ(a | s) is the policy: the probability of choosing action a in state s. This formula is the **policy gradient**, and with a learned value of the state as b it is the actor-critic method named above.

One more connection. Ordinary next-token training of a language model is this same update with the sampling removed: the gradient of log p of the known correct token, with weight 1. Reinforcement replaces the known token by a sampled one, and the weight by its advantage.

### Step 6: Moving the randomness out of the way

The score-function estimator treats f as a black box. When f is a known, differentiable function and x is continuous, that throws away the most useful information available: the slope of f.

Take x drawn from a normal distribution with centre μ and width σ. Such a draw can be produced in two stages: draw ε from a standard normal, which involves no parameters, then compute

$$x = \mu + \sigma\,\varepsilon$$

Now x is an ordinary function of μ and σ, with the randomness entering as an outside input. (Here ε is a random draw. It is neither the step size of Hamiltonian Monte Carlo nor the share of random actions on the last page.) The chain rule applies:

$$\frac{\partial}{\partial \mu}\, \mathbb{E}\big[f(x)\big] = \mathbb{E}\Big[f'(\mu + \sigma\varepsilon)\Big], \qquad \frac{\partial}{\partial \sigma}\, \mathbb{E}\big[f(x)\big] = \mathbb{E}\Big[f'(\mu + \sigma\varepsilon)\;\varepsilon\Big]$$

This is the **reparameterisation trick**, also called the pathwise gradient. Sample ε, run the computation forward, and backpropagate through it as through any deterministic network. The [variational autoencoder](/ai/images/image-autoencoders/) is built on it.

Compare the two estimators on f(x) = −(x − 3)², with μ = 0 and σ = 1. The exact gradient with respect to μ is 6: moving the centre towards 3 improves the average.

```text
d/d mu of E[-(x - 3)^2], x ~ Normal(0, 1): exact +6.000; spread over 1,000 estimates of 100 draws
  score function             mean +5.979, spread 1.455
  score function + baseline  mean +5.978, spread 0.913
  reparameterisation         mean +6.000, spread 0.195
```

All three are unbiased. Reparameterisation has a seventh of the spread of the plain score function, which means about fifty times fewer samples for the same accuracy. Each sample tells it *which way f slopes* at that point. The score function learns that only by comparing the values of f at different draws. The order can turn round. If f swings up and down many times within the spread of x, as sin(10x) would here, the slopes are large and point both ways, and reparameterisation is the noisier of the two, by a factor of ten.

Reparameterisation needs two things the score function does not: a differentiable f, and a distribution whose samples can be written as a smooth function of the parameters and parameter-free noise. A discrete choice fails the second. A token cannot be written as a smooth function of its logits, which is why language models trained by reinforcement use the score function.

### Step 7: Inference by optimisation

Reparameterised gradients opened a different route to the posterior distributions that [MCMC](/ai/monte-carlo/metropolis-hastings/) samples. Pick a simple family of distributions q, such as normal curves, and adjust its parameters until q is as close to the posterior as possible. This is **variational inference**. It turns inference into optimisation.

The quantity maximised is

$$\text{ELBO} = \mathbb{E}_{z \sim q}\big[\log(\text{prior} \times \text{likelihood at } z)\big] + \text{entropy of } q$$

The first term pulls q towards where the posterior is high. The second, the [entropy](/ai/math/entropy-and-cross-entropy/), rewards q for being spread out and stops it collapsing onto the single best point. The name stands for **evidence lower bound**: this quantity can never exceed the log of the evidence, the normalising constant that [Bayesian Inference](/ai/monte-carlo/bayesian-inference/) could not compute.

Why is that the right thing to maximise? Three lines, using only what you have met.

- Prior × likelihood = posterior × evidence. So log(prior × likelihood at z) = log posterior(z) + log evidence.
- The entropy of q is the average, under q, of −log q(z).
- Put both into the definition: ELBO = log evidence + E_q[log posterior(z) − log q(z)] = log evidence − KL(q ‖ posterior).

KL is the [KL divergence](/ai/math/entropy-and-cross-entropy/), the measure of how far one distribution is from another. It is never negative, and it is zero only when q is the posterior. That gives the bound. And because the evidence does not depend on q, pushing the ELBO up is exactly pushing q's distance from the posterior down, without ever computing the evidence.

Fit a normal curve to the posterior of the completion rate from that page, 7 completions by 10 users. From here on it is written as a coin with 7 heads in 10 tosses, which is the same problem. Work with z = the **log odds** of heads, log(p / (1 − p)), which turns a probability between 0 and 1 into any real number, so that a normal curve is a possible shape for it.

```text
coin with 7 heads in 10: posterior of the heads probability
  fitted normal curve in log odds: centre 0.765, width 0.640
  mean:          fitted 0.669   exact 0.667
  95% interval:  fitted 0.380 to 0.883   exact 0.390 to 0.891
  objective reached -7.189 (estimated from a million draws); it can never exceed the log evidence -7.185
```

The fitted curve gives a posterior mean of 0.669 against the exact 0.667, a 95% interval close to the exact one, and an objective within 0.004 of the bound. That 0.004 is the KL divergence left over: the distance from the best normal curve to the true posterior. (The bound is known here only because this small problem has a formula for its evidence. The area under $$t^7(1-t)^3$$ between 0 and 1 is $$7! \cdot 3! / 11! = 1/1320$$, and its logarithm is −7.185. In the program, `math.lgamma(n)` is the logarithm of the factorial of n − 1.) The fit took 4,000 gradient steps of 16 samples and no Markov chain.

The gap that remains is the method's limit. The true posterior is not a normal curve in log odds, and no amount of optimisation makes it one. Variational inference is fast and scales to millions of parameters. Its answer is the best member of the family you chose, and its uncertainties are typically too narrow. MCMC is slow and, run long enough, exact. [Choosing a Method](/ai/monte-carlo/choosing-a-method/) returns to this trade.

### Step 8: Which estimator, when

| | finite difference | score function | reparameterisation |
| --- | --- | --- | --- |
| needs from f | values | values | values and slopes |
| discrete outcomes | yes | yes | no |
| cost in runs | two per parameter | one, for all parameters | one, for all parameters |
| variance | high | high, needs a baseline | usually low |
| typical use | a few sensitivities | reinforcement learning | variational autoencoders, variational inference |

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- **Score function:** discrete choices, black-box or non-differentiable rewards, anything scored only at the end
- **Reparameterisation:** continuous randomness and a differentiable computation after it
- **Finite differences with common random numbers:** a few parameters of a simulator you cannot differentiate

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- **Score function:** sparse rewards with no partial credit, very long sequences, no good baseline
- **Reparameterisation:** discrete variables, or f with jumps (the slope is zero almost everywhere and misses the jump)
- **Finite differences:** more than a handful of parameters

</div>
</div>

Between the two main estimators lies a family of compromises for discrete variables: *relaxations* such as Gumbel-softmax replace a discrete choice with a smooth approximation that can be reparameterised, and the *straight-through* estimator samples a discrete value going forward and pretends it was continuous going backward. Both are biased and often work well.

## What people get wrong

- **"You cannot backpropagate through sampling."** You cannot differentiate a sample with respect to the probabilities directly. You can still get an unbiased gradient of the *average*, by the score function whenever the probabilities change smoothly with the parameters, and by reparameterisation when its two conditions hold. (The score function fails when a parameter decides which values are possible at all. For x drawn evenly between 0 and θ and f(x) = x the true slope is +½, and the estimator gives −½.)
- **"The baseline changes what is being optimised."** A baseline that does not depend on the action leaves the expected gradient exactly unchanged. It changes only the variance.
- **"A larger reward means a larger learning signal."** Only reward *differences* carry signal. Adding a constant to all rewards adds nothing but noise, unless a baseline removes it.
- **"The score-function gradient needs the gradient of the reward."** It needs the gradient of the log-probability of the model's own choice, which the model can always compute. The reward is only a number.
- **"Unbiased means usable."** An unbiased estimator with enormous variance is worse in practice than a slightly biased one with low variance. Most of the engineering in policy-gradient methods is variance control.
- **"Variational inference gives the posterior."** It gives the closest member of the chosen family, with no warning about how far that is. Check it against MCMC on a small version of the problem.

## Try it yourself

{% include viz.html type="score-gradient" %}

Each update draws one outcome and applies the score-function rule. The dashed lines show the probabilities before the update.

1. Press **One update** several times. When an outcome with a below-average reward is drawn, which way does its bar move? (The first draw moves nothing, because its reward becomes the baseline. After that a bar goes down when its reward is below the baseline in the panel, and up when it is above. So A never goes up and C never goes down. B can go either way while the average is still low.)
2. Press **100 updates** until the policy settles. Where does it end? (On C, which usually holds 95% to 99% after the first 100.)
3. Press **Start over**, set **Baseline** to **None**, and repeat. With rewards 1, 2, 5, does it still find C? Try several seeds, and press **Start over** after typing each one. (Yes, and about as fast. C's reward is so much larger than the other two that its pushes win without help.)
4. Now set **Rewards** to **101, 102, 105** with no baseline, and press **One update** once. What happened to the bars after a single sample? (The one that was drawn jumps from 33% to 100%, whichever it is, and the other two fall to 0%.)
5. Keep the shifted rewards and turn the baseline back on. Is the behaviour the same as with rewards 1, 2, 5? (Yes, bar for bar. With the same seed every draw and every percentage is the same as with 1, 2, 5. The baseline has taken the 100 out.)
6. With the baseline on, raise the **Learning rate** to 0.5. Does it always end on C? (Nearly. In 20,000 seeds all but 4 were on C after 100 updates. The way there is rougher. In a typical run one draw moves C's bar by 36 points, against 7 at a rate of 0.1.)

## Build it by hand

**What you will have at the end.** Three gradient estimators checked against an exact gradient, a measurement of what a baseline buys, a policy trained from a checker's score alone, and a posterior fitted by reparameterised gradients.

**Before you start.** The softmax gradient from [Softmax and Likelihood](/ai/math/softmax-and-likelihood/), and common random numbers and control variates from [Variance Reduction](/ai/monte-carlo/variance-reduction/).

### Build 1: The exact gradient and finite differences

```python
import math

import numpy as np

REWARD = np.array([1.0, 2.0, 5.0])


def softmax(theta: np.ndarray) -> np.ndarray:
    e = np.exp(theta - theta.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def exact_gradient(theta: np.ndarray, reward: np.ndarray) -> np.ndarray:
    """Gradient of the expected reward, sum of p_i * reward_i, with respect to the scores theta."""
    p = softmax(theta)
    return p * (reward - p @ reward)
```

```python
def sample_outcomes(theta: np.ndarray, u: np.ndarray) -> np.ndarray:
    """Turn uniform random numbers into outcomes with probabilities softmax(theta)."""
    return np.minimum(np.searchsorted(np.cumsum(softmax(theta)), u), len(theta) - 1)


def finite_difference(theta, reward, j: int, n: int, rng, common: bool, h: float = 0.1) -> float:
    """Slope of the expected reward along theta[j], from two sampled estimates."""
    step = np.zeros_like(theta)
    step[j] = h
    u_up = rng.random(n)
    u_down = u_up if common else rng.random(n)            # common random numbers: reuse the same draws
    up = reward[sample_outcomes(theta + step, u_up)].mean()
    down = reward[sample_outcomes(theta - step, u_down)].mean()
    return (up - down) / (2 * h)
```

`sample_outcomes` uses the inverse transform method from [Sampling from Any Distribution](/ai/monte-carlo/sampling-from-distributions/). Because the same uniform number maps to the same outcome unless a boundary has moved past it, reusing the uniforms gives common random numbers.

### Build 2: The score function and a baseline

```python
def score_gradient(theta, reward, n: int, rng, baseline: float = 0.0) -> np.ndarray:
    """Score-function estimate: average of (reward - baseline) * gradient of log probability."""
    p = softmax(theta)
    x = sample_outcomes(theta, rng.random(n))
    grad_log_p = np.eye(len(theta))[x] - p                # for a softmax: one-hot of the outcome, minus p
    return ((reward[x] - baseline)[:, None] * grad_log_p).mean(axis=0)
```

### Build 3: A policy trained from a verdict

```python
def train_tokens(reward_kind: str, use_baseline: bool, steps: int, rng, length: int = 6, vocab: int = 4,
                 batch: int = 1, rate: float = 2.0) -> list[float]:
    """Learn to emit a hidden target sequence from a checker's score alone. Returns P(target) over time."""
    target = np.arange(length) % vocab
    theta = np.zeros((length, vocab))
    baseline, history = 0.0, []
    for step in range(steps + 1):
        p = softmax(theta)
        if step % 100 == 0:
            history.append(float(np.prod(p[np.arange(length), target])))
        u = rng.random((batch, length, 1))
        seq = np.minimum((u > np.cumsum(p, axis=1)[None]).sum(axis=2), vocab - 1)      # batch of sampled sequences
        matches = (seq == target).mean(axis=1)
        reward = matches if reward_kind == "partial" else (matches == 1.0).astype(float)
        advantage = reward - (baseline if use_baseline else 0.0)
        grad_log_p = np.eye(vocab)[seq] - p[None]                                      # batch x length x vocab
        theta += rate * (advantage[:, None, None] * grad_log_p).mean(axis=0)
        baseline += 0.1 * (reward.mean() - baseline)                                    # running average reward
    return history
```

The baseline is a running average of past rewards. It must not be computed from the very sample it is subtracted from: with one sample per step that would make every advantage zero.

### Build 4: Reparameterisation

```python
def f(x):
    return -(x - 3.0) ** 2


def f_slope(x):
    return -2.0 * (x - 3.0)


def gaussian_gradients(mu: float, sigma: float, n: int, rng) -> dict[str, float]:
    """Three estimates of d/d mu of E[f(x)], x ~ Normal(mu, sigma), from the same n draws."""
    eps = rng.standard_normal(n)
    x = mu + sigma * eps                                   # reparameterisation: x is a function of mu
    score = (x - mu) / sigma ** 2                          # gradient of log density with respect to mu
    return {
        "score function": float((f(x) * score).mean()),
        "score function + baseline": float(((f(x) - f(mu + sigma * rng.standard_normal(n)).mean()) * score).mean()),
        "reparameterisation": float(f_slope(x).mean()),
    }
```

### Build 5: Fitting a posterior

```python
def fit_posterior(heads: int, tails: int, steps: int, rng, samples: int = 16, rate: float = 0.02) -> tuple[float, float]:
    """Fit a normal curve q(z) = Normal(m, s) to a coin's posterior, z = log odds, by reparameterised gradients."""
    a, b = heads + 1, tails + 1                            # log posterior of z, up to a constant: a*log(t) + b*log(1 - t)
    m, log_s = 0.0, 0.0
    m_sum, log_s_sum = 0.0, 0.0
    for step in range(steps):
        s = math.exp(log_s)
        eps = rng.standard_normal(samples)
        z = m + s * eps                                    # a draw from q, written as a function of m and s
        t = 1 / (1 + np.exp(-z))
        slope = a * (1 - t) - b * t                        # d/dz of the log posterior
        m += rate * slope.mean()
        log_s += rate * ((slope * s * eps).mean() + 1.0)   # the + 1 is the gradient of the entropy term
        if step >= steps // 2:                             # average the second half of the run to smooth the noise
            m_sum += m
            log_s_sum += log_s
    return m_sum / (steps - steps // 2), math.exp(log_s_sum / (steps - steps // 2))


def objective(m: float, s: float, heads: int, tails: int, rng, n: int = 1_000_000) -> float:
    """The quantity being maximised: E_q[log posterior, unnormalised] + entropy of q. Called the ELBO."""
    t = 1 / (1 + np.exp(-(m + s * rng.standard_normal(n))))
    return float(((heads + 1) * np.log(t) + (tails + 1) * np.log(1 - t)).mean() + math.log(s) + 0.5 * math.log(2 * math.pi * math.e))
```

In log odds z, with t = 1/(1 + e^(−z)) the heads probability, a uniform prior and 7 heads and 3 tails give a log posterior of 8 log t + 4 log(1 − t) up to a constant. The extra 1 in each exponent comes from changing variables from t to z. Its slope in z is 8(1 − t) − 4t. The entropy of a normal curve of width s is log s + ½ log(2πe), so its derivative with respect to log s is 1, which is the `+ 1.0` in the update. The step size of 0.02 suits small data like this. The slope grows with the number of tosses, and from about 500 tosses on the updates of `m` overshoot and never settle. Nothing warns you: `fit_posterior(700, 300, 4000, rng)` returns a centre that stands for 98% heads, with a width near 0. With `rate=0.002` it returns 70%, and its 95% interval, 0.671 to 0.727, agrees with the exact one.

### Build 6: Run it

```python
rng = np.random.default_rng(0)
theta = np.zeros(3)

print("three outcomes with rewards 1, 2, 5 and equal probabilities")
print(f"expected reward: {softmax(theta) @ REWARD:.3f}")
print("exact gradient:            " + "  ".join(f"{g:+.3f}" for g in exact_gradient(theta, REWARD)))
g = score_gradient(theta, REWARD, 100_000, rng)
print("score function, 100,000:   " + "  ".join(f"{x:+.3f}" for x in g))
```

```python
print()
print("spread of 1,000 estimates of the third component (exact +0.778), 200 samples each")
fd_indep = [finite_difference(theta, REWARD, 2, 100, rng, common=False) for _ in range(1000)]
fd_common = [finite_difference(theta, REWARD, 2, 100, rng, common=True) for _ in range(1000)]
sf = [score_gradient(theta, REWARD, 200, rng)[2] for _ in range(1000)]
print(f"  finite difference, independent draws: mean {np.mean(fd_indep):+.3f}, spread {np.std(fd_indep):.3f}")
print(f"  finite difference, common draws:      mean {np.mean(fd_common):+.3f}, spread {np.std(fd_common):.3f}")
print(f"  score function:                       mean {np.mean(sf):+.3f}, spread {np.std(sf):.3f}")
```

```python
print()
print("the same problem with 100 added to every reward (the gradient is unchanged)")
shifted = REWARD + 100
plain = [score_gradient(theta, shifted, 200, rng)[2] for _ in range(1000)]
based = [score_gradient(theta, shifted, 200, rng, baseline=shifted[sample_outcomes(theta, rng.random(200))].mean())[2]
         for _ in range(1000)]
print(f"  score function, no baseline:          mean {np.mean(plain):+.3f}, spread {np.std(plain):.3f}")
print(f"  score function, baseline = average:   mean {np.mean(based):+.3f}, spread {np.std(based):.3f}")
```

```python
print()
print("learning a 6-token sequence from a checker's score, one sampled sequence per step")
print("probability of emitting the target sequence")
print("step     partial credit    partial credit    all-or-nothing")
print("         with baseline     no baseline       with baseline")
runs = [train_tokens("partial", True, 500, rng), train_tokens("partial", False, 500, rng),
        train_tokens("exact", True, 500, rng)]
for i in range(6):
    print(f"{i * 100:>4}     {runs[0][i]:<17.4f} {runs[1][i]:<17.4f} {runs[2][i]:.4f}")
big_batch = train_tokens("exact", True, 1000, rng, batch=32)
print(f"all-or-nothing with 32 sequences per step, after 1,000 steps (32,000 sequences): {big_batch[-1]:.4f}")
fresh = np.random.default_rng(1)
print("partial credit, 20 fresh runs of each: how many end with the target more likely than not")
for name, baseline, steps, rate in (("with baseline, step size 2.0, 500 steps", True, 500, 2.0), ("no baseline,   step size 2.0, 500 steps", False, 500, 2.0),
                                    ("no baseline,   step size 0.2, 5,000 steps", False, 5_000, 0.2)):
    print(f"  {name:<42} {sum(train_tokens('partial', baseline, steps, fresh, rate=rate)[-1] > 0.5 for _ in range(20)):>2} of 20")
```

```python
print()
print("d/d mu of E[-(x - 3)^2], x ~ Normal(0, 1): exact +6.000; spread over 1,000 estimates of 100 draws")
estimates = [gaussian_gradients(0.0, 1.0, 100, rng) for _ in range(1000)]
for name in estimates[0]:
    values = [e[name] for e in estimates]
    print(f"  {name:<26} mean {np.mean(values):+.3f}, spread {np.std(values):.3f}")
```

```python
print()
m, s = fit_posterior(7, 3, 4000, rng)
z = m + s * rng.standard_normal(1_000_000)
fitted = 1 / (1 + np.exp(-z))
exact = rng.beta(8, 4, 1_000_000)
log_evidence = math.lgamma(8) + math.lgamma(4) - math.lgamma(12)
print("coin with 7 heads in 10: posterior of the heads probability")
print(f"  fitted normal curve in log odds: centre {m:.3f}, width {s:.3f}")
print(f"  mean:          fitted {fitted.mean():.3f}   exact {exact.mean():.3f}")
print(f"  95% interval:  fitted {np.quantile(fitted, 0.025):.3f} to {np.quantile(fitted, 0.975):.3f}"
      f"   exact {np.quantile(exact, 0.025):.3f} to {np.quantile(exact, 0.975):.3f}")
print(f"  objective reached {objective(m, s, 7, 3, rng):.3f} (estimated from a million draws); it can never exceed the log evidence {log_evidence:.3f}")
```

### Check it

Run the complete program. It prints:

```text
three outcomes with rewards 1, 2, 5 and equal probabilities
expected reward: 2.667
exact gradient:            -0.556  -0.222  +0.778
score function, 100,000:   -0.558  -0.220  +0.778

spread of 1,000 estimates of the third component (exact +0.778), 200 samples each
  finite difference, independent draws: mean +0.758, spread 1.183
  finite difference, common draws:      mean +0.764, spread 0.316
  score function:                       mean +0.783, spread 0.135

the same problem with 100 added to every reward (the gradient is unchanged)
  score function, no baseline:          mean +1.007, spread 3.447
  score function, baseline = average:   mean +0.777, spread 0.042

learning a 6-token sequence from a checker's score, one sampled sequence per step
probability of emitting the target sequence
step     partial credit    partial credit    all-or-nothing
         with baseline     no baseline       with baseline
   0     0.0002            0.0002            0.0002
 100     0.8448            0.0015            0.0002
 200     0.9304            0.0000            0.0002
 300     0.9540            0.0000            0.0002
 400     0.9680            0.0000            0.0002
 500     0.9742            0.0000            0.0002
all-or-nothing with 32 sequences per step, after 1,000 steps (32,000 sequences): 0.9710
partial credit, 20 fresh runs of each: how many end with the target more likely than not
  with baseline, step size 2.0, 500 steps    20 of 20
  no baseline,   step size 2.0, 500 steps     0 of 20
  no baseline,   step size 0.2, 5,000 steps  18 of 20

d/d mu of E[-(x - 3)^2], x ~ Normal(0, 1): exact +6.000; spread over 1,000 estimates of 100 draws
  score function             mean +5.979, spread 1.455
  score function + baseline  mean +5.978, spread 0.913
  reparameterisation         mean +6.000, spread 0.195

coin with 7 heads in 10: posterior of the heads probability
  fitted normal curve in log odds: centre 0.765, width 0.640
  mean:          fitted 0.669   exact 0.667
  95% interval:  fitted 0.380 to 0.883   exact 0.390 to 0.891
  objective reached -7.189 (estimated from a million draws); it can never exceed the log evidence -7.185
```

- The score-function estimate with 100,000 samples matches the exact gradient to two decimal places.
- All the estimators have means near the exact value, and they differ in spread.
- The fitted posterior's objective is below the log evidence. If it ever came out above, there would be a bug.

**Break it on purpose.** In `train_tokens`, compute the baseline from the current sample: replace `advantage = reward - (baseline if use_baseline else 0.0)` with `advantage = reward - reward.mean()`. With one sequence per step the advantage is then always exactly zero, and the probability of the target stays at 0.0002 for all 500 steps. The mistake is subtler with larger batches, where it shrinks every gradient by a factor of (batch − 1)/batch and is easy to miss. A baseline must not depend on the outcome whose gradient it is multiplying.

### Take it further

1. **Your turn.** A model answers a customer question by choosing one of two reply templates. It currently picks template 1 with probability 0.8. Over the last day, replies from template 1 got an average rating of 3.9, and from template 2 an average of 4.4. The baseline is the overall average rating. Which way does a score-function update move the probability of template 2, and why would using raw ratings with no baseline be a poor idea here? *Answer: the overall average is 0.8 × 3.9 + 0.2 × 4.4 = 4.0. Template 2's advantage is +0.4 and template 1's is −0.1, so the update raises the probability of template 2. With no baseline both advantages would be about +4, every reply would push its own template up, and since template 1 is sampled four times as often, noise in which templates were drawn would swamp the 0.5 difference.*
2. Rerun the baseline comparison with 5 added to every reward, then 20, then 100, and plot the spread of the no-baseline estimator against the shift. (0.29, 0.79 and 3.45, from 0.13 without a shift. It soon becomes a straight line that rises by 0.033 for every point added. With the baseline the spread is 0.042 whatever the shift.)
3. In `train_tokens`, give each position its own advantage: reward a token only for its own position being right. Keep one running average per position as the baseline, and record the probability every 5 steps. How much faster does it learn? This is the idea of *credit assignment*. (About seven times. The target passes 50% after about 10 steps, where the shared advantage needs about 75.)
4. Estimate the gradient with respect to σ in the normal example with both estimators and compare their spreads. The exact value is −2. (For σ the gradient of the log density is $$((x-\mu)^2-\sigma^2)/\sigma^3$$. With 100 draws per estimate the spread is 2.8 for the score function, 2.0 with a baseline and 0.67 for reparameterisation.)
5. Fit the A/B posterior from [Bayesian Inference](/ai/monte-carlo/bayesian-inference/), 21 of 100 against 30 of 100, with two independent normal curves, and compare P(B > A) with the page's answer of 0.927. (About 0.925. The centres are −1.31 and −0.84 in log odds, the widths 0.24 and 0.22.)
6. Fit a normal curve to a posterior with two separate peaks, for example half of Normal(−3, 0.5) plus half of Normal(3, 0.5). Take the slope of its logarithm from two values close together. Which peak does it choose, and what does it report about the other? (Started at m = 0 it lands on either, by luck. Started at m = 1 it takes the right-hand peak every time, even if the left one holds 80% of the probability. It reports a width of 0.5, that of one peak, and nothing about the other. Only the objective shows that something is missing. It stops 0.69 below the log evidence, and in a real problem you do not know the log evidence.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
goal: gradient of J(theta) = average of f(x), x drawn from p_theta

finite difference (per parameter j, same random numbers both times)
    slope_j = (J_hat(theta + h e_j) - J_hat(theta - h e_j)) / (2 h)

score function (REINFORCE)
    draw x_1 .. x_n from p_theta
    gradient = average of (f(x_i) - baseline) * grad log p_theta(x_i)
    baseline = average reward, or a learned value of the state

reparameterisation
    draw noise e_1 .. e_n that does not depend on theta
    x_i = g(theta, e_i)                    e.g. mu + sigma * e_i
    gradient = average of grad_theta f(g(theta, e_i))    by backpropagation

variational inference
    repeat: gradient of [ average log(prior * likelihood) at x_i + entropy of q ]
            by reparameterisation; take a step
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Gradients of expectations by sampling: finite differences, the score-function trick, baselines, reparameterisation."""
import math

import numpy as np

REWARD = np.array([1.0, 2.0, 5.0])


def softmax(theta: np.ndarray) -> np.ndarray:
    e = np.exp(theta - theta.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def exact_gradient(theta: np.ndarray, reward: np.ndarray) -> np.ndarray:
    """Gradient of the expected reward, sum of p_i * reward_i, with respect to the scores theta."""
    p = softmax(theta)
    return p * (reward - p @ reward)

def sample_outcomes(theta: np.ndarray, u: np.ndarray) -> np.ndarray:
    """Turn uniform random numbers into outcomes with probabilities softmax(theta)."""
    return np.minimum(np.searchsorted(np.cumsum(softmax(theta)), u), len(theta) - 1)


def finite_difference(theta, reward, j: int, n: int, rng, common: bool, h: float = 0.1) -> float:
    """Slope of the expected reward along theta[j], from two sampled estimates."""
    step = np.zeros_like(theta)
    step[j] = h
    u_up = rng.random(n)
    u_down = u_up if common else rng.random(n)            # common random numbers: reuse the same draws
    up = reward[sample_outcomes(theta + step, u_up)].mean()
    down = reward[sample_outcomes(theta - step, u_down)].mean()
    return (up - down) / (2 * h)

def score_gradient(theta, reward, n: int, rng, baseline: float = 0.0) -> np.ndarray:
    """Score-function estimate: average of (reward - baseline) * gradient of log probability."""
    p = softmax(theta)
    x = sample_outcomes(theta, rng.random(n))
    grad_log_p = np.eye(len(theta))[x] - p                # for a softmax: one-hot of the outcome, minus p
    return ((reward[x] - baseline)[:, None] * grad_log_p).mean(axis=0)

def train_tokens(reward_kind: str, use_baseline: bool, steps: int, rng, length: int = 6, vocab: int = 4,
                 batch: int = 1, rate: float = 2.0) -> list[float]:
    """Learn to emit a hidden target sequence from a checker's score alone. Returns P(target) over time."""
    target = np.arange(length) % vocab
    theta = np.zeros((length, vocab))
    baseline, history = 0.0, []
    for step in range(steps + 1):
        p = softmax(theta)
        if step % 100 == 0:
            history.append(float(np.prod(p[np.arange(length), target])))
        u = rng.random((batch, length, 1))
        seq = np.minimum((u > np.cumsum(p, axis=1)[None]).sum(axis=2), vocab - 1)      # batch of sampled sequences
        matches = (seq == target).mean(axis=1)
        reward = matches if reward_kind == "partial" else (matches == 1.0).astype(float)
        advantage = reward - (baseline if use_baseline else 0.0)
        grad_log_p = np.eye(vocab)[seq] - p[None]                                      # batch x length x vocab
        theta += rate * (advantage[:, None, None] * grad_log_p).mean(axis=0)
        baseline += 0.1 * (reward.mean() - baseline)                                    # running average reward
    return history

def f(x):
    return -(x - 3.0) ** 2


def f_slope(x):
    return -2.0 * (x - 3.0)


def gaussian_gradients(mu: float, sigma: float, n: int, rng) -> dict[str, float]:
    """Three estimates of d/d mu of E[f(x)], x ~ Normal(mu, sigma), from the same n draws."""
    eps = rng.standard_normal(n)
    x = mu + sigma * eps                                   # reparameterisation: x is a function of mu
    score = (x - mu) / sigma ** 2                          # gradient of log density with respect to mu
    return {
        "score function": float((f(x) * score).mean()),
        "score function + baseline": float(((f(x) - f(mu + sigma * rng.standard_normal(n)).mean()) * score).mean()),
        "reparameterisation": float(f_slope(x).mean()),
    }

def fit_posterior(heads: int, tails: int, steps: int, rng, samples: int = 16, rate: float = 0.02) -> tuple[float, float]:
    """Fit a normal curve q(z) = Normal(m, s) to a coin's posterior, z = log odds, by reparameterised gradients."""
    a, b = heads + 1, tails + 1                            # log posterior of z, up to a constant: a*log(t) + b*log(1 - t)
    m, log_s = 0.0, 0.0
    m_sum, log_s_sum = 0.0, 0.0
    for step in range(steps):
        s = math.exp(log_s)
        eps = rng.standard_normal(samples)
        z = m + s * eps                                    # a draw from q, written as a function of m and s
        t = 1 / (1 + np.exp(-z))
        slope = a * (1 - t) - b * t                        # d/dz of the log posterior
        m += rate * slope.mean()
        log_s += rate * ((slope * s * eps).mean() + 1.0)   # the + 1 is the gradient of the entropy term
        if step >= steps // 2:                             # average the second half of the run to smooth the noise
            m_sum += m
            log_s_sum += log_s
    return m_sum / (steps - steps // 2), math.exp(log_s_sum / (steps - steps // 2))


def objective(m: float, s: float, heads: int, tails: int, rng, n: int = 1_000_000) -> float:
    """The quantity being maximised: E_q[log posterior, unnormalised] + entropy of q. Called the ELBO."""
    t = 1 / (1 + np.exp(-(m + s * rng.standard_normal(n))))
    return float(((heads + 1) * np.log(t) + (tails + 1) * np.log(1 - t)).mean() + math.log(s) + 0.5 * math.log(2 * math.pi * math.e))


def main() -> None:
    rng = np.random.default_rng(0)
    theta = np.zeros(3)

    print("three outcomes with rewards 1, 2, 5 and equal probabilities")
    print(f"expected reward: {softmax(theta) @ REWARD:.3f}")
    print("exact gradient:            " + "  ".join(f"{g:+.3f}" for g in exact_gradient(theta, REWARD)))
    g = score_gradient(theta, REWARD, 100_000, rng)
    print("score function, 100,000:   " + "  ".join(f"{x:+.3f}" for x in g))

    print()
    print("spread of 1,000 estimates of the third component (exact +0.778), 200 samples each")
    fd_indep = [finite_difference(theta, REWARD, 2, 100, rng, common=False) for _ in range(1000)]
    fd_common = [finite_difference(theta, REWARD, 2, 100, rng, common=True) for _ in range(1000)]
    sf = [score_gradient(theta, REWARD, 200, rng)[2] for _ in range(1000)]
    print(f"  finite difference, independent draws: mean {np.mean(fd_indep):+.3f}, spread {np.std(fd_indep):.3f}")
    print(f"  finite difference, common draws:      mean {np.mean(fd_common):+.3f}, spread {np.std(fd_common):.3f}")
    print(f"  score function:                       mean {np.mean(sf):+.3f}, spread {np.std(sf):.3f}")

    print()
    print("the same problem with 100 added to every reward (the gradient is unchanged)")
    shifted = REWARD + 100
    plain = [score_gradient(theta, shifted, 200, rng)[2] for _ in range(1000)]
    based = [score_gradient(theta, shifted, 200, rng, baseline=shifted[sample_outcomes(theta, rng.random(200))].mean())[2]
             for _ in range(1000)]
    print(f"  score function, no baseline:          mean {np.mean(plain):+.3f}, spread {np.std(plain):.3f}")
    print(f"  score function, baseline = average:   mean {np.mean(based):+.3f}, spread {np.std(based):.3f}")

    print()
    print("learning a 6-token sequence from a checker's score, one sampled sequence per step")
    print("probability of emitting the target sequence")
    print("step     partial credit    partial credit    all-or-nothing")
    print("         with baseline     no baseline       with baseline")
    runs = [train_tokens("partial", True, 500, rng), train_tokens("partial", False, 500, rng),
            train_tokens("exact", True, 500, rng)]
    for i in range(6):
        print(f"{i * 100:>4}     {runs[0][i]:<17.4f} {runs[1][i]:<17.4f} {runs[2][i]:.4f}")
    big_batch = train_tokens("exact", True, 1000, rng, batch=32)
    print(f"all-or-nothing with 32 sequences per step, after 1,000 steps (32,000 sequences): {big_batch[-1]:.4f}")
    fresh = np.random.default_rng(1)
    print("partial credit, 20 fresh runs of each: how many end with the target more likely than not")
    for name, baseline, steps, rate in (("with baseline, step size 2.0, 500 steps", True, 500, 2.0), ("no baseline,   step size 2.0, 500 steps", False, 500, 2.0),
                                        ("no baseline,   step size 0.2, 5,000 steps", False, 5_000, 0.2)):
        print(f"  {name:<42} {sum(train_tokens('partial', baseline, steps, fresh, rate=rate)[-1] > 0.5 for _ in range(20)):>2} of 20")

    print()
    print("d/d mu of E[-(x - 3)^2], x ~ Normal(0, 1): exact +6.000; spread over 1,000 estimates of 100 draws")
    estimates = [gaussian_gradients(0.0, 1.0, 100, rng) for _ in range(1000)]
    for name in estimates[0]:
        values = [e[name] for e in estimates]
        print(f"  {name:<26} mean {np.mean(values):+.3f}, spread {np.std(values):.3f}")

    print()
    m, s = fit_posterior(7, 3, 4000, rng)
    z = m + s * rng.standard_normal(1_000_000)
    fitted = 1 / (1 + np.exp(-z))
    exact = rng.beta(8, 4, 1_000_000)
    log_evidence = math.lgamma(8) + math.lgamma(4) - math.lgamma(12)
    print("coin with 7 heads in 10: posterior of the heads probability")
    print(f"  fitted normal curve in log odds: centre {m:.3f}, width {s:.3f}")
    print(f"  mean:          fitted {fitted.mean():.3f}   exact {exact.mean():.3f}")
    print(f"  95% interval:  fitted {np.quantile(fitted, 0.025):.3f} to {np.quantile(fitted, 0.975):.3f}"
          f"   exact {np.quantile(exact, 0.025):.3f} to {np.quantile(exact, 0.975):.3f}")
    print(f"  objective reached {objective(m, s, 7, 3, rng):.3f} (estimated from a million draws); it can never exceed the log evidence {log_evidence:.3f}")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Policy-gradient reinforcement learning.** REINFORCE is the score-function estimator as it stands. Actor-critic methods add a learned baseline. PPO, the algorithm behind many trained robot controllers and game agents, also limits how far one update may move the policy.
- **Training language models by reinforcement.** Fine-tuning from human preferences, and training reasoning models on problems with checkable answers, sample complete replies and reinforce the tokens of the better ones. The group-relative method used for DeepSeek-R1 ({% include paper.html id="guo-2025" compact=true %}) takes as its baseline the average score of several replies sampled for the same question. That average includes the reply itself, which with G replies only scales the gradient by (G − 1)/G.
- **Variational autoencoders and latent diffusion.** The encoder outputs a centre and a width, a latent is drawn as centre + width × noise, and the gradient flows through ([Image Autoencoders and Latents](/ai/images/image-autoencoders/)).
- **Probabilistic programming.** Stan, PyMC, NumPyro and Pyro all offer automatic variational inference by reparameterised gradients as the fast alternative to their MCMC samplers.
- **Finance.** The sensitivities of a derivative's price to market inputs, called the Greeks, are computed by all three methods under the names bump-and-revalue, likelihood-ratio and pathwise. The [next page](/ai/monte-carlo/project-option-pricing/) computes one.
- **Simulation optimisation.** Tuning the staffing or buffer sizes of a simulated factory or call centre by finite differences with common random numbers.

### The papers

{% include paper.html id="williams-1992" %}

{% include paper.html id="kingma-2013" %}

{% include paper.html id="mohamed-2020" %}

## Limits

- **Variance grows with sequence length.** In the score-function estimator every choice in a sequence is credited with the whole outcome. Over thousands of tokens the signal about any one choice is faint.
- **Sparse rewards give no gradient at all** until a success is sampled.
- **Baselines must be learned too.** A poor value estimate gives a poor baseline, and its errors interact with the policy's.
- **Reparameterisation does not cover discrete variables,** and its relaxations are biased.
- **Stochastic gradients need small steps.** A noisy gradient with a large learning rate can make one bad update that the policy never recovers from, as the visual shows.
- **Variational answers are limited by the family.** A normal curve cannot represent two peaks, skew or heavy tails, and usually underestimates the spread.

## Check yourself

<details class="check">
<summary>State the score-function estimator in words.</summary>
<p>Draw outcomes from the current distribution. For each, take the direction in parameter space that makes that outcome more likely, and scale it by how good the outcome was, minus a baseline. The average of these is an unbiased estimate of the gradient of the expected result.</p>
</details>

<details class="check">
<summary>Why does subtracting a baseline not bias the gradient?</summary>
<p>Because the score, the gradient of the log-probability, averages to zero under the distribution: the probabilities always sum to 1, so their total gradient is zero. A constant times something with mean zero has mean zero.</p>
</details>

<details class="check">
<summary>With probabilities (0.5, 0.3, 0.2), rewards (1, 2, 5) and a baseline of 2.1, outcome B is drawn. What is its contribution to the gradient with respect to the three scores?</summary>
<p>Advantage: 2 − 2.1 = −0.1. Score: one-hot of B minus the probabilities = (−0.5, 0.7, −0.2). Contribution: −0.1 × (−0.5, 0.7, −0.2) = (0.05, −0.07, 0.02). B was slightly worse than average, so it is made slightly less likely.</p>
</details>

<details class="check">
<summary>In the token task, why did all-or-nothing reward produce no learning in 500 steps?</summary>
<p>The reward is zero unless the whole sequence is right, which happens by chance once in 4,096 samples. With every reward zero, every update is zero. There is no signal until a first success is sampled.</p>
</details>

<details class="check">
<summary>What two conditions does reparameterisation need, and what does it gain?</summary>
<p>The random variable must be expressible as a smooth function of the parameters and parameter-free noise, and the function applied to it must be differentiable. It gains the use of that function's slope at each sample, which usually gives much lower variance than the score function.</p>
</details>

<details class="check">
<summary>Why does reinforcement fine-tuning of a language model use the score function, while a variational autoencoder uses reparameterisation?</summary>
<p>A language model's random choice is a discrete token, which cannot be written as a smooth function of its logits, and its reward is often a black-box verdict. A variational autoencoder's random choice is a continuous latent vector, centre plus width times noise, followed by a differentiable decoder.</p>
</details>

<details class="check">
<summary>What does variational inference trade against MCMC?</summary>
<p>Speed and scale against exactness. It turns inference into optimisation, which is fast, and returns only the best approximation within a chosen family, usually with uncertainty that is too small. MCMC is slower and converges to the true posterior.</p>
</details>
