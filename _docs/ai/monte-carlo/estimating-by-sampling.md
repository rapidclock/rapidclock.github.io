---
title: "Estimating by Sampling"
description: "The whole of Monte Carlo in its plainest form: when a quantity is too tangled to calculate, run the random process many times and average what happens. Estimate a probability, an expected value, an area and an integral, then answer a real engineering question no formula covers."
level: Beginner
time: 20 min
math: true
prereqs:
  - /ai/math/probability/
  - /ai/math/spread-and-estimates/
  - /ai/math/continuous-distributions/
next:
  - /ai/monte-carlo/error-and-sample-size/
papers:
  - metropolis-1949
  - eckhardt-1987
---

## The problem

In 1946 the mathematician Stanislaw Ulam was recovering from an illness and passing the time with a card game, Canfield solitaire. A question occurred to him: what is the chance that a game laid out with 52 cards comes out successfully?

He tried to calculate it. A shuffled deck has 52! orderings, a number with 68 digits, and whether a given ordering wins depends on a long chain of forced moves with no pattern to exploit. After, in his words, "a lot of time trying to estimate them by pure combinatorial calculations", he wondered whether a more practical method might be to lay the game out a hundred times and count the wins.

That is the whole idea. It sounds too simple to be a method. But Ulam had spent the last part of the war at Los Alamos and was about to return there, and at Los Alamos the same shape of problem was everywhere: a neutron travels through a block of material, and at each collision it scatters, is absorbed, or splits an atom, each with a known probability. Nobody could write down a formula for how many neutrons would come out the far side. Anyone could follow one neutron with dice. He described the idea to John von Neumann, who saw that the new electronic computers could follow thousands of them.

You have your own versions of this problem. A request passes through retries and timeouts: how often does it take more than two seconds? A project has forty tasks with uncertain durations: when will it finish? A model's benchmark score moved by a point: is that real? Each has many random parts tangled together by ordinary logic (an `if`, a `max`, a loop), and no formula you would want to derive.

So the question for this page: **how do you get a trustworthy number out of a process that is too tangled to calculate, using nothing but the ability to run it?**

## Building the idea

### Step 1: Start where you can check the answer

Before trusting a method on a problem with no known answer, try it on one that has one.

Throw two dice. What is the chance the total is 10 or more? You can count this exactly: of the 36 equally likely pairs, six qualify (4+6, 5+5, 6+4, 5+6, 6+5, 6+6), so the answer is 6/36 = 1/6 ≈ 0.1667.

Now pretend you cannot count, and do what Ulam proposed. Throw the dice many times and record the share of throws in which the total was 10 or more.

```text
      100 throws: sum >= 10 in 0.2400 of them (exact 1/6 = 0.1667)
   10,000 throws: sum >= 10 in 0.1648 of them (exact 1/6 = 0.1667)
1,000,000 throws: sum >= 10 in 0.1667 of them (exact 1/6 = 0.1667)
```

With 100 throws the estimate is 0.24, well off. With 10,000 it is 0.165. With a million it agrees with the exact answer to four decimal places.

The share of trials in which something happens approaches its probability as the number of trials grows. This is the **law of large numbers**, and it is what "probability 1/6" *means*: do it over and over and it happens a sixth of the time. Estimating a quantity this way, by running a random experiment many times and averaging the results, is the **Monte Carlo method**.

### Step 2: A probability is an average of 0s and 1s

Look at what the program did. For each throw it wrote down 1 if the total was 10 or more and 0 if not. The share of 1s is the average of that list.

That reframing makes the method general. Nothing requires the number written down for each trial to be 0 or 1. Write down *any* number computed from the trial and average it, and you estimate that number's expected value ([Probability](/ai/math/probability/), Step 5).

What is the average of the larger of two dice? The exact answer takes a little care to count: 161/36 ≈ 4.472. By sampling it takes one line: throw two dice, write down the larger, average.

```text
average of the larger die: 4.472 (exact 161/36 = 4.472)
```

So here is the recipe, in four steps. Every page in this section is a variation on it.

1. **Write the quantity you want as an average** of some number computed from a random trial.
2. **Draw** the random inputs for one trial.
3. **Compute** the number for that trial. This step can be any program at all.
4. **Repeat and average.**

The collection of trials is called a **sample**, each trial is a **draw**, and the average is a **Monte Carlo estimate**. The whole rule that turns a sample into the estimate (here: compute each trial's number, then average) is the **estimator**.

### Step 3: An area is a probability in disguise

Throw a dart at a square board so that every point is equally likely to be hit. The chance of landing inside a shape drawn on the board is the share of the board the shape covers. Turn that around: **the share of darts landing inside, times the board's area, estimates the shape's area.**

Draw a quarter circle of radius 1 in the corner of a 1 × 1 square. Its area is π/4. A dart at position (x, y) is inside if x² + y² ≤ 1. So four times the share of darts inside estimates π.

```text
      100 darts: pi is about 3.2400 (error 0.0984)
   10,000 darts: pi is about 3.1348 (error 0.0068)
1,000,000 darts: pi is about 3.1438 (error 0.0022)
```

Nobody computes π this way. It is the standard first example because the answer is known and the picture is clear. The same three lines estimate the area, or the volume, of any shape for which you can answer one question: is this point inside? That question is usually easy even when the area is hopeless. Metropolis and Ulam's 1949 paper uses a region in twenty-dimensional space as its example.

### Step 4: An integral is an average height

[Distributions as Curves](/ai/math/continuous-distributions/) found the area under a curve by adding thin strips, and the program there confirmed that 68.27% of a bell curve lies within one spread of its centre. There is a second way to get that area.

The area under a curve between −1 and 1 is the curve's *average height* over that stretch, times the stretch's width of 2. An average is something we can estimate: pick a million x values at random between −1 and 1, evaluate the curve at each, and average.

```text
area under the bell curve from -1 to 1: 0.6827 (by thin strips: 0.6827)
```

The same 0.6827. In symbols, for x drawn uniformly between a and b:

$$\int_a^b f(x)\,dx = (b - a) \times \mathbb{E}[f(x)] \approx (b - a) \times \frac{1}{n}\sum_{i=1}^{n} f(x_i)$$

This connects the two halves of the subject. Probabilities, expected values, areas, volumes and integrals are all the same kind of object, an average, and the same recipe estimates every one of them. When a paper says it "computes an intractable integral by Monte Carlo", it means: it wrote the integral as an expected value and averaged samples.

For one variable, thin strips are better: more accurate for less work. Sampling earns its place when there are many variables at once, which the [next page](/ai/monte-carlo/error-and-sample-size/) shows with numbers.

### Step 5: A real question

Now a problem where the recipe is the practical way to an answer.

A service answers requests with a latency that is lognormal: the median is 0.3 seconds, with a long tail, so about one request in fifteen takes more than a second. The client gives up on an attempt after 1 second, waits 0.1 seconds, and tries again, up to three attempts. Your service-level objective says a caller must have an answer within 2 seconds.

How often is that met? What are the average and the 99th percentile of the time to an answer? And how much extra load do the retries create?

You could derive the first number by hand with some care. The 99th percentile is harder. And the moment someone changes the design, you would start again. So write the system as a function that simulates n requests, and read the answers off the results.

A colleague then proposes a different design, **hedging**: if there is no answer after 0.5 seconds, send a second copy of the request and take whichever answers first. Is that better? Changing the model takes five lines.

```text
policy       mean    P50    P99  P99.9  within 2 s  attempts
retries     0.413  0.300  1.785  2.753      0.9944     1.070
hedging     0.364  0.299  1.101  1.591      0.9998     1.261
```

Read the two rows against each other.

- Both designs answer within 2 seconds almost always, but hedging misses the target in 2 requests per 10,000 against 56.
- The median is the same, 0.3 seconds. Most requests never notice either mechanism.
- The tails differ enormously. With retries the P99 is 1.79 seconds, because a request that times out has already lost 1.1 seconds. With hedging it is 1.10.
- Hedging costs more: 1.26 attempts per request against 1.07. That is 18% more load on the service, the price of the better tail.

None of those numbers came from a formula. Each came from running a short model a million times, which took a fraction of a second. And the model is plainly readable: an engineer can check it against the real client code line by line, which is not true of a page of algebra.

This is what Monte Carlo is for. The dice and the darts were practice.

### Step 6: The answer is itself random

Run the same estimate again with different random draws and you get a slightly different answer. That is not a bug, but it does mean a Monte Carlo result is never just a number.

```text
ten runs of   1,000 requests: lowest 0.9910, highest 0.9980, range 0.0070
ten runs of 100,000 requests: lowest 0.9939, highest 0.9945, range 0.0006
```

Ten runs of 1,000 requests each gave answers from 0.9910 to 0.9980, a range of 0.007. Ten runs of 100,000 requests each varied by 0.0006. A hundred times the work bought about a tenth of the wobble.

Two things follow. First, the estimate gets better with more samples, but slowly, and the pattern is the 1/√n you met in [Averages, Spread and Estimates](/ai/math/spread-and-estimates/). Second, **every Monte Carlo number needs an error bar**, and a result reported without one cannot be judged. How to compute that error bar from a single run, and how many samples a given accuracy needs, is the next page.

### Step 7: When to reach for it, and when not to

Monte Carlo is a method of last resort that turns out to be the first resort surprisingly often.

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Many uncertain inputs at once: tens, hundreds, thousands
- Logic between inputs and output that algebra handles badly: `if`, `max`, loops, queues, retries
- You can simulate one case easily but cannot enumerate all cases
- Two or three correct digits are enough
- The design keeps changing, and you want to change the model in minutes

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- A formula exists, or the cases can simply be listed (two dice have 36)
- One or two smooth variables: thin strips are far more accurate
- You need six or more correct digits
- The event of interest is very rare, one in a million: plain sampling almost never sees it
- You cannot say what distribution the inputs follow: the output will be precise and wrong

</div>
</div>

Later pages remove some of the entries on the right. [Importance Sampling](/ai/monte-carlo/importance-sampling/) handles rare events, and [Quasi-Monte Carlo](/ai/monte-carlo/quasi-monte-carlo/) and [Variance Reduction](/ai/monte-carlo/variance-reduction/) buy more digits. The last entry never goes away.

A note on the name. Nicholas Metropolis, a colleague of Ulam and von Neumann, suggested it, after the casino in Monaco. It is used in two ways. In this section, "Monte Carlo" means estimating a quantity by random sampling. In algorithms courses, a **Monte Carlo algorithm** is any randomised algorithm that runs for a fixed time and has a small chance of a wrong answer (a randomised primality test, for instance), as opposed to a **Las Vegas algorithm**, which is always right but takes a random amount of time (randomised quicksort). The two meanings share an ancestor and little else.

## What people get wrong

- **"Monte Carlo is a specific algorithm."** It is a way of turning a calculation into an averaging problem. The algorithms are the many techniques for drawing the samples well.
- **"It gives an approximate answer, so it is sloppy."** It gives an answer with a known, measurable error, which is more than most hand calculations offer. The sloppiness comes from reporting it without the error.
- **"More samples will fix it."** More samples shrink the random error. They do nothing for a wrong model: simulate a million requests with the wrong latency distribution and you have a very precise wrong answer.
- **"Random means unrepeatable."** Fix the random generator's seed and the run repeats exactly, which is how you debug it ([Where Random Numbers Come From](/ai/monte-carlo/random-numbers/)).
- **"Simulation is for when you cannot do the maths."** It is also for checking the maths. A formula and a simulation that agree are each far more believable than either alone.
- **"The average is the answer."** Often the answer is a percentile, or the chance of crossing a line. The same samples give all of them, and Step 5's most useful number was not a mean.

## Try it yourself

{% include viz.html type="mc-darts" %}

Random points are thrown into the box on the left. The plot on the right follows the estimate as throws accumulate, on an axis where each tick is ten times the last.

1. Press **Throw 1** several times and watch the estimate lurch. With five darts, π might be 2.4 or 4.0.
2. Press **Throw 100**, then **Throw 10,000**. The amber line closes in on the dashed line, with wobbles.
3. Press **Throw 10,000** nine more times, to about 100,000 throws. How many correct digits do you have? (With seed 1 the estimate ends at 3.1424: three digits. At about 40,000 throws it shows 3.1416, and the next throws lose it again. That was luck. The typical error at 100,000 throws is 0.005.)
4. Change **Seed** to 2 and press **Clear**, then throw 10,000. The path is different and ends close to the same place.
5. Choose **Area under the bell curve** and repeat. The same procedure, a different question about "inside".

## Build it by hand

**What you will have at the end.** An 80-line program that estimates a probability, an expected value, π and an integral, then models a request with retries and one with hedging and reads the service-level numbers off a million simulated requests.

**Before you start.** [NumPy for This Track](/ai/math/numpy/) (random draws and boolean masks), and lognormal times from [Distributions as Curves](/ai/math/continuous-distributions/).

### Build 1: The estimator

```python
def estimate(outcomes: np.ndarray) -> float:
    """A Monte Carlo estimate is the average of one number per trial."""
    return float(np.mean(outcomes))
```

One line, and deliberately so. Everything else in the program is about producing the `outcomes`: one number per trial. `np.mean` of a true/false array counts `True` as 1, so the same function estimates probabilities.

### Build 2: Dice, where the answer is known

```python
rng = np.random.default_rng(0)

# 1. A probability is the average of 0s and 1s. Two dice: how often is the sum 10 or more?
for n in (100, 10_000, 1_000_000):
    dice = rng.integers(1, 7, size=(n, 2))
    hit = dice.sum(axis=1) >= 10
    print(f"{n:>9,} throws: sum >= 10 in {estimate(hit):.4f} of them (exact 1/6 = {1 / 6:.4f})")
```

`rng` is the random number generator for all the builds. Starting it with seed 0 gives you the same numbers as on this page. `rng.integers(1, 7, size=(n, 2))` throws n pairs of dice at once: n rows, two columns, values 1 to 6 (the upper limit is excluded). Summing along `axis=1` gives each pair's total, and `>= 10` turns it into the 0-or-1 outcome.

```python
# 2. An expected value is the average of any number computed from each trial.
dice = rng.integers(1, 7, size=(1_000_000, 2))
print(f"average of the larger die: {estimate(dice.max(axis=1)):.3f} (exact 161/36 = {161 / 36:.3f})")
```

The same dice, a different number per trial: `max(axis=1)` is the larger die of each pair.

### Build 3: An area and an integral

```python
# 3. An area is a probability: the share of random points that land inside.
for n in (100, 10_000, 1_000_000):
    x, y = rng.random(n), rng.random(n)
    inside = x**2 + y**2 <= 1.0
    print(f"{n:>9,} darts: pi is about {4 * estimate(inside):.4f} (error {abs(4 * estimate(inside) - np.pi):.4f})")
```

`rng.random(n)` draws n numbers uniformly between 0 and 1. A point is inside the quarter circle when its distance from the corner is at most 1.

```python
def bell(x: np.ndarray) -> np.ndarray:
    return np.exp(-(x**2) / 2) / np.sqrt(2 * np.pi)
```

```python
# 4. An integral is an average height times a width.
x = rng.uniform(-1, 1, 1_000_000)
print(f"area under the bell curve from -1 to 1: {2 * estimate(bell(x)):.4f} (by thin strips: 0.6827)")
```

No inside-or-outside test here. Each trial's number is the curve's height at a random x, and the average height times the width is the area.

### Build 4: A request with retries

```python
def with_retries(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Time to an answer, in seconds, for n requests: give up on an attempt after 1 s, wait 0.1 s, try again (3 attempts)."""
    total = np.zeros(n)
    attempts = np.zeros(n)
    waiting = np.ones(n, dtype=bool)
    for _ in range(3):
        latency = rng.lognormal(mean=np.log(0.3), sigma=0.8, size=n)
        answered = waiting & (latency <= 1.0)
        timed_out = waiting & (latency > 1.0)
        attempts[waiting] += 1
        total[answered] += latency[answered]
        total[timed_out] += 1.0 + 0.1
        waiting = timed_out
    total[waiting] = np.inf                    # all three attempts timed out
    return total, attempts
```

All n requests are simulated side by side, one attempt per loop pass. `waiting` marks the requests that have no answer yet. In each pass, those whose latency is under the limit are `answered` and add that latency to their total. The rest `timed_out`: they add the full second plus the 0.1-second pause, and stay in `waiting` for the next pass. A request that fails three times gets a time of infinity, so that it counts as missing any deadline.

### Build 5: The alternative design

```python
def with_hedging(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Send a second copy if there is no answer after 0.5 s, and take whichever answers first."""
    first = rng.lognormal(mean=np.log(0.3), sigma=0.8, size=n)
    second = 0.5 + rng.lognormal(mean=np.log(0.3), sigma=0.8, size=n)
    hedged = first > 0.5
    return np.where(hedged, np.minimum(first, second), first), 1.0 + hedged
```

Hedging needs no loop. The second copy starts at 0.5 seconds, so it finishes at `0.5 + its own latency`, and the caller gets the earlier of the two. `np.where(hedged, a, b)` picks `a` where the condition holds and `b` elsewhere. The second return value is the number of attempts: 1, plus 1 where a hedge was sent.

### Build 6: Ask the questions

```python
# 5. A question nobody wants to derive a formula for: how long until a request is answered?
n = 1_000_000
print(f"{'policy':10s} {'mean':>6s} {'P50':>6s} {'P99':>6s} {'P99.9':>6s} {'within 2 s':>11s} {'attempts':>9s}")
for name, policy in (("retries", with_retries), ("hedging", with_hedging)):
    seconds, tries = policy(n, rng)
    answered = np.isfinite(seconds)
    p50, p99, p999 = np.quantile(seconds, [0.5, 0.99, 0.999])
    print(f"{name:10s} {seconds[answered].mean():6.3f} {p50:6.3f} {p99:6.3f} {p999:6.3f} {estimate(seconds <= 2.0):11.4f} {tries.mean():9.3f}")
```

Each policy returns a million times. The mean is taken over answered requests; the percentiles and the within-2-seconds share use all of them.

```python
# 6. The answer is itself random: ten runs of the same estimate.
for n in (1_000, 100_000):
    runs = [estimate(with_retries(n, rng)[0] <= 2.0) for _ in range(10)]
    print(f"ten runs of {n:>7,} requests: lowest {min(runs):.4f}, highest {max(runs):.4f}, range {max(runs) - min(runs):.4f}")
```

The same estimate, ten times over at two sample sizes, to see how much it moves.

### Check it

Run the complete program. It prints:

```text
      100 throws: sum >= 10 in 0.2400 of them (exact 1/6 = 0.1667)
   10,000 throws: sum >= 10 in 0.1648 of them (exact 1/6 = 0.1667)
1,000,000 throws: sum >= 10 in 0.1667 of them (exact 1/6 = 0.1667)
average of the larger die: 4.472 (exact 161/36 = 4.472)
      100 darts: pi is about 3.2400 (error 0.0984)
   10,000 darts: pi is about 3.1348 (error 0.0068)
1,000,000 darts: pi is about 3.1438 (error 0.0022)
area under the bell curve from -1 to 1: 0.6827 (by thin strips: 0.6827)
policy       mean    P50    P99  P99.9  within 2 s  attempts
retries     0.413  0.300  1.785  2.753      0.9944     1.070
hedging     0.364  0.299  1.101  1.591      0.9998     1.261
ten runs of   1,000 requests: lowest 0.9910, highest 0.9980, range 0.0070
ten runs of 100,000 requests: lowest 0.9939, highest 0.9945, range 0.0006
```

- The first eight lines all have exact answers beside them, and every estimate converges on its answer. That is the evidence that the machinery works.
- The retries row can be checked too: the share within 2 seconds is 0.99439 by a hand calculation, and the simulation says 0.9944.
- The last two lines: a hundred times the samples, about a tenth of the range.

**Break it on purpose.** In `with_retries`, change `total[timed_out] += 1.0 + 0.1` to `total[timed_out] += 0.1`, as if a timed-out attempt cost only the pause. The retries row becomes:

```text
retries     0.343  0.289  0.956  1.048      0.9997     1.070
```

Every number still looks reasonable, and retries now beat hedging on the P99. The model is wrong and nothing in the output says so. A simulation's errors are silent, which is why Step 1 mattered: check the model on a case you can verify, here the 0.9944, before believing it on one you cannot.

### Take it further

1. **Your turn.** Three people each pick a number from 1 to 10 at random. Estimate the chance that at least two pick the same number, then work it out exactly. *Answer: 1 − (10 × 9 × 8) / 1000 = 0.28.*
2. Estimate the volume of a ball of radius 1 in three dimensions by throwing points into the cube from −1 to 1. *The exact value is 4π/3 ≈ 4.189.*
3. Add a third policy to Step 5: hedge at 0.2 seconds. *P99 about 0.94 seconds, 1.69 attempts per request.* Plot the P99 against the attempts per request for hedging delays from 0.1 to 1.0 seconds. Where would you set it? *The P99 rises from 0.89 to 1.39 seconds, the attempts fall from 1.92 to 1.07. A delay of 1.0 seconds already beats the retries: as many attempts, and a P99 of 1.39 against 1.79 seconds, because the slow first attempt may still answer.*
4. Estimate the average distance between two random points in a unit square. *About 0.5214.* Then try a unit cube. *About 0.6617.*
5. Simulate the birthday problem: how many people must be in a room before the chance of a shared birthday passes 50%? *23. The chance is 0.507, and 0.476 with 22 people.*

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
monte_carlo(trial, n):
    total = 0
    repeat n times:
        inputs  = draw the random inputs for one trial
        total  += trial(inputs)        # any number computed from them
    return total / n

probability of an event:   trial returns 1 if it happened, else 0
expected value:            trial returns the value
area of a shape:           trial returns 1 if a random point of the box
                           is inside; multiply the result by the box's area
integral of f from a to b: trial returns f(random x in [a, b]);
                           multiply the result by (b - a)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Monte Carlo in its plainest form: run the random thing many times and average."""
import numpy as np

def estimate(outcomes: np.ndarray) -> float:
    """A Monte Carlo estimate is the average of one number per trial."""
    return float(np.mean(outcomes))


def bell(x: np.ndarray) -> np.ndarray:
    return np.exp(-(x**2) / 2) / np.sqrt(2 * np.pi)


def with_retries(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Time to an answer, in seconds, for n requests: give up on an attempt after 1 s, wait 0.1 s, try again (3 attempts)."""
    total = np.zeros(n)
    attempts = np.zeros(n)
    waiting = np.ones(n, dtype=bool)
    for _ in range(3):
        latency = rng.lognormal(mean=np.log(0.3), sigma=0.8, size=n)
        answered = waiting & (latency <= 1.0)
        timed_out = waiting & (latency > 1.0)
        attempts[waiting] += 1
        total[answered] += latency[answered]
        total[timed_out] += 1.0 + 0.1
        waiting = timed_out
    total[waiting] = np.inf                    # all three attempts timed out
    return total, attempts


def with_hedging(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Send a second copy if there is no answer after 0.5 s, and take whichever answers first."""
    first = rng.lognormal(mean=np.log(0.3), sigma=0.8, size=n)
    second = 0.5 + rng.lognormal(mean=np.log(0.3), sigma=0.8, size=n)
    hedged = first > 0.5
    return np.where(hedged, np.minimum(first, second), first), 1.0 + hedged


def main() -> None:
    rng = np.random.default_rng(0)

    # 1. A probability is the average of 0s and 1s. Two dice: how often is the sum 10 or more?
    for n in (100, 10_000, 1_000_000):
        dice = rng.integers(1, 7, size=(n, 2))
        hit = dice.sum(axis=1) >= 10
        print(f"{n:>9,} throws: sum >= 10 in {estimate(hit):.4f} of them (exact 1/6 = {1 / 6:.4f})")

    # 2. An expected value is the average of any number computed from each trial.
    dice = rng.integers(1, 7, size=(1_000_000, 2))
    print(f"average of the larger die: {estimate(dice.max(axis=1)):.3f} (exact 161/36 = {161 / 36:.3f})")

    # 3. An area is a probability: the share of random points that land inside.
    for n in (100, 10_000, 1_000_000):
        x, y = rng.random(n), rng.random(n)
        inside = x**2 + y**2 <= 1.0
        print(f"{n:>9,} darts: pi is about {4 * estimate(inside):.4f} (error {abs(4 * estimate(inside) - np.pi):.4f})")

    # 4. An integral is an average height times a width.
    x = rng.uniform(-1, 1, 1_000_000)
    print(f"area under the bell curve from -1 to 1: {2 * estimate(bell(x)):.4f} (by thin strips: 0.6827)")

    # 5. A question nobody wants to derive a formula for: how long until a request is answered?
    n = 1_000_000
    print(f"{'policy':10s} {'mean':>6s} {'P50':>6s} {'P99':>6s} {'P99.9':>6s} {'within 2 s':>11s} {'attempts':>9s}")
    for name, policy in (("retries", with_retries), ("hedging", with_hedging)):
        seconds, tries = policy(n, rng)
        answered = np.isfinite(seconds)
        p50, p99, p999 = np.quantile(seconds, [0.5, 0.99, 0.999])
        print(f"{name:10s} {seconds[answered].mean():6.3f} {p50:6.3f} {p99:6.3f} {p999:6.3f} {estimate(seconds <= 2.0):11.4f} {tries.mean():9.3f}")

    # 6. The answer is itself random: ten runs of the same estimate.
    for n in (1_000, 100_000):
        runs = [estimate(with_retries(n, rng)[0] <= 2.0) for _ in range(10)]
        print(f"ten runs of {n:>7,} requests: lowest {min(runs):.4f}, highest {max(runs):.4f}, range {max(runs) - min(runs):.4f}")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Nuclear and particle physics**, where it began. Codes such as MCNP and Geant4 follow individual particles through matter; they design reactors and radiation shielding, plan radiotherapy doses, and simulate the detectors at CERN.
- **Finance.** A derivative's price is an expected value over many possible futures, and a bank's risk figure is a percentile of simulated losses ([Project: Pricing an Option](/ai/monte-carlo/project-option-pricing/)).
- **Film and game rendering.** A pixel's colour is an integral over every path light could take to the camera. Path tracers estimate it by following random paths, which is why a render is grainy until enough samples have been averaged.
- **Engineering and planning.** Schedules, costs, capacity and reliability, each with dozens of uncertain inputs ([Simulating a System](/ai/monte-carlo/simulating-systems/)).
- **Forecasting.** Weather services run an ensemble of simulations from slightly different starting conditions, and "70% chance of rain" is roughly the share of runs in which it rained. Election forecasters simulate the election tens of thousands of times.
- **Machine learning.** A mini-batch gradient is a Monte Carlo estimate of the full gradient. A language model's output is a sample, and running it several times and voting is a Monte Carlo estimate of its most likely answer ([Reasoning Models](/ai/frontier/reasoning-models/)).

### The papers

The first is the paper that named the method. The second is the best account of how it came about, written forty years later with access to the original letters.

{% include paper.html id="metropolis-1949" %}

{% include paper.html id="eckhardt-1987" %}

## Limits

- **Slow convergence.** The error falls like 1/√n: a hundred times the work for one more digit. Much of this section is about getting more out of each sample.
- **Garbage in, garbage out.** The estimate is exact, in the limit, for the model you wrote. It says nothing about whether the model matches reality. Input distributions are usually the weakest part.
- **Rare events are invisible.** If something happens once in a million trials, ten thousand trials will report that it never happens.
- **Averages can be untrustworthy.** For heavy-tailed quantities the estimate settles very slowly and its error bar is wrong ([Distributions as Curves](/ai/math/continuous-distributions/), Step 7), and for the heaviest tails the mean does not exist at all.
- **The model here is kinder than a real service.** It treats a retry's latency as independent of the first attempt's, and assumes the extra attempts do not slow the service. A slow first attempt often means a slow server, so real retries do somewhat worse than this.
- **It needs randomness you can trust.** A flawed random number generator has quietly spoiled real research ([Where Random Numbers Come From](/ai/monte-carlo/random-numbers/)).

## Check yourself

<details class="check">
<summary>You want the probability that a shuffled deck has an ace on top. Why would Monte Carlo be a poor choice?</summary>
<p>The answer is 4/52 by counting. Sampling would give 0.077 plus or minus an error, at far greater cost, for a number you can write down exactly. Use Monte Carlo when counting or a formula is out of reach.</p>
</details>

<details class="check">
<summary>A simulation of 10,000 trials reports that an alarm condition "never occurs". What can you conclude?</summary>
<p>Only that it is uncommon: probably rarer than about 3 in 10,000 (the "rule of three"). It may well happen once in a million trials, which this run could not have seen.</p>
</details>

<details class="check">
<summary>You throw 1,000 darts at the unit square and 600 land under a curve drawn inside it. What is your estimate of the area under the curve? What if the box had been 2 wide and 3 high?</summary>
<p>0.6 × 1 = 0.6 for the unit square. For the larger box, 0.6 × 6 = 3.6: the share inside times the area of the box.</p>
</details>

<details class="check">
<summary>Write "the average waiting time of customers who waited more than five minutes" as a Monte Carlo estimate. What is tricky about it?</summary>
<p>Simulate customers, keep only those who waited over five minutes, and average their waits. It is a ratio of two averages (total long waits over number of long waits), and only the trials that pass the condition contribute, so the effective sample is much smaller than the number of trials.</p>
</details>

<details class="check">
<summary>In Step 5, why is the median the same for both policies while the P99 differs so much?</summary>
<p>Half of all requests answer within 0.3 seconds on the first attempt, before either mechanism does anything. The policies differ only in what happens to slow requests, so they differ only in the tail.</p>
</details>

<details class="check">
<summary>Your simulation and a colleague's formula disagree by 30%. What do you do?</summary>
<p>Find the simplest case both should handle and compare there. One of the two is wrong, or they answer slightly different questions. Do not average them, and do not assume the formula is right because it looks more rigorous.</p>
</details>
