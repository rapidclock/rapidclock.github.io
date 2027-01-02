---
title: "Choosing a Method"
description: "A map of the whole section and of what lies beyond it. Start from the problem you have: what you can compute, what you want, how many dimensions. Find the method, its price and its usual failure. Then the honest case for and against Monte Carlo, the tools in use in December 2026, and the methods this section did not build."
kind: survey
as_of: 2026-12
level: Intermediate
time: 20 min
math: true
prereqs:
  - /ai/monte-carlo/error-and-sample-size/
  - /ai/monte-carlo/metropolis-hastings/
next:
  - /ai/ml/learning-from-data/
papers:
  - mohamed-2020
---

## Why it matters

You have built twenty-odd methods, each on a problem chosen to suit it. Real work arrives the other way round. Someone has a queue that is too long, a posterior with forty parameters, a contract to price or two models to compare, and no label saying which page applies.

Picking the wrong method rarely produces an error message. A random-walk sampler on a hundred-dimensional posterior runs happily and returns numbers. Importance sampling with a poor proposal returns a confident estimate from three effective samples. The skill this page is about is choosing well and knowing what to check, and it starts from the problem.

## The mental model

### Four jobs

Everything in this section does one of four jobs.

| job | you have | you want | pages |
| --- | --- | --- | --- |
| **Estimate** | a way to draw samples, or a simulator | an average, a probability, a percentile, with an error bar | Foundations, Simulation, Efficiency |
| **Sample** | a formula for a density up to a constant | draws from it | Bayesian Inference to Particle Filters |
| **Search** | a score to maximise and a way to try candidates | a good solution | Simulated Annealing, Tree Search |
| **Learn** | rewards for actions, or a sampled objective | a better policy or better parameters | Reinforcement Learning, Gradients |

The first question about any problem is which job it is. Many are two in sequence: sample a posterior, then estimate an average over the draws.

### One price

Wherever a method averages, it pays the same price. (Simulated annealing does not average. It keeps the best it has seen, and no error bar comes with it.) The error of a Monte Carlo average falls as one over the square root of the number of *effectively independent* samples:

$$\text{error} \approx \frac{\sigma}{\sqrt{n_{\text{eff}}}}$$

Three consequences organise everything else.

- **One more digit costs a hundred times the work.** Monte Carlo is a method for two or three significant figures. If you need eight, you need a different method or a formula.
- **The dimension does not appear.** A grid in d dimensions needs a number of points that grows exponentially with d. The Monte Carlo error rate is the same in 3 dimensions and in 3,000. This is the whole reason the method exists. (The rate is the same. The constant σ, and for a Markov chain the work per effective sample, can still grow with dimension, which is what defeated importance sampling and random-walk Metropolis in many dimensions.)
- **You can move σ, n_eff and sometimes the exponent.** Variance reduction shrinks σ. Better samplers raise n_eff per unit of computing. Quasi-Monte Carlo changes the exponent when the problem allows, and so does stratified sampling when there are few inputs. Every efficiency technique in this section is one of those three.

### Before you sample at all

Monte Carlo is the method of last resort in the good sense: it works when nothing else does. Check the alternatives first.

| if | then prefer | because |
| --- | --- | --- |
| a formula exists | the formula | exact and instant. Keep the simulation as a test of it |
| 1 to 3 dimensions and a smooth integrand (the function being averaged) | numerical quadrature or a grid | error falls far faster than 1/√n |
| you need only the single best value | an optimiser | no need to explore the whole distribution |
| the posterior is close to a bell curve | optimise, then fit a normal at the peak (the Laplace approximation) | seconds in place of minutes |
| millions of parameters and a rough answer suffices | variational inference | optimisation scales where sampling does not |
| the system is a small Markov chain | linear algebra on its transition matrix | exact stationary and absorption probabilities |
| a single asset with early exercise | a tree or a grid | faster, and accurate to many more digits |
| a hidden state whose motion and sensor readings are both linear, with bell-curve noise | the [Kalman filter](/ai/monte-carlo/particle-filters/) | exact, with no particles |
| a search problem with slopes, or within reach of an exact solver | gradient methods, or integer programming | far faster, and the solver proves its answer is best |

Reach for Monte Carlo when the dimension is high, the integrand or the model is irregular, the system has too many interacting parts for a formula, or the answer must come with an honest distribution and not a point.

### For and against

| Monte Carlo gives you | and charges you |
| --- | --- |
| indifference to dimension | slow convergence, 1/√n |
| an error bar from the same samples | an error bar that covers sampling error only, never model error |
| any model you can simulate, however irregular | long runs for rare events unless you tilt the sampling |
| trivial parallelism | answers that differ from run to run |
| code that is short and looks like the problem | bugs that give plausible wrong numbers and no crash |
| a full distribution, not a point | the duty to check convergence before believing it |

### Which method: start from what you have

**You can draw samples directly, or run a simulator.**

| you want | use | watch for |
| --- | --- | --- |
| an average or a probability | [plain Monte Carlo](/ai/monte-carlo/estimating-by-sampling/) with a [standard error](/ai/monte-carlo/error-and-sample-size/) | heavy tails, where the error bar itself is unreliable |
| the behaviour of a system over time | [simulate the system](/ai/monte-carlo/simulating-systems/) or [the process](/ai/monte-carlo/simulating-processes/) | warm-up, successive values that resemble each other and make s/√n far too small, and validating against a case with a known answer |
| to compare two designs | [common random numbers](/ai/monte-carlo/variance-reduction/) | feeding the same random stream to the same purpose in both |
| the same accuracy for less work | [control variates, antithetic and stratified sampling](/ai/monte-carlo/variance-reduction/) | a control whose mean you only think you know |
| the average of a smooth integrand, when a few inputs carry most of its variation | [quasi-Monte Carlo](/ai/monte-carlo/quasi-monte-carlo/), randomised | jumps in the integrand, and many equally important inputs |
| the probability of a rare event | [importance sampling](/ai/monte-carlo/importance-sampling/) | a second way for it to happen that the tilted runs never visit. The check is the standard error, not the effective sample size of the weights |
| a percentile far in the tail | importance sampling, or many more samples than you expect | the handful of points the estimate rests on |
| which inputs drive the result | [sensitivity analysis](/ai/monte-carlo/simulating-systems/): vary one input at a time, then all together | inputs that matter only in combination |
| each run takes minutes or more | fit a cheap stand-in (a surrogate, often a Gaussian process) to a few hundred runs and sample that; or quasi-Monte Carlo points; or multilevel Monte Carlo | the stand-in's own error, which the Monte Carlo error bar does not include |

**You have data and no simulator.**

| you want | use | watch for |
| --- | --- | --- |
| an error bar on a statistic without a simple formula (a plain mean has s/√n) | [the bootstrap](/ai/monte-carlo/bootstrap/) | extremes, heavy tails, tiny samples, dependent data |
| whether chance alone could explain a difference | [a permutation test](/ai/monte-carlo/bootstrap/), next to an interval for its size | pairing: keep matched measurements together. A large p-value does not show that there is no difference |
| estimates for many groups of unequal size | [a hierarchical model](/ai/monte-carlo/project-comparing-models/) | groups that are not alike in kind |

**You can evaluate a density up to a constant, typically a posterior.**

| situation | use | watch for |
| --- | --- | --- |
| one to three unknowns | [a grid](/ai/monte-carlo/bayesian-inference/) | a grid too coarse for the peak, or too narrow to hold the tails. Otherwise it needs no diagnostics |
| the prior and likelihood are a matched pair | [the conjugate formula](/ai/monte-carlo/bayesian-inference/) | forcing a model into that shape for convenience |
| continuous unknowns and you can get gradients | [HMC or NUTS](/ai/monte-carlo/hamiltonian-monte-carlo/), through a library | divergences, and funnels in hierarchical models |
| discrete unknowns, or standard conditionals | [Gibbs sampling](/ai/monte-carlo/gibbs-sampling/) | strong correlation between unknowns |
| no gradients, a handful to a few dozen unknowns | [Metropolis](/ai/monte-carlo/metropolis-hastings/) | step size, narrow ridges, and a cost that grows with every unknown |
| several separated peaks | parallel tempering, or [sequential Monte Carlo](/ai/monte-carlo/particle-filters/) | chains that agree because they all found the same peak |
| data arriving over time, a hidden state to track | [a particle filter](/ai/monte-carlo/particle-filters/) | weight collapse, and high-dimensional states |
| too large for any of these | [variational inference](/ai/monte-carlo/monte-carlo-gradients/) | uncertainty that is too narrow |
| any Markov chain above, whichever sampler ran it | [the diagnostics](/ai/monte-carlo/mcmc-diagnostics/), always | R-hat above 1.01, effective sample size below 400 |

**You want the best solution, not a distribution.**

| situation | use | watch for |
| --- | --- | --- |
| a rugged landscape, cheap to score, no structure to exploit | [simulated annealing](/ai/monte-carlo/simulated-annealing/) | cooling too fast, and comparing against restarts of plain descent |
| a sequence of decisions and a simulator | [Monte Carlo tree search](/ai/monte-carlo/monte-carlo-tree-search/) | needle-in-a-haystack tactics that sampling misses |
| the same, with a learned policy and value | tree search guided by networks | the cost of every decision |

**You want to learn from outcomes.**

| situation | use | watch for |
| --- | --- | --- |
| episodes that end, reward at the end | [Monte Carlo returns](/ai/monte-carlo/reinforcement-learning/) | variance, and exploration |
| discrete choices, black-box reward | [the score-function gradient with a baseline](/ai/monte-carlo/monte-carlo-gradients/) | sparse rewards |
| continuous randomness, differentiable downstream | [reparameterisation](/ai/monte-carlo/monte-carlo-gradients/) | a jump further down, such as a threshold or a barrier, where the gradient is wrong without an error. Discrete variables it cannot handle at all |
| a decision at every date along simulated paths | [regression across paths](/ai/monte-carlo/project-early-exercise-and-risk/) | judging the rule on the paths that made it |
| long or never-ending tasks, rewards along the way | [temporal-difference methods](/ai/monte-carlo/reinforcement-learning/) such as Q-learning | estimates that feed on their own errors |

### Six habits that outlast any method

1. **Report an error bar with every number.** A Monte Carlo estimate without one is a rumour.
2. **Test against a case you can solve.** Every project in this section kept a yardstick: a formula, a tree, or a benchmark whose truth was known. A simulation that has never reproduced a known answer has not been tested.
3. **Fix the seed while debugging, vary it before believing.** A result that appears with one seed and not another was noise.
4. **Evaluate on fresh samples.** A rule, a proposal or a baseline fitted to a set of samples looks better on those samples than it is.
5. **Ask what the error bar leaves out.** It measures sampling error under your model. The jump model, the fat tails and the wrong growth rate were all invisible to it.
6. **Test random code statistically.** In automated tests, fix the seed and assert that the estimate is within about four standard errors of the known answer. A tolerance chosen by eye is either so tight that a harmless change of the code breaks the test, or so wide that it hides a real fault.

## Where things stand

<div class="callout callout-dated" markdown="1">
**As of December 2026.** The paragraphs in this part describe tools and research that change from year to year. The mental model above does not.
</div>

### The tools people use

**Random numbers and basic sampling.** NumPy's `Generator`, with the PCG64 generator by default, is the standard in Python. JAX and the GPU frameworks use counter-based generators, in which each random number is a function of a key and a position, so that parallel streams never overlap ([Where Random Numbers Come From](/ai/monte-carlo/random-numbers/)). SciPy provides Sobol and Halton points with scrambling in `scipy.stats.qmc`, and bootstrap and permutation tests in `scipy.stats`.

**Bayesian inference.** Four systems cover most applied work: Stan, PyMC, NumPyro and, for those building their own samplers, BlackJAX. All are built around the No-U-Turn sampler: Stan and PyMC run it by default, and in NumPyro and BlackJAX you ask for it by name. Since version 6, PyMC uses the nutpie sampler by default when it is installed, and returns its results in the tree-structured format of ArviZ 1.0, the standard library for diagnostics and plots. The WALNUTS algorithm, which varies the step size within a trajectory, got a first packaged sampler for general use in 2026 and is still experimental.

**Many short chains.** GPUs changed the economics of MCMC. Running thousands of chains for a few hundred steps each is now often cheaper than four chains for thousands of steps, and diagnostics designed for that regime have followed.

**Simulation.** SimPy remains the usual discrete-event library in Python. In finance, QuantLib is the open reference implementation for pricing. In particle transport, Geant4, OpenMC and MCNP carry on the lineage that began at Los Alamos.

**Reinforcement learning and search.** Policy-gradient methods with baselines train many game and robot policies and the reinforcement stage of language models. AlphaZero-style search guided by networks remains the strongest approach in Go and in other problems whose branching defeats exhaustive search. In chess the strongest engines are again alpha-beta searchers ([Game Trees](/ai/search/game-trees/)), now with a small neural network as the evaluation function.

### What is moving

**Neural networks as samplers.** [Diffusion](/ai/images/diffusion-models/) and [flow](/ai/images/flow-matching/) models are learned samplers: they turn noise into draws from a distribution known only through examples. The same machinery is now trained to sample from distributions known through a density, such as the configurations of a molecule, and to propose moves inside a Markov chain.

**Inference without a likelihood.** For a simulator too complicated to have a likelihood, *simulation-based inference* trains a network on simulated pairs of parameters and data, then reads the posterior for the real data off the network. Once trained, the commonest variants answer for any new dataset at once. Their posteriors can be overconfident, and need their own checks against simulations with known parameters. It is displacing the older rejection-based method, approximate Bayesian computation, in fields such as neuroscience and cosmology.

**Sampling from language models under constraints.** [Sequential Monte Carlo](/ai/monte-carlo/particle-filters/) over partial outputs is an active way to make a language model's output satisfy a grammar, a type system or a test, while keeping the right distribution over the outputs that do.

**Variational and sampling methods are merging.** Flows that learn a change of variables to simplify a posterior before HMC, and variational methods corrected by importance weights, blur the line drawn in [Gradients Through Randomness](/ai/monte-carlo/monte-carlo-gradients/).

### Methods this section did not build

Each of these is a real tool with its own literature. A sentence on what it is and when to look it up.

- **Multilevel Monte Carlo.** When each sample requires a numerical approximation, such as a path with many time steps, run most samples at a coarse and cheap resolution and a few at fine resolution to correct the bias. The standard method wherever the cost of a single sample depends on its accuracy.
- **Splitting and subset simulation.** For very rare events, reach the event through a chain of less rare intermediate events, cloning the runs that get closer at each stage. Used in reliability engineering where no good importance-sampling proposal is known.
- **The cross-entropy method and adaptive importance sampling.** Learn the proposal from the samples themselves, in rounds: keep the best samples, refit the proposal to them, repeat.
- **Annealed importance sampling and bridge sampling.** Estimate the evidence, the normalising constant that MCMC never needs and model comparison does. The first moves gradually from the prior to the posterior. The second compares draws from the posterior with draws from a simple distribution whose constant is known.
- **Nested sampling.** Another route to the evidence, standard in astronomy, which also copes with several peaks.
- **Ensemble samplers.** Many walkers that propose moves using each other's positions, needing no gradients and little tuning. The `emcee` package made them the default in astrophysics.
- **Parallel tempering.** Several chains at different temperatures that swap states, so that the hot ones carry the cold one between separated peaks ([Simulated Annealing](/ai/monte-carlo/simulated-annealing/), Step 6).
- **Stochastic-gradient MCMC.** Sampling a posterior using a small random batch of a very large dataset at each step, for example stochastic-gradient Langevin dynamics.
- **Particle MCMC and pseudo-marginal methods.** A Markov chain whose likelihood is itself a Monte Carlo estimate. The standard way to fit the fixed parameters of the models that [particle filters](/ai/monte-carlo/particle-filters/) track.
- **Model comparison by cross-validation.** Estimating how well a fitted model predicts data it has not seen, from the posterior draws you already have. This is what the libraries report in place of the evidence, under the name LOO, for leave-one-out. (ArviZ dropped the older WAIC in version 1.0.)
- **Reversible-jump MCMC.** Sampling when the *number* of unknowns is itself unknown, such as the number of components in a mixture.
- **Cluster algorithms.** Flipping whole groups of linked variables at once, which beats single-site updates by orders of magnitude near a phase transition in physics.
- **The Gillespie algorithm and kinetic Monte Carlo.** Exact simulation of systems of reactions that fire at random times, the workhorse of chemical and biological modelling. It is the event-driven simulation of [Simulating Processes over Time](/ai/monte-carlo/simulating-processes/) applied to molecules.
- **Evolution strategies and genetic algorithms.** The population-based relatives of simulated annealing: keep many candidate solutions, perturb them at random, and breed from the best. CMA-ES is the usual choice for continuous problems with no gradient.
- **Surrogates, emulators and Bayesian optimisation.** When one run of the simulator is expensive, fit a fast statistical model to a small designed set of runs, and do the sampling, or the search for the best input, on that model.
- **Sobol sensitivity indices.** A way to split the variance of a simulation's output among its inputs and their combinations, which finishes the sensitivity analysis that [Simulating a System](/ai/monte-carlo/simulating-systems/) began.
- **Randomised linear algebra.** Monte Carlo inside matrix computations: estimating the trace of a huge matrix from a few random probes, or a low-rank factorisation from random projections. A random-probe trace estimate is how continuous flow models compute the probability of a sample.
- **Agent-based simulation.** Many individuals following simple rules, used in epidemiology, traffic and economics when the behaviour of the whole cannot be written down.
- **Walk on spheres.** Solve certain differential equations at a single point by random walks that jump to the edge of the largest empty sphere, with no mesh. Revived in computer graphics for geometry too intricate to mesh.
- **Path tracing.** Rendering an image by sampling the paths light takes to the camera. Every technique in the Efficiency part, above all importance sampling, was sharpened there.
- **Quantum Monte Carlo.** Sampling methods for the equations of many interacting quantum particles, on ordinary computers. Separately, *quantum amplitude estimation* on a quantum computer would improve the 1/√n rate to 1/n in principle. It is not practical on present hardware.

### Where to go next

| goal | do this |
| --- | --- |
| Use Bayesian models at work | Install PyMC or Stan and refit the eight-schools model and the model-comparison project. Compare the library's answers with yours. Then read *Statistical Rethinking* by Richard McElreath. |
| Go deeper into the methods | Art Owen's free book *Monte Carlo Theory, Methods and Examples* covers the Foundations and Efficiency parts rigorously. The survey below does the same for gradients. |
| Reinforcement learning | Sutton and Barto's book, Chapters 1 to 6 and 13, then implement a policy-gradient method on a small control task. |
| Finance | Glasserman's *Monte Carlo Methods in Financial Engineering*, after the two finance projects. |
| Keep the skill | Whenever you meet a probability puzzle or a claim with a number in it, simulate it before you reason about it. |

{% include paper.html id="mohamed-2020" %}

## Check yourself

<details class="check">
<summary>You must compute a two-dimensional integral of a smooth function to eight significant figures. Monte Carlo?</summary>
<p>No. Eight figures by Monte Carlo would need on the order of 10¹⁶ samples. In two dimensions with a smooth integrand, quadrature reaches that accuracy with a few hundred points. Monte Carlo earns its place in high dimensions and for irregular problems, at two or three figures.</p>
</details>

<details class="check">
<summary>A posterior has 60 continuous unknowns and you can compute its gradient. Which sampler, and what do you check before using the draws?</summary>
<p>HMC, in practice NUTS through a library. Check R-hat below 1.01 and effective sample size above 400 for every unknown, and that there are no divergences. If there are, look for a funnel and re-express the model.</p>
</details>

<details class="check">
<summary>You need the probability that a system fails, believed to be around one in a million. What is wrong with plain simulation, and what do you use?</summary>
<p>A million runs would see about one failure, and the estimate would rest on it. Use importance sampling: simulate under conditions that make failure common and weight each run by how much less likely it was under the real conditions. Judge the result by its standard error, and not by the effective sample size of the weights, which is tiny for the best proposals. And ask whether the system can fail in a second way that the tilted runs never visit, because no number in the output will show it. If no good tilted distribution is known, use splitting.</p>
</details>

<details class="check">
<summary>A colleague reports a simulated price of 12.50 with a standard error of 0.02 and concludes it is accurate to a few cents. What has the error bar not covered?</summary>
<p>Whether the model is right. The standard error measures sampling variation under the simulated model only. A wrong growth rate, ignored jumps or fat tails can move the answer by far more than 0.02 and leave the error bar unchanged.</p>
</details>

<details class="check">
<summary>Name the three levers for making a Monte Carlo estimate cheaper, with one technique for each.</summary>
<p>Shrink the variance per sample: control variates, antithetic or stratified sampling, importance sampling. Get more effective samples per unit of computing: a better sampler such as HMC in place of a random walk. Improve the rate itself: quasi-Monte Carlo, when the integrand is smooth and a few inputs dominate.</p>
</details>

<details class="check">
<summary>For each, say which of the four jobs it is: pricing an Asian option, fitting a hierarchical model, routing a delivery van, training a policy from game results.</summary>
<p>Estimate: an average over simulated paths. Sample: draws from a posterior known up to a constant, followed by estimates from the draws. Search: a good solution on a rugged landscape. Learn: improving a policy from sampled returns.</p>
</details>
