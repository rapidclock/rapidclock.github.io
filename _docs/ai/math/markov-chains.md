---
title: "Markov Chains"
description: "A system that hops between states, where the next hop depends only on where it is now. Learn to write one as a table, push a distribution through it, find where it settles, recognise the chains that never settle, and check a long-run answer with the balance of flows."
level: Beginner
time: 25 min
math: true
prereqs:
  - /ai/math/probability/
  - /ai/math/vectors-and-matrices/
next:
  - /ai/monte-carlo/metropolis-hastings/
  - /ai/monte-carlo/simulating-processes/
---

## The problem

You run a service. Each hour it is in one of three states: **healthy**, **degraded** or **down**. From a year of logs you have counted how it moves from one hour to the next:

| Now | Healthy next hour | Degraded next hour | Down next hour |
| --- | --- | --- | --- |
| **Healthy** | 0.95 | 0.04 | 0.01 |
| **Degraded** | 0.30 | 0.60 | 0.10 |
| **Down** | 0.50 | 0.00 | 0.50 |

Two questions. It is healthy now: what is the chance it is down six hours from now? And over a year, what share of hours will it spend down?

The table answers "one hour from now" directly. For six hours you could list every path the service might take: healthy, healthy, degraded, down, down, healthy and so on. Each path's probability is a product of six table entries, by the chain rule from [Probability](/ai/math/probability/). Then add up the paths that end in "down".

There are 3⁶ = 729 paths. For a day there are 3²⁴, about 280 billion. For a year there are 3⁸⁷⁶⁰, a number with 4,180 digits.

So the question for this page: **when a system moves at random from state to state, how do you find where it will be after many steps, and where it spends its time in the long run, without listing paths?**

## Building the idea

### Step 1: The next state depends only on the current one

The table makes a strong assumption without announcing it. It says that if the service is degraded now, the chance it is down next hour is 0.10, *whatever happened before*. Degraded for one hour or for ten, reached from healthy or from down: none of that matters.

A random process with this property is a **Markov chain**. The present state is all of the past that the future needs. The property is called being **memoryless**, or the **Markov property**.

It is an assumption, and you choose the states to make it true enough. If "degraded for five hours" really behaves differently from "just degraded", then make those two different states.

You may have met Markov chains on this site already. A bigram language model predicts the next word from the current word alone ([Language Models](/ai/transformers/language-models/)): its states are words and its table has one row per word.

### Step 2: The table is a matrix

Write the table as a matrix P, the **transition matrix**. Row i is "from state i", column j is "to state j", and the entry is the probability of that move in one step.

$$P = \begin{pmatrix} 0.95 & 0.04 & 0.01 \\ 0.30 & 0.60 & 0.10 \\ 0.50 & 0.00 & 0.50 \end{pmatrix}$$

Each row is a probability distribution over where to go next, so **each row sums to 1**.

Describe "where the service is" the same way, as a distribution: a row vector with one number per state. "Healthy for certain" is (1, 0, 0).

### Step 3: One step is one multiplication

Suppose that right now the service is healthy with probability 0.92, degraded with 0.06 and down with 0.02. What is the chance it is down next hour? There are three ways to arrive at "down", one from each state, and they cannot happen together, so add them:

$$0.92 \times 0.01 + 0.06 \times 0.10 + 0.02 \times 0.50 = 0.0252$$

Each term is "the chance of being there now" times "the chance of moving from there to down". Do the same for the other two destinations and you have the whole next distribution. That calculation, every entry of a row vector against every column of a matrix, is the vector-times-matrix product from [Matrices](/ai/math/vectors-and-matrices/):

$$v_{\text{next}} = v\,P$$

Six hours is six multiplications. Listing 729 paths and adding them gives the same number, because the multiplication is that sum, organised so shared prefixes are computed once.

```text
after  1 h: from healthy [0.95 0.04 0.01]   from down [0.5 0.  0.5]
after  2 h: from healthy [0.9195 0.062  0.0185]   from down [0.725 0.02  0.255]
after  6 h: from healthy [0.8814 0.0857 0.0329]   from down [0.8805 0.0764 0.043 ]
after 24 h: from healthy [0.8772 0.0877 0.0351]   from down [0.8772 0.0877 0.0351]
after 72 h: from healthy [0.8772 0.0877 0.0351]   from down [0.8772 0.0877 0.0351]
```

The first question is answered by the third row: starting healthy, the chance of being down after six hours is 0.033.

### Step 4: The chain forgets where it started

Look at the two columns of that output together. After one hour they are completely different. After six hours they nearly agree. After 24 they are identical to four digits, and they stay that way.

Two things have happened, and both matter.

**The distribution stopped changing.** There is a distribution π (pi, used here as a name and not as 3.14159) that one more step leaves alone:

$$\pi\,P = \pi$$

This is the **stationary distribution**. For this service it is (0.8772, 0.0877, 0.0351).

```text
stationary: [0.8772 0.0877 0.0351]   one more step: [0.8772 0.0877 0.0351]
long-run availability: 96.49%; hours down in a 30-day month: 25.3
```

**The start no longer matters.** Healthy or down at hour zero, the chain arrives at the same π. That is why "the long-run share of time down" has an answer at all: 3.5% of hours, about 25 hours in a 30-day month, an availability of 96.5%.

"Stationary" does not mean the service stops moving. It keeps hopping every hour. What is stationary is the *distribution*: in any given hour far in the future, the chance of finding it down is 0.0351.

To find π, the program does the simplest thing that works: start anywhere and multiply until the vector stops changing. This is called **power iteration**.

### Step 5: One long walk gives the same answer

So far every number has been exact, pushed through the matrix. There is a completely different way to get π, and it is the one the Monte Carlo section depends on.

Follow a *single* path. Start healthy, roll for the next state using the current row, move, and repeat. Count the share of hours spent in each state.

```text
one walk of     100 hours: share of time [0.83 0.09 0.08]
one walk of  10,000 hours: share of time [0.8836 0.0821 0.0343]
one walk of 200,000 hours: share of time [0.8786 0.0867 0.0347]
```

After 100 hours the shares are rough. After 200,000 they match π to about a thousandth.

This is a remarkable fact, so state it carefully. π was defined as a distribution over *many parallel copies* of the service at one moment. The walk is *one* copy over a long time. **For a chain that settles, the time average along one path equals the average over the stationary distribution.** Chains with this property are called **ergodic**.

Here is why it will matter. Suppose you want samples from some complicated distribution and cannot draw from it directly. If you can *design* a chain whose stationary distribution is the one you want, you can just walk it and record where it goes. That is Markov chain Monte Carlo ([Metropolis-Hastings](/ai/monte-carlo/metropolis-hastings/)).

Notice one cost already. Consecutive hours of the walk are not independent: after a "down" hour the next is "down" half the time. So 200,000 steps of a walk carry less information than 200,000 independent draws from π would. The walk's error still shrinks like 1/√n, but as if n were several times smaller.

### Step 6: How fast it forgets

The service chain forgot its start within a day. Not every chain is so quick. Take two states that each stay put 99.9% of the time. Measure how far the distribution is from stationary as the share of probability that would still have to move:

```text
steps  gap to stationary (service)  gap to stationary (sticky)
    1                       0.4649                      0.4990
   10                       0.0014                      0.4901
  100                       0.0000                      0.4093
 1000                       0.0000                      0.0675
 5000                       0.0000                      0.0000
```

The service chain is within 0.0014 after ten steps. The sticky chain, started in one state, is still 41% away after a hundred steps and needs thousands. The number of steps a chain needs to get close to its stationary distribution is its **mixing time**.

A slow-mixing chain is a trap for the "one long walk" method. Walk the sticky chain for 500 steps and you will probably report that it lives entirely in one state, with no warning. Deciding whether a walk has run long enough is a whole page of the Monte Carlo section ([Is the Chain Working?](/ai/monte-carlo/mcmc-diagnostics/)).

### Step 7: Three chains that misbehave

"Start anywhere, end up at π" is certain under two conditions. The first two chains of the program each break one of them. The third does settle, but where you did not want it.

```text
periodic: after 100 steps [1. 0.], after 101 steps [0. 1.]
two islands: start in state 0 -> [0.833 0.167 0.    0.   ], start in state 2 -> [0.    0.    0.429 0.571]
no repairs: after 1000 h [0. 0. 1.]
```

- **Periodic.** Two states that always swap. The distribution is (1, 0) on even steps and (0, 1) on odd steps, for ever. There is a stationary distribution, (0.5, 0.5), and a long walk does spend half its time in each state. But the distribution after k steps never converges to it. A chain with a fixed rhythm like this is **periodic**. Any chance of staying put breaks the rhythm. In [Metropolis-Hastings](/ai/monte-carlo/metropolis-hastings/) the rejected moves provide it.
- **Disconnected.** Two islands with no bridge. Start on one and you stay on it, so the long-run answer depends on the start. Each island has its own stationary distribution and the chain as a whole has no single one. A chain in which every state can eventually reach every other is **irreducible**, and this one is not.
- **Absorbing.** Remove the repair crew, so that "down" leads only to "down". Every path ends there eventually and the stationary distribution is (0, 0, 1). That is a correct answer to a model you probably did not intend. A state that cannot be left is an **absorbing state**.

A chain with finitely many states that is irreducible and not periodic has exactly one stationary distribution and reaches it from any start. Those two properties are enough, and they are the ones to check, or to build in.

### Step 8: Checking a stationary distribution by balancing flows

Suppose someone hands you a candidate π. How would you check it without running anything?

Think of probability as water. In the stationary state, a share π₁ of all the water sits in state 1, and each step a fraction P₁₂ of it flows to state 2. So the **flow** from 1 to 2 is π₁P₁₂ per step. A distribution is stationary exactly when, for every state, **total flow in equals total flow out**. The levels do not change although the water keeps moving.

There is a stricter condition that is much easier to check. Demand that the flow balances *along every single link*:

$$\pi_i\,P_{ij} = \pi_j\,P_{ji} \quad \text{for every pair } i, j$$

This is **detailed balance**. If every pair of states exchanges equal amounts, then certainly every state's total in equals its total out, so π is stationary. A chain that satisfies it is called **reversible**: filmed in its stationary state and played backwards, it would look the same.

```text
queue, stationary: [0.3657 0.2743 0.2057 0.1543]
queue: flow 0->1 0.1097, flow 1->0 0.1097; into state 0 0.3657, out of state 0 0.3657
service: flow 0->1 0.0351, flow 1->0 0.0263; into state 0 0.8772, out of state 0 0.8772
```

The queue chain (jobs arrive, jobs finish, the count goes up or down by one) satisfies detailed balance: 0.1097 flows from 0 to 1 and 0.1097 flows back. The service chain does not: 0.0351 from healthy to degraded and only 0.0263 back. It makes up the difference by going round a loop, healthy to degraded to down to healthy. Both are stationary: for both, flow into state 0 equals flow out. Detailed balance is *sufficient* for stationarity, not necessary.

Why care about the stricter condition? Because it is a design tool. To build a chain with a stationary distribution of your choosing, you do not have to solve πP = π. You only have to make each pair of states trade fairly, one pair at a time. The Metropolis algorithm is a recipe for doing exactly that.

## What people get wrong

- **"Memoryless means the past has no influence."** The past influences the future *through* the present state. Nothing reaches the future by any other route.
- **"Stationary means it stops moving."** The chain keeps hopping. The probability of finding it in each state stops changing.
- **"Every chain settles down."** Periodic chains oscillate, disconnected chains depend on the start, and chains with a trap end in the trap.
- **"A long walk gives independent samples."** Neighbouring steps are correlated. A walk of n steps is worth fewer than n independent draws, sometimes far fewer.
- **"If the walk's shares look stable, it has converged."** A sticky chain looks perfectly stable inside one region for a long time before it ever visits another.
- **"A stationary distribution must satisfy detailed balance."** Detailed balance is one convenient way to guarantee stationarity. Plenty of chains are stationary by flowing round loops.
- **"The columns of the transition matrix sum to 1."** Here the rows do, and a column can sum to anything. (Some books write "from" at the top and "to" at the side. Then the columns sum to 1, and a step is P times v. Look before you multiply.)

## Try it yourself

{% include viz.html type="markov-chain" %}

The diagram is the chain. The upper bars are exact: the chance of each state after k steps. The lower bars count where one random walker has spent its time.

1. Press play and watch the upper bars for the service chain. By step 20 they have stopped moving.
2. Set **Start in state** to 3 (down) and press **Restart**. The early frames differ and the final bars are the same.
3. Press **Walk 1 step** a few times, then **Walk 20**, then **Walk 5,000**. The lower bars approach the upper ones.
4. Choose **Sticky** and press **Walk 20**. The walker probably never leaves its state. Press **Walk 5,000** a few times and watch how slowly the lower bars even out.
5. Choose **Periodic**. The upper bars swap sides for ever. Walk 5,000 steps: the share of time is still half and half.
6. Choose **Two islands** and try starting in state 1 and then state 3. The long-run answer depends on where you begin.

## Build it by hand

**What you will have at the end.** A 100-line program that answers both questions about the service, checks the answer with a single long walk, measures how fast two chains forget their start, breaks the chain three ways, tests detailed balance, and ranks four web pages.

**Before you start.** Vector-times-matrix from [Matrices](/ai/math/vectors-and-matrices/), and `rng.choice` from [NumPy for This Track](/ai/math/numpy/).

### Build 1: The chain

```python
STATES = ["healthy", "degraded", "down"]
# Row = the state now, column = the state one hour later. Each row sums to 1.
P = np.array([[0.95, 0.04, 0.01],
              [0.30, 0.60, 0.10],
              [0.50, 0.00, 0.50]])
```

A list of names and a matrix. The last row says a down service has an even chance of being repaired within the hour, and never passes through "degraded" on the way.

### Build 2: Push a distribution forward

```python
def after(start: np.ndarray, matrix: np.ndarray, steps: int) -> np.ndarray:
    """The distribution over states after some steps: one vector-times-matrix per step."""
    v = start.copy()
    for _ in range(steps):
        v = v @ matrix
    return v
```

`v @ matrix` with `v` on the left treats `v` as a row vector: entry j of the result is the sum over i of `v[i] * matrix[i, j]`, which is "arrive at j from anywhere". Repeating it `steps` times is all there is.

### Build 3: Follow one path

```python
def walk(matrix: np.ndarray, start: int, steps: int, rng: np.random.Generator) -> np.ndarray:
    """Follow one path, and return the share of time spent in each state."""
    visits = np.zeros(len(matrix))
    state = start
    for _ in range(steps):
        state = rng.choice(len(matrix), p=matrix[state])
        visits[state] += 1
    return visits / steps
```

`matrix[state]` is the current row, a distribution over next states, and `rng.choice` draws from it. The function returns shares of time, not the path.

### Build 4: A distance between distributions

```python
def gap(v: np.ndarray, target: np.ndarray) -> float:
    """How far apart two distributions are: the share of probability that would have to move."""
    return float(np.abs(v - target).sum() / 2)
```

Half the sum of absolute differences. It is 0 when the two distributions agree and 1 when they do not overlap at all, and it can be read as the share of probability sitting in the wrong place. Its name in the literature is the **total variation distance**.

### Build 5: Ask the questions

```python
rng = np.random.default_rng(0)
healthy = np.array([1.0, 0.0, 0.0])
down = np.array([0.0, 0.0, 1.0])

# 1. Where is the service some hours from now?
for hours in (1, 2, 6, 24, 72):
    print(f"after {hours:2d} h: from healthy {np.round(after(healthy, P, hours), 4)}   from down {np.round(after(down, P, hours), 4)}")
```

```python
# 2. The distribution that one more step does not change.
pi = after(healthy, P, 500)
print(f"stationary: {np.round(pi, 4)}   one more step: {np.round(pi @ P, 4)}")
print(f"long-run availability: {1 - pi[2]:.2%}; hours down in a 30-day month: {pi[2] * 720:.1f}")
```

Five hundred multiplications are far more than this chain needs; the point is that `pi @ P` returns `pi`.

```python
# 3. One long walk spends its time the same way.
for steps in (100, 10_000, 200_000):
    print(f"one walk of {steps:>7,} hours: share of time {np.round(walk(P, 0, steps, rng), 4)}")
```

### Build 6: Forgetting, and failing to

```python
# 4. How fast the start is forgotten, for this chain and a sticky one.
sticky = np.array([[0.999, 0.001],
                   [0.001, 0.999]])
half = np.array([0.5, 0.5])
print("steps  gap to stationary (service)  gap to stationary (sticky)")
for k in (1, 10, 100, 1000, 5000):
    print(f"{k:5d}  {gap(after(down, P, k), pi):27.4f}  {gap(after(np.array([1.0, 0.0]), sticky, k), half):26.4f}")
```

```python
# 5. Three chains that misbehave.
flip = np.array([[0.0, 1.0],
                 [1.0, 0.0]])
print(f"periodic: after 100 steps {after(np.array([1.0, 0.0]), flip, 100)}, after 101 steps {after(np.array([1.0, 0.0]), flip, 101)}")
islands = np.array([[0.9, 0.1, 0.0, 0.0],
                    [0.5, 0.5, 0.0, 0.0],
                    [0.0, 0.0, 0.2, 0.8],
                    [0.0, 0.0, 0.6, 0.4]])
print(f"two islands: start in state 0 -> {np.round(after(np.array([1.0, 0, 0, 0]), islands, 500), 3)}, start in state 2 -> {np.round(after(np.array([0, 0, 1.0, 0]), islands, 500), 3)}")
trap = P.copy()
trap[2] = [0.0, 0.0, 1.0]                 # nobody repairs it: down is forever
print(f"no repairs: after 1000 h {np.round(after(healthy, trap, 1000), 4)}")
```

Three small matrices, each breaking one requirement. `trap[2] = [0, 0, 1]` rewrites the "down" row so that it leads only to itself.

### Build 7: Flows and PageRank

```python
# 6. Flow between each pair of states, in both directions.
queue = np.array([[0.7, 0.3, 0.0, 0.0],   # 0 to 3 jobs waiting; each step one arrives (0.3),
                  [0.4, 0.3, 0.3, 0.0],   # one finishes (0.4), or nothing changes
                  [0.0, 0.4, 0.3, 0.3],
                  [0.0, 0.0, 0.4, 0.6]])
q = after(np.array([1.0, 0, 0, 0]), queue, 500)
print(f"queue, stationary: {np.round(q, 4)}")
for name, matrix, dist in (("queue", queue, q), ("service", P, pi)):
    flow = dist[:, None] * matrix             # flow[i, j]: share of all steps that go from i to j
    print(f"{name}: flow 0->1 {flow[0, 1]:.4f}, flow 1->0 {flow[1, 0]:.4f}; into state 0 {flow[:, 0].sum():.4f}, out of state 0 {flow[0, :].sum():.4f}")
```

`dist[:, None] * matrix` multiplies each row of the matrix by that state's stationary share, giving the flow along every link. Column sums are flow in and row sums are flow out.

```python
# 7. PageRank: a random surfer on four pages.
links = np.array([[0, 1, 1, 0],            # page 0 links to pages 1 and 2
                  [0, 0, 1, 0],
                  [1, 0, 0, 0],
                  [0, 0, 1, 0]], dtype=float)
follow = links / links.sum(axis=1, keepdims=True)
surfer = 0.85 * follow + 0.15 / 4          # 15% of the time, jump to a random page
rank = after(np.full(4, 0.25), surfer, 100)
print(f"PageRank: {np.round(rank, 3)}")
```

Each row of `links` is divided by its total so that a surfer picks one of the page's links at random. Mixing in a 15% chance of jumping to a random page guarantees that every page can reach every other, so the chain is irreducible and has one stationary distribution. That distribution is the ranking.

### Check it

Run the complete program. It prints:

```text
after  1 h: from healthy [0.95 0.04 0.01]   from down [0.5 0.  0.5]
after  2 h: from healthy [0.9195 0.062  0.0185]   from down [0.725 0.02  0.255]
after  6 h: from healthy [0.8814 0.0857 0.0329]   from down [0.8805 0.0764 0.043 ]
after 24 h: from healthy [0.8772 0.0877 0.0351]   from down [0.8772 0.0877 0.0351]
after 72 h: from healthy [0.8772 0.0877 0.0351]   from down [0.8772 0.0877 0.0351]
stationary: [0.8772 0.0877 0.0351]   one more step: [0.8772 0.0877 0.0351]
long-run availability: 96.49%; hours down in a 30-day month: 25.3
one walk of     100 hours: share of time [0.83 0.09 0.08]
one walk of  10,000 hours: share of time [0.8836 0.0821 0.0343]
one walk of 200,000 hours: share of time [0.8786 0.0867 0.0347]
steps  gap to stationary (service)  gap to stationary (sticky)
    1                       0.4649                      0.4990
   10                       0.0014                      0.4901
  100                       0.0000                      0.4093
 1000                       0.0000                      0.0675
 5000                       0.0000                      0.0000
periodic: after 100 steps [1. 0.], after 101 steps [0. 1.]
two islands: start in state 0 -> [0.833 0.167 0.    0.   ], start in state 2 -> [0.    0.    0.429 0.571]
no repairs: after 1000 h [0. 0. 1.]
queue, stationary: [0.3657 0.2743 0.2057 0.1543]
queue: flow 0->1 0.1097, flow 1->0 0.1097; into state 0 0.3657, out of state 0 0.3657
service: flow 0->1 0.0351, flow 1->0 0.0263; into state 0 0.8772, out of state 0 0.8772
PageRank: [0.373 0.196 0.394 0.037]
```

- Rows 1 to 5: the two starting points agree by 24 hours.
- Row 6: the stationary distribution is unchanged by one more step.
- Rows 8 to 10: one walk's time shares close in on the same three numbers.
- The PageRank line: page 2 ranks highest (0.394) because three pages link to it, and page 3, which nothing links to, gets only the random-jump share.

**Break it on purpose.** In `P`, change the first row to `[0.95, 0.04, 0.02]`, so it sums to 1.01. The matrix arithmetic raises no error. The stationary lines become:

```text
stationary: [64.2418  6.2882  3.7623]   one more step: [64.7973  6.3426  3.7948]
long-run availability: -276.23%; hours down in a 30-day month: 2708.8
```

Probability is being created out of nothing each time the service is healthy, and the "distribution" grows by almost 1% per step without limit. Only then does the program stop, at the walk, with `ValueError: Probabilities do not sum to 1`. `rng.choice` checks its row. The matrix product does not, so seven lines of wrong answers were printed before anything objected. A transition matrix whose rows do not sum to 1 is the commonest bug in this kind of code: assert it.

### Take it further

1. **Your turn.** A machine is either working or broken. Each day a working machine breaks with probability 0.1 and a broken one is fixed with probability 0.5. What share of days is it working in the long run? Solve it with detailed balance on paper first. *Answer: the flows 0.1 π₁ and 0.5 π₂ must be equal, so π = (5/6, 1/6): working 83.3% of days.*
2. Add a fourth state, "maintenance", entered from healthy with probability 0.02 and always followed by healthy. (Take the 0.02 from the 0.95, so that the row still sums to 1.) How does availability change? (The share of hours down falls a little, from 3.5% to 3.4%. But 1.7% of the hours go to maintenance. If nobody can use the service then, availability falls from 96.5% to 94.8%.)
3. Estimate the mixing time of the service chain as the first k at which `gap` falls below 0.01 from every start, then do the same for the sticky chain with 0.99 and 0.999. How does it scale?
4. Build a bigram chain from a paragraph of text: states are words, transitions are counted. Walk it for 30 steps to generate text. (The last word of the paragraph needs a successor too. Let it lead back to the first.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
P[i][j] = chance of moving from state i to state j     # rows sum to 1

after(v, k):                 # distribution after k steps
    repeat k times:  v = v times P
    return v

stationary:  the v that satisfies  v times P = v
    start anywhere, multiply until v stops changing

walk(k):                     # one path
    repeat k times:  state = draw from row P[state];  count it
    return counts / k        # approaches the stationary distribution

detailed balance:  pi[i] * P[i][j] == pi[j] * P[j][i]  for all pairs
    if it holds, pi is stationary
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Markov chains: a transition matrix, where the chain is after k steps, and where it settles."""
import numpy as np

STATES = ["healthy", "degraded", "down"]
# Row = the state now, column = the state one hour later. Each row sums to 1.
P = np.array([[0.95, 0.04, 0.01],
              [0.30, 0.60, 0.10],
              [0.50, 0.00, 0.50]])


def after(start: np.ndarray, matrix: np.ndarray, steps: int) -> np.ndarray:
    """The distribution over states after some steps: one vector-times-matrix per step."""
    v = start.copy()
    for _ in range(steps):
        v = v @ matrix
    return v


def walk(matrix: np.ndarray, start: int, steps: int, rng: np.random.Generator) -> np.ndarray:
    """Follow one path, and return the share of time spent in each state."""
    visits = np.zeros(len(matrix))
    state = start
    for _ in range(steps):
        state = rng.choice(len(matrix), p=matrix[state])
        visits[state] += 1
    return visits / steps


def gap(v: np.ndarray, target: np.ndarray) -> float:
    """How far apart two distributions are: the share of probability that would have to move."""
    return float(np.abs(v - target).sum() / 2)


def main() -> None:
    rng = np.random.default_rng(0)
    healthy = np.array([1.0, 0.0, 0.0])
    down = np.array([0.0, 0.0, 1.0])

    # 1. Where is the service some hours from now?
    for hours in (1, 2, 6, 24, 72):
        print(f"after {hours:2d} h: from healthy {np.round(after(healthy, P, hours), 4)}   from down {np.round(after(down, P, hours), 4)}")

    # 2. The distribution that one more step does not change.
    pi = after(healthy, P, 500)
    print(f"stationary: {np.round(pi, 4)}   one more step: {np.round(pi @ P, 4)}")
    print(f"long-run availability: {1 - pi[2]:.2%}; hours down in a 30-day month: {pi[2] * 720:.1f}")

    # 3. One long walk spends its time the same way.
    for steps in (100, 10_000, 200_000):
        print(f"one walk of {steps:>7,} hours: share of time {np.round(walk(P, 0, steps, rng), 4)}")

    # 4. How fast the start is forgotten, for this chain and a sticky one.
    sticky = np.array([[0.999, 0.001],
                       [0.001, 0.999]])
    half = np.array([0.5, 0.5])
    print("steps  gap to stationary (service)  gap to stationary (sticky)")
    for k in (1, 10, 100, 1000, 5000):
        print(f"{k:5d}  {gap(after(down, P, k), pi):27.4f}  {gap(after(np.array([1.0, 0.0]), sticky, k), half):26.4f}")

    # 5. Three chains that misbehave.
    flip = np.array([[0.0, 1.0],
                     [1.0, 0.0]])
    print(f"periodic: after 100 steps {after(np.array([1.0, 0.0]), flip, 100)}, after 101 steps {after(np.array([1.0, 0.0]), flip, 101)}")
    islands = np.array([[0.9, 0.1, 0.0, 0.0],
                        [0.5, 0.5, 0.0, 0.0],
                        [0.0, 0.0, 0.2, 0.8],
                        [0.0, 0.0, 0.6, 0.4]])
    print(f"two islands: start in state 0 -> {np.round(after(np.array([1.0, 0, 0, 0]), islands, 500), 3)}, start in state 2 -> {np.round(after(np.array([0, 0, 1.0, 0]), islands, 500), 3)}")
    trap = P.copy()
    trap[2] = [0.0, 0.0, 1.0]                 # nobody repairs it: down is forever
    print(f"no repairs: after 1000 h {np.round(after(healthy, trap, 1000), 4)}")

    # 6. Flow between each pair of states, in both directions.
    queue = np.array([[0.7, 0.3, 0.0, 0.0],   # 0 to 3 jobs waiting; each step one arrives (0.3),
                      [0.4, 0.3, 0.3, 0.0],   # one finishes (0.4), or nothing changes
                      [0.0, 0.4, 0.3, 0.3],
                      [0.0, 0.0, 0.4, 0.6]])
    q = after(np.array([1.0, 0, 0, 0]), queue, 500)
    print(f"queue, stationary: {np.round(q, 4)}")
    for name, matrix, dist in (("queue", queue, q), ("service", P, pi)):
        flow = dist[:, None] * matrix             # flow[i, j]: share of all steps that go from i to j
        print(f"{name}: flow 0->1 {flow[0, 1]:.4f}, flow 1->0 {flow[1, 0]:.4f}; into state 0 {flow[:, 0].sum():.4f}, out of state 0 {flow[0, :].sum():.4f}")

    # 7. PageRank: a random surfer on four pages.
    links = np.array([[0, 1, 1, 0],            # page 0 links to pages 1 and 2
                      [0, 0, 1, 0],
                      [1, 0, 0, 0],
                      [0, 0, 1, 0]], dtype=float)
    follow = links / links.sum(axis=1, keepdims=True)
    surfer = 0.85 * follow + 0.15 / 4          # 15% of the time, jump to a random page
    rank = after(np.full(4, 0.25), surfer, 100)
    print(f"PageRank: {np.round(rank, 3)}")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **PageRank.** The original Google ranking is the stationary distribution of a random surfer on the web graph, found by power iteration. The matrix had one row for every web page, 26 million of them in 1998.
- **Language models.** A bigram model is a Markov chain over words. A transformer conditions on a whole context window, which makes it a Markov chain whose "state" is the entire window ([Language Models](/ai/transformers/language-models/)).
- **Reliability and queues.** Availability figures, expected queue lengths and time-to-failure estimates come from chains like the one on this page ([Simulating Processes over Time](/ai/monte-carlo/simulating-processes/)).
- **Markov chain Monte Carlo.** Design a chain whose stationary distribution is the one you need, then walk it ([Metropolis-Hastings](/ai/monte-carlo/metropolis-hastings/), [Gibbs Sampling](/ai/monte-carlo/gibbs-sampling/)).
- **Reinforcement learning.** An agent choosing actions in an environment is a Markov chain with decisions attached, a Markov decision process ([Monte Carlo Reinforcement Learning](/ai/monte-carlo/reinforcement-learning/)).

## Limits

- **The Markov property is a modelling choice.** Real systems have memory: a service that has been degraded for hours is not like one that just became degraded. You can restore the property by enlarging the state, and the state count grows quickly when you do.
- **The matrix must fit in memory.** Three states are easy. A chain whose state is "the position of every particle" or "a black-and-white picture of 20 × 20 pixels" has more states than atoms in the universe, and no matrix can be written down. Then the only option is to walk it.
- **Transition probabilities are estimates.** The 0.01 in the top row came from a year of logs. Rare transitions are measured least well and often matter most.
- **Long-run answers assume the rules do not change.** A stationary distribution describes a system whose transition table stays fixed. Deploy a fix and the old π is history.

## Check yourself

<details class="check">
<summary>A chain's distribution is (0.5, 0.5, 0) and its transition matrix has rows (0.8, 0.2, 0), (0.1, 0.6, 0.3), (0, 0.5, 0.5). What is the chance of state 3 after one step?</summary>
<p>Arrive at state 3 from each state: 0.5 × 0 + 0.5 × 0.3 + 0 × 0.5 = 0.15.</p>
</details>

<details class="check">
<summary>What does it mean, in plain words, that a distribution is stationary?</summary>
<p>If the chance of being in each state is given by that distribution now, it is given by the same distribution after one more step. Individual paths keep moving; the probabilities do not change.</p>
</details>

<details class="check">
<summary>A two-state chain moves from A to B with probability 0.2 and from B to A with probability 0.6. Find its stationary distribution.</summary>
<p>Balance the flow on the one link: 0.2 π(A) = 0.6 π(B), so π(A) is three times π(B). With both adding to 1, π = (0.75, 0.25).</p>
</details>

<details class="check">
<summary>You simulate one long path of a chain and the time shares come out very different in two runs with different starting states. Name two possible causes.</summary>
<p>The chain may be disconnected, so each start is trapped in its own region. Or it may mix slowly, so neither run was long enough to forget its start. The fix for the first is in the model; the fix for the second is a longer run or a better chain.</p>
</details>

<details class="check">
<summary>Why does adding a small chance of staying put to every state cure a periodic chain?</summary>
<p>Periodicity needs every return to a state to take a multiple of some fixed number of steps. If the chain can also wait a step, returns of every length become possible and the rhythm is broken. If the chance is the same in every state, the stationary distribution does not change.</p>
</details>

<details class="check">
<summary>A walk of 10,000 steps on a chain where each state usually repeats 50 times in a row is worth roughly how many independent samples?</summary>
<p>On the order of 10,000 / 50 = 200, give or take a small factor. Long runs of repeated values carry little new information, so the error bar is that of a few hundred draws, not ten thousand.</p>
</details>
