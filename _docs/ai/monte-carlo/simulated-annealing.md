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

A van must visit 60 customers and return to the depot. In what order?

The number of possible orders is 59!/2, about 7 × 10⁷⁹. No computer will try them all. And this is not a contrived puzzle. The same structure, choose the best arrangement from an astronomically large set, is the daily business of engineering: placing a million components on a chip, assigning jobs to machines, packing virtual machines onto servers, building a timetable.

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

Before trusting any optimiser, test it where the answer is known. With 9 cities there are only 40,320 distinct orders, few enough to check every one.

```text
9 cities, all 40,320 tours checked: shortest 2.8030, average 4.5704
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

The temperature sets how tolerant the search is. A move that lengthens the route by 0.1 is accepted with probability e^(−0.1/T): 90% of the time at T = 1, 37% at T = 0.1, and 0.005% at T = 0.01.

Run the sampler at several fixed temperatures.

```text
60 cities, fixed temperature, 100,000 moves
temperature   average length   best seen
      1.000            28.46       21.53
      0.100            11.24        8.75
      0.030             6.57        6.05
      0.010             6.48        6.19
      0.001             6.87        6.73
```

At T = 1 nearly everything is accepted. The walk wanders among essentially random routes, with an average length of 28. It explores everything and settles nowhere.

At T = 0.001 almost nothing uphill is accepted. This is greedy descent, and it sticks in a local minimum near 6.9.

In between, at T = 0.03, the walk spends its time among quite good routes and still moves freely among them. But it never settles on one: its average is 6.57 because it keeps accepting small steps backwards.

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

From a random tour of length about 52, annealing reaches 6.2767, the known optimum to four decimal places.

### Step 4: Is it better than restarting?

An honest test needs a strong competitor at equal cost. The natural one is greedy descent restarted from fresh random routes until the same number of moves has been evaluated, keeping the best result.

```text
60 random cities, equal budgets, 10 runs each (average best length, and the best of the 10)
   budget   greedy with restarts    annealing
   30,000      6.151 (5.975)        6.199 (6.010)
  100,000      6.038 (5.936)        6.002 (5.921)
  300,000      6.002 (5.942)        5.948 (5.921)
200 cities, 1,000,000 evaluations, 3 runs: greedy 11.36, annealing 11.01
```

Read this table carefully, because it does not say what advertisements for the method say.

With a small budget, restarts win: 6.15 against 6.20. Annealing forced through its whole schedule in 30,000 moves is cooled too fast to work.

With more time annealing pulls ahead, modestly: 5.95 against 6.00 at 300,000 moves on 60 cities.

On 200 cities the gap is wider: 11.01 against 11.36, about 3%. A single greedy descent now consumes the whole budget, so there are no restarts to speak of, and one mediocre local minimum is all it finds.

The pattern is general. **Restarting helps when good local minima are common enough to hit by chance.** As problems grow, the number of local minima explodes and almost all are mediocre. Annealing gets better with scale because it does not start again: it improves one solution at every scale in turn. For small problems, try the simple thing first.

### Step 5: Choosing the schedule

```text
100,000 moves, different schedules (average of 10)
  far too cold throughout    6.567
  start hot, stop hot        7.120
  start cool, end cold       6.167
  start hot, end cold        5.959
  start very hot, end cold   6.109
```

Every way of getting the schedule wrong is in this table.

- **Too cold throughout** (6.57): greedy descent. Stuck.
- **Stop while still hot** (7.12): the walk never settles, and the answer is whatever it happened to be visiting. Always finish cold.
- **Start cool** (6.17): the large-scale structure is frozen at once, in whatever form the random start gave it.
- **Start far too hot** (6.11): not wrong, only wasteful. A third of the run is spent at temperatures where the walk is shuffling at random, leaving less time for the range that matters.

Practical rules, in place of theory:

1. **Starting temperature:** high enough that most uphill moves are accepted, around 80%. Measure the typical size of an uphill Δ on a few hundred random moves and set T to several times that.
2. **Final temperature:** low enough that almost no uphill move is accepted, so the run ends with a pure descent.
3. **Length:** as long as you can afford. Returns diminish: each doubling of the run buys a smaller improvement than the last.
4. **Keep the best state seen**, not merely the final one.
5. **Make moves cheap.** Computing the cost change from the few things a move touches, instead of recomputing the whole cost, is what makes millions of moves possible.

There is a theorem, due to Geman and Geman, that annealing finds the global optimum with certainty if the temperature falls no faster than a constant divided by the logarithm of the step number. It is true and of no practical use: such a schedule would take longer than checking every route. In practice simulated annealing is a **heuristic**. It gives good solutions, with no guarantee and no measure of how far from the best they are.

### Step 6: Relatives

**Parallel tempering.** Run several walks at once, each at a different *fixed* temperature, and every so often propose to swap the states of two neighbouring temperatures, accepting by a Metropolis rule. Hot walks explore and hand good discoveries down. Cold walks refine and can escape upward. Unlike annealing, every walk remains a valid sampler of its own distribution. That makes parallel tempering the standard answer to the problem that defeated every sampler in the last six pages: a posterior with separated peaks.

**Temperature in generative models.** The temperature setting of a language model is this same T. [Sampling a token](/ai/transformers/sampling/) divides the scores by T before the softmax, which is the Boltzmann formula with cost equal to minus the score. High temperature flattens the distribution, and as T goes to zero the model always takes the top choice: greedy decoding.

**Quantum annealing.** Hardware built to solve the same kind of problem by letting a physical system settle towards a low-energy state. The name and the problem formulation both come from this algorithm.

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

- **"Simulated annealing finds the global optimum."** Only in a limit that takes longer than exhaustive search. In any real run it finds a good local optimum.
- **"The cleverness is in the cooling schedule."** A reasonable geometric schedule is nearly always fine. The choice of *move* matters far more: a move that changes the cost smoothly and can be evaluated cheaply is most of the method.
- **"Accepting worse solutions means the result gets worse."** Early on it does. The acceptance of worse moves is what lets the search leave poor regions, and by the end almost none are accepted.
- **"It is a sampler, so the final state is a sample from something useful."** With a falling temperature the chain has no stationary distribution. The output is one optimised state, not a sample. For samples, hold the temperature fixed, or use parallel tempering.
- **"It beats local search."** It beats *one* local search. Against local search with restarts at an equal budget, the margin is often small, and on small problems negative. Always run that comparison.
- **"Temperature is in the units of the problem, so any value will do."** T is compared with cost changes Δ. A temperature of 1 is scalding if moves change the cost by 0.01 and frozen if they change it by 1,000.

## Try it yourself

{% include viz.html type="annealing-tour" %}

The left panel is the current tour. The right panel plots its length as the run proceeds, with the temperature schedule dashed.

1. Press **Run to the end** and play back the frames. Watch the tangle resolve: first into a rough circuit of the map, then into a tour with no crossings.
2. Press **Start over**, choose **Greedy** and run to the end. Compare the final length with annealing's. Look for places where the tour is clearly poor and no single reversal would fix it.
3. Choose **Stay hot** and run to the end. What does the tour look like, and what does the length curve do?
4. Choose **40 on a circle** with the annealing schedule. Does it reach the dashed line? Try **Start cool** on the same cities.
5. With 60 random cities, compare annealing and greedy over five different seeds. How often does greedy win?

## Build it by hand

**What you will have at the end.** A route-length function, a reversal move with a four-distance cost update, greedy descent with restarts, simulated annealing, a brute-force check on 9 cities, an exact check on a circle, and an equal-budget comparison.

**Before you start.** The Metropolis acceptance rule from [Metropolis-Hastings](/ai/monte-carlo/metropolis-hastings/).

### Build 1: Cost and move

```python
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
def descend(dist: list[list[float]], order: list[int]) -> tuple[list[int], int]:
    """Greedy descent: keep applying any reversal that shortens the tour until none does. Returns the tour and the work."""
    n, order, evaluations, improved = len(order), order[:], 0, True
    while improved:
        improved = False
        for i in range(n - 2):
            for j in range(i + 2, n):
                evaluations += 1
                if reversal_change(dist, order, i, j) < -1e-12:
                    order[i + 1 : j + 1] = order[i + 1 : j + 1][::-1]
                    improved = True
    return order, evaluations


def restarts(dist: list[list[float]], budget: int, rng: np.random.Generator) -> float:
    """Greedy descent from fresh random tours until the budget of evaluations is spent. Returns the best length."""
    best, spent = math.inf, 0
    while spent < budget:
        order, used = descend(dist, rng.permutation(len(dist)).tolist())
        spent += used
        best = min(best, tour_length(dist, order))
    return best
```

`descend` sweeps over every pair of cut points and applies any reversal that shortens the tour, until a whole sweep finds none. The tour it returns is a local minimum for this move.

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
    for u, v, coin in rng.random((budget, 3)).tolist():
        i, j = cut_points(n, u, v)
        change = reversal_change(dist, order, i, j)
        if change <= 0 or coin < math.exp(-change / temperature):                # Metropolis acceptance
            order[i + 1 : j + 1] = order[i + 1 : j + 1][::-1]
            length += change
            best = min(best, length)
        total += length
        temperature *= cooling
    return best, length, total / budget
```

`cooling` is the constant factor that takes the temperature from `t_start` to `t_end` in exactly `budget` steps. The acceptance line is the Metropolis rule. `length += change` keeps the route's length up to date without re-measuring.

### Build 4: Test and compare

```python
small = rng.random((9, 2))
dist = distances(small)
lengths = [tour_length(dist, [0, *rest]) for rest in itertools.permutations(range(1, 9))]
optimum = min(lengths)
print(f"9 cities, all {len(lengths):,d} tours checked: shortest {optimum:.4f}, average {np.mean(lengths):.4f}")
ends = [tour_length(dist, descend(dist, rng.permutation(9).tolist())[0]) for _ in range(500)]
print(f"greedy descent from 500 random tours reached the shortest in {np.mean(np.isclose(ends, optimum)):.0%}; annealing (20,000 moves) ended at {anneal(dist, 0.3, 0.001, 20_000, rng)[1]:.4f}")
```

```python
cities = rng.random((60, 2))
dist = distances(cities)
ends = sorted(tour_length(dist, descend(dist, rng.permutation(60).tolist())[0]) for _ in range(200))
print(f"\n60 cities, greedy descent from 200 random tours: best {ends[0]:.3f}, median {ends[100]:.3f}, worst {ends[-1]:.3f}; {len(set(np.round(ends, 6)))} different end points")
print("\n60 cities, fixed temperature, 100,000 moves")
print("temperature   average length   best seen")
for temperature in (1.0, 0.1, 0.03, 0.01, 0.001):
    best, _, average = anneal(dist, temperature, temperature, 100_000, rng, fixed=True)
    print(f"{temperature:11.3f}   {average:14.2f}   {best:9.2f}")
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
print("\n60 random cities, equal budgets, 10 runs each (average best length, and the best of the 10)")
print("   budget   greedy with restarts    annealing")
for budget in (30_000, 100_000, 300_000):
    greedy = [restarts(dist, budget, rng) for _ in range(10)]
    cooled = [anneal(dist, 0.3, 0.001, budget, rng)[0] for _ in range(10)]
    print(f"{budget:9,d}   {np.mean(greedy):8.3f} ({min(greedy):.3f})     {np.mean(cooled):8.3f} ({min(cooled):.3f})")
```

```python
large = distances(rng.random((200, 2)))
greedy = [restarts(large, 1_000_000, rng) for _ in range(3)]
cooled = [anneal(large, 0.1, 0.0005, 1_000_000, rng)[0] for _ in range(3)]
print(f"200 cities, 1,000,000 evaluations, 3 runs: greedy {np.mean(greedy):.2f}, annealing {np.mean(cooled):.2f}")
```

```python
print("\n100,000 moves, different schedules (average of 10)")
for label, t_start, t_end in (("far too cold throughout", 0.0005, 0.0005), ("start hot, stop hot", 1.0, 0.05), ("start cool, end cold", 0.02, 0.001), ("start hot, end cold", 0.3, 0.001), ("start very hot, end cold", 30.0, 0.001)):
    print(f"  {label:26s} {np.mean([anneal(dist, t_start, t_end, 100_000, rng)[0] for _ in range(10)]):.3f}")
```

### Check it

Run the complete program. It prints:

```text
9 cities, all 40,320 tours checked: shortest 2.8030, average 4.5704
greedy descent from 500 random tours reached the shortest in 76%; annealing (20,000 moves) ended at 2.8030

60 cities, greedy descent from 200 random tours: best 5.921, median 6.535, worst 7.224; 199 different end points

60 cities, fixed temperature, 100,000 moves
temperature   average length   best seen
      1.000            28.46       21.53
      0.100            11.24        8.75
      0.030             6.57        6.05
      0.010             6.48        6.19
      0.001             6.87        6.73

40 cities on a circle: known shortest tour 6.2767; annealing ended at 6.2767; a random tour is about 52.3

60 random cities, equal budgets, 10 runs each (average best length, and the best of the 10)
   budget   greedy with restarts    annealing
   30,000      6.151 (5.975)        6.199 (6.010)
  100,000      6.038 (5.936)        6.002 (5.921)
  300,000      6.002 (5.942)        5.948 (5.921)
200 cities, 1,000,000 evaluations, 3 runs: greedy 11.36, annealing 11.01

100,000 moves, different schedules (average of 10)
  far too cold throughout    6.567
  start hot, stop hot        7.120
  start cool, end cold       6.167
  start hot, end cold        5.959
  start very hot, end cold   6.109
```

- On 9 cities annealing ends at the brute-force optimum, 2.8030.
- On the circle it ends at the exact perimeter, 6.2767.
- At a fixed temperature the average length falls as the temperature does, until the coldest setting, where it rises again because the walk is stuck.

**Break it on purpose.** In `anneal`, multiply by the temperature where the rule divides: change `math.exp(-change / temperature)` to `math.exp(-change * temperature)`. At T = 1 the two are identical, so the run starts normally. But as the temperature falls, the acceptance probability for an uphill move now *rises* towards 1. The walk gets hotter as it is told to cool. The 40-city circle run ends at a length of 51.1 instead of 6.28, a random tour, and the best tour seen at any point was 27.9. Nothing crashes. A temperature that is used the wrong way round is a common bug, and a problem with a known answer is the only thing that exposes it.

### Take it further

1. **Your turn.** You must assign 200 batch jobs to 20 machines so that the busiest machine finishes as early as possible. Each job has a known duration. Define a state, a cost and a move for simulated annealing, and say how to compute the cost change cheaply. *Answer: a state is a list giving each job's machine. The cost is the largest total duration on any machine. A move reassigns one job to a different machine, or swaps two jobs between machines. Keep each machine's running total: a move changes two totals, so the new cost is found by updating those two and taking the maximum of twenty numbers, without touching the other jobs.*
2. Add a second move, "take one city out and insert it elsewhere", chosen half the time. Does the combination beat reversal alone at equal budgets?
3. Set the starting temperature automatically: sample 500 random moves, take the average uphill change, and choose T so that such a move is accepted 80% of the time.
4. Implement parallel tempering with 8 temperatures on the 60-city problem and compare it with annealing at the same total number of moves.
5. Use `anneal` with `fixed=True` at T = 0.03 as a *sampler*, record the tour length every 100 moves, and estimate the autocorrelation time with the tools from [Is the Chain Working?](/ai/monte-carlo/mcmc-diagnostics/).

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

T_start: most uphill moves accepted (~80%)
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


def descend(dist: list[list[float]], order: list[int]) -> tuple[list[int], int]:
    """Greedy descent: keep applying any reversal that shortens the tour until none does. Returns the tour and the work."""
    n, order, evaluations, improved = len(order), order[:], 0, True
    while improved:
        improved = False
        for i in range(n - 2):
            for j in range(i + 2, n):
                evaluations += 1
                if reversal_change(dist, order, i, j) < -1e-12:
                    order[i + 1 : j + 1] = order[i + 1 : j + 1][::-1]
                    improved = True
    return order, evaluations


def restarts(dist: list[list[float]], budget: int, rng: np.random.Generator) -> float:
    """Greedy descent from fresh random tours until the budget of evaluations is spent. Returns the best length."""
    best, spent = math.inf, 0
    while spent < budget:
        order, used = descend(dist, rng.permutation(len(dist)).tolist())
        spent += used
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
    for u, v, coin in rng.random((budget, 3)).tolist():
        i, j = cut_points(n, u, v)
        change = reversal_change(dist, order, i, j)
        if change <= 0 or coin < math.exp(-change / temperature):                # Metropolis acceptance
            order[i + 1 : j + 1] = order[i + 1 : j + 1][::-1]
            length += change
            best = min(best, length)
        total += length
        temperature *= cooling
    return best, length, total / budget


def main() -> None:
    rng = np.random.default_rng(1)

    small = rng.random((9, 2))
    dist = distances(small)
    lengths = [tour_length(dist, [0, *rest]) for rest in itertools.permutations(range(1, 9))]
    optimum = min(lengths)
    print(f"9 cities, all {len(lengths):,d} tours checked: shortest {optimum:.4f}, average {np.mean(lengths):.4f}")
    ends = [tour_length(dist, descend(dist, rng.permutation(9).tolist())[0]) for _ in range(500)]
    print(f"greedy descent from 500 random tours reached the shortest in {np.mean(np.isclose(ends, optimum)):.0%}; annealing (20,000 moves) ended at {anneal(dist, 0.3, 0.001, 20_000, rng)[1]:.4f}")

    cities = rng.random((60, 2))
    dist = distances(cities)
    ends = sorted(tour_length(dist, descend(dist, rng.permutation(60).tolist())[0]) for _ in range(200))
    print(f"\n60 cities, greedy descent from 200 random tours: best {ends[0]:.3f}, median {ends[100]:.3f}, worst {ends[-1]:.3f}; {len(set(np.round(ends, 6)))} different end points")
    print("\n60 cities, fixed temperature, 100,000 moves")
    print("temperature   average length   best seen")
    for temperature in (1.0, 0.1, 0.03, 0.01, 0.001):
        best, _, average = anneal(dist, temperature, temperature, 100_000, rng, fixed=True)
        print(f"{temperature:11.3f}   {average:14.2f}   {best:9.2f}")

    angles = np.linspace(0, 2 * np.pi, 40, endpoint=False)
    circle = distances(np.column_stack([np.cos(angles), np.sin(angles)]))
    perimeter = 40 * 2 * math.sin(math.pi / 40)
    best, final, _ = anneal(circle, 1.0, 0.001, 200_000, rng)
    print(f"\n40 cities on a circle: known shortest tour {perimeter:.4f}; annealing ended at {final:.4f}; a random tour is about {np.mean([tour_length(circle, rng.permutation(40).tolist()) for _ in range(200)]):.1f}")

    print("\n60 random cities, equal budgets, 10 runs each (average best length, and the best of the 10)")
    print("   budget   greedy with restarts    annealing")
    for budget in (30_000, 100_000, 300_000):
        greedy = [restarts(dist, budget, rng) for _ in range(10)]
        cooled = [anneal(dist, 0.3, 0.001, budget, rng)[0] for _ in range(10)]
        print(f"{budget:9,d}   {np.mean(greedy):8.3f} ({min(greedy):.3f})     {np.mean(cooled):8.3f} ({min(cooled):.3f})")

    large = distances(rng.random((200, 2)))
    greedy = [restarts(large, 1_000_000, rng) for _ in range(3)]
    cooled = [anneal(large, 0.1, 0.0005, 1_000_000, rng)[0] for _ in range(3)]
    print(f"200 cities, 1,000,000 evaluations, 3 runs: greedy {np.mean(greedy):.2f}, annealing {np.mean(cooled):.2f}")

    print("\n100,000 moves, different schedules (average of 10)")
    for label, t_start, t_end in (("far too cold throughout", 0.0005, 0.0005), ("start hot, stop hot", 1.0, 0.05), ("start cool, end cold", 0.02, 0.001), ("start hot, end cold", 0.3, 0.001), ("start very hot, end cold", 30.0, 0.001)):
        print(f"  {label:26s} {np.mean([anneal(dist, t_start, t_end, 100_000, rng)[0] for _ in range(10)]):.3f}")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Chip design.** The original application. Placement of components by simulated annealing was standard in the industry for decades, and VPR, the widely used open-source tool for field-programmable chips, still places designs with it.
- **Scheduling and routing.** Timetables for universities and sports leagues, crew rosters, vehicle routes and warehouse layouts, usually alongside other local-search methods.
- **Structural biology.** Refining the three-dimensional structure of a protein against X-ray or NMR data by annealing a molecular simulation, a standard step in structure determination since the late 1980s.
- **Compilers and systems.** Register allocation, code layout, database query planning with many joins, and the placement of virtual machines, wherever a search over arrangements has no better structure to exploit.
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
