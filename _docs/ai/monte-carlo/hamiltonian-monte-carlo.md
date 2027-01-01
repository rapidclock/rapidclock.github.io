---
title: "Hamiltonian Monte Carlo"
description: "Random-walk samplers ignore the one thing that could guide them: the slope of the density. Hamiltonian Monte Carlo treats the target as a landscape, flicks a frictionless ball across it, and takes where the ball ends up as the next draw. Build the simulator and the sampler, beat Metropolis by a factor of hundreds, and learn what a divergence warning is telling you."
level: Advanced
time: 35 min
math: true
prereqs:
  - /ai/monte-carlo/metropolis-hastings/
  - /ai/monte-carlo/gibbs-sampling/
  - /ai/math/derivatives-and-gradients/
  - /ai/math/vectors-and-matrices/
next:
  - /ai/monte-carlo/particle-filters/
papers:
  - duane-1987
  - neal-2011
  - hoffman-2014
---

## The problem

The last three pages built two samplers and found the same wall twice.

- **Random-walk Metropolis** proposes blindly. In 50 dimensions its steps had to shrink until 1,000 of them were worth 8 independent draws.
- **Gibbs sampling** moves along one axis at a time. With a correlation of 0.99 between two unknowns, 1,000 sweeps were worth 8 draws.

Both crawl for the same reason. They explore by a **random walk**: small steps in directions unrelated to the shape of the target, so that covering a distance of L with steps of size s takes about (L/s)² steps.

Both also ignore information that is sitting there for the taking. At any point you can compute not only the height of the log density but its **slope**, the [gradient](/ai/math/derivatives-and-gradients/): the direction in which probability increases fastest, for all unknowns at once. Automatic differentiation, the machinery that trains neural networks, delivers it for a few times the cost of evaluating the density itself, typically two or three.

So the question for this page: **how can a sampler use the slope of the density to make long, directed moves that are still accepted, and still give exactly the right distribution?**

## Building the idea

### Step 1: Turn the target into a landscape

Turn the density upside down. Define the **potential energy** of a point q as

$$U(q) = -\log(\text{unnormalised target density at } q)$$

High probability means low ground. The most probable point is the bottom of a valley, and improbable regions are the surrounding hills. For a standard bell curve, U(q) = q²/2: a bowl.

Now place a ball on this landscape and give it a shove. With no friction it rolls: it speeds up going downhill, slows going uphill, and never stops. Physics describes its state with two numbers per unknown: its position q and its **momentum** p (mass times velocity; take the mass as 1 for now). Its **kinetic energy**, the energy of motion, is p²/2. (On earlier pages p and q were the target and the proposal. Here they are momentum and position, the letters physics uses.) The total,

$$H(q, p) = U(q) + \tfrac{1}{2}p^2,$$

is called the **Hamiltonian**, and for a frictionless ball it never changes. Height is traded for speed and back again.

The motion follows two rules, each obvious when said in words:

- position changes at a rate equal to the momentum: the ball moves the way it is going
- momentum changes at a rate equal to minus the slope of U: the ball is pushed downhill

Here is the plan. From the current point, give the ball a *random* shove. Let it glide for a while. Take the place it ends up as the proposed next draw. The proposal will be far away, because the ball has travelled, and it will be somewhere sensible, because the landscape steered it: it cannot climb higher than its energy allows.

### Step 2: Why gliding gives the right distribution

Invent a joint distribution over position and momentum together, with density proportional to e^(−H):

$$e^{-H(q,p)} = e^{-U(q)} \times e^{-p^2/2}$$

The first factor is the target. The second is a standard bell curve for p. The two are independent. So if you could sample pairs (q, p) from this joint distribution and throw the p's away, the q's would be draws from the target.

Two kinds of move leave that joint distribution unchanged.

1. **Redraw p from a standard bell curve.** This is a Gibbs update: p's distribution given q is a bell curve, whatever q is.
2. **Glide.** The ball moves along a path on which H is constant, so the joint density e^(−H) is the same at the end as at the start. In Metropolis-Hastings terms the glide is a proposal with density ratio exactly 1. The motion has two more properties which make it a legitimate proposal: it is **reversible** (flip the momentum and the ball retraces its path), and it **preserves volume** (a cloud of starting points keeps its volume as it moves, so no correction factor is needed). With those, the acceptance probability is 1.

Alternate the two and you have a sampler. Step 1 changes the energy level. Step 2 travels a long way at that energy level. Neither needs a rejection, in principle.

### Step 3: Simulating the glide

In principle, because the ball's path cannot be computed exactly. It has to be simulated in small time steps of size ε, and the simulation's errors will matter.

The obvious method, **Euler's**, updates position and momentum together from their current values:

- q ← q + ε p
- p ← p − ε × slope(q)

A better method, the **leapfrog**, staggers them:

- p ← p − (ε/2) × slope(q): half a step of momentum
- q ← q + ε p: a full step of position, using the new momentum
- p ← p − (ε/2) × slope(q): the other half step of momentum, using the new position

Try both on the bowl with ε = 0.3, starting from q = 1 at rest, so the energy is 0.5 and should stay 0.5.

```text
steps   energy with Euler   energy with leapfrog   (start: 0.5)
   10                1.18                 0.4998
   50                37.2                 0.4959
  100            2.76e+03                 0.4895
 1000            1.33e+37                 0.4978
run 100 steps, flip the momentum, run 100 more: back at q = 1.000000000000
```

Euler's energy grows without limit: 1.18 after 10 steps, 2,760 after 100. Each step overshoots slightly outward, and the errors compound. The ball spirals out of the bowl. A proposal from this simulator would have a huge energy error and never be accepted.

The leapfrog's energy wobbles between 0.49 and 0.50 and after 1,000 steps is still 0.498. Its errors do not accumulate. This is no accident of the example. The leapfrog exactly conserves a slightly different energy: on this bowl every step leaves ½p² + ½(1 − ε²/4)q² unchanged, so the true energy can only wobble around it. (On other landscapes the same holds nearly, as long as the step is not too large.) It also has the two properties of Step 2. Each of its three sub-steps changes only q or only p, by an amount depending only on the other, and a move of that kind is exactly reversible and exactly volume-preserving. The last line shows the reversibility: run forward 100 steps, flip the momentum, run 100 more, and the ball is back at its start to twelve decimal places.

So the leapfrog path is not the true path, but it keeps the two properties that make a proposal legitimate. Only the energy is slightly off, and that is something a Metropolis step can fix.

### Step 4: The algorithm

**Hamiltonian Monte Carlo** (HMC), one iteration:

1. Draw a fresh momentum p from a standard bell curve, one value per unknown.
2. Compute the starting energy H = U(q) + ½p·p.
3. Run L leapfrog steps of size ε to reach (q′, p′).
4. Compute the ending energy H′.
5. Accept q′ with probability min(1, e^(H − H′)). Otherwise stay at q and record it again.

Step 5 is a Metropolis accept-reject on the joint density e^(−H). If the simulation were perfect, H′ would equal H and every proposal would be accepted. With the leapfrog, H′ differs from H by a small amount, and the acceptance step removes exactly that error. In the long run the sampler is exact for any ε. A poor ε costs acceptance, not correctness. (The long run can be out of reach, as Step 7 shows.)

Each iteration costs L slope evaluations, against one density evaluation for Metropolis. It has to earn that.

### Step 5: Does it earn its cost?

Take the target that crippled Gibbs: two variables with correlation 0.99. Every row below spends the same budget, 60,000 leapfrog steps of size 0.15 with one slope evaluation each. (The program computes one more at the start of every trajectory. A library keeps it from the trajectory before.) A sample can be good for one purpose and poor for another, so each row is scored twice with the effective sample size of [Is the Chain Working?](/ai/monte-carlo/mcmc-diagnostics/): once for estimating the mean of the first unknown, and once for estimating its spread. The last column takes the worse of the two.

```text
two variables, correlation 0.99
                            1,000 draws are worth      the worse of the two,
leapfrog steps   accepted   for the mean   for the spread   per 1,000 slope evaluations
             1       74%              1                3                  1.4
             5       81%             63              117                 12.5
            15       83%            633              629                 41.9
            30       81%           2514               67                  2.2
random-walk Metropolis: accepted 42%, worth 3.2 per 1,000 evaluations
```

With **1 leapfrog step** per iteration the ball barely moves before being flicked again in a new random direction. That is a random walk with extra steps, and it is as slow as one: 1.4 effective draws per 1,000 evaluations.

With **15 steps** the ball travels far along the ridge in one trajectory. Each draw is nearly independent of the last, and even after paying 15 evaluations per draw the sampler delivers 42 effective draws per 1,000 evaluations. Random-walk Metropolis delivers 3.2 at an acceptance rate of 42%. (Its best step here is about 2, which is more than the spread along the ridge, 1.41. Only 5% of such jumps are accepted, and it still delivers about 13. In many dimensions that trick fails.) Gibbs delivered 8 per 1,000 sweeps.

With **30 steps** the ball swings through the valley to roughly the mirror image of where it started, so each draw sits opposite the last. Mirror-image draws are excellent for the mean, because their errors cancel: 1,000 of them are worth 2,514 independent ones. An effective sample size above the number of draws is not a mistake. It is the antithetic effect of [Variance Reduction](/ai/monte-carlo/variance-reduction/). For questions about how far x lies from its centre they are poor. The *size* of x hardly changes from one draw to the next, so for the spread, or for the ends of an interval, 1,000 draws are worth 67. That is 2 per 1,000 evaluations, against 42 at 15 steps. The extra steps cost twice as much and returned a worse sample.

Now the case that matters, many unknowns. A hundred of them, with spreads ranging from 0.1 to 1.0. The table scores the widest unknown, and then the slowest of all hundred, each by the worse of its mean and its spread.

```text
100 unknowns, spreads from 0.1 to 1.0; effective draws per 1,000 evaluations
                                  accepted   widest unknown   slowest unknown
random-walk Metropolis                24%             0.16              0.16
HMC, 16 steps of 0.1                  84%            36.63              3.25
HMC with scales, 3 steps of 0.5       75%           168.18            128.54
```

Random-walk Metropolis delivers 0.16 effective draws per 1,000 evaluations for its slowest unknown, which for a random walk is the widest. (This measurement is rough, because 150,000 steps of the walk hold only some fifty independent draws. Over many runs it delivers about 0.35.) HMC with one step size delivers 37 for that same unknown, about a hundred times as many.

Its slowest unknown is another matter: 3.2, and it is not the widest. It is the one with spread near 0.5. For that unknown a trajectory of 16 steps of 0.1 is exactly half a swing, so it suffers the mirror-image problem of the 30-step row above. The unknown with spread near 0.25 has the opposite trouble: the trajectory is one full swing, and the ball arrives back where it began. **A fixed trajectory length always resonates with some direction like this**, which is a second reason the length is hard to set by hand.

The third row removes the problem by telling the sampler each unknown's spread, as Step 6 explains. Every unknown now swings in step. The slowest is worth 129, **hundreds of times the random walk**, and the gap widens with dimension. The theory says the computing time for one independent draw grows like d² for random-walk Metropolis (d times as many steps, each costing d times as much) and like d^(5/4) for HMC.

The reason HMC escapes the dimension trap is worth saying plainly. A random-walk proposal in 100 dimensions is a blind guess about 100 numbers at once. A leapfrog step is a small, *informed* move: the slope tells each of the 100 unknowns which way to go. Many small informed moves in a consistent direction add up to a long journey along the distribution, where many small blind moves add up to a short stagger.

### Step 6: The three things to tune

**The step size ε.** Too large and the simulation is inaccurate: energy errors grow and proposals are rejected. Far too large and the simulation becomes unstable and blows up. Too small and each trajectory needs many more slope evaluations to cover the same distance. The step is limited by the *narrowest* direction of the target, here the unknown with spread 0.1. In practice ε is adjusted automatically during warm-up until the acceptance rate reaches a target, usually **about 80%**. Notice that this is much higher than the 23% that suits a random walk: HMC proposals are expensive and good, so few should be wasted.

**The trajectory length L.** Too short gives a random walk. Too long wastes work on a return trip. The best fixed length is about half the way to the point where the ball turns back: 15 steps on the ridge of Step 5. There the flick, and no longer the start, decides where the ball is. At the turning point itself, 30 steps, each draw is the mirror image of the last. How far away that point is depends on the *widest* direction of the target.

**The scales of the unknowns.** The step must suit the narrowest direction and the trajectory must span the widest, so a target with very different spreads needs many steps per trajectory: 16 above. But if you know each unknown's spread roughly, you can rescale, which is equivalent to giving the ball a different mass in each direction. This is the **mass matrix**. The third line of the output uses it: the stretched target becomes a round one, 3 steps per trajectory suffice, no unknown is out of step, and the slowest unknown goes from 3.2 effective draws per 1,000 evaluations to 129.

Tuning these by hand is tedious and was the reason HMC stayed a specialist tool for twenty years. The **No-U-Turn Sampler** (NUTS), published by Matthew Hoffman and Andrew Gelman in 2014, automated the first two, and the warm-up routine of Stan, the library it was written for, automated the third.

- **Trajectory length:** extend the path, doubling its length each time, forwards and backwards from the start, until its two ends begin to approach each other. That U-turn is the signal that going further is wasted. The next draw is chosen from points along the path.
- **Step size:** adapted during warm-up to hit the target acceptance rate.
- **Scales:** estimated during warm-up from the spread of the draws so far.

NUTS with warm-up adaptation is what runs when you ask Stan or PyMC for samples, and what you name when you run NumPyro. It is why those libraries can take a model and return a posterior without asking you to design a sampler.

### Step 7: Divergences, and the funnel

HMC has one characteristic failure, and learning to recognise it is the most practically useful thing on this page.

Recall the hierarchical model from the [Gibbs page](/ai/monte-carlo/gibbs-sampling/): group effects θⱼ drawn from a distribution with spread τ, where τ is also unknown. When τ is large the θ's may roam widely. When τ is small they must huddle together. Plot the posterior with log τ on the vertical axis and it is a **funnel**: a wide mouth at the top, narrowing to a thin neck at the bottom.

No single step size suits a funnel. A step sized for the mouth is enormous relative to the neck. When a trajectory enters the neck, the slopes there are so steep that the leapfrog overshoots violently, the energy error explodes, and the proposal is rejected. This is a **divergence**. The ball is thrown back out. The sampler ends up avoiding the neck, and the draws under-represent small values of τ.

The standard test case, due to Radford Neal, has one unknown v drawn from a bell curve with spread 3, and nine more unknowns each drawn from a bell curve with spread e^(v/2).

```text
funnel as written:   accepted 72%  divergences  14  mean of v +0.42 (true 0)  share with v < -3: 0.035 (true 0.159)
```

The acceptance rate, 72%, looks reasonable. There were 14 divergences in 8,000 iterations, which is easy to dismiss. And the result is badly wrong: the mean of v is +0.42 instead of 0, and only 3.5% of the draws have v below −3, where 15.9% of the true distribution lies. Three quarters of the neck is missing. **A handful of divergences is not noise. It is the sampler reporting that a region exists which it cannot enter.**

The fix is not a better sampler. It is a better description of the same model. Instead of sampling the nine unknowns x directly, sample *standardised* versions z, each a plain standard bell curve, and compute x = e^(v/2) × z afterwards. In the new coordinates v and the z's are independent, the funnel is gone, and the target is a plain bowl, which one step size suits everywhere.

```text
funnel rewritten:    accepted 98%  divergences   0  mean of v -0.07           share with v < -3: 0.168   largest |x| reached 334
```

No divergences, and the right answer: 16.8% of draws below −3, and x values out to 334, deep in the wide mouth, as well as tiny ones in the neck. The model is unchanged. This rewriting is called the **non-centred parameterisation**, and it is the first thing to try when a hierarchical model produces divergences. The second is to ask for a higher target acceptance rate, which forces a smaller step.

In a library both remedies are one line each. This is the eight-schools model of the [Gibbs page](/ai/monte-carlo/gibbs-sampling/), which warns of divergences as written there, in its non-centred form for PyMC:

```text
with pm.Model():
    mu = pm.Normal("mu", 0, 50)
    tau = pm.HalfNormal("tau", 50)
    eta = pm.Normal("eta", 0, 1, shape=8)                # standardised effects: a round target
    theta = pm.Deterministic("theta", mu + tau * eta)    # rebuilt from them, not sampled
    pm.Normal("measured", theta, sigma, observed=y)
    draws = pm.sample(target_accept=0.95)                # the second remedy: a smaller step
```

After a run the library reports the number of divergences, and its summary table lists R-hat and the effective sample sizes for every unknown. Two other warnings are worth recognising. "Maximum tree depth reached" means trajectories are being cut short before they turn, usually because the unknowns are badly scaled. A low energy score (E-BFMI) means the fresh momentum at each iteration is not changing the energy level enough to explore the whole target, which again points at a funnel.

### Step 8: What it needs

- **A slope.** The log density must be differentiable in the unknowns, and all unknowns must be continuous. Discrete unknowns, such as labels and counts, have no slope. They must be summed out of the model by algebra or handled by a different sampler.
- **Unconstrained unknowns.** A ball rolling on a landscape does not respect a wall at zero. Libraries transform every constrained unknown automatically (the log of a positive quantity, for instance), sample on the transformed scale, and include the correction factor that the change of variable requires ([Metropolis-Hastings](/ai/monte-carlo/metropolis-hastings/), Step 9, shows where that factor comes from).
- **Automatic differentiation.** Nobody derives slopes by hand. You write the model, and the library differentiates it.

### Step 9: When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- continuous unknowns and a differentiable log density, from a handful to tens of thousands
- correlated posteriors, where Gibbs and random walks crawl
- hierarchical models, with non-centring where groups have little data
- any model you can write in Stan, PyMC or NumPyro: it is their standard sampler for good reason

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- discrete unknowns that cannot be summed out
- several well-separated peaks: the ball lacks the energy to cross between them
- densities with cliffs, kinks or noisy evaluations, where the slope misleads
- each slope evaluation costs minutes (a large simulation inside the model)

</div>
</div>

## What people get wrong

- **"The acceptance step is a formality, since energy is conserved."** Energy is conserved by the true motion. The leapfrog only approximates it, and the acceptance step is what makes the sampler exact. Remove it and the draws are from a slightly wrong distribution whose error depends on ε.
- **"A higher acceptance rate needs smaller steps, so smaller is safer."** Smaller steps cost proportionally more slope evaluations for the same trajectory. The target is around 80%, not 99%.
- **"A few divergences out of thousands of draws can be ignored."** Divergences cluster in the region the sampler cannot explore. Even a few indicate bias. Fix the model's geometry, or shrink the step until they vanish.
- **"HMC follows the slope to the peak, like gradient descent."** There is no friction, so the ball does not settle. It converts height into speed and coasts up the far side. The slope shapes the path, and the random momentum supplies the exploration.
- **"HMC handles multiple peaks because it makes long moves."** Its moves are long within a connected region. Crossing a deep valley between peaks needs more energy than a random flick almost ever supplies.
- **"Longer trajectories are always better."** Past the U-turn the ball is coming back, and the computation is wasted or even harmful. That is the problem NUTS solves.

## Try it yourself

{% include viz.html type="hmc-trajectory" %}

The contours are a landscape whose valley floor is the target's most probable region. The right-hand plot tracks total energy along the trajectory, which a perfect simulation would hold level.

1. Press **One trajectory** several times and watch the playback. The ball leaves in the direction of the flick, and then the landscape bends its path along the ridge. How far does it end from where it began, compared with a Metropolis step? (About 4, from one end of the ridge to the other. A Metropolis move that is accepted one time in two or three is 0.5 to 0.9 long here.)
2. Switch **Simulate with** to **Euler** and run one trajectory. Watch the energy trace and the path. What chance does the end point have of being accepted? (None. The energy rises by hundreds.)
3. Back on **Leapfrog**, raise the **Step size** to 0.3, 0.5, 0.62 and 0.64, and run 200 trajectories each time. At what point do trajectories start being rejected? At what point do they blow up? (About 1 in 16 is rejected at 0.3, 3 in 10 at 0.5, 3 in 4 at 0.62. At 0.64 every one blows up. The limit of the leapfrog is twice the spread of the narrowest direction. Across this ridge the spread is 0.316, so the limit is 0.632.)
4. Set the **Step size** back to 0.2 and **Steps per trajectory** to 1, and run 200 trajectories. Then set the steps to 11 and run 200. Compare how the recorded draws cover the ridge. (With 1 step the draws crawl, and one independent draw costs about 200 of them. With 11, a quarter of a swing along the ridge, nearly every draw is independent, and both ends are reached.) Set the steps to 20, nearly half a swing, and run 200. Each draw is close to the mirror image of the last, and the ends of the ridge stay empty. Then try 60 on the **round bowl**: where does the ball end up? (Near its start, about 0.7 away. It has made almost two full swings.)
5. Set the steps back to 20, choose **A funnel**, type 2 into **Seed** and press **Start over**. With step 0.2, run one trajectory. The flick sends the ball down into the neck. What happens to the energy? Reduce the step to 0.04, raise the steps to 60 and try again. (At 0.2 the ball is thrown out of the neck, the energy jumps by 563 and the end point is rejected. At 0.04 the same flick takes it down to v = −3.8, and the energy changes by 0.004.)

## Build it by hand

**What you will have at the end.** Two simulators of frictionless motion, an HMC sampler with optional rescaling of the unknowns, a comparison with random-walk Metropolis in 2 and in 100 dimensions, and a funnel that breaks the sampler and a rewriting that repairs it.

**Before you start.** Metropolis acceptance from [Metropolis-Hastings](/ai/monte-carlo/metropolis-hastings/), effective sample size from [Is the Chain Working?](/ai/monte-carlo/mcmc-diagnostics/), and gradients from [Gradients and the Chain Rule](/ai/math/derivatives-and-gradients/).

### Build 1: Two ways to simulate motion

```python
def euler(q, p, grad, step: float, steps: int):
    """The obvious way to simulate motion: update position and momentum from the current values. It gains energy."""
    for _ in range(steps):
        q, p = q + step * p, p - step * grad(q)
    return q, p


def leapfrog(q, p, grad, step: float, steps: int, inv_mass=1.0):
    """Half a momentum update, then alternate full position and momentum updates, ending on a half."""
    p = p - 0.5 * step * grad(q)
    for i in range(steps):
        q = q + step * inv_mass * p
        p = p - (step if i < steps - 1 else 0.5 * step) * grad(q)
    return q, p
```

In `leapfrog`, the two half steps of momentum from consecutive iterations are merged into one full step inside the loop, so that only the first and last are halves. `inv_mass` rescales each unknown's velocity and defaults to 1.

```python
bowl_grad = lambda q: q                                                  # potential q^2 / 2: a standard bell curve
energy = lambda q, p: 0.5 * q * q + 0.5 * p * p
print("steps   energy with Euler   energy with leapfrog   (start: 0.5)")
for steps in (10, 50, 100, 1_000):
    print(f"{steps:5d}   {energy(*euler(1.0, 0.0, bowl_grad, 0.3, steps)):17.3g}   {energy(*leapfrog(1.0, 0.0, bowl_grad, 0.3, steps)):20.4f}")
q, p = leapfrog(1.0, 0.0, bowl_grad, 0.3, 100)
q_back, p_back = leapfrog(q, -p, bowl_grad, 0.3, 100)
print(f"run 100 steps, flip the momentum, run 100 more: back at q = {q_back:.12f}")
```

### Build 2: The sampler

```python
def hmc(potential, grad, start, step: float, steps: int, draws: int, rng: np.random.Generator, inv_mass=1.0):
    """Hamiltonian Monte Carlo. potential(q) is -log density up to a constant; grad is its slope."""
    q = np.array(start, dtype=float)
    chain = np.empty((draws, len(q)))
    accepted = diverged = 0
    for t in range(draws):
        p = rng.normal(size=len(q)) / np.sqrt(inv_mass)                      # a fresh random flick
        energy = potential(q) + 0.5 * np.sum(inv_mass * p * p)
        jittered = step * rng.uniform(0.8, 1.2)                             # vary the step so no rhythm sets in
        q_new, p_new = leapfrog(q, p, grad, jittered, steps, inv_mass)
        energy_new = potential(q_new) + 0.5 * np.sum(inv_mass * p_new * p_new)
        if not np.isfinite(energy_new) or energy_new - energy > 1_000:
            diverged += 1                                                   # the simulation blew up: reject
        elif np.log(rng.random()) < energy - energy_new:
            q = q_new
            accepted += 1
        chain[t] = q
    return chain, accepted / draws, diverged
```

`potential` returns U(q), minus the log of the unnormalised density. The step size is varied by up to 20% each iteration. With a perfectly fixed step and length, the ball on a symmetric target can return exactly to its start every time, and a little randomness prevents that. An energy error above 1,000 is counted as a divergence.

```python
def random_walk(potential, start, step: float, draws: int, rng: np.random.Generator):
    """Random-walk Metropolis, for comparison."""
    q = np.array(start, dtype=float)
    u = potential(q)
    chain = np.empty((draws, len(q)))
    accepted = 0
    for t in range(draws):
        q_new = q + step * rng.normal(size=len(q))
        u_new = potential(q_new)
        if np.log(rng.random()) < u - u_new:
            q, u = q_new, u_new
            accepted += 1
        chain[t] = q
    return chain, accepted / draws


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


def worth(x: np.ndarray) -> tuple[float, float]:
    """Effective draws per 1,000 draws, for estimating the mean of x and for estimating its spread."""
    scale = 1_000 / len(x)
    return effective_size(x) * scale, effective_size((x - x.mean()) ** 2) * scale


def slowest(chain: np.ndarray) -> float:
    """The worst of `worth`, for the mean or the spread, over every unknown in the chain."""
    return min(min(worth(chain[:, j])) for j in range(chain.shape[1]))
```

### Build 3: The ridge, and a hundred unknowns

```python
rng = np.random.default_rng(0)

rho = 0.99
precision = np.linalg.inv(np.array([[1.0, rho], [rho, 1.0]]))
ridge = lambda q: 0.5 * q @ precision @ q
ridge_grad = lambda q: precision @ q
print("\ntwo variables, correlation 0.99")
print("                            1,000 draws are worth      the worse of the two,")
print("leapfrog steps   accepted   for the mean   for the spread   per 1,000 slope evaluations")
for steps in (1, 5, 15, 30):
    draws = 60_000 // steps                                              # the same budget of slope evaluations each
    chain, rate, _ = hmc(ridge, ridge_grad, [0.0, 0.0], 0.15, steps, draws, rng)
    for_mean, for_spread = worth(chain[:, 0])
    print(f"{steps:14d}   {rate:7.0%}   {for_mean:12.0f}   {for_spread:14.0f}   {min(for_mean, for_spread) / steps:18.1f}")
chain, rate = random_walk(ridge, [0.0, 0.0], 0.25, 60_000, rng)
print(f"random-walk Metropolis: accepted {rate:.0%}, worth {min(worth(chain[:, 0])):.1f} per 1,000 evaluations")
```

For a bell-shaped target with covariance matrix Σ, the potential is ½ q·Σ⁻¹q and its slope is Σ⁻¹q, where Σ⁻¹ is the matrix inverse of Σ, computed by `np.linalg.inv`.

```python
scales = np.linspace(0.1, 1.0, 100)                                      # 100 unknowns with very different spreads
stretched = lambda q: 0.5 * np.sum((q / scales) ** 2)
stretched_grad = lambda q: q / scales**2
print("\n100 unknowns, spreads from 0.1 to 1.0; effective draws per 1,000 evaluations")
print("                                  accepted   widest unknown   slowest unknown")
chain, rate = random_walk(stretched, np.zeros(100), 0.075, 150_000, rng)
widest = min(worth(chain[:, -1]))                                        # for a random walk the widest is the slowest
print(f"random-walk Metropolis            {rate:7.0%}   {widest:14.2f}   {widest:15.2f}")
chain, rate, _ = hmc(stretched, stretched_grad, np.zeros(100), 0.1, 16, 4_000, rng)
print(f"HMC, 16 steps of 0.1              {rate:7.0%}   {min(worth(chain[:, -1])) / 16:14.2f}   {slowest(chain) / 16:15.2f}")
chain, rate, _ = hmc(stretched, stretched_grad, np.zeros(100), 0.5, 3, 6_000, rng, inv_mass=scales**2)
print(f"HMC with scales, 3 steps of 0.5   {rate:7.0%}   {min(worth(chain[:, -1])) / 3:14.2f}   {slowest(chain) / 3:15.2f}")
```

With `inv_mass=scales**2`, momentum for each unknown is drawn with a spread of 1/scale and each position step is multiplied by scale². The effect is the same as sampling a round target and rescaling afterwards. `worth` scores a chain twice, for its mean and for its spread, and `slowest` takes the worst score over all the unknowns.

### Build 4: The funnel

```python
def funnel(q):                                                           # v sets the spread of nine other unknowns
    return q[0] ** 2 / 18 + 4.5 * q[0] + 0.5 * np.exp(-q[0]) * np.sum(q[1:] ** 2)

def funnel_grad(q):
    tight = np.exp(-q[0])
    return np.concatenate([[q[0] / 9 + 4.5 - 0.5 * tight * np.sum(q[1:] ** 2)], tight * q[1:]])

chain, rate, diverged = hmc(funnel, funnel_grad, np.zeros(10), 0.4, 8, 8_000, rng)
v = chain[:, 0]
print(f"\nfunnel as written:   accepted {rate:.0%}  divergences {diverged:3d}  mean of v {v.mean():+.2f} (true 0)  share with v < -3: {np.mean(v < -3):.3f} (true 0.159)")
chain, rate, diverged = hmc(lambda q: q[0] ** 2 / 18 + 0.5 * np.sum(q[1:] ** 2), lambda q: np.concatenate([[q[0] / 9], q[1:]]), np.zeros(10), 0.5, 6, 8_000, rng)
v = chain[:, 0]
x = np.exp(v / 2) * chain[:, 1]                                          # rebuild the original unknown
print(f"funnel rewritten:    accepted {rate:.0%}  divergences {diverged:3d}  mean of v {v.mean():+.2f}           share with v < -3: {np.mean(v < -3):.3f}   largest |x| reached {np.abs(x).max():.0f}")
```

The first potential is the funnel as written: v from a bell curve with variance 9, and nine x's with variance eᵛ, which contributes the 4.5v term (nine halves of v, from the normalising constants that now depend on v) and the e^(−v) Σx² / 2 term. The second potential is the rewritten model, in which every unknown is an independent bell curve.

### Check it

Run the complete program. It prints:

```text
steps   energy with Euler   energy with leapfrog   (start: 0.5)
   10                1.18                 0.4998
   50                37.2                 0.4959
  100            2.76e+03                 0.4895
 1000            1.33e+37                 0.4978
run 100 steps, flip the momentum, run 100 more: back at q = 1.000000000000

two variables, correlation 0.99
                            1,000 draws are worth      the worse of the two,
leapfrog steps   accepted   for the mean   for the spread   per 1,000 slope evaluations
             1       74%              1                3                  1.4
             5       81%             63              117                 12.5
            15       83%            633              629                 41.9
            30       81%           2514               67                  2.2
random-walk Metropolis: accepted 42%, worth 3.2 per 1,000 evaluations

100 unknowns, spreads from 0.1 to 1.0; effective draws per 1,000 evaluations
                                  accepted   widest unknown   slowest unknown
random-walk Metropolis                24%             0.16              0.16
HMC, 16 steps of 0.1                  84%            36.63              3.25
HMC with scales, 3 steps of 0.5       75%           168.18            128.54

funnel as written:   accepted 72%  divergences  14  mean of v +0.42 (true 0)  share with v < -3: 0.035 (true 0.159)
funnel rewritten:    accepted 98%  divergences   0  mean of v -0.07           share with v < -3: 0.168   largest |x| reached 334
```

- Leapfrog energy stays within 3% of 0.5 for 1,000 steps and the reversed run returns to 1.000000000000.
- At 30 steps on the ridge, 1,000 draws are worth more than 1,000 for the mean and fewer than 100 for the spread.
- The rewritten funnel gives a share below −3 close to the true 0.159, with no divergences.

**Break it on purpose.** In `hmc`, replace the acceptance test with `elif True:` so that every finite proposal is accepted, and after the "16 steps of 0.1" run print `chain[:, -1].std()` and `chain[:, 0].std()`. The last unknown, whose true spread is 1, still comes out at 1.00, because that unknown is wide and the step is small relative to it. The *first* unknown, whose true spread is 0.1, comes out at 0.116, which is 16% too wide, where the proper sampler gives 0.101. The leapfrog's error is concentrated in the narrow directions, and without the acceptance step nothing removes it.

### Take it further

1. **Your turn.** A model has 2,000 continuous unknowns. A NUTS run reports an acceptance rate of 0.81, R-hat below 1.01 everywhere, and 37 divergent transitions out of 4,000. A colleague says "under 1%, ship it". What do you say, and what two changes do you try? *Answer: divergences mark a region the sampler cannot enter, so the posterior is probably biased there however few they are. First, look for a hierarchical spread whose small values are being avoided and non-centre those groups. Second, raise the target acceptance rate (to 0.95 or 0.99) so that the step shrinks. Accept the run only when the divergences are gone.*
2. Add step-size adaptation: during a warm-up phase, multiply ε by 1.02 after an accepted trajectory and by 0.9 after a rejected one. What acceptance rate does that rule settle at, and why? *Answer: 84%. The step size stops drifting when the rises and falls cancel: a × ln 1.02 = (1 − a) × ln(1/0.9), which gives a = 0.84, on every target.*
3. Implement the U-turn test: stop a trajectory when (q − q_start) · p becomes negative. Compare the lengths it chooses on the ridge and on the round bowl. (Stopping this way is not quite a valid sampler, which is the subtlety NUTS resolves.) *Answer: with step 0.15, starting from draws of the target, about 17 steps on the round bowl (half of them between 12 and 21). On the ridge only about 9, and 4 in 10 stop within 3 steps, although 15 would be best. The ball bounces off the side of the ridge, and the rule takes the bounce for a U-turn.*
4. Estimate the scales from a short warm-up run and feed them back as `inv_mass`. How close does this get to the efficiency of the exact scales? *Answer: for the hundred unknowns, with a warm-up of 16 steps of 0.1, the slowest unknown is worth about 95 per 1,000 evaluations after 500 warm-up draws and about 105 after 1,000, against 130 with the exact scales. After only 100 draws some spreads are off by half, and it is worth about 60.*
5. Apply HMC to the eight-schools model of the previous page in its non-centred form, θⱼ = μ + τ ηⱼ with u = log τ as the unknown, and compare the effective sample size of τ with the Gibbs sampler's. Because the sampler works with u, the density must be multiplied by τ, which means subtracting u from U. Leave that out and you are sampling the 1/τ prior that broke the Gibbs sampler on the previous page. *Answer: with rⱼ = (yⱼ − μ − τηⱼ)/σⱼ² the slopes of U are −Σrⱼ for μ, −τΣrⱼηⱼ − 1 for u and ηⱼ − τrⱼ for ηⱼ. Four chains of 11,000 draws with 10 steps of 0.3, the first 1,000 dropped, give a mean of τ of 6.6 and an effective sample size between about 4,500 and 7,500 of 40,000, against 632. μ has a spread of about 5. Give it `inv_mass` 25 and leave the rest at 1, and it is about 11,000.*

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
U(q)    = -log(unnormalised target density at q)
slope   = gradient of U

leapfrog(q, p, eps, L):
    p = p - eps/2 * slope(q)
    repeat L times:
        q = q + eps * p
        p = p - eps * slope(q)        # eps/2 on the last repeat
    return q, p

one HMC iteration from q:
    p  = standard normal draws, one per unknown
    H  = U(q) + p.p / 2
    q', p' = leapfrog(q, p, eps, L)
    H' = U(q') + p'.p' / 2
    accept q' with probability min(1, exp(H - H'))
    a huge H' - H is a divergence: report it

NUTS: choose L by extending the path until it turns back;
      adapt eps and the unknowns' scales during warm-up
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Hamiltonian Monte Carlo: propose distant points by sliding a frictionless ball over the surface of -log density."""
import numpy as np


def euler(q, p, grad, step: float, steps: int):
    """The obvious way to simulate motion: update position and momentum from the current values. It gains energy."""
    for _ in range(steps):
        q, p = q + step * p, p - step * grad(q)
    return q, p


def leapfrog(q, p, grad, step: float, steps: int, inv_mass=1.0):
    """Half a momentum update, then alternate full position and momentum updates, ending on a half."""
    p = p - 0.5 * step * grad(q)
    for i in range(steps):
        q = q + step * inv_mass * p
        p = p - (step if i < steps - 1 else 0.5 * step) * grad(q)
    return q, p


def hmc(potential, grad, start, step: float, steps: int, draws: int, rng: np.random.Generator, inv_mass=1.0):
    """Hamiltonian Monte Carlo. potential(q) is -log density up to a constant; grad is its slope."""
    q = np.array(start, dtype=float)
    chain = np.empty((draws, len(q)))
    accepted = diverged = 0
    for t in range(draws):
        p = rng.normal(size=len(q)) / np.sqrt(inv_mass)                      # a fresh random flick
        energy = potential(q) + 0.5 * np.sum(inv_mass * p * p)
        jittered = step * rng.uniform(0.8, 1.2)                             # vary the step so no rhythm sets in
        q_new, p_new = leapfrog(q, p, grad, jittered, steps, inv_mass)
        energy_new = potential(q_new) + 0.5 * np.sum(inv_mass * p_new * p_new)
        if not np.isfinite(energy_new) or energy_new - energy > 1_000:
            diverged += 1                                                   # the simulation blew up: reject
        elif np.log(rng.random()) < energy - energy_new:
            q = q_new
            accepted += 1
        chain[t] = q
    return chain, accepted / draws, diverged


def random_walk(potential, start, step: float, draws: int, rng: np.random.Generator):
    """Random-walk Metropolis, for comparison."""
    q = np.array(start, dtype=float)
    u = potential(q)
    chain = np.empty((draws, len(q)))
    accepted = 0
    for t in range(draws):
        q_new = q + step * rng.normal(size=len(q))
        u_new = potential(q_new)
        if np.log(rng.random()) < u - u_new:
            q, u = q_new, u_new
            accepted += 1
        chain[t] = q
    return chain, accepted / draws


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


def worth(x: np.ndarray) -> tuple[float, float]:
    """Effective draws per 1,000 draws, for estimating the mean of x and for estimating its spread."""
    scale = 1_000 / len(x)
    return effective_size(x) * scale, effective_size((x - x.mean()) ** 2) * scale


def slowest(chain: np.ndarray) -> float:
    """The worst of `worth`, for the mean or the spread, over every unknown in the chain."""
    return min(min(worth(chain[:, j])) for j in range(chain.shape[1]))


def main() -> None:
    rng = np.random.default_rng(0)

    bowl_grad = lambda q: q                                                  # potential q^2 / 2: a standard bell curve
    energy = lambda q, p: 0.5 * q * q + 0.5 * p * p
    print("steps   energy with Euler   energy with leapfrog   (start: 0.5)")
    for steps in (10, 50, 100, 1_000):
        print(f"{steps:5d}   {energy(*euler(1.0, 0.0, bowl_grad, 0.3, steps)):17.3g}   {energy(*leapfrog(1.0, 0.0, bowl_grad, 0.3, steps)):20.4f}")
    q, p = leapfrog(1.0, 0.0, bowl_grad, 0.3, 100)
    q_back, p_back = leapfrog(q, -p, bowl_grad, 0.3, 100)
    print(f"run 100 steps, flip the momentum, run 100 more: back at q = {q_back:.12f}")

    rho = 0.99
    precision = np.linalg.inv(np.array([[1.0, rho], [rho, 1.0]]))
    ridge = lambda q: 0.5 * q @ precision @ q
    ridge_grad = lambda q: precision @ q
    print("\ntwo variables, correlation 0.99")
    print("                            1,000 draws are worth      the worse of the two,")
    print("leapfrog steps   accepted   for the mean   for the spread   per 1,000 slope evaluations")
    for steps in (1, 5, 15, 30):
        draws = 60_000 // steps                                              # the same budget of slope evaluations each
        chain, rate, _ = hmc(ridge, ridge_grad, [0.0, 0.0], 0.15, steps, draws, rng)
        for_mean, for_spread = worth(chain[:, 0])
        print(f"{steps:14d}   {rate:7.0%}   {for_mean:12.0f}   {for_spread:14.0f}   {min(for_mean, for_spread) / steps:18.1f}")
    chain, rate = random_walk(ridge, [0.0, 0.0], 0.25, 60_000, rng)
    print(f"random-walk Metropolis: accepted {rate:.0%}, worth {min(worth(chain[:, 0])):.1f} per 1,000 evaluations")

    scales = np.linspace(0.1, 1.0, 100)                                      # 100 unknowns with very different spreads
    stretched = lambda q: 0.5 * np.sum((q / scales) ** 2)
    stretched_grad = lambda q: q / scales**2
    print("\n100 unknowns, spreads from 0.1 to 1.0; effective draws per 1,000 evaluations")
    print("                                  accepted   widest unknown   slowest unknown")
    chain, rate = random_walk(stretched, np.zeros(100), 0.075, 150_000, rng)
    widest = min(worth(chain[:, -1]))                                        # for a random walk the widest is the slowest
    print(f"random-walk Metropolis            {rate:7.0%}   {widest:14.2f}   {widest:15.2f}")
    chain, rate, _ = hmc(stretched, stretched_grad, np.zeros(100), 0.1, 16, 4_000, rng)
    print(f"HMC, 16 steps of 0.1              {rate:7.0%}   {min(worth(chain[:, -1])) / 16:14.2f}   {slowest(chain) / 16:15.2f}")
    chain, rate, _ = hmc(stretched, stretched_grad, np.zeros(100), 0.5, 3, 6_000, rng, inv_mass=scales**2)
    print(f"HMC with scales, 3 steps of 0.5   {rate:7.0%}   {min(worth(chain[:, -1])) / 3:14.2f}   {slowest(chain) / 3:15.2f}")

    def funnel(q):                                                           # v sets the spread of nine other unknowns
        return q[0] ** 2 / 18 + 4.5 * q[0] + 0.5 * np.exp(-q[0]) * np.sum(q[1:] ** 2)

    def funnel_grad(q):
        tight = np.exp(-q[0])
        return np.concatenate([[q[0] / 9 + 4.5 - 0.5 * tight * np.sum(q[1:] ** 2)], tight * q[1:]])

    chain, rate, diverged = hmc(funnel, funnel_grad, np.zeros(10), 0.4, 8, 8_000, rng)
    v = chain[:, 0]
    print(f"\nfunnel as written:   accepted {rate:.0%}  divergences {diverged:3d}  mean of v {v.mean():+.2f} (true 0)  share with v < -3: {np.mean(v < -3):.3f} (true 0.159)")
    chain, rate, diverged = hmc(lambda q: q[0] ** 2 / 18 + 0.5 * np.sum(q[1:] ** 2), lambda q: np.concatenate([[q[0] / 9], q[1:]]), np.zeros(10), 0.5, 6, 8_000, rng)
    v = chain[:, 0]
    x = np.exp(v / 2) * chain[:, 1]                                          # rebuild the original unknown
    print(f"funnel rewritten:    accepted {rate:.0%}  divergences {diverged:3d}  mean of v {v.mean():+.2f}           share with v < -3: {np.mean(v < -3):.3f}   largest |x| reached {np.abs(x).max():.0f}")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Probabilistic programming.** NUTS is the standard sampler in Stan, PyMC, NumPyro, Turing.jl and BlackJAX, and Stan and PyMC run it by default. Stan in particular made full Bayesian analysis routine in pharmacology, epidemiology, political science and ecology.
- **The tools as of late 2026.** NumPyro and BlackJAX run on JAX, so thousands of chains can be run in parallel on a GPU. The nutpie sampler, written in Rust by Adrian Seyboldt, runs PyMC and Stan models with a warm-up that adapts the scales using the slopes as well as the draws. PyMC 6 uses it by itself once it is installed. Recent variants such as WALNUTS adapt the step size *within* a trajectory, aimed squarely at funnels.
- **Particle physics.** Lattice calculations of the strong nuclear force, which the method was invented for in 1987, still consume a substantial share of the world's scientific supercomputer time using it.
- **Epidemic modelling.** Many of the models used to estimate reproduction numbers and forecast hospital demand during the COVID-19 pandemic were written in Stan and fitted by NUTS.
- **Bayesian neural networks.** Radford Neal's 1990s work sampled network weights with HMC. Full-batch HMC on modern networks is used as the "ground truth" against which cheaper approximations are judged.
- **Generative models.** Langevin dynamics, HMC with a single leapfrog step, underlies the samplers used with energy-based models, and the reverse process of [diffusion models](/ai/images/diffusion-models/) is a close relative: follow a learned slope of the log density, with noise added.

### The papers

{% include paper.html id="duane-1987" %}

{% include paper.html id="neal-2011" %}

{% include paper.html id="hoffman-2014" %}

## Limits

- **Continuous and differentiable only.** Models with discrete unknowns must be rewritten to sum them out, or combined with another sampler.
- **Separated peaks.** HMC explores one connected region very well and does not find others. Multiple chains and R-hat will reveal the problem and not solve it.
- **Varying curvature.** A single step size cannot suit a posterior that is wide in one region and narrow in another. Reparameterisation is the usual cure and requires understanding the model.
- **Cost per slope.** Each iteration needs tens to hundreds of slope evaluations over the whole data set. With millions of observations this becomes expensive, and using slopes from random subsets of the data breaks the acceptance step.
- **Warm-up is a real cost.** Adaptation needs several hundred to a thousand iterations before useful sampling begins, per chain.
- **Too slow for the largest models.** When even HMC cannot be afforded, variational inference fits a simple distribution to the posterior by optimisation. It is faster and less exact ([Gradients Through Randomness](/ai/monte-carlo/monte-carlo-gradients/), Step 7).

## Check yourself

<details class="check">
<summary>What plays the role of potential energy in HMC, and what does the ball's momentum correspond to in the original sampling problem?</summary>
<p>Potential energy is minus the log of the unnormalised target density, so probable points are low ground. The momentum corresponds to nothing in the original problem. It is an extra variable introduced to make long moves possible, drawn fresh from a bell curve each iteration and discarded afterwards.</p>
</details>

<details class="check">
<summary>A trajectory starts with total energy 12.0 and ends with 12.3. What is the probability that its end point is accepted? What if it ends with 11.8?</summary>
<p>For 12.3: e^(12.0 − 12.3) = e^(−0.3) ≈ 0.74. For 11.8 the energy went down, the ratio exceeds 1, and the proposal is accepted with certainty.</p>
</details>

<details class="check">
<summary>Why is the leapfrog used instead of Euler's method, given that both are approximations?</summary>
<p>The leapfrog is exactly reversible and exactly volume-preserving, which a valid proposal requires, and its energy error stays bounded instead of growing. Euler's method has none of these properties: its energy error compounds, so long trajectories are always rejected.</p>
</details>

<details class="check">
<summary>Your HMC sampler uses 1 leapfrog step per iteration and mixes slowly. Explain why, without mentioning the step size.</summary>
<p>After one step the momentum is thrown away and redrawn in a random direction, so successive moves are in unrelated directions. That is a random walk, with its (L/s)² cost. Longer trajectories keep the momentum and so keep moving in a consistent direction.</p>
</details>

<details class="check">
<summary>A hierarchical model gives divergence warnings. What is probably happening geometrically, and what is the standard fix?</summary>
<p>The posterior is funnel-shaped: when the group-level spread is small the group effects are tightly constrained, and the step size that suits the wide part is far too large for the narrow part, so the simulation blows up there. The fix is the non-centred parameterisation: sample standardised effects and multiply by the spread, which removes the dependence.</p>
</details>

<details class="check">
<summary>What does the No-U-Turn Sampler decide automatically, and by what signal?</summary>
<p>The trajectory length. It extends the path until the two ends start moving towards each other, which signals that the ball has gone as far as it usefully can. Together with warm-up adaptation of the step size and the scales, that removes all hand tuning.</p>
</details>
