---
title: "Particle Filters"
description: "A robot knows the map and not where it is. Each second it moves a little and gets one noisy reading. A particle filter tracks it with a cloud of guesses that move, get reweighted by the evidence, and breed from the best. Build one, check it against the exact answer, see how it fails, and meet the same algorithm steering language models."
level: Intermediate
time: 30 min
math: true
prereqs:
  - /ai/monte-carlo/importance-sampling/
  - /ai/monte-carlo/bayesian-inference/
  - /ai/monte-carlo/simulating-processes/
next:
  - /ai/monte-carlo/simulated-annealing/
papers:
  - gordon-1993
  - loula-2025
---

## The problem

A delivery robot is switched on somewhere in a corridor that runs around a building floor in a 40-metre loop. It has a map: three identical doors, at 4 m, 10 m and 25 m. It has one sensor, which reports "door" or "wall" for the spot beside it and is wrong about one time in twenty. Each second it drives forward about a metre. Its wheels slip, so the true distance is a metre give or take 25 cm.

Where is the robot?

After one reading it cannot know. "Wall" rules out three small stretches and leaves the rest. But readings accumulate. "Door", then five steps of "wall", then "door" points to one place on the map, because only one pair of doors is six metres apart.

This is Bayesian inference, and the machinery of the last five pages does not fit it. The unknown, the robot's position, **changes at every step**. A new reading arrives every second, and an answer is wanted every second. Running a Markov chain to convergence over the whole history each time a reading arrives would be absurd.

The same shape of problem is everywhere: a phone fusing GPS, compass and accelerometer into a position; a radar following an aircraft; a model of an epidemic updated with each day's case counts; an estimate of a service's true load from noisy metrics.

So the question for this page: **how do you keep a sample-based belief about a hidden state that moves, and update it cheaply each time a new observation arrives?**

## Building the idea

### Step 1: Two models and a loop

The problem has two ingredients, both of which you can write as a few lines of code.

- A **motion model**: given where the robot was, where might it be now? Here, one metre further on, plus bell-curve noise with spread 0.25 m.
- A **sensor model**: given where the robot is, how probable is each reading? Here, "door" has probability 95% beside a door, falling to 5% a couple of metres away.

The robot's true position is a **hidden state**: never observed directly, only through the readings. A system described this way, a hidden state that evolves by a motion model and is seen through a sensor model, is called a **state-space model**, or a hidden Markov model.

Tracking it is a loop of two steps, repeated for ever:

1. **Predict.** The robot has moved. Push the belief forward through the motion model. The belief shifts and, because the move was uncertain, it spreads.
2. **Update.** A reading has arrived. Apply [Bayes' rule](/ai/monte-carlo/bayesian-inference/): multiply the belief at each position by the probability of that reading there, and rescale. The belief sharpens.

Yesterday's posterior is today's prior, as the Bayesian inference page said, with one addition: between readings, the world moves. Computing the current belief this way is called **filtering**.

### Step 2: The exact answer, while it lasts

In one dimension the loop can be done exactly on a grid. Divide the corridor into 800 cells of 5 cm. The belief is 800 numbers that sum to 1. Predict by shifting the array 20 cells and blurring it. Update by multiplying by the sensor model's 800 likelihoods and rescaling. The program does this, and the result is the reference for everything that follows.

But a real robot's state is not one number. On a floor it is two coordinates and a heading. Add velocity and it is six numbers. A grid with 800 cells per dimension in six dimensions has 10¹⁷ cells. The grid dies of the same [curse of dimensionality](/ai/monte-carlo/error-and-sample-size/) as always.

There is one famous special case where no grid is needed. If the motion and sensor models are both *linear* with bell-curve noise, the belief is always a bell curve, and tracking its mean and variance is exact. That is the **Kalman filter**, from 1960, and it guided Apollo to the Moon. It cannot represent this page's problem at all: after the first "door" reading the belief has three separate peaks, and a single bell curve cannot say "one of three places".

### Step 3: A belief made of guesses

Represent the belief by samples instead. Scatter N guesses, called **particles**, along the corridor. Each is a complete hypothesis: "the robot is at 17.3 m". Give each a weight, all equal to start. Where particles are dense and heavy, the belief is strong.

Now the two steps of the loop become almost trivially simple.

**Predict: move every particle.** For each particle, simulate the motion model once: add one metre plus a fresh random error. Each particle gets its own error, because each is a guess about what the wheels really did. No formula for how the belief changes is needed. You only need to be able to *simulate* the motion.

**Update: reweight every particle.** Multiply each particle's weight by the probability of the reading at that particle's position. A particle beside a door that hears "door" has its weight multiplied by 0.95. One in the middle of a wall has its weight multiplied by 0.05. Rescale the weights to sum to 1.

This is [importance sampling](/ai/monte-carlo/importance-sampling/), performed one step at a time. The particles are proposed by the motion model, and the weights correct for the evidence. It is called **sequential importance sampling**.

### Step 4: The weights collapse

Run that for a while and watch the effective sample size, the count of particles that actually carry the weight.

```text
without resampling, ESS after 1, 5, 10, 20, 40 steps: 1814 225 66 73 11
```

Of 2,000 particles, 225 matter after five steps, 66 after ten, and 11 after forty. Each update multiplies every weight by a number between 0.05 and 0.95, and products of many such numbers spread over many orders of magnitude. Nearly all the particles are now guesses that have been contradicted again and again. They are still being moved and weighed at full cost, and contribute nothing. This is the **weight degeneracy** that the importance sampling page warned about, and with sequential updates it is unavoidable.

### Step 5: Resampling

The repair is one extra step, and it is what turned a 1960s idea that never worked into a practical algorithm in 1993.

**Resample.** Draw N new particles from the current ones, with replacement, each chosen with probability equal to its weight. Then set all weights back to 1/N.

A particle with ten times the average weight is copied about ten times. A particle with negligible weight is almost certainly not chosen and disappears. The population's *weights* have been converted into *numbers*: the belief is the same, represented now by where the particles are instead of how heavy they are.

The copies are identical at the moment of resampling. At the next predict step each receives its own random motion error, and they spread apart into a cluster that explores the neighbourhood of a good hypothesis. Computational effort has been moved from discredited guesses to promising ones. It is selection, in the evolutionary sense: the fit reproduce and the unfit die.

Two refinements are standard.

- **Resample only when needed.** Resampling adds a little randomness of its own. The usual rule is to resample when the effective sample size falls below half the number of particles.
- **Resample systematically.** Instead of N independent draws, lay the weights end to end on a line of length 1 and pick N evenly spaced points with one random offset. A particle of weight w gets either the whole number below N × w copies or the one above, never anything wilder. It is the [stratified sampling](/ai/monte-carlo/variance-reduction/) idea applied to the resampling itself.

Predict, update, resample when needed: this is the **particle filter**, also called the bootstrap filter or sequential Monte Carlo.

### Step 6: Track the robot

Forty steps, one full lap. The robot starts near 1 m. Its readings:

```text
readings (D = door, . = wall): ..DD.....D..............D...............
```

The table compares the particle filter's belief with the exact grid answer, by asking how much of each lies within 2 m of where the robot really is.

```text
step  true position  reading   belief within 2 m of the robot    particles carrying
                                   exact      2,000 particles      the weight (ESS)
   1         2.5     wall       0.078         0.083                1832
   3         4.0     door       0.234         0.246                 566
   4         4.8     door       0.320         0.333                1276
   9         8.9     wall       0.141         0.146                 985
  10        10.7     door       0.687         0.704                 516
  20        20.3     wall       0.720         0.738                1452
  24        24.7     wall       0.764         0.772                 924
  25        25.7     door       0.938         0.928                1505
  40         0.6     wall       0.922         0.915                1881
log probability of the whole reading sequence: exact -10.275, particle estimate -10.204
```

Follow the story. At step 1, "wall" says little: 8% of the belief is near the robot, about what a uniform guess gives. At steps 3 and 4 the robot passes the door at 4 m and hears "door" twice. The belief jumps to 33%: it is now split three ways among the three doors, and one of the three clusters is right. Five steps of wall follow. The clusters drift along and blur, and by step 9 the belief near the robot has fallen to 14%. Its cluster is arriving at the door at 10 m and hears "wall" there. The other two are beside blank wall, where "wall" is what they expect.

At step 10 it hears "door" again, six metres after the first. Only the cluster that started at the 4 m door is now beside another door. The other two are beside blank wall and are crushed: 69% of the belief is on the robot. At step 25 the third door confirms it: 94%.

Notice two more things. Between doors the belief does not stay put. From step 11 to step 24 the robot hears only "wall". The exact belief near it drops to 58% at once, because part of its cluster is still beside the 10 m door and expected "door". It stays there for five steps, while no cluster passes a door. Then the clusters of wrong guesses reach doors of their own, hear "wall" there and lose weight, and by step 23 it is 81%. At step 24 the robot stands beside the third door and the sensor errs, which costs five points. Information arrives at landmarks. And the particle filter's column tracks the exact column to within a couple of percent at every step, with 2,000 particles in place of 800 grid cells. In one dimension that is no saving. In six dimensions the grid is impossible and the particle filter is unchanged: its code never mentions the dimension.

The last line is a quantity worth knowing about. The sum of the weights at each step, taken just before they are rescaled, is the average probability that the particles gave to the reading. Multiplied over all steps, these sums estimate the probability of the entire reading sequence under the model, the **evidence** from the Bayesian inference page. A particle filter produces it as a by-product, which no Markov chain sampler does, and it is what you would use to compare two candidate maps or motion models.

### Step 7: How many particles, and how it fails

```text
particles   average error in the final belief   runs that lost the robot (of 200)
       20                0.323                     63
      100                0.023                      0
      500                0.011                      0
    2,500                0.005                      0
```

The error falls like 1/√N, as with all Monte Carlo: quadrupling the particles halves it.

But look at the first row. With 20 particles the filter **lost the robot in 63 of 200 runs**: less than half of its final belief was near it. (With 100 particles this still happens, in about one run of 150.) Twenty guesses spread over 40 metres leave gaps, and in many runs no particle starts close enough to the truth to survive the first few readings. Once every particle near the truth is gone, resampling can only copy wrong hypotheses. The filter becomes confidently wrong and cannot recover. This is **particle deprivation**, and it is the main way particle filters fail.

It has a mirror image. If the motion noise in the model is very small, copies made by resampling never spread apart, and every round leaves fewer different places to choose from: **sample impoverishment**. (With no noise at all, 500 particles stand in about 50 places after 40 steps and in about 14 after 200.) The standard defences are to use enough particles, to add a little extra noise after resampling, to inject a few random particles each step so that recovery is possible, and to propose moves using the latest reading instead of blindly. (If particles are moved by anything other than the motion model, each weight must also be multiplied by the motion model's density over the proposal's density, exactly as in [Importance Sampling](/ai/monte-carlo/importance-sampling/).)

```text
500 particles: average error in the final belief over 200 runs
  never resample           0.096
  resample when ESS < n/2  0.010
  resample every step      0.010
```

And resampling earns its place: without it the error is ten times larger. Resampling at every step is no worse here than waiting for the ESS to fall. It costs accuracy in models whose readings say little: the weights are then nearly equal, and each resampling adds noise for nothing. (With a sensor that is right only 60% of the time, the error averaged over the 40 steps grows by a quarter. With independent draws in place of the evenly spaced points it more than triples.)

### Step 8: The same algorithm, far from robots

Strip away the corridor and the particle filter is a general recipe for sampling from a sequence of distributions, each a modification of the last: extend, reweight, resample. Under the name **sequential Monte Carlo** it is used well beyond tracking.

**Bridging to a hard posterior.** To sample a difficult static posterior, invent a sequence that starts at the prior, which is easy, and ends at the posterior, introducing the likelihood a little at a time. Particles are reweighted at each stage, resampled, and jiggled with a few Metropolis steps. Unlike a single Markov chain, the population can hold several separate peaks at once.

**Steering language models.** A language model generates a token at a time. Suppose the output must satisfy a hard constraint: valid SQL against a schema, or code that passes a type check. The usual method masks out invalid tokens at each step, which guarantees validity and distorts the distribution, since the model can be led step by valid step into a dead end or a poor completion. The alternative, developed in a line of papers from 2023, treats it as this page's problem. Keep a population of partial outputs. Extend each by one token. Weight each by how well it satisfies the constraints so far, correcting for any masking. Resample: partial outputs heading for failure are dropped and their budget goes to copies of promising ones. The "state" is the text so far, the "motion model" is the language model, and the "reading" is the constraint check.

### Step 9: When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- a hidden state that evolves, with observations arriving one at a time
- motion or sensor models that are nonlinear, or beliefs with several peaks
- models you can simulate but cannot write as a formula
- an answer is needed at every step, in bounded time
- you need the evidence, to compare models

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- linear models with bell-curve noise: the Kalman filter is exact and far cheaper
- states of high dimension (dozens of numbers or more) with informative readings: the weights collapse however many particles you use
- unknown constants of the model, which never move and so never recover diversity after resampling
- a static posterior with a smooth density: Hamiltonian Monte Carlo is the better tool

</div>
</div>

## What people get wrong

- **"Each particle is a robot."** Each particle is a *hypothesis* about the one robot. The cloud is a picture of uncertainty, not a swarm.
- **"Resampling improves the estimate."** At the moment it happens, resampling adds noise: it replaces exact weights with random counts. Its benefit comes later, by focusing future particles where they matter.
- **"More resampling is better."** Resampling when weights are nearly equal throws away diversity for nothing. That is why the ESS threshold exists.
- **"If the particles have converged to one cluster, the filter has found the robot."** A tight cluster means the filter is confident. With too few particles it may be confident and wrong, and the tightness of the cluster does not show it. The weights do: a lost filter is surprised again and again, so their sum before rescaling stays low. Robot software can watch a running average of that sum and scatter new particles when it drops.
- **"The particle with the largest weight is the estimate."** The estimate is the weighted population: its mean, its spread, or its several clusters when the belief is split.
- **"Particle filters work in any dimension because Monte Carlo ignores dimension."** The error for a fixed set of weights does. The weights themselves degenerate faster as the state and the observations grow, and the number of particles needed can grow exponentially.

## Try it yourself

{% include viz.html type="particle-filter" %}

The red dot is the robot, which the filter never sees. The blue dots are particles, drawn larger when heavier. Below, the bars are the belief the particles represent and the line is the exact belief.

1. Press **Next step** twice and play the three frames each time: predict, update, resample. The second reading is "door". Watch most dots shrink at the update. The resampling then replaces them by copies of the big ones. (The number of dots stays the same.)
2. Keep stepping until the robot passes its first door. How many clusters are there, and where? Keep going to the second door. (Three, one just past each door and equally strong. At the second door, at step 10, the robot's own cluster grows to about half of the belief and the other two shrink.)
3. Press **Start over**, set **Resampling** to **Never** and press **Run 10 steps** three times. Compare the ESS with the number of particles. How well do the bars match the line now? (After 30 steps 4 of the 400 particles carry the weight. The bars are a few spikes beside a smooth line.)
4. Set **Particles** to 20 with resampling back on, and run 10 steps at a time. Try several seeds, and press **Start over** after typing each one. How often does the belief end up nowhere near the robot? (At step 40, with about two of five seeds.)
5. With 3,000 particles, run to step 40. Between doors, watch the cluster widen. When does it tighten again? (At the next door. "Wall" removes the particles that are already beside it, and "door" those that are not.)

## Build it by hand

**What you will have at the end.** A simulated robot, an exact grid filter to serve as the truth, a particle filter with systematic resampling, and experiments on degeneracy, particle count and resampling policy.

**Before you start.** Importance weights and effective sample size from [Importance Sampling](/ai/monte-carlo/importance-sampling/), and the prior-times-likelihood update from [Bayesian Inference](/ai/monte-carlo/bayesian-inference/).

### Build 1: The world

```python
import numpy as np

LOOP = 40.0                                  # the corridor is a 40 m loop
DOORS = np.array([4.0, 10.0, 25.0])
MOVE, MOVE_NOISE = 1.0, 0.25                 # each step the robot drives about 1 m


def door_probability(x: np.ndarray) -> np.ndarray:
    """Chance that the sensor says 'door' at position x: 95% right at a door, 5% far from one."""
    gap = np.abs(x[..., None] - DOORS)
    nearest = np.minimum(gap, LOOP - gap).min(axis=-1)
    return 0.05 + 0.9 * np.exp(-0.5 * (nearest / 0.7) ** 2)


def likelihood(saw_door: bool, x: np.ndarray) -> np.ndarray:
    """How probable the reading is at each candidate position."""
    p = door_probability(x)
    return p if saw_door else 1 - p


def simulate(steps: int, start: float, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """The real robot: its true positions and the noisy readings it gets."""
    positions = (start + np.cumsum(MOVE + MOVE_NOISE * rng.normal(size=steps))) % LOOP
    return positions, rng.random(steps) < door_probability(positions)
```

The corridor is a loop, so the distance to a door is the shorter way round: `np.minimum(gap, LOOP - gap)`. `simulate` plays the real robot, which the filters never see. They receive only `readings`.

### Build 2: The exact filter

```python
def grid_filter(readings: np.ndarray, cells: int = 800) -> tuple[np.ndarray, np.ndarray, float]:
    """The exact answer for one dimension: a belief over 800 small cells, moved, blurred and reweighted."""
    centres = (np.arange(cells) + 0.5) * LOOP / cells
    width = LOOP / cells
    reach = round(5 * MOVE_NOISE / width)                                         # the blur reaches 5 spreads to each side
    offsets = np.arange(-reach, reach + 1)
    kernel = np.exp(-0.5 * (offsets * width / MOVE_NOISE) ** 2)
    kernel /= kernel.sum()
    belief = np.full(cells, 1 / cells)
    history, log_evidence = [], 0.0
    for saw_door in readings:
        moved = np.roll(belief, int(round(MOVE / width)))                         # predict: shift by the commanded move
        belief = sum(k * np.roll(moved, int(o)) for k, o in zip(kernel, offsets))  # and blur by the motion noise
        belief = belief * likelihood(saw_door, centres)                           # update: reweight by the reading
        log_evidence += np.log(belief.sum())
        belief /= belief.sum()
        history.append(belief)
    return centres, np.array(history), log_evidence
```

`np.roll` shifts the belief round the loop. The blur is a weighted sum of 51 slightly shifted copies, with bell-curve weights: each cell's belief is spread over where the robot might have ended up. To check the grid itself, pass a finer one. Take a multiple of 40 cells, so that one metre is a whole number of them. (With 1,600 cells no belief near the robot changes by more than 0.01.)

### Build 3: The particle filter

```python
def systematic_resample(weights: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Indices of the survivors: one evenly spaced comb through the cumulative weights."""
    n = len(weights)
    points = (rng.random() + np.arange(n)) / n
    return np.minimum(np.searchsorted(np.cumsum(weights), points), n - 1)
```

`points` is a comb of n evenly spaced values with one shared random offset. `np.searchsorted` finds, for each tooth, which particle's stretch of the cumulative weights it lands in.

```python
def particle_filter(readings: np.ndarray, n: int, rng: np.random.Generator, threshold: float = 0.5):
    """Bootstrap particle filter. Resamples when the ESS falls below threshold * n (0 = never, above 1 = always)."""
    x = rng.uniform(0, LOOP, size=n)                       # no idea where the robot is
    w = np.full(n, 1 / n)
    history, ess_history, log_evidence = [], [], 0.0
    for saw_door in readings:
        x = (x + MOVE + MOVE_NOISE * rng.normal(size=n)) % LOOP  # predict: move every particle as the robot might have moved
        w = w * likelihood(saw_door, x)                     # update: reweight by how well each explains the reading
        log_evidence += np.log(w.sum())
        w = w / w.sum()
        ess = 1 / np.sum(w**2)
        ess_history.append(ess)
        history.append((x.copy(), w.copy()))
        if ess < threshold * n:                             # too few particles carry the weight: breed from the good ones
            x = x[systematic_resample(w, rng)]
            w = np.full(n, 1 / n)
    return history, np.array(ess_history), log_evidence
```

The whole filter is the three commented steps inside the loop. `1 / np.sum(w**2)` is the effective sample size from the importance sampling page. `log_evidence` accumulates the log of each step's total weight before rescaling.

One trap waits for other sensors. Here no reading is ever less probable than 5%. With a sensor whose probabilities can round to 0, such as a distance measured to 3 cm, *every* weight can become 0. Then `w / w.sum()` is `nan`. No comparison with `nan` is true, so the filter never resamples again and reports `nan` to the end, without an error. (With 500 particles this happened in 54 of 200 runs.) Look at `w.sum()` at every step. If it is 0, no particle was anywhere near the truth: scatter them anew and start again with equal weights.

### Build 4: Run and measure

```python
def mass_near(position: float, x: np.ndarray, w: np.ndarray, within: float = 2.0) -> float:
    """Share of the belief lying within 2 m of a position, on the loop."""
    gap = np.abs(x - position)
    return float(w[np.minimum(gap, LOOP - gap) < within].sum())
```

```python
rng = np.random.default_rng(3)

truth, readings = simulate(40, 1.0, rng)
print("readings (D = door, . = wall):", "".join("D" if r else "." for r in readings))
centres, exact, exact_evidence = grid_filter(readings)
```

```python
history, ess, evidence = particle_filter(readings, 2_000, rng)
print("\nstep  true position  reading   belief within 2 m of the robot    particles carrying")
print("                                   exact      2,000 particles      the weight (ESS)")
for t in (0, 2, 3, 8, 9, 19, 23, 24, 39):
    x, w = history[t]
    print(f"{t + 1:4d}  {truth[t]:10.1f}     {'door' if readings[t] else 'wall'}      {mass_near(truth[t], centres, exact[t]):6.3f}      {mass_near(truth[t], x, w):8.3f}          {ess[t]:10.0f}")
print(f"log probability of the whole reading sequence: exact {exact_evidence:.3f}, particle estimate {evidence:.3f}")
```

`mass_near` is given the grid's cell centres and beliefs for the exact column, and the particles' positions and weights for the other.

```python
_, ess_never, _ = particle_filter(readings, 2_000, rng, threshold=0)
print("\nwithout resampling, ESS after 1, 5, 10, 20, 40 steps:", " ".join(f"{ess_never[t]:.0f}" for t in (0, 4, 9, 19, 39)))
```

```python
print("\nparticles   average error in the final belief   runs that lost the robot (of 200)")
final_exact = mass_near(truth[-1], centres, exact[-1])
for n in (20, 100, 500, 2_500):
    finals = np.array([mass_near(truth[-1], *particle_filter(readings, n, rng)[0][-1]) for _ in range(200)])
    print(f"{n:9,d}   {np.mean(np.abs(finals - final_exact)):18.3f}   {np.sum(finals < 0.5):20d}")
```

```python
print("\n500 particles: average error in the final belief over 200 runs")
for label, threshold in (("never resample", 0.0), ("resample when ESS < n/2", 0.5), ("resample every step", 1.1)):
    finals = np.array([mass_near(truth[-1], *particle_filter(readings, 500, rng, threshold)[0][-1]) for _ in range(200)])
    print(f"  {label:24s} {np.mean(np.abs(finals - final_exact)):.3f}")
```

### Check it

Run the complete program. It prints:

```text
readings (D = door, . = wall): ..DD.....D..............D...............

step  true position  reading   belief within 2 m of the robot    particles carrying
                                   exact      2,000 particles      the weight (ESS)
   1         2.5     wall       0.078         0.083                1832
   3         4.0     door       0.234         0.246                 566
   4         4.8     door       0.320         0.333                1276
   9         8.9     wall       0.141         0.146                 985
  10        10.7     door       0.687         0.704                 516
  20        20.3     wall       0.720         0.738                1452
  24        24.7     wall       0.764         0.772                 924
  25        25.7     door       0.938         0.928                1505
  40         0.6     wall       0.922         0.915                1881
log probability of the whole reading sequence: exact -10.275, particle estimate -10.204

without resampling, ESS after 1, 5, 10, 20, 40 steps: 1814 225 66 73 11

particles   average error in the final belief   runs that lost the robot (of 200)
       20                0.323                     63
      100                0.023                      0
      500                0.011                      0
    2,500                0.005                      0

500 particles: average error in the final belief over 200 runs
  never resample           0.096
  resample when ESS < n/2  0.010
  resample every step      0.010
```

- The particle column tracks the exact column to within about 0.02 at every step shown.
- The two log-evidence values agree to within about 0.1.
- From 100 particles up, the error falls by a little more than half each time the particle count is multiplied by five (0.023, 0.011, 0.005), as 1/√N predicts.

**Break it on purpose.** In `particle_filter`, give every particle the *same* motion error: change `rng.normal(size=n)` to `rng.normal()`. This looks harmless, since the robot only has one true error per step. Run the particle-count experiment again. With 500 particles the average error in the final belief rises from 0.011 to 0.190, and the filter loses the robot in 29 of 200 runs. More particles barely help: with 2,500 the error is still 0.171. Switching the resampling off does not help either: the error is then 0.177, where it was 0.096. All particles now share one guess about each slip, so the cloud moves as a block along its own path and never widens to cover the robot's. Copies made by resampling never separate, which adds sample impoverishment. All of it comes from one missing argument.

### Take it further

1. **Your turn.** You are tracking the true request rate of a service that drifts slowly, from a noisy per-minute count. Name the hidden state, the motion model and the sensor model, and say what "resampling" does in this setting. *Answer: the hidden state is the true rate. The motion model is a small random drift each minute, say multiply by e to the power of a small bell-curve draw. The sensor model is the probability of the observed count given the rate, a Poisson distribution. Resampling drops candidate rates that the recent counts contradict and duplicates the ones that fit, and the next minute's drift spreads the copies.*
2. Kidnap the robot: run 120 steps, and at step 60 move the true position by 15 m. Does the filter recover? Now replace 2% of the particles with uniformly random ones at every step and try again. (Without them it recovered in 30 of 200 worlds, with them in 175, with 2,000 particles. The price: before the kidnapping only 66% of the belief is near the robot, where it was 84%. Kidnapped at step 20 the filter mostly recovers without help, because it is not yet sure of itself.)
3. Replace systematic resampling with N independent draws (`rng.choice` with `p=w`) and compare the error over 200 runs. (Under the ESS rule there is no visible difference with 500 particles, 0.010 for both. Resampling at every step, the error more than doubles, from 0.010 to about 0.023.)
4. Make the sensor nearly perfect (99% and 1%, and 0.2 m wide in place of 0.7 m). What happens to the ESS at the first "door", and to the error? (The ESS falls from about 30% of the particles to about 8%. The error stays about the same: the rarer false readings help as much as the narrower doors hurt.) Now give the robot a sensor that is sharp at every step: it measures the distance to the nearest door, with a bell-curve error. Why does a *better* sensor of this kind make the plain particle filter work *worse*? (With 500 particles and an error of 10 cm it finds the robot in nearly every run, with 1 cm in four of ten. Only the particles within a few centimetres of the truth keep any weight, and often there is none.)
5. Extend the state to two numbers, position and speed, where speed drifts slowly and is unknown. Three lines of `particle_filter` change: the start draws a speed for each particle too, the predict line moves each particle at its own speed, and the update line looks at the position only. (With a true speed of 1.2 m per step, guesses from 0.5 to 1.5 at the start and 2,000 particles, the cloud's average speed is within about 0.05 of the truth after 80 steps, and 80% of the belief is near the robot. The old filter, which assumes 1 m, has lost it by then: 21%.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
particles = N draws from the initial belief;  weights = 1/N each

for each new observation:
    for each particle:                               # predict
        particle = simulate motion model once
    for each particle:                               # update
        weight *= P(observation | particle)
    evidence *= sum of weights
    weights /= sum of weights

    ESS = 1 / sum(weights^2)
    if ESS < N / 2:                                  # resample
        particles = N draws from particles, with probability = weight
        weights = 1/N each

    estimate = weighted summary of the particles
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Particle filters: track a hidden, moving state with a cloud of weighted guesses, updated as each reading arrives."""
import numpy as np

LOOP = 40.0                                  # the corridor is a 40 m loop
DOORS = np.array([4.0, 10.0, 25.0])
MOVE, MOVE_NOISE = 1.0, 0.25                 # each step the robot drives about 1 m


def door_probability(x: np.ndarray) -> np.ndarray:
    """Chance that the sensor says 'door' at position x: 95% right at a door, 5% far from one."""
    gap = np.abs(x[..., None] - DOORS)
    nearest = np.minimum(gap, LOOP - gap).min(axis=-1)
    return 0.05 + 0.9 * np.exp(-0.5 * (nearest / 0.7) ** 2)


def likelihood(saw_door: bool, x: np.ndarray) -> np.ndarray:
    """How probable the reading is at each candidate position."""
    p = door_probability(x)
    return p if saw_door else 1 - p


def simulate(steps: int, start: float, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """The real robot: its true positions and the noisy readings it gets."""
    positions = (start + np.cumsum(MOVE + MOVE_NOISE * rng.normal(size=steps))) % LOOP
    return positions, rng.random(steps) < door_probability(positions)


def grid_filter(readings: np.ndarray, cells: int = 800) -> tuple[np.ndarray, np.ndarray, float]:
    """The exact answer for one dimension: a belief over 800 small cells, moved, blurred and reweighted."""
    centres = (np.arange(cells) + 0.5) * LOOP / cells
    width = LOOP / cells
    reach = round(5 * MOVE_NOISE / width)                                         # the blur reaches 5 spreads to each side
    offsets = np.arange(-reach, reach + 1)
    kernel = np.exp(-0.5 * (offsets * width / MOVE_NOISE) ** 2)
    kernel /= kernel.sum()
    belief = np.full(cells, 1 / cells)
    history, log_evidence = [], 0.0
    for saw_door in readings:
        moved = np.roll(belief, int(round(MOVE / width)))                         # predict: shift by the commanded move
        belief = sum(k * np.roll(moved, int(o)) for k, o in zip(kernel, offsets))  # and blur by the motion noise
        belief = belief * likelihood(saw_door, centres)                           # update: reweight by the reading
        log_evidence += np.log(belief.sum())
        belief /= belief.sum()
        history.append(belief)
    return centres, np.array(history), log_evidence


def systematic_resample(weights: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Indices of the survivors: one evenly spaced comb through the cumulative weights."""
    n = len(weights)
    points = (rng.random() + np.arange(n)) / n
    return np.minimum(np.searchsorted(np.cumsum(weights), points), n - 1)


def particle_filter(readings: np.ndarray, n: int, rng: np.random.Generator, threshold: float = 0.5):
    """Bootstrap particle filter. Resamples when the ESS falls below threshold * n (0 = never, above 1 = always)."""
    x = rng.uniform(0, LOOP, size=n)                       # no idea where the robot is
    w = np.full(n, 1 / n)
    history, ess_history, log_evidence = [], [], 0.0
    for saw_door in readings:
        x = (x + MOVE + MOVE_NOISE * rng.normal(size=n)) % LOOP  # predict: move every particle as the robot might have moved
        w = w * likelihood(saw_door, x)                     # update: reweight by how well each explains the reading
        log_evidence += np.log(w.sum())
        w = w / w.sum()
        ess = 1 / np.sum(w**2)
        ess_history.append(ess)
        history.append((x.copy(), w.copy()))
        if ess < threshold * n:                             # too few particles carry the weight: breed from the good ones
            x = x[systematic_resample(w, rng)]
            w = np.full(n, 1 / n)
    return history, np.array(ess_history), log_evidence


def mass_near(position: float, x: np.ndarray, w: np.ndarray, within: float = 2.0) -> float:
    """Share of the belief lying within 2 m of a position, on the loop."""
    gap = np.abs(x - position)
    return float(w[np.minimum(gap, LOOP - gap) < within].sum())


def main() -> None:
    rng = np.random.default_rng(3)

    truth, readings = simulate(40, 1.0, rng)
    print("readings (D = door, . = wall):", "".join("D" if r else "." for r in readings))
    centres, exact, exact_evidence = grid_filter(readings)

    history, ess, evidence = particle_filter(readings, 2_000, rng)
    print("\nstep  true position  reading   belief within 2 m of the robot    particles carrying")
    print("                                   exact      2,000 particles      the weight (ESS)")
    for t in (0, 2, 3, 8, 9, 19, 23, 24, 39):
        x, w = history[t]
        print(f"{t + 1:4d}  {truth[t]:10.1f}     {'door' if readings[t] else 'wall'}      {mass_near(truth[t], centres, exact[t]):6.3f}      {mass_near(truth[t], x, w):8.3f}          {ess[t]:10.0f}")
    print(f"log probability of the whole reading sequence: exact {exact_evidence:.3f}, particle estimate {evidence:.3f}")

    _, ess_never, _ = particle_filter(readings, 2_000, rng, threshold=0)
    print("\nwithout resampling, ESS after 1, 5, 10, 20, 40 steps:", " ".join(f"{ess_never[t]:.0f}" for t in (0, 4, 9, 19, 39)))

    print("\nparticles   average error in the final belief   runs that lost the robot (of 200)")
    final_exact = mass_near(truth[-1], centres, exact[-1])
    for n in (20, 100, 500, 2_500):
        finals = np.array([mass_near(truth[-1], *particle_filter(readings, n, rng)[0][-1]) for _ in range(200)])
        print(f"{n:9,d}   {np.mean(np.abs(finals - final_exact)):18.3f}   {np.sum(finals < 0.5):20d}")

    print("\n500 particles: average error in the final belief over 200 runs")
    for label, threshold in (("never resample", 0.0), ("resample when ESS < n/2", 0.5), ("resample every step", 1.1)):
        finals = np.array([mass_near(truth[-1], *particle_filter(readings, 500, rng, threshold)[0][-1]) for _ in range(200)])
        print(f"  {label:24s} {np.mean(np.abs(finals - final_exact)):.3f}")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Robot localisation.** Monte Carlo localisation, a particle filter over position and heading against a map, was first demonstrated on museum tour-guide robots in the late 1990s and has been the standard method for indoor mobile robots since. It is the default localiser in the ROS robotics software, and map-based localisation in early self-driving cars used the same idea.
- **Tracking.** Following aircraft, ships and missiles from radar and sonar, the application the 1993 paper was written for, and following people and objects through video.
- **Navigation.** Fusing GPS, inertial sensors and map constraints in phones and vehicles, especially where GPS drops out and the belief becomes multi-peaked, as in street canyons and indoors.
- **Epidemiology and ecology.** Fitting models of disease spread to case counts, where the true number of infections is a hidden state. Particle filters supply the likelihood that makes the fitting possible.
- **Economics and finance.** Estimating hidden volatility and the unobserved state of an economy in models too nonlinear for the Kalman filter.
- **Language models.** Constrained and steered generation by sequential Monte Carlo, as in Step 8.

### The papers

{% include paper.html id="gordon-1993" %}

{% include paper.html id="loula-2025" %}

## Limits

- **Dimension.** As the state and the observation grow, the weights after each update concentrate on fewer particles, and the number needed grows exponentially. Plain particle filters are used with a handful of state variables, and weather-scale problems use other methods.
- **Fixed unknowns.** A constant of the model, such as the sensor's error rate, has no motion noise. After resampling, its diversity is never restored. Estimating constants needs extra machinery, such as Metropolis moves or a particle filter nested inside a Markov chain.
- **The past is thin.** Repeated resampling means all current particles descend from very few ancestors. Estimates of where the robot *was* many steps ago are based on almost no distinct samples.
- **Cost per step is fixed and real.** Every particle is moved and weighed at every step, and thousands of particles at high rates is a real computational load on a small robot.
- **Model error.** The filter trusts its motion and sensor models. If real slips are larger than modelled, or the sensor fails in an unmodelled way, the filter becomes confidently wrong.

## Check yourself

<details class="check">
<summary>What are the three steps of a particle filter, and what does each do to the particles?</summary>
<p>Predict: move every particle through the motion model with its own random noise, so the cloud shifts and spreads. Update: multiply each particle's weight by the probability of the new reading at that particle. Resample: draw a new population in proportion to weight and reset the weights, so effort concentrates on plausible hypotheses.</p>
</details>

<details class="check">
<summary>Four particles have weights 0.7, 0.1, 0.1, 0.1. What is the effective sample size, and would the usual rule resample?</summary>
<p>ESS = 1 / (0.49 + 0.01 + 0.01 + 0.01) = 1 / 0.52 ≈ 1.9. That is below half of 4, so yes.</p>
</details>

<details class="check">
<summary>Why must each particle receive its own random motion error at the predict step?</summary>
<p>Each particle is a separate guess about what happened, including what the unknown error was. Independent errors make the cloud spread to cover the possibilities, and they separate the identical copies that resampling creates. With a shared error the copies stay identical and the population collapses.</p>
</details>

<details class="check">
<summary>After the first "door" reading the belief has three peaks. Why can a Kalman filter not represent this?</summary>
<p>A Kalman filter's belief is always a single bell curve, described by a mean and a variance. It has no way to express "one of three separate places". A set of particles can sit in three clusters.</p>
</details>

<details class="check">
<summary>A particle filter with 50 particles reports a tight cluster 12 m from the robot's true position and stays there. What happened, and what would help?</summary>
<p>Particle deprivation: at some point no particle near the truth survived, and resampling has since only been copying wrong hypotheses. More particles, extra noise after resampling, or a small share of random particles injected each step would allow it to recover.</p>
</details>

<details class="check">
<summary>In sequential Monte Carlo steering of a language model, what plays the role of the particles, the motion model and the sensor reading?</summary>
<p>The particles are partial outputs. The motion model is the language model extending each by a token. The reading is the constraint check, which sets each partial output's weight, after which resampling drops failing ones and duplicates promising ones.</p>
</details>
