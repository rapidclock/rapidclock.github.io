---
title: "Simulated Annealing"
description: "Improving a solution one small change at a time gets stuck at the first arrangement no small change can fix. Simulated annealing is the Metropolis sampler with a temperature that falls: it accepts some changes for the worse early on, and fewer as it cools. Build it for route planning, check it against known answers, and compare it honestly with simply restarting."
level: Intermediate
time: 25 min
math: true
prereqs:
  - /ai/monte-carlo/metropolis-hastings/
  - /ai/math/exponentials-and-logarithms/
next:
  - /ai/monte-carlo/monte-carlo-tree-search/
papers:
  - kirkpatrick-1983
---

## The problem

A van must visit 59 customers and return to the depot. In what order?

With the depot these are 60 stops, and the number of possible orders is 59!/2, about 7 × 10⁷⁹. No computer will try them all. And this is not a contrived puzzle. The same structure, choose the best arrangement from an astronomically large set, is the daily business of engineering: placing a million components on a chip, assigning jobs to machines, packing virtual machines onto servers, building a timetable.

The obvious practical method is to start with any order and improve it. Look for a small change that shortens the route. Make it. Repeat until no small change helps.

That works, up to a point. Run it on 60 random cities from 200 different starting orders:

```text
60 cities, greedy descent from 200 random tours: best 5.921, median 6.535, worst 7.224; 199 different end points
```

Two hundred runs ended at 199 different routes, ranging from 5.92 to 7.22. Each of those is a route that no single small change can improve, a **local minimum**, and nearly all of them are mediocre. The method has no way to know, and no way out: escaping would mean first making the route *worse*.

So the question for this page: **how can a search accept changes for the worse, enough to escape poor solutions, and still finish at a good one?**

## Building the idea

### Step 1: A search space, a cost, and a move

Three ingredients define any problem of this kind.

- A **state**: one candidate solution. Here, an order in which to visit the cities.
- A **cost**: the number to make small. Here, the route's total length. (Physicists call it the energy.)
- A **move**: a small change that turns one state into a neighbouring one.

The move matters most. For routes the standard one is to pick a stretch of the tour and **reverse it**. If the tour is A B C D E F and you reverse C D E, you get A B E D C F. Only two roads change: B–C and E–F are replaced by B–E and C–F. So the change in length can be computed from four distances, without re-measuring the whole route. When a route crosses over itself, reversing the stretch between the crossing roads uncrosses it, which is why this move is so effective.

Improving with this move until nothing helps is **greedy descent**, also called hill climbing or local search.

Before trusting any optimiser, test it where the answer is known. With 9 cities there are only 40,320 orders that start from the first city, few enough to check every one. (Each round trip appears twice in that count, once in each direction, so there are 20,160 different routes.)

```text
9 cities, all 40,320 orders checked: shortest 2.8030, average 4.5704
greedy descent from 500 random tours reached the shortest in 76%; annealing (20,000 moves) ended at 2.8030
```

Even here, greedy descent finds the true shortest route from only 76% of starting points. And 9 cities is tiny.

### Step 2: Borrow the Metropolis rule

You have already built a procedure that sometimes moves to worse states. [Metropolis-Hastings](/ai/monte-carlo/metropolis-hastings/) accepts every move to higher probability and accepts a move to lower probability with a chance equal to the ratio of the two.

To use it, turn costs into probabilities. Give each state a weight that falls off exponentially with its cost:

$$\text{weight}(s) = e^{-\text{cost}(s)/T}$$

T is a positive number called the **temperature**. This is the Boltzmann distribution of physics, and it is the target the 1953 Metropolis paper was written for. With it, the Metropolis rule for a move that changes the cost by Δ becomes:

- if Δ ≤ 0 (the route gets shorter), accept
- if Δ > 0 (longer), accept with probability e^(−Δ/T)

The plain ratio is the right rule because the reversal move is symmetric: the same two cut points undo a reversal, and they are as likely to be drawn from the new tour as from the old. (With a lopsided move the rule would need the correction from [Metropolis-Hastings](/ai/monte-carlo/metropolis-hastings/).)

The temperature sets how tolerant the search is. A move that lengthens the route by 0.1 is accepted with probability e^(−0.1/T): 90% of the time at T = 1, 37% at T = 0.1, and 0.005% at T = 0.01.

Run the sampler at several fixed temperatures. Every run starts from a random route, so the average leaves out the first fifth of the moves, the burn-in you met on the Metropolis-Hastings page.

```text
60 cities, fixed temperature, 100,000 moves
temperature   average length (after the first fifth)   best seen
      1.000                                    28.47       21.53
      0.100                                    11.20        8.75
      0.030                                     6.39        6.05
      0.010                                     6.29        6.19
      0.001                                     6.73        6.73
```

At T = 1 nearly everything is accepted. The walk wanders among essentially random routes, with an average length of 28. It explores everything and settles nowhere.

At T = 0.001 almost nothing uphill is accepted. This is greedy descent, and it sticks in a local minimum near 6.7. Its average and the best it ever saw are the same number, because once stuck it never moves again.

In between, at T = 0.03, the walk spends its time among quite good routes and still moves freely among them. But it never settles on one: its average is 6.39 although it visited a route of 6.05, because it keeps accepting small steps backwards.

A hot walk explores and cannot commit. A cold walk commits and cannot explore. No single temperature does both.

### Step 3: Cool it

So change the temperature during the run. Start hot, when exploring matters. Lower it gradually. End cold, when the search should settle into the best place it has found. This is **simulated annealing**, published by Kirkpatrick, Gelatt and Vecchi at IBM in 1983.

The name comes from metalworking. A metal cooled suddenly freezes with its atoms in disorder and is brittle. Cooled slowly, annealed, its atoms have time to find a regular, low-energy arrangement. The simulated version cools a route instead of a metal.

Why should slow cooling find good solutions and not merely different ones? At each temperature the walk is a Metropolis sampler for the Boltzmann distribution, which favours low costs. At high temperature that distribution is broad, and the walk settles the *coarse* features of the solution: which region of the map is visited before which. A mistake at that scale costs a lot, so it is the first kind of move to be refused as the temperature falls. Finer features are decided at lower temperatures, each while the walk can still move among the alternatives at that scale. The solution is built from the large scale down, with the chance to repair errors at each scale before it freezes.

The usual **cooling schedule** multiplies the temperature by a constant slightly below 1 at every step, so that it falls smoothly from a starting value to a final one over the planned number of moves.

Test it where the answer is known. Forty cities evenly spaced on a circle, visited at first in a random order: the shortest tour goes round the circle, and its length is exact.

```text
40 cities on a circle: known shortest tour 6.2767; annealing ended at 6.2767; a random tour is about 52.3
```

From a random tour of length about 52, annealing reaches 6.2767, the known optimum to four decimal places. This tests the program, not the idea. On a circle the only route without a crossing is the shortest one, so there is no poor local minimum to escape from, and greedy descent gets there too, from every start. The idea is tested next.

### Step 4: Is it better than restarting?

An honest test needs a strong competitor at equal cost. The natural one is greedy descent restarted from fresh random routes, keeping the best result, and stopped at exactly the same number of evaluated moves, in the middle of a descent if need be.

It also needs repetition. Both methods are random, so one run of each proves nothing. Each cell below is the average of 40 runs, followed by its standard error from [How Wrong Is the Estimate?](/ai/monte-carlo/error-and-sample-size/). Two averages that differ by less than two or three standard errors have not been shown to differ.

```text
60 random cities, equal budgets, 40 runs each: average best length, with its standard error
   budget   greedy with restarts       annealing
   30,000      6.232 +/- 0.029        6.224 +/- 0.040
  100,000      6.048 +/- 0.014        5.996 +/- 0.012
  300,000      5.982 +/- 0.007        5.965 +/- 0.007
200 cities, 1,000,000 evaluations, 6 runs: greedy 11.63 +/- 0.06, annealing 11.20 +/- 0.05; one greedy descent costs about 118,206 evaluations
```

Read this table carefully, because it does not say what advertisements for the method say.

With a small budget there is nothing between them: 6.23 against 6.22, a gap far inside the standard errors. Annealing forced through its whole schedule in 30,000 moves is cooled too fast to gain anything over simple restarts.

With more time annealing pulls ahead, modestly. At 100,000 moves it is ahead by 0.05, about three standard errors of the difference. At 300,000 the lead is 0.017, under two standard errors, which is a hint and not a finding. On 60 cities the honest summary is that annealing is at best about 1% better. (With 400 runs in each cell the lead is 0.4% at both of the larger budgets.)

On 200 cities the gap is clear: 11.20 against 11.63, about 4%, and over five times the standard error of the difference. One greedy descent on 200 cities costs over 100,000 evaluations, so the whole budget buys about eight of them, against about thirty-five at the largest budget on 60 cities, and there are far more local minima to draw from. A handful of draws from a much larger pool of mostly mediocre minima does not find a good one.

The pattern is general. **Restarting helps when good local minima are common enough to hit by chance.** As problems grow, the number of local minima explodes and almost all are mediocre. Annealing gets better with scale because it does not start again: it improves one solution at every scale in turn. For small problems, try the simple thing first.

One caution about fairness in annealing's favour. Its schedule was chosen by trying a few on this very map, in the next step, and the 200-city run uses a different one, also chosen by trial. Greedy descent has nothing to tune. A comparison in which only one side was tuned flatters that side a little.

### Step 5: Choosing the schedule

```text
a typical uphill move on a random tour adds 0.41; at temperature 0.3 a move of that size is accepted 25% of the time, at 1.6, 77%
100,000 moves, different schedules (average of 20, with its standard error)
  far too cold throughout     6.542 +/- 0.077
  start hot, stop hot         7.169 +/- 0.060
  start cool, end cold        6.300 +/- 0.054
  start warm (0.3), end cold  5.996 +/- 0.019
  start hot (1.6), end cold   6.072 +/- 0.034
  start very hot, end cold    6.059 +/- 0.029
```

The ways of choosing the two temperatures badly are in this table, beside two that work. (The third mistake, cooling too fast, is the first row of the table in Step 4.)

- **Too cold throughout** (6.54): greedy descent. Stuck.
- **Stop while still hot** (7.17): the walk never settles. The table shows the best route it passed on the way. The one on which it stopped is longer still, about 7.6. Always finish cold.
- **Start cool** (6.30): the large-scale structure is frozen at once, in whatever form the random start gave it.
- **Start warm or hot** (6.00 and 6.07): the two good rows. The first line of the output explains the two starting temperatures. A typical uphill move on a random route adds 0.41. At T = 0.3 a move of that size is accepted a quarter of the time, and at T = 1.6 over three quarters of the time, close to the 80% that most textbooks recommend for the start. Here the cooler start did slightly better, by about two standard errors, because it wastes less of a short run.
- **Start far too hot** (6.06): not wrong, only wasteful. A third of the run is spent at temperatures where the walk is shuffling at random, leaving less time for the range that matters.

Between a sensible start and a start a hundred times hotter, the result moves by about 1%. Between finishing cold and finishing hot, it moves by 20%. The end of the schedule matters far more than the beginning.

Practical rules, in place of theory:

1. **Starting temperature:** high enough that a typical uphill move is accepted somewhere between a quarter and 80% of the time. Measure the typical size of an uphill Δ on a few hundred random moves. A temperature equal to that size accepts such a move 37% of the time, and four times that size accepts it 78% of the time. When in doubt start hotter: it is safe, and costs only time.
2. **Final temperature:** low enough that almost no uphill move is accepted, so the run ends with a pure descent.
3. **Length:** as long as you can afford. Returns diminish: each doubling of the run buys a smaller improvement than the last.
4. **Keep the best state seen**, not merely the final one.
5. **Make moves cheap.** Computing the cost change from the few things a move touches, instead of recomputing the whole cost, is what makes millions of moves possible.

There is a theorem, due to Geman and Geman (1984): if the temperature falls no faster than a large enough constant divided by the logarithm of the step number, the chance that the walk stands at a global optimum approaches 1 as the steps go on. It is true and of no practical use: such a schedule would take longer than checking every route. In practice simulated annealing is a **heuristic**. It gives good solutions, with no guarantee and no measure of how far from the best they are.

### Step 6: Relatives

**Parallel tempering.** Run several walks at once, each at a different *fixed* temperature, and every so often propose to swap the states of two neighbouring temperatures, accepting by a Metropolis rule. Hot walks explore and hand good discoveries down. Cold walks refine and can escape upward. Unlike annealing, every walk remains a valid sampler of its own distribution. That makes parallel tempering the standard answer to the problem that defeated Metropolis-Hastings, Gibbs sampling and Hamiltonian Monte Carlo alike: a posterior with separated peaks.

**Temperature in generative models.** The temperature setting of a language model is this same T. [Sampling a token](/ai/transformers/sampling/) divides the scores by T before the softmax, which is the Boltzmann formula with cost equal to minus the score. High temperature flattens the distribution, and as T goes to zero the model always takes the top choice: greedy decoding.

**Quantum annealing.** Hardware built to solve the same kind of problem by letting a physical system settle towards a low-energy state. The name comes from this algorithm.

### Step 7: When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- large arrangement problems: ordering, placing, assigning, scheduling
- a cost you can compute but that has no useful slope, or is not even continuous
- a move whose effect on the cost is cheap to compute
- a good answer is wanted and the best answer is not required
- a rugged landscape, where restarts keep landing in poor local minima

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- smooth problems with slopes: gradient methods are far faster
- problems an exact solver can handle: integer programming and constraint solvers return provably best answers at moderate sizes
- small problems, or ones with few local minima: restarts are simpler and as good
- you need a guarantee, or a bound on how far the answer is from the best
- each cost evaluation is expensive: annealing needs hundreds of thousands

</div>
</div>

## What people get wrong

- **"Simulated annealing finds the global optimum."** It may, and on small problems it often does. It is guaranteed only in a limit that takes longer than exhaustive search. In a real run you get a good solution, and nothing tells you whether it is the best.
- **"The cleverness is in the cooling schedule."** A reasonable geometric schedule is nearly always fine. The choice of *move* matters far more: a move that changes the cost smoothly and can be evaluated cheaply is most of the method.
- **"Accepting worse solutions means the result gets worse."** Early on it does. The acceptance of worse moves is what lets the search leave poor regions, and by the end almost none are accepted.
- **"It is a sampler, so the final state is a sample from something useful."** With a falling temperature the chain has no stationary distribution. The output is one optimised state, not a sample. For samples, hold the temperature fixed, or use parallel tempering.
- **"It beats local search."** It beats *one* local search. Against local search with restarts at an equal budget, the margin is often small, and on small problems or small budgets it is nil. Always run that comparison, with enough repeats to put a standard error on it.
- **"Temperature is in the units of the problem, so any value will do."** T is compared with cost changes Δ. A temperature of 1 is scalding if moves change the cost by 0.01 and frozen if they change it by 1,000.

## Try it yourself

{% include viz.html type="annealing-tour" %}

The left panel is the current tour. The right panel plots its length as the run proceeds, with the temperature schedule dashed.

1. Press **Run to the end** and play back the frames. Watch the tangle resolve: first into a rough circuit of the map, then into a tour with no crossings.
2. Press **Start over**, choose **Greedy** and run to the end. Compare the final length with annealing's. Look for places where the tour is clearly poor and no single reversal would fix it. (With seed 2 greedy ends at 6.30 and annealing at 6.20.)
3. Choose **Stay hot** and run to the end. What does the tour look like, and what does the length curve do? (A tangle, about 14 long, more than twice as long as a good tour. The curve falls at once and then goes up and down around that height to the end.)
4. Choose **40 on a circle** with the annealing schedule. Does it reach the dashed line? Try **Start cool** and **Greedy** on the same cities. (All three reach it, with every seed. On a circle the only tour without a crossing is the shortest one, so no poor tour can hold them.)
5. With 60 random cities, compare annealing and greedy over five different seeds, and press **Start over** after typing each one. How often does greedy win? (Seldom: with 14 of the first 200 seeds. But here it gets a single descent and then stands still. Step 4 gives it restarts, and most of the lead is gone.)

## Build it by hand

**What you will have at the end.** A route-length function, a reversal move with a four-distance cost update, greedy descent with restarts, simulated annealing, a brute-force check on 9 cities, an exact check on a circle, and an equal-budget comparison.

**Before you start.** The Metropolis acceptance rule from [Metropolis-Hastings](/ai/monte-carlo/metropolis-hastings/).

### Build 1: Cost and move

```python
import itertools
import math

import numpy as np


def distances(points: np.ndarray) -> list[list[float]]:
    """Table of straight-line distances between every pair of cities."""
    gap = points[:, None, :] - points[None, :, :]
    return np.sqrt((gap**2).sum(axis=2)).tolist()


def tour_length(dist: list[list[float]], order: list[int]) -> float:
    """Length of the round trip that visits the cities in this order and returns to the start."""
    return sum(dist[order[k - 1]][order[k]] for k in range(len(order)))
```

The distance table is converted to plain Python lists, which are faster than NumPy arrays for looking up one number at a time. `order[k - 1]` with k = 0 is the last city, which closes the loop.

```python
def reversal_change(dist: list[list[float]], order: list[int], i: int, j: int) -> float:
    """Change in length if the stretch order[i+1 .. j] is reversed. Only two roads change."""
    a, b = order[i], order[i + 1]
    c, d = order[j], order[(j + 1) % len(order)]
    return dist[a][c] + dist[b][d] - dist[a][b] - dist[c][d]


def cut_points(n: int, u: float, v: float) -> tuple[int, int]:
    """Two cut points i < j, at least two apart, from a pair of uniform numbers."""
    i = int(u * (n - 2))
    return i, min(i + 2 + int(v * (n - i - 2)), n - 1)
```

Reversing the stretch between positions i + 1 and j removes the roads a–b and c–d and adds a–c and b–d. Everything inside the stretch is travelled in the opposite direction at the same length.

### Build 2: Greedy descent

```python
def descend(dist: list[list[float]], order: list[int], limit: float = math.inf) -> tuple[list[int], int]:
    """Greedy descent: keep applying any reversal that shortens the tour until none does, or until `limit` evaluations
    have been spent. Returns the tour and the work."""
    n, order, evaluations, improved = len(order), order[:], 0, True
    while improved:
        improved = False
        for i in range(n - 2):
            for j in range(i + 2, n):
                if evaluations >= limit:
                    return order, evaluations
                evaluations += 1
                if reversal_change(dist, order, i, j) < -1e-12:
                    order[i + 1 : j + 1] = order[i + 1 : j + 1][::-1]
                    improved = True
    return order, evaluations


def restarts(dist: list[list[float]], budget: int, rng: np.random.Generator) -> float:
    """Greedy descent from fresh random tours until the budget of evaluations is spent. Returns the best length."""
    best, spent = math.inf, 0
    while spent < budget:
        order, used = descend(dist, rng.permutation(len(dist)).tolist(), budget - spent)
        spent += used                                    # the last descent is cut off when the budget runs out
        best = min(best, tour_length(dist, order))
    return best
```

`descend` sweeps over every pair of cut points and applies any reversal that shortens the tour, until a whole sweep finds none. The tour it returns is a local minimum for this move. `limit` lets `restarts` cut the last descent off the moment the budget is used up, so that greedy descent and annealing are charged exactly the same number of evaluations. Without it the last descent always runs to its end, and at the smallest budget greedy quietly gets a seventh more work than annealing on average, and in some runs half as much again.

### Build 3: Annealing

```python
def anneal(dist: list[list[float]], t_start: float, t_end: float, budget: int, rng: np.random.Generator, fixed: bool = False):
    """Metropolis over tours with reversal moves. The temperature falls geometrically from t_start to t_end."""
    n = len(dist)
    order = rng.permutation(n).tolist()
    length = tour_length(dist, order)
    best, total = length, 0.0
    cooling = 1.0 if fixed else (t_end / t_start) ** (1 / budget)
    temperature = t_start
    settled = budget // 5                                # the average leaves out the first fifth, as burn-in
    for step, (u, v, coin) in enumerate(rng.random((budget, 3)).tolist()):
        i, j = cut_points(n, u, v)
        change = reversal_change(dist, order, i, j)
        if change <= 0 or coin < math.exp(-change / temperature):                # Metropolis acceptance
            order[i + 1 : j + 1] = order[i + 1 : j + 1][::-1]
            length += change
            best = min(best, length)
        if step >= settled:
            total += length
        temperature *= cooling
    return best, length, total / (budget - settled)
```

`cooling` is the constant factor that takes the temperature from `t_start` to `t_end` in exactly `budget` steps. The acceptance line is the Metropolis rule. `length += change` keeps the route's length up to date without re-measuring. `settled` marks the end of the first fifth of the run, which the average leaves out as burn-in.

The function returns lengths, which is all that the comparisons need. The van needs the route. To get it, write `if length < best: best, best_order = length, order[:]` in place of the line with `min`, start with `best_order = order[:]`, and return `best_order` too. The `[:]` matters: without a copy the saved route goes on changing with the walk. `best` improves only about 200 times in a run, so the copies cost nothing.

### Build 4: Test and compare

```python
rng = np.random.default_rng(1)

small = rng.random((9, 2))
dist = distances(small)
lengths = [tour_length(dist, [0, *rest]) for rest in itertools.permutations(range(1, 9))]
optimum = min(lengths)
print(f"9 cities, all {len(lengths):,d} orders checked: shortest {optimum:.4f}, average {np.mean(lengths):.4f}")
ends = [tour_length(dist, descend(dist, rng.permutation(9).tolist())[0]) for _ in range(500)]
print(f"greedy descent from 500 random tours reached the shortest in {np.mean(np.isclose(ends, optimum)):.0%}; annealing (20,000 moves) ended at {anneal(dist, 0.3, 0.001, 20_000, rng)[1]:.4f}")
```

```python
cities = rng.random((60, 2))
dist = distances(cities)
ends = sorted(tour_length(dist, descend(dist, rng.permutation(60).tolist())[0]) for _ in range(200))
print(f"\n60 cities, greedy descent from 200 random tours: best {ends[0]:.3f}, median {ends[100]:.3f}, worst {ends[-1]:.3f}; {len(set(np.round(ends, 6)))} different end points")
print("\n60 cities, fixed temperature, 100,000 moves")
print("temperature   average length (after the first fifth)   best seen")
for temperature in (1.0, 0.1, 0.03, 0.01, 0.001):
    best, _, average = anneal(dist, temperature, temperature, 100_000, rng, fixed=True)
    print(f"{temperature:11.3f}   {average:38.2f}   {best:9.2f}")
```

```python
angles = np.linspace(0, 2 * np.pi, 40, endpoint=False)
circle = distances(np.column_stack([np.cos(angles), np.sin(angles)]))
perimeter = 40 * 2 * math.sin(math.pi / 40)
best, final, _ = anneal(circle, 1.0, 0.001, 200_000, rng)
print(f"\n40 cities on a circle: known shortest tour {perimeter:.4f}; annealing ended at {final:.4f}; a random tour is about {np.mean([tour_length(circle, rng.permutation(40).tolist()) for _ in range(200)]):.1f}")
```

Forty points on a circle of radius 1 are each 2 sin(π/40) from their neighbours, which gives the exact shortest tour.

```python
standard_error = lambda values: np.std(values, ddof=1) / math.sqrt(len(values))
print("\n60 random cities, equal budgets, 40 runs each: average best length, with its standard error")
print("   budget   greedy with restarts       annealing")
for budget in (30_000, 100_000, 300_000):
    greedy = [restarts(dist, budget, rng) for _ in range(40)]
    cooled = [anneal(dist, 0.3, 0.001, budget, rng)[0] for _ in range(40)]
    print(f"{budget:9,d}   {np.mean(greedy):8.3f} +/- {standard_error(greedy):.3f}     {np.mean(cooled):8.3f} +/- {standard_error(cooled):.3f}")
```

```python
large = distances(rng.random((200, 2)))
greedy = [restarts(large, 1_000_000, rng) for _ in range(6)]
cooled = [anneal(large, 0.1, 0.0005, 1_000_000, rng)[0] for _ in range(6)]
one_descent = descend(large, rng.permutation(200).tolist())[1]
print(f"200 cities, 1,000,000 evaluations, 6 runs: greedy {np.mean(greedy):.2f} +/- {standard_error(greedy):.2f}, annealing {np.mean(cooled):.2f} +/- {standard_error(cooled):.2f}; one greedy descent costs about {one_descent:,d} evaluations")
```

```python
uphill = [change for change in (reversal_change(dist, order, *cut_points(60, u, v)) for order in [rng.permutation(60).tolist()] for u, v in rng.random((5_000, 2)).tolist()) if change > 0]
print(f"\na typical uphill move on a random tour adds {np.mean(uphill):.2f}; at temperature 0.3 a move of that size is accepted {math.exp(-np.mean(uphill) / 0.3):.0%} of the time, at 1.6, {math.exp(-np.mean(uphill) / 1.6):.0%}")
print("100,000 moves, different schedules (average of 20, with its standard error)")
for label, t_start, t_end in (("far too cold throughout", 0.0005, 0.0005), ("start hot, stop hot", 1.0, 0.05), ("start cool, end cold", 0.02, 0.001), ("start warm (0.3), end cold", 0.3, 0.001), ("start hot (1.6), end cold", 1.6, 0.001), ("start very hot, end cold", 30.0, 0.001)):
    results = [anneal(dist, t_start, t_end, 100_000, rng)[0] for _ in range(20)]
    print(f"  {label:27s} {np.mean(results):.3f} +/- {standard_error(results):.3f}")
```

### Check it

Run the complete program. It prints:

```text
9 cities, all 40,320 orders checked: shortest 2.8030, average 4.5704
greedy descent from 500 random tours reached the shortest in 76%; annealing (20,000 moves) ended at 2.8030

60 cities, greedy descent from 200 random tours: best 5.921, median 6.535, worst 7.224; 199 different end points

60 cities, fixed temperature, 100,000 moves
temperature   average length (after the first fifth)   best seen
      1.000                                    28.47       21.53
      0.100                                    11.20        8.75
      0.030                                     6.39        6.05
      0.010                                     6.29        6.19
      0.001                                     6.73        6.73

40 cities on a circle: known shortest tour 6.2767; annealing ended at 6.2767; a random tour is about 52.3

60 random cities, equal budgets, 40 runs each: average best length, with its standard error
   budget   greedy with restarts       annealing
   30,000      6.232 +/- 0.029        6.224 +/- 0.040
  100,000      6.048 +/- 0.014        5.996 +/- 0.012
  300,000      5.982 +/- 0.007        5.965 +/- 0.007
200 cities, 1,000,000 evaluations, 6 runs: greedy 11.63 +/- 0.06, annealing 11.20 +/- 0.05; one greedy descent costs about 118,206 evaluations

a typical uphill move on a random tour adds 0.41; at temperature 0.3 a move of that size is accepted 25% of the time, at 1.6, 77%
100,000 moves, different schedules (average of 20, with its standard error)
  far too cold throughout     6.542 +/- 0.077
  start hot, stop hot         7.169 +/- 0.060
  start cool, end cold        6.300 +/- 0.054
  start warm (0.3), end cold  5.996 +/- 0.019
  start hot (1.6), end cold   6.072 +/- 0.034
  start very hot, end cold    6.059 +/- 0.029
```

- On 9 cities annealing ends at the brute-force optimum, 2.8030.
- On the circle it ends at the exact perimeter, 6.2767.
- At a fixed temperature the average length falls as the temperature does, until the coldest setting, where it rises again because the walk is stuck.

**Break it on purpose.** In `anneal`, multiply by the temperature where the rule divides: change `math.exp(-change / temperature)` to `math.exp(-change * temperature)`. At T = 1 the two are identical, so the run starts normally. But as the temperature falls, the acceptance probability for an uphill move now *rises* towards 1. The walk gets hotter as it is told to cool. The first symptom is on the second line of output, where the 9-city run now ends at 4.5899 instead of the optimum 2.8030. The 40-city circle run ends at a length of 54.4 instead of 6.28, a random tour, and the best tour seen at any point was 29.0 (`best`, which the program does not print). Nothing crashes. A temperature that is used the wrong way round is a common bug. A problem with a known answer exposes it at once. So does the comparison with greedy descent, which now wins by 6.2 to 24.8.

### Take it further

1. **Your turn.** You must assign 200 batch jobs to 20 machines so that the busiest machine finishes as early as possible. Each job has a known duration. Define a state, a cost and a move for simulated annealing, and say how to compute the cost change cheaply. *Answer: a state is a list giving each job's machine. The cost is the largest total duration on any machine. A move reassigns one job to a different machine, or swaps two jobs between machines. Keep each machine's running total: a move changes two totals, so the new cost is found by updating those two and taking the maximum of twenty numbers, without touching the other jobs. In practice a smoother cost, such as the sum of the squared machine totals, guides the search better: most single moves leave the maximum unchanged, so the walk gets no signal from them, while almost every move changes the sum of squares.*
2. Add a second move, "take one city out and insert it elsewhere", chosen half the time. Does the combination beat reversal alone at equal budgets? (Yes, by 1% at 30,000 moves and by 0.4% at 300,000: 5.94 against 5.96 on the page's map. It takes some hundred runs to see it.)
3. Set the starting temperature automatically: sample 500 random moves, take the average uphill change, and choose T so that such a move is accepted 80% of the time. (T = −0.41 / ln 0.8 = 1.8 on the 60 cities. 100,000 moves then end at about 6.05, like the row "start hot".)
4. Implement parallel tempering with 8 temperatures on the 60-city problem and compare it with annealing at the same total number of moves. (With temperatures from 0.01 to 0.05, and swaps proposed after every 100 moves of each walk, it is a little behind at 100,000 moves, 6.05 against 6.03, and ahead at 300,000, 5.94 against 5.96. A ladder from 0.002 to 0.3 is too coarse for 8 walks: about one swap in twenty is accepted.)
5. Use `anneal` with `fixed=True` at T = 0.03 as a *sampler*, record the tour length every 100 moves, and estimate the autocorrelation time with the tools from [Is the Chain Working?](/ai/monte-carlo/mcmc-diagnostics/). (About 65 records, which is 6,500 moves. Even 1,000,000 moves are worth only about 120 independent routes.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
state = random starting solution
T = T_start
repeat for the planned number of moves:
    propose a small random change to the state
    delta = cost(changed) - cost(state)          # computed from what the move touches
    if delta <= 0 or random() < exp(-delta / T):
        state = changed
        remember it if it is the best so far
    T = T * cooling                              # cooling slightly below 1

return the best state seen

T_start: a typical uphill move accepted with 25% to 80%
T_end:   almost none accepted
always compare against greedy descent with restarts at the same budget
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Simulated annealing: a Metropolis walk over solutions whose temperature falls, so that it ends in a deep minimum."""
import itertools
import math

import numpy as np


def distances(points: np.ndarray) -> list[list[float]]:
    """Table of straight-line distances between every pair of cities."""
    gap = points[:, None, :] - points[None, :, :]
    return np.sqrt((gap**2).sum(axis=2)).tolist()


def tour_length(dist: list[list[float]], order: list[int]) -> float:
    """Length of the round trip that visits the cities in this order and returns to the start."""
    return sum(dist[order[k - 1]][order[k]] for k in range(len(order)))


def reversal_change(dist: list[list[float]], order: list[int], i: int, j: int) -> float:
    """Change in length if the stretch order[i+1 .. j] is reversed. Only two roads change."""
    a, b = order[i], order[i + 1]
    c, d = order[j], order[(j + 1) % len(order)]
    return dist[a][c] + dist[b][d] - dist[a][b] - dist[c][d]


def cut_points(n: int, u: float, v: float) -> tuple[int, int]:
    """Two cut points i < j, at least two apart, from a pair of uniform numbers."""
    i = int(u * (n - 2))
    return i, min(i + 2 + int(v * (n - i - 2)), n - 1)


def descend(dist: list[list[float]], order: list[int], limit: float = math.inf) -> tuple[list[int], int]:
    """Greedy descent: keep applying any reversal that shortens the tour until none does, or until `limit` evaluations
    have been spent. Returns the tour and the work."""
    n, order, evaluations, improved = len(order), order[:], 0, True
    while improved:
        improved = False
        for i in range(n - 2):
            for j in range(i + 2, n):
                if evaluations >= limit:
                    return order, evaluations
                evaluations += 1
                if reversal_change(dist, order, i, j) < -1e-12:
                    order[i + 1 : j + 1] = order[i + 1 : j + 1][::-1]
                    improved = True
    return order, evaluations


def restarts(dist: list[list[float]], budget: int, rng: np.random.Generator) -> float:
    """Greedy descent from fresh random tours until the budget of evaluations is spent. Returns the best length."""
    best, spent = math.inf, 0
    while spent < budget:
        order, used = descend(dist, rng.permutation(len(dist)).tolist(), budget - spent)
        spent += used                                    # the last descent is cut off when the budget runs out
        best = min(best, tour_length(dist, order))
    return best


def anneal(dist: list[list[float]], t_start: float, t_end: float, budget: int, rng: np.random.Generator, fixed: bool = False):
    """Metropolis over tours with reversal moves. The temperature falls geometrically from t_start to t_end."""
    n = len(dist)
    order = rng.permutation(n).tolist()
    length = tour_length(dist, order)
    best, total = length, 0.0
    cooling = 1.0 if fixed else (t_end / t_start) ** (1 / budget)
    temperature = t_start
    settled = budget // 5                                # the average leaves out the first fifth, as burn-in
    for step, (u, v, coin) in enumerate(rng.random((budget, 3)).tolist()):
        i, j = cut_points(n, u, v)
        change = reversal_change(dist, order, i, j)
        if change <= 0 or coin < math.exp(-change / temperature):                # Metropolis acceptance
            order[i + 1 : j + 1] = order[i + 1 : j + 1][::-1]
            length += change
            best = min(best, length)
        if step >= settled:
            total += length
        temperature *= cooling
    return best, length, total / (budget - settled)


def main() -> None:
    rng = np.random.default_rng(1)

    small = rng.random((9, 2))
    dist = distances(small)
    lengths = [tour_length(dist, [0, *rest]) for rest in itertools.permutations(range(1, 9))]
    optimum = min(lengths)
    print(f"9 cities, all {len(lengths):,d} orders checked: shortest {optimum:.4f}, average {np.mean(lengths):.4f}")
    ends = [tour_length(dist, descend(dist, rng.permutation(9).tolist())[0]) for _ in range(500)]
    print(f"greedy descent from 500 random tours reached the shortest in {np.mean(np.isclose(ends, optimum)):.0%}; annealing (20,000 moves) ended at {anneal(dist, 0.3, 0.001, 20_000, rng)[1]:.4f}")

    cities = rng.random((60, 2))
    dist = distances(cities)
    ends = sorted(tour_length(dist, descend(dist, rng.permutation(60).tolist())[0]) for _ in range(200))
    print(f"\n60 cities, greedy descent from 200 random tours: best {ends[0]:.3f}, median {ends[100]:.3f}, worst {ends[-1]:.3f}; {len(set(np.round(ends, 6)))} different end points")
    print("\n60 cities, fixed temperature, 100,000 moves")
    print("temperature   average length (after the first fifth)   best seen")
    for temperature in (1.0, 0.1, 0.03, 0.01, 0.001):
        best, _, average = anneal(dist, temperature, temperature, 100_000, rng, fixed=True)
        print(f"{temperature:11.3f}   {average:38.2f}   {best:9.2f}")

    angles = np.linspace(0, 2 * np.pi, 40, endpoint=False)
    circle = distances(np.column_stack([np.cos(angles), np.sin(angles)]))
    perimeter = 40 * 2 * math.sin(math.pi / 40)
    best, final, _ = anneal(circle, 1.0, 0.001, 200_000, rng)
    print(f"\n40 cities on a circle: known shortest tour {perimeter:.4f}; annealing ended at {final:.4f}; a random tour is about {np.mean([tour_length(circle, rng.permutation(40).tolist()) for _ in range(200)]):.1f}")

    standard_error = lambda values: np.std(values, ddof=1) / math.sqrt(len(values))
    print("\n60 random cities, equal budgets, 40 runs each: average best length, with its standard error")
    print("   budget   greedy with restarts       annealing")
    for budget in (30_000, 100_000, 300_000):
        greedy = [restarts(dist, budget, rng) for _ in range(40)]
        cooled = [anneal(dist, 0.3, 0.001, budget, rng)[0] for _ in range(40)]
        print(f"{budget:9,d}   {np.mean(greedy):8.3f} +/- {standard_error(greedy):.3f}     {np.mean(cooled):8.3f} +/- {standard_error(cooled):.3f}")

    large = distances(rng.random((200, 2)))
    greedy = [restarts(large, 1_000_000, rng) for _ in range(6)]
    cooled = [anneal(large, 0.1, 0.0005, 1_000_000, rng)[0] for _ in range(6)]
    one_descent = descend(large, rng.permutation(200).tolist())[1]
    print(f"200 cities, 1,000,000 evaluations, 6 runs: greedy {np.mean(greedy):.2f} +/- {standard_error(greedy):.2f}, annealing {np.mean(cooled):.2f} +/- {standard_error(cooled):.2f}; one greedy descent costs about {one_descent:,d} evaluations")

    uphill = [change for change in (reversal_change(dist, order, *cut_points(60, u, v)) for order in [rng.permutation(60).tolist()] for u, v in rng.random((5_000, 2)).tolist()) if change > 0]
    print(f"\na typical uphill move on a random tour adds {np.mean(uphill):.2f}; at temperature 0.3 a move of that size is accepted {math.exp(-np.mean(uphill) / 0.3):.0%} of the time, at 1.6, {math.exp(-np.mean(uphill) / 1.6):.0%}")
    print("100,000 moves, different schedules (average of 20, with its standard error)")
    for label, t_start, t_end in (("far too cold throughout", 0.0005, 0.0005), ("start hot, stop hot", 1.0, 0.05), ("start cool, end cold", 0.02, 0.001), ("start warm (0.3), end cold", 0.3, 0.001), ("start hot (1.6), end cold", 1.6, 0.001), ("start very hot, end cold", 30.0, 0.001)):
        results = [anneal(dist, t_start, t_end, 100_000, rng)[0] for _ in range(20)]
        print(f"  {label:27s} {np.mean(results):.3f} +/- {standard_error(results):.3f}")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Chip design.** The original application. Placement of components by simulated annealing was standard in the industry for decades, and VPR, the widely used open-source tool for field-programmable chips, still places designs with it.
- **Scheduling and routing.** Timetables for universities and sports leagues, crew rosters, vehicle routes and warehouse layouts, usually alongside other local-search methods.
- **Structural biology.** Refining the three-dimensional structure of a protein against X-ray or NMR data by annealing a molecular simulation, a standard step in structure determination since the late 1980s.
- **Compilers and systems.** Stochastic superoptimisers such as STOKE search over short sequences of machine instructions with the same Metropolis acceptance rule. Research query optimisers have used annealing to order large joins, and it is a common baseline for placing virtual machines or jobs on servers.
- **Machine learning.** Hyperparameter and architecture search over discrete choices, and the annealed temperature schedules used when training models with discrete latent choices.
- **Sampling.** With the temperature held or exchanged instead of lowered, the same code is a sampler: parallel tempering is the workhorse for multi-peaked posteriors in physics, chemistry and astronomy.

### The papers

{% include paper.html id="kirkpatrick-1983" %}

## Limits

- **No guarantee and no certificate.** You get a solution and no information about how far it is from optimal. When that matters, use an exact solver, or compute a lower bound separately.
- **Slow.** Good results need hundreds of thousands to billions of cheap moves. If a cost evaluation involves a simulation or a model, annealing is the wrong tool.
- **Problem-specific design.** The state representation, the move, and the fast cost update must be invented for each problem, and they decide the outcome.
- **Constraints are awkward.** Hard constraints must be built into the moves, so that every state is valid, or added to the cost as penalties whose weights need tuning.
- **Specialised methods beat it where they exist.** For route planning itself, purpose-built local-search methods are far better than plain annealing. It is the general-purpose option, valuable when nothing specialised exists.

## Check yourself

<details class="check">
<summary>A move would increase the cost by 2.0. With what probability is it accepted at T = 4, at T = 1 and at T = 0.2?</summary>
<p>e^(−2/4) = e^(−0.5) ≈ 0.61, e^(−2) ≈ 0.14, and e^(−10) ≈ 0.00005.</p>
</details>

<details class="check">
<summary>What is a local minimum, and why can greedy descent not leave one?</summary>
<p>A state that no single move improves. Greedy descent accepts only improvements, and leaving would require first accepting a move that makes the cost worse.</p>
</details>

<details class="check">
<summary>Why is the tour reversal move cheap to evaluate?</summary>
<p>It replaces exactly two roads with two others, and every other road is unchanged. The change in length is two distances added and two subtracted, whatever the size of the tour.</p>
</details>

<details class="check">
<summary>Your annealing run returns a poor answer, and the cost was still jumping up and down at the end. What is wrong?</summary>
<p>The final temperature is too high: uphill moves are still being accepted, so the walk never settled. Lower the final temperature until almost no uphill move is accepted, and return the best state seen instead of the last.</p>
</details>

<details class="check">
<summary>On a problem with 20 items, annealing and greedy descent with restarts give the same answer. On one with 2,000 items annealing is clearly better. Why the difference?</summary>
<p>A small problem has few local minima, and random restarts soon hit the best. A large one has an enormous number, almost all mediocre, and each descent is expensive, so restarts sample only a few of them. Annealing improves one solution at all scales without starting again.</p>
</details>

<details class="check">
<summary>How is the temperature of a language model related to the temperature here?</summary>
<p>It is the same quantity. Token probabilities are proportional to e^(score/T), the Boltzmann formula with cost equal to minus the score. A high T flattens the distribution, and T near zero always picks the highest score, which is greedy decoding.</p>
</details>
