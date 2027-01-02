---
title: "Simulating Processes over Time"
description: "Some systems cannot be captured by one draw of the inputs: their state evolves, and what happens next depends on what has happened so far. Simulate a random walk, a drifting quantity, random arrivals and a queue, and learn why the usual error bar is wrong by a factor of twenty when samples come from one long run."
level: Intermediate
time: 30 min
math: true
prereqs:
  - /ai/monte-carlo/simulating-systems/
  - /ai/monte-carlo/sampling-from-distributions/
  - /ai/math/markov-chains/
next:
  - /ai/monte-carlo/bootstrap/
---

## The problem

A server handles requests one at a time. Each takes a tenth of a second on average, so the server can finish 10 a second. Requests arrive at 9 a second on average.

A capacity spreadsheet says: demand 9, capacity 10, utilisation 90%, a tenth of the server to spare. No queue should form.

In fact the average request waits **0.9 seconds** before the server even starts on it, nine times as long as the work itself. At 95% utilisation the wait is 1.9 seconds. At 99% it is 9.9.

The spreadsheet is not wrong about the averages. It is wrong to think averages decide. Requests arrive in random clumps. A clump builds a line. The line can only be worked off with the 10% of capacity that is spare, which is slow, and the next clump often arrives first. What a request experiences depends on the *history* of the requests before it.

[The previous page](/ai/monte-carlo/simulating-systems/) drew all the inputs once and computed an output. Here there is no fixed list of inputs. There is a state (the line's length) that changes through time, with randomness arriving at every moment.

So the question for this page: **how do you simulate a system that unfolds in time, and how do you get a trustworthy number out of a run in which every sample depends on the one before?**

## Building the idea

### Step 1: Randomness accumulates, as the square root of time

Start with the simplest process there is. A walker takes one step each second, forward or back with equal chance. Where is the walker after *n* steps?

On average, at the start: the steps cancel. But "on average at the start" does not mean "near the start". Count the paths of four steps. There are 16, all equally likely. One ends at +4, four at +2, six at 0, four at −2 and one at −4. The typical distance from the start (the standard deviation) is 2, which is √4.

```text
steps   spread of final position   sqrt(steps)
  100     9.96                     10
  400    19.83                     20
 1600    39.66                     40
```

A hundred steps give a spread of 10. Four hundred give 20. Each step adds its variance of 1 to the total, so the variance after *n* steps is *n* and the spread is √n. This process is a **random walk**.

Two things to carry forward. Accumulated randomness grows without limit, so a process with no restoring force wanders arbitrarily far. And it grows as the *square root* of time: four times as long, twice as far.

### Step 2: Stepping a continuous quantity forward

Many quantities change continuously: a disk filling, a price moving, a temperature drifting. Model them as a steady trend plus an accumulating random part. To simulate, chop time into small steps of length *dt* and advance:

$$x \leftarrow x + \text{trend} \times dt \;+\; \text{noise} \times \sqrt{dt} \times z$$

where *z* is a fresh standard normal draw at every step.

The trend term is multiplied by *dt*: half the time, half the trend. The noise term is multiplied by $$\sqrt{dt}$$, and Step 1 is the reason. Random contributions add up as the square root of time, so a step of length *dt* must contribute a spread of √dt. Then two half-steps have the same total variance as one full step, and the result does not depend on how finely you chop time. A random walk with infinitely fine steps is called **Brownian motion**, and this recipe for stepping it forward is the **Euler-Maruyama method**.

The trend and the noise need not be constants. Both may depend on the current value of *x*, and that is where the method earns its keep. A quantity that is pulled back towards a target of 300 has trend = 0.1 × (300 − x): the further it strays, the harder the pull. A quantity that grows in proportion to its size has trend = 0.02 × x. Recompute them from the current *x* at every step.

Example: a disk holds 300 GB of a 500 GB limit. Usage grows by 2 GB a day on average, with day-to-day noise of 10 GB. When does it fill?

```text
disk full (step 1.0 day): mean day 103.3   5% of paths by day 43.0   95% by day 200.0
disk full (step 0.1 day): mean day 100.9   5% of paths by day 42.0   95% by day 196.8
```

The spreadsheet answer is (500 − 300) / 2 = 100 days, and the simulated mean agrees. But one path in twenty fills the disk by day 42, and the alert had better not be scheduled for day 90.

The two rows use steps of one day and a tenth of a day. They nearly agree, as they should. The coarser step is late (103 against 101) because it looks at the level only once a day. A path that pokes above the limit between looks and drops back goes unnoticed. More paths do not repair that: two million of them give 103.2 ± 0.1 with the daily step, and the exact answer is 100. Only a smaller step does, and slowly, because this error shrinks with the square root of the step. A step ten times smaller leaves about a third of it. Whenever you step time, **rerun with a smaller step**. If the answer moves, the step was too large. Once the trend or the noise depends on *x*, the step size matters for a second reason: each step uses the value of *x* at its start for the whole step, and a long step lets that value go stale.

### Step 3: Events at random moments

Requests do not trickle in continuously. They arrive at instants. The standard model: in every tiny sliver of time *dt*, an arrival occurs with probability *rate × dt*, regardless of what happened before. This is a **Poisson process**.

That definition can be simulated literally, by walking through time in slivers of half a millisecond and flipping a weighted coin at each. From nothing but that rule, two properties emerge.

```text
arrivals by small steps: mean gap 0.1122  gaps over 0.3 s 0.0694  per second: mean 8.91 variance 9.11
arrivals by gaps       : mean gap 0.1106  gaps over 0.3 s 0.0670  per second: mean 9.04 variance 9.38
exact                  : mean gap 0.1111  gaps over 0.3 s 0.0672  per second: mean 9.00 variance 9.00
```

**The gaps between arrivals are exponential.** Their mean is 1/rate, and the share longer than 0.3 seconds matches the exponential formula. A consequence that surprises people: the process has no memory. If you have already waited 0.2 seconds for the next arrival, the expected further wait is still 1/9 of a second, because each sliver flips its coin afresh.

**The count per second has variance equal to its mean.** Nine arrivals a second on average means a typical swing of √9 = 3. Seconds with 6 arrivals and seconds with 12 are both routine. This is where clumps come from: nothing causes them except independence.

The second row of the table generates the same process another way. Since gaps are exponential, draw the gaps directly and add them up. It needs one random number per arrival, where the sliver method needed about two hundred. Jumping from event to event, with nothing computed in between, is the idea behind the next step.

### Step 4: Let events drive the clock

Now the queue. Work five customers by hand first. Each has an arrival time and a service time:

| Customer | Arrives | Service | Starts | Waits | Leaves |
| --- | --- | --- | --- | --- | --- |
| 1 | 0.0 | 2.0 | 0.0 | 0.0 | 2.0 |
| 2 | 1.0 | 1.0 | 2.0 | 1.0 | 3.0 |
| 3 | 1.5 | 1.0 | 3.0 | 1.5 | 4.0 |
| 4 | 4.0 | 0.5 | 4.0 | 0.0 | 4.5 |
| 5 | 4.2 | 1.0 | 4.5 | 0.3 | 5.5 |

One rule fills in every row: **a customer starts at their arrival time or when the previous customer leaves, whichever is later.** Customer 2 arrives at 1.0 but the server is busy until 2.0, so they wait 1.0. Customer 4 arrives to a free server and waits nothing.

```text
five customers wait [0.  1.  1.5 0.  0.3]  fast version agrees: True
```

Nothing was computed for the moments between events, because nothing changes between events. This is **discrete-event simulation**: keep the system's state, jump to the time of the next event, update the state, repeat.

For one server and one line, the single rule above is the whole simulator. For anything richer (several servers, priorities, breakdowns, customers who give up) you need the general mechanism: a list of scheduled future events kept in time order, called the **event queue**. The loop takes the earliest event off the list, changes the state accordingly, and schedules whatever new events follow from it. An arrival schedules the next arrival. A service start schedules its own departure. The program below builds both versions.

### Step 5: Check it against a case with a known answer

A single server with Poisson arrivals and exponential service times is the simplest queue with an exact formula. With arrival rate λ, service rate μ and utilisation ρ = λ/μ (the letters queueing theory uses; this ρ is not a correlation and this μ is not a mean), the average wait before service is

$$W = \frac{\rho}{\mu\,(1 - \rho)}$$

```text
utilisation   simulated wait   formula    19 in 20 wait less than
       0.50   0.100 s          0.100 s    0.46 s
       0.80   0.398 s          0.400 s    1.38 s
       0.90   0.902 s          0.900 s    2.87 s
       0.95   1.948 s          1.900 s    6.08 s
```

The simulation reproduces the formula, and the table is the opening problem in full. Going from 50% to 90% utilisation multiplies the wait by nine. The last five points, 90% to 95%, double it again. The 1 − ρ in the denominator means the wait grows without limit as spare capacity vanishes. At 100% and above the formula no longer holds, because there is no average to find: the line grows for as long as you run. A simulation still prints a number, which only tells you how long the run was. At 105% it is about 25 seconds over 10,000 customers and 2,400 over a million.

The last column is the number an engineer is usually asked for, and the formula above does not give it. At 90% utilisation the average wait is 0.9 seconds, but one request in twenty waits more than 2.9 seconds. The simulation holds every customer's wait, so any percentile is one line of code.

This check matters beyond the queue. Exact formulas exist for this case and a few close relatives: several identical servers (the **Erlang C formula**, which Step 8 uses), and one server whose service times follow any distribution (the Pollaczek-Khinchine formula, which says among other things that constant service times halve the wait). Some other single changes have formulas too: priorities at one server, customers who give up (the Erlang A formula of call centres), or breakdowns. But combine two or three changes, or let the arrivals follow the time of day, and there is usually none. The simulator handles all of them with small edits. For arrivals that follow the time of day, for instance, make `rate` in `arrivals_by_small_steps` a function of each sliver's time. Validating the simulator where a formula exists is what earns the right to trust it where none does.

### Step 6: The error bar is wrong, by a lot

Simulate 200,000 customers at 90% utilisation, and put an error bar on the average wait using the formula from [How Wrong Is the Estimate](/ai/monte-carlo/error-and-sample-size/), 1.96 × s/√n (every ± on this page is such a 95% range, and not one standard error):

```text
one run of 200,000 customers: mean wait 0.917 s
error bar the usual formula gives   +/- 0.004
```

The usual formula claims ± 0.004. Now do what that page taught and test the claim. Run 300 independent simulations of the same length and see how their averages actually scatter, and how often each kind of interval contains the true value of 0.9:

```text
error bar from 20 batch means       +/- 0.108
actual spread of 300 such runs      +/- 0.078
intervals containing the truth: usual formula 0.10, batch means 0.95
correlation between one customer's wait and the next: 0.991
```

The true scatter is ± 0.078 (the second line). The formula's error bar is about twenty times too small, and its "95%" intervals contain the truth 10% of the time.

The last line shows the cause. Each customer's wait is almost identical to the previous customer's: correlation 0.991. If you waited a long time, the person behind you is waiting behind you. The formula s/√n assumes 200,000 *independent* samples. This run contains far fewer independent pieces of information, about six hundred. (The waits have a variance of 0.99. The averages of the 300 runs have a standard deviation of 0.078 ÷ 1.96 = 0.040, so a variance of 0.040², and 0.99 ÷ 0.040² is about 600.) Successive samples that resemble each other are called **autocorrelated**, and they are the rule in any simulation that evolves through time.

Two fixes, both simple.

**Independent replications.** Run the whole simulation many times with different random streams. The runs' averages are independent of each other, so the usual formula applies *to those averages*. This is the cleanest method. The error bar of the combined answer is the spread of the averages divided by the square root of their number. For the 300 runs above that is 0.078 ÷ √300, or ± 0.0045, and their mean is 0.899.

**Batch means.** If you have one long run, cut it into, say, 20 long consecutive stretches and average each. If the stretches are much longer than the time over which samples stay correlated, the 20 averages are nearly independent, and the usual formula applies to them. The batch-means line above did this and reported ± 0.108, the right order of size, and its intervals contain the truth 95% of the time.

The same problem and the same cure return in [Is the Chain Working?](/ai/monte-carlo/mcmc-diagnostics/), where the samples come from a Markov chain.

### Step 7: The start is not typical

Every run above began with an empty system: no line, idle server. That is not a typical state for a server at 90% utilisation, where there are usually several requests in the system. The first customers find a shorter line than later ones will.

```text
mean wait of the first 2,000 customers from an empty start: 0.869 s (long-run value 0.900)
```

The first 2,000 customers of a run wait 0.87 seconds on average, against a long-run 0.90. The early stretch drags the estimate down. Including it produces a bias that no amount of replication removes, because every replication starts empty too.

The standard remedy is to discard an initial stretch, the **warm-up period**, before collecting statistics. The runs in Steps 5 and 6 dropped their first 20,000 customers. How long is long enough? Average the wait of the first customer over many replications, then that of the second, and so on. See where these averages level off, and discard generously beyond that. The closer the utilisation is to 1, the longer the system takes to forget its starting state.

Sometimes the start *is* the question (how long until the first overflow after a restart?). Then you keep it, and each replication is one sample of that transient.

### Step 8: Use it to decide

With a validated simulator, compare designs. Traffic stays at 9 a second. Option one: add a second identical server. Option two: replace the server with one twice as fast.

```text
design                         mean wait   mean total time   formula for the wait
one server, 10 per second      0.864 s     0.964 s           0.9000 s
two servers, 10 per second     0.026 s     0.126 s           0.0254 s
one server, 20 per second      0.041 s     0.091 s           0.0409 s
```

Both options roughly cost double and both remove nearly all the waiting. But they differ in what a request experiences in total. Two servers give the shortest wait (0.026 seconds) and a total time of 0.126, because each request still takes 0.1 seconds of work. One fast server has a slightly longer wait and a shorter total, 0.091, because the work itself takes half as long.

The last column checks the event-queue code against exact answers. The first and third rows use the formula of Step 5. The second uses the Erlang C formula for several identical servers, which the program computes in a few lines. Both low-wait designs agree with their formulas to within a thousandth of a second.

Look also at the first row: the same system as Step 5, simulated here by the general event-queue code, reports 0.864 where the truth is 0.900. That is one run of 300,000 customers, and Step 6 says such a run carries an uncertainty of roughly ± 0.07. The number is consistent with the truth, and a reminder to compute that uncertainty before reading anything into a difference between designs.

### Step 9: When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- the system has state that carries over: queues, inventories, pools, buffers, populations
- timing matters: things wait, collide, expire or arrive in clumps
- no formula covers your combination of rules
- you want to try designs or policies before building them

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- a standard queueing formula already answers it: use the formula, and keep the simulator for checking
- you need a rare event in a long-running system (a buffer overflow once a year): plain simulation will almost never see it
- you have no data on arrival and service patterns: the output will mirror your guesses
- the question is about one moment, not about evolution: [the previous page](/ai/monte-carlo/simulating-systems/) is simpler

</div>
</div>

## What people get wrong

- **"Utilisation under 100% means no queue."** It means the queue does not grow forever. How long it typically is depends on how close to 100% you are and on how variable arrivals and service are.
- **"Random arrivals are evenly spaced."** They are clumpy. Evenly spaced arrivals would be the *least* random arrangement.
- **"I simulated a million events, so the estimate is precise."** Precision depends on the number of independent pieces of information. A million strongly correlated waits may be worth a few thousand independent ones, or fewer.
- **"Noise scales with the time step."** Trend scales with *dt*. Noise scales with √dt. Using *dt* for both makes the noise fade away as the step shrinks.
- **"A smaller time step is always more accurate, so use the smallest."** Cost grows as the step shrinks. Halve the step until the answer stops changing, then stop. Or avoid stepping altogether and jump between events.
- **"The simulation agrees with production on the average, so it is validated."** Compare the percentiles and the behaviour under load too. Many wrong models get the mean right.

## Try it yourself

{% include viz.html type="queue-sim" %}

The left plot is the number of customers in the system over two minutes. The right plot is the theory: average wait against utilisation.

1. Play the four frames at 90%. Watch how a pile-up forms from a clump of arrivals and how slowly it drains.
2. Set **Utilisation** to 50%. The server is idle for about half of the time. Clumps still lift the number of customers to eight or ten, but each spike is gone within a second or two.
3. Raise it to 95%, then 98%. Both vertical scales change. Read the amber dot against the curve, and compare the two averages in the panel. At 98% they can be far apart, because 60,000 customers are too few there.
4. Press **Run again** with a different **Seed** at 95%. The measured average moves noticeably between seeds, even with 60,000 customers. That is Step 6's autocorrelation.
5. Set **Service times** to *Always exactly 0.1 s*. The arrival pattern is unchanged, but the curve and the dot drop to half. Removing variability from service removed half the waiting.

## Build it by hand

**What you will have at the end.** A random walk, a time-stepped drifting quantity, two generators of random arrivals, a queue simulator in two forms (a single rule, and a general event queue), and the output analysis that gives its results an honest error bar.

**Before you start.** Exponential gaps from [Sampling from Any Distribution](/ai/monte-carlo/sampling-from-distributions/) and standard error from [How Wrong Is the Estimate](/ai/monte-carlo/error-and-sample-size/). Python's `heapq` module keeps a list arranged so that the smallest item can always be removed quickly.

### Build 1: A walk and a drifting quantity

```python
def walk_spread(steps: int, walkers: int, rng: np.random.Generator) -> float:
    """Spread of the final positions of many walkers who each take `steps` steps of +1 or -1."""
    moves = rng.choice([-1, 1], size=(walkers, steps))
    return float(np.std(moves.sum(axis=1)))
```

```python
def days_until_full(start: float, limit: float, growth: float, noise: float, dt: float, paths: int, rng: np.random.Generator) -> np.ndarray:
    """Step many disk-usage paths forward in time until each crosses the limit. Returns the crossing day of each."""
    level = np.full(paths, float(start))
    crossed = np.full(paths, np.nan)
    t = 0.0
    while np.isnan(crossed).any():
        t += dt
        level += growth * dt + noise * np.sqrt(dt) * rng.standard_normal(paths)
        crossed[np.isnan(crossed) & (level >= limit)] = t
    return crossed
```

All paths advance together, one time step per pass of the loop. `crossed` starts as "not yet" (`nan`) for every path and records the time of the first step at which the path is at or over the limit. The loop needs a positive `growth`. With zero or less, some paths take for ever to arrive or never do, and the loop does not end.

### Build 2: Random arrivals, two ways

```python
def arrivals_by_small_steps(rate: float, horizon: float, dt: float, rng: np.random.Generator) -> np.ndarray:
    """The definition: in every sliver of time dt an arrival happens with probability rate * dt."""
    ticks = np.arange(0, horizon, dt)
    return ticks[rng.random(len(ticks)) < rate * dt]


def arrivals_by_gaps(rate: float, count: int, rng: np.random.Generator) -> np.ndarray:
    """The shortcut: jump from one arrival to the next by an exponential gap."""
    return np.cumsum(rng.exponential(1 / rate, size=count))
```

### Build 3: The queue as one rule

```python
def queue_waits(arrivals: np.ndarray, services: np.ndarray) -> np.ndarray:
    """One server, first come first served. Each customer starts when they arrive or when the server frees up."""
    waits = np.zeros(len(arrivals))
    free_at = 0.0
    for i in range(len(arrivals)):
        start = max(arrivals[i], free_at)
        waits[i] = start - arrivals[i]
        free_at = start + services[i]
    return waits
```

`free_at` is the system's entire state: the time at which the server next becomes free.

```python
def queue_waits_fast(arrivals: np.ndarray, services: np.ndarray) -> np.ndarray:
    """The same waits without a Python loop, for long runs."""
    change = services[:-1] - np.diff(arrivals)             # work brought minus time passed, between neighbours
    backlog = np.concatenate([[0.0], np.cumsum(change)])
    return backlog - np.minimum.accumulate(np.minimum(backlog, 0.0))
```

The loop version is the definition. This version computes the same numbers with array operations, which matters when a run has millions of customers. The idea: track the backlog of work as if it could go negative, then subtract its lowest point so far. A server cannot store idle time, and that subtraction is what removes it. The program checks the two versions against each other.

### Build 4: The queue as an event loop

```python
import heapq


def many_servers(rate: float, service_rate: float, servers: int, customers: int, rng: np.random.Generator) -> tuple[float, float]:
    """Event-by-event simulation of a queue with several servers. Returns mean wait and mean total time."""
    events = [(rng.exponential(1 / rate), "arrival")]      # a heap of (time, kind): the future, in time order
    waiting: list[float] = []                              # arrival times of customers in line
    busy = served = 0
    total_wait = total_time = 0.0
    while served < customers:
        now, kind = heapq.heappop(events)
        if kind == "arrival":
            heapq.heappush(events, (now + rng.exponential(1 / rate), "arrival"))
            waiting.append(now)
        else:
            busy -= 1
        while waiting and busy < servers:                  # start service for anyone who can be served
            arrived = waiting.pop(0)
            duration = rng.exponential(1 / service_rate)
            busy += 1
            served += 1
            total_wait += now - arrived
            total_time += now - arrived + duration
            heapq.heappush(events, (now + duration, "departure"))
    return total_wait / customers, total_time / customers
```

```python
def exact_wait(rate: float, service_rate: float, servers: int) -> float:
    """Mean wait from the Erlang C formula, for Poisson arrivals and exponential service at identical servers."""
    load = rate / service_rate                             # work arriving, in units of one server's capacity
    busy_share = load / servers
    term = total = 1.0                                     # term is load^k / k!, starting at k = 0
    for k in range(1, servers):
        term *= load / k
        total += term
    all_busy = term * load / servers / (1 - busy_share)    # load^servers / servers! / (1 - busy_share)
    return all_busy / (total + all_busy) / (servers * service_rate - rate)
```

`exact_wait` is the Erlang C formula. It first works out the chance that an arriving customer finds every server busy, from the terms load^k / k! for k = 0, 1, … up to the number of servers. That chance, divided by the spare capacity (servers × service rate − arrival rate), is the mean wait. With one server it reduces to the formula of Step 5. Keep it for checking any multi-server simulation you write. It needs an arrival rate below servers × service rate, and returns a negative number otherwise.

The heap holds future events as (time, kind) pairs. Each pass removes the earliest. An arrival schedules the next arrival and joins the line. A departure frees a server. Then anyone who can start service does, and their departure is scheduled. Changing the number of servers changes one comparison. Adding breakdowns or priorities would add an event kind and a rule.

### Build 5: Runs and error bars

```python
def one_run(utilisation: float, customers: int, rng: np.random.Generator, service_rate: float = 10.0) -> np.ndarray:
    """Waits of `customers` successive customers at a single server, starting from an empty system."""
    arrivals = arrivals_by_gaps(utilisation * service_rate, customers, rng)
    services = rng.exponential(1 / service_rate, size=customers)
    return queue_waits_fast(arrivals, services)
```

```python
def naive_interval(waits: np.ndarray) -> tuple[float, float]:
    half = 1.96 * np.std(waits, ddof=1) / np.sqrt(len(waits))
    return waits.mean() - half, waits.mean() + half


def batch_interval(waits: np.ndarray, batches: int = 20) -> tuple[float, float]:
    """Cut the run into long stretches, average each, and treat the averages as the independent samples."""
    means = waits[: len(waits) // batches * batches].reshape(batches, -1).mean(axis=1)
    half = 2.09 * np.std(means, ddof=1) / np.sqrt(batches)          # 2.09 replaces 1.96 when there are only 20 samples
    return means.mean() - half, means.mean() + half
```

With only 20 batch means, the multiplier for a 95% interval is 2.09 instead of 1.96. The larger number allows for the extra uncertainty in a spread estimated from few values. It belongs to 20 batches: with 10 it is 2.26, and with 5 it is 2.78.

### Build 6: The experiments

```python
rng = np.random.default_rng(0)

print("steps   spread of final position   sqrt(steps)")
for steps in (100, 400, 1_600):
    print(f"{steps:5d}   {walk_spread(steps, 10_000, rng):6.2f}                     {np.sqrt(steps):.0f}")
```

```python
for dt in (1.0, 0.1):
    days = days_until_full(start=300, limit=500, growth=2.0, noise=10.0, dt=dt, paths=20_000, rng=rng)
    print(f"disk full (step {dt:3.1f} day): mean day {days.mean():5.1f}   5% of paths by day {np.percentile(days, 5):4.1f}   95% by day {np.percentile(days, 95):5.1f}")
```

```python
slow = arrivals_by_small_steps(rate=9.0, horizon=2_000.0, dt=0.0005, rng=rng)
quick = arrivals_by_gaps(rate=9.0, count=18_000, rng=rng)
for name, times in (("small steps", slow), ("gaps", quick)):
    gaps = np.diff(times)
    per_second = np.bincount(times[times < 1_900].astype(int), minlength=1_900)    # whole seconds that both lists cover
    print(f"arrivals by {name:11s}: mean gap {gaps.mean():.4f}  gaps over 0.3 s {np.mean(gaps > 0.3):.4f}  per second: mean {per_second.mean():.2f} variance {per_second.var():.2f}")
print(f"exact                  : mean gap {1 / 9:.4f}  gaps over 0.3 s {np.exp(-2.7):.4f}  per second: mean 9.00 variance 9.00")
```

```python
arrive = np.array([0.0, 1.0, 1.5, 4.0, 4.2])
serve = np.array([2.0, 1.0, 1.0, 0.5, 1.0])
print("\nfive customers wait", queue_waits(arrive, serve), " fast version agrees:", np.allclose(queue_waits(arrive, serve), queue_waits_fast(arrive, serve)))
```

```python
print("\nutilisation   simulated wait   formula    19 in 20 wait less than")
for utilisation in (0.5, 0.8, 0.9, 0.95):
    waits = one_run(utilisation, 2_000_000, rng)[20_000:]
    print(f"{utilisation:11.2f}   {waits.mean():.3f} s          {utilisation / (10 * (1 - utilisation)):.3f} s    {np.percentile(waits, 95):.2f} s")
```

```python
truth, runs, length, warm = 0.9, 300, 220_000, 20_000
naive_hits = batch_hits = 0
means = []
for _ in range(runs):
    waits = one_run(0.9, length, rng)[warm:]
    means.append(waits.mean())
    low, high = naive_interval(waits)
    naive_hits += low <= truth <= high
    low, high = batch_interval(waits)
    batch_hits += low <= truth <= high
waits = one_run(0.9, length, rng)[warm:]
print(f"\none run of {length - warm:,d} customers: mean wait {waits.mean():.3f} s")
print(f"error bar the usual formula gives   +/- {1.96 * np.std(waits, ddof=1) / np.sqrt(len(waits)):.3f}")
print(f"error bar from 20 batch means       +/- {(batch_interval(waits)[1] - batch_interval(waits)[0]) / 2:.3f}")
print(f"actual spread of {runs} such runs      +/- {1.96 * np.std(means):.3f}")
print(f"intervals containing the truth: usual formula {naive_hits / runs:.2f}, batch means {batch_hits / runs:.2f}")
neighbours = np.corrcoef(waits[:-1], waits[1:])[0, 1]
print(f"correlation between one customer's wait and the next: {neighbours:.3f}")
```

```python
early = np.mean([one_run(0.9, 2_000, rng).mean() for _ in range(2_000)])
print(f"mean wait of the first 2,000 customers from an empty start: {early:.3f} s (long-run value 0.900)")
```

```python
print("\ndesign                         mean wait   mean total time   formula for the wait")
for label, service_rate, servers in (("one server, 10 per second", 10.0, 1), ("two servers, 10 per second", 10.0, 2), ("one server, 20 per second", 20.0, 1)):
    wait, total = many_servers(9.0, service_rate, servers, 300_000, rng)
    print(f"{label:28s}   {wait:.3f} s     {total:.3f} s           {exact_wait(9.0, service_rate, servers):.4f} s")
```

### Check it

Run the complete program. It takes a few seconds and prints:

```text
steps   spread of final position   sqrt(steps)
  100     9.96                     10
  400    19.83                     20
 1600    39.66                     40
disk full (step 1.0 day): mean day 103.3   5% of paths by day 43.0   95% by day 200.0
disk full (step 0.1 day): mean day 100.9   5% of paths by day 42.0   95% by day 196.8
arrivals by small steps: mean gap 0.1122  gaps over 0.3 s 0.0694  per second: mean 8.91 variance 9.11
arrivals by gaps       : mean gap 0.1106  gaps over 0.3 s 0.0670  per second: mean 9.04 variance 9.38
exact                  : mean gap 0.1111  gaps over 0.3 s 0.0672  per second: mean 9.00 variance 9.00

five customers wait [0.  1.  1.5 0.  0.3]  fast version agrees: True

utilisation   simulated wait   formula    19 in 20 wait less than
       0.50   0.100 s          0.100 s    0.46 s
       0.80   0.398 s          0.400 s    1.38 s
       0.90   0.902 s          0.900 s    2.87 s
       0.95   1.948 s          1.900 s    6.08 s

one run of 200,000 customers: mean wait 0.917 s
error bar the usual formula gives   +/- 0.004
error bar from 20 batch means       +/- 0.108
actual spread of 300 such runs      +/- 0.078
intervals containing the truth: usual formula 0.10, batch means 0.95
correlation between one customer's wait and the next: 0.991
mean wait of the first 2,000 customers from an empty start: 0.869 s (long-run value 0.900)

design                         mean wait   mean total time   formula for the wait
one server, 10 per second      0.864 s     0.964 s           0.9000 s
two servers, 10 per second     0.026 s     0.126 s           0.0254 s
one server, 20 per second      0.041 s     0.091 s           0.0409 s
```

- The five-customer waits match the hand-worked table, and the fast version agrees with the loop.
- Simulated waits match the formula at four utilisations. The 95% row is the furthest off, as the row with the longest memory should be.
- Both arrival generators match the exact gap and count statistics.

**Break it on purpose.** In `days_until_full`, change `np.sqrt(dt)` to `dt`. The disk rows become:

```text
disk full (step 1.0 day): mean day 103.3   5% of paths by day 43.0   95% by day 200.0
disk full (step 0.1 day): mean day 100.3   5% of paths by day 76.8   95% by day 128.4
```

With a step of one day nothing changes, since √1 = 1. With a step of a tenth of a day, the early-fill date moves from day 42 to day 77: most of the risk has disappeared. The model's answer now moves further with every smaller step (day 92 with a step of a hundredth), while a correct model's settles down. This bug is invisible if you only ever test with dt = 1, and it is the reason for Step 2's advice to rerun with a smaller step.

### Take it further

1. **Your turn.** A help desk has one agent. Calls arrive at 5 an hour and take 10 minutes on average (both random, as on this page). What is the utilisation and the average wait? What happens to the wait if calls rise to 5.7 an hour? *Answer: the agent can handle 6 an hour, so utilisation is 5/6 = 83% and the wait is (5/6) / (6 × 1/6) = 0.83 hours, 50 minutes. At 5.7 an hour, utilisation is 95% and the wait is 0.95 / (6 × 0.05) = 3.2 hours.*
2. Make service times constant (always 0.1 seconds) in `one_run` and rebuild the utilisation table. Compare with half the formula's value.
3. Add impatience to `many_servers`: a customer who has waited more than one second leaves. Report the share who leave at 90% and 99% utilisation. (About 5% and 8%.)
4. At 95% utilisation, average the wait of each customer number over 500 replications. Print the mean of the 200 customers around number 100, 300, 1,000, 3,000 and 10,000, and use it to choose a warm-up period. (About 0.75, 1.2, 1.7, 1.8 and 1.9 seconds, against a long-run 1.9. Discard 10,000 or more.)
5. Try batch means with 2,000 batches of 100 customers instead of 20 of 10,000. What happens to the coverage, and why? (It falls from about 0.94 to 0.68. A stretch of 100 customers is shorter than the queue's memory, so neighbouring averages still resemble each other. With 200 batches of 1,000 the loss is too small to see in 300 runs.)
6. Change `days_until_full` into a simulator for a quantity that is pulled back towards a target: start at 400, with trend = 0.1 × (300 − level) and noise 10. Step 20,000 paths for 200 days. Where is the average on day 10, and what spread do the paths settle to? Run it with steps of 1 and 0.1. *Answer: the average decays towards 300, reaching about 337 on day 10 (the gap of 100 shrinks by the factor e⁻¹ every 10 days). The spread settles near 22.4, which is noise ÷ √(2 × 0.1). A step of 1 gives about 23.0, which is 3% too wide. A step of 0.1 gives 22.4, give or take 0.1 from one run to the next.*

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
time stepping (continuous change):
    repeat:
        x = x + trend * dt + noise * sqrt(dt) * normal()
        t = t + dt

discrete-event simulation:
    events = { first arrival }              # future events, in time order
    while events remain:
        now, event = remove earliest from events
        update state for this event
        schedule the events it causes       # next arrival, a departure, ...

output analysis:
    discard the warm-up period
    either: run R independent replications, error bar from the R means
    or:     cut one long run into ~20 batches, error bar from the batch means
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Processes that unfold in time: a random walk, a drifting quantity, random arrivals, and a queue with honest error bars."""
import heapq

import numpy as np


def walk_spread(steps: int, walkers: int, rng: np.random.Generator) -> float:
    """Spread of the final positions of many walkers who each take `steps` steps of +1 or -1."""
    moves = rng.choice([-1, 1], size=(walkers, steps))
    return float(np.std(moves.sum(axis=1)))


def days_until_full(start: float, limit: float, growth: float, noise: float, dt: float, paths: int, rng: np.random.Generator) -> np.ndarray:
    """Step many disk-usage paths forward in time until each crosses the limit. Returns the crossing day of each."""
    level = np.full(paths, float(start))
    crossed = np.full(paths, np.nan)
    t = 0.0
    while np.isnan(crossed).any():
        t += dt
        level += growth * dt + noise * np.sqrt(dt) * rng.standard_normal(paths)
        crossed[np.isnan(crossed) & (level >= limit)] = t
    return crossed


def arrivals_by_small_steps(rate: float, horizon: float, dt: float, rng: np.random.Generator) -> np.ndarray:
    """The definition: in every sliver of time dt an arrival happens with probability rate * dt."""
    ticks = np.arange(0, horizon, dt)
    return ticks[rng.random(len(ticks)) < rate * dt]


def arrivals_by_gaps(rate: float, count: int, rng: np.random.Generator) -> np.ndarray:
    """The shortcut: jump from one arrival to the next by an exponential gap."""
    return np.cumsum(rng.exponential(1 / rate, size=count))


def queue_waits(arrivals: np.ndarray, services: np.ndarray) -> np.ndarray:
    """One server, first come first served. Each customer starts when they arrive or when the server frees up."""
    waits = np.zeros(len(arrivals))
    free_at = 0.0
    for i in range(len(arrivals)):
        start = max(arrivals[i], free_at)
        waits[i] = start - arrivals[i]
        free_at = start + services[i]
    return waits


def queue_waits_fast(arrivals: np.ndarray, services: np.ndarray) -> np.ndarray:
    """The same waits without a Python loop, for long runs."""
    change = services[:-1] - np.diff(arrivals)             # work brought minus time passed, between neighbours
    backlog = np.concatenate([[0.0], np.cumsum(change)])
    return backlog - np.minimum.accumulate(np.minimum(backlog, 0.0))


def many_servers(rate: float, service_rate: float, servers: int, customers: int, rng: np.random.Generator) -> tuple[float, float]:
    """Event-by-event simulation of a queue with several servers. Returns mean wait and mean total time."""
    events = [(rng.exponential(1 / rate), "arrival")]      # a heap of (time, kind): the future, in time order
    waiting: list[float] = []                              # arrival times of customers in line
    busy = served = 0
    total_wait = total_time = 0.0
    while served < customers:
        now, kind = heapq.heappop(events)
        if kind == "arrival":
            heapq.heappush(events, (now + rng.exponential(1 / rate), "arrival"))
            waiting.append(now)
        else:
            busy -= 1
        while waiting and busy < servers:                  # start service for anyone who can be served
            arrived = waiting.pop(0)
            duration = rng.exponential(1 / service_rate)
            busy += 1
            served += 1
            total_wait += now - arrived
            total_time += now - arrived + duration
            heapq.heappush(events, (now + duration, "departure"))
    return total_wait / customers, total_time / customers


def exact_wait(rate: float, service_rate: float, servers: int) -> float:
    """Mean wait from the Erlang C formula, for Poisson arrivals and exponential service at identical servers."""
    load = rate / service_rate                             # work arriving, in units of one server's capacity
    busy_share = load / servers
    term = total = 1.0                                     # term is load^k / k!, starting at k = 0
    for k in range(1, servers):
        term *= load / k
        total += term
    all_busy = term * load / servers / (1 - busy_share)    # load^servers / servers! / (1 - busy_share)
    return all_busy / (total + all_busy) / (servers * service_rate - rate)


def one_run(utilisation: float, customers: int, rng: np.random.Generator, service_rate: float = 10.0) -> np.ndarray:
    """Waits of `customers` successive customers at a single server, starting from an empty system."""
    arrivals = arrivals_by_gaps(utilisation * service_rate, customers, rng)
    services = rng.exponential(1 / service_rate, size=customers)
    return queue_waits_fast(arrivals, services)


def naive_interval(waits: np.ndarray) -> tuple[float, float]:
    half = 1.96 * np.std(waits, ddof=1) / np.sqrt(len(waits))
    return waits.mean() - half, waits.mean() + half


def batch_interval(waits: np.ndarray, batches: int = 20) -> tuple[float, float]:
    """Cut the run into long stretches, average each, and treat the averages as the independent samples."""
    means = waits[: len(waits) // batches * batches].reshape(batches, -1).mean(axis=1)
    half = 2.09 * np.std(means, ddof=1) / np.sqrt(batches)          # 2.09 replaces 1.96 when there are only 20 samples
    return means.mean() - half, means.mean() + half


def main() -> None:
    rng = np.random.default_rng(0)

    print("steps   spread of final position   sqrt(steps)")
    for steps in (100, 400, 1_600):
        print(f"{steps:5d}   {walk_spread(steps, 10_000, rng):6.2f}                     {np.sqrt(steps):.0f}")

    for dt in (1.0, 0.1):
        days = days_until_full(start=300, limit=500, growth=2.0, noise=10.0, dt=dt, paths=20_000, rng=rng)
        print(f"disk full (step {dt:3.1f} day): mean day {days.mean():5.1f}   5% of paths by day {np.percentile(days, 5):4.1f}   95% by day {np.percentile(days, 95):5.1f}")

    slow = arrivals_by_small_steps(rate=9.0, horizon=2_000.0, dt=0.0005, rng=rng)
    quick = arrivals_by_gaps(rate=9.0, count=18_000, rng=rng)
    for name, times in (("small steps", slow), ("gaps", quick)):
        gaps = np.diff(times)
        per_second = np.bincount(times[times < 1_900].astype(int), minlength=1_900)    # whole seconds that both lists cover
        print(f"arrivals by {name:11s}: mean gap {gaps.mean():.4f}  gaps over 0.3 s {np.mean(gaps > 0.3):.4f}  per second: mean {per_second.mean():.2f} variance {per_second.var():.2f}")
    print(f"exact                  : mean gap {1 / 9:.4f}  gaps over 0.3 s {np.exp(-2.7):.4f}  per second: mean 9.00 variance 9.00")

    arrive = np.array([0.0, 1.0, 1.5, 4.0, 4.2])
    serve = np.array([2.0, 1.0, 1.0, 0.5, 1.0])
    print("\nfive customers wait", queue_waits(arrive, serve), " fast version agrees:", np.allclose(queue_waits(arrive, serve), queue_waits_fast(arrive, serve)))

    print("\nutilisation   simulated wait   formula    19 in 20 wait less than")
    for utilisation in (0.5, 0.8, 0.9, 0.95):
        waits = one_run(utilisation, 2_000_000, rng)[20_000:]
        print(f"{utilisation:11.2f}   {waits.mean():.3f} s          {utilisation / (10 * (1 - utilisation)):.3f} s    {np.percentile(waits, 95):.2f} s")

    truth, runs, length, warm = 0.9, 300, 220_000, 20_000
    naive_hits = batch_hits = 0
    means = []
    for _ in range(runs):
        waits = one_run(0.9, length, rng)[warm:]
        means.append(waits.mean())
        low, high = naive_interval(waits)
        naive_hits += low <= truth <= high
        low, high = batch_interval(waits)
        batch_hits += low <= truth <= high
    waits = one_run(0.9, length, rng)[warm:]
    print(f"\none run of {length - warm:,d} customers: mean wait {waits.mean():.3f} s")
    print(f"error bar the usual formula gives   +/- {1.96 * np.std(waits, ddof=1) / np.sqrt(len(waits)):.3f}")
    print(f"error bar from 20 batch means       +/- {(batch_interval(waits)[1] - batch_interval(waits)[0]) / 2:.3f}")
    print(f"actual spread of {runs} such runs      +/- {1.96 * np.std(means):.3f}")
    print(f"intervals containing the truth: usual formula {naive_hits / runs:.2f}, batch means {batch_hits / runs:.2f}")
    neighbours = np.corrcoef(waits[:-1], waits[1:])[0, 1]
    print(f"correlation between one customer's wait and the next: {neighbours:.3f}")

    early = np.mean([one_run(0.9, 2_000, rng).mean() for _ in range(2_000)])
    print(f"mean wait of the first 2,000 customers from an empty start: {early:.3f} s (long-run value 0.900)")

    print("\ndesign                         mean wait   mean total time   formula for the wait")
    for label, service_rate, servers in (("one server, 10 per second", 10.0, 1), ("two servers, 10 per second", 10.0, 2), ("one server, 20 per second", 20.0, 1)):
        wait, total = many_servers(9.0, service_rate, servers, 300_000, rng)
        print(f"{label:28s}   {wait:.3f} s     {total:.3f} s           {exact_wait(9.0, service_rate, servers):.4f} s")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Capacity planning.** Web servers, call centres, hospital emergency departments and checkout lanes are all queues, and the curve from Step 5 is why operators aim for utilisation well below 100%.
- **Networks.** Packet-level simulators such as ns-3 are discrete-event simulators: every packet transmission, arrival and timeout is an event on a time-ordered list.
- **Manufacturing and logistics.** Factories, warehouses and ports are simulated before they are built, to find the station where work will pile up.
- **Finance.** Prices are modelled as a random walk in the logarithm of the price and stepped forward as in Step 2. [Project: Pricing an Option](/ai/monte-carlo/project-option-pricing/) builds on exactly this.
- **Epidemics and chemistry.** Infections and chemical reactions are events at random moments whose rates depend on the current state. The Gillespie algorithm simulates them event by event, drawing an exponential gap to the next event each time.
- **Diffusion models.** Image generators that turn noise into pictures do so by stepping a process of this trend-plus-noise form through time, with a learned trend.
- **Testing distributed systems.** Deterministic simulation testing runs a whole cluster inside a discrete-event simulator with a seeded clock and network, so that a rare failure can be replayed exactly.

## Limits

- **Output analysis is where the errors hide.** Warm-up bias and autocorrelation both produce confident wrong numbers. Budget as much care for them as for the model.
- **Near saturation, runs must be very long.** At 99% utilisation the system's memory spans tens of thousands of customers, and a run needs many multiples of that.
- **Rare events in long processes are out of reach of plain simulation.** They need the techniques of [Importance Sampling](/ai/monte-carlo/importance-sampling/) or special splitting methods.
- **Time stepping has discretisation error** on top of sampling error. Only comparison across step sizes reveals it.
- **The Poisson assumption is often wrong in the direction that hurts.** Real traffic is burstier than independent arrivals, with daily cycles and correlated surges, and real queues are correspondingly worse. Drive the simulator with recorded arrival times when you have them.

## Check yourself

<details class="check">
<summary>A random walker takes 10,000 steps of ±1. About how far from the start do you expect to find them, and is the walk more likely to end at 0 or at 100?</summary>
<p>The spread is √10,000 = 100, so typically within a hundred or so steps of the start. The single most likely end point is still 0, since the distribution is a bell centred there, though the chance of landing exactly on 0 is small.</p>
</details>

<details class="check">
<summary>You halve the time step in a trend-plus-noise simulation. By what factor does each step's trend contribution change, and each step's noise contribution?</summary>
<p>The trend per step halves. The noise per step is multiplied by 1/√2, about 0.71. There are twice as many steps, so the total trend is unchanged, and the total noise variance (twice as many steps, each with half the variance) is unchanged too.</p>
</details>

<details class="check">
<summary>Buses arrive as a Poisson process, one every 10 minutes on average. You have been waiting 8 minutes. How much longer do you expect to wait?</summary>
<p>Ten minutes. The process has no memory, so the time already waited tells you nothing. (Real buses run to a timetable and are not a Poisson process, which is why this feels wrong.)</p>
</details>

<details class="check">
<summary>A queue is at 80% utilisation with an average wait of 0.4 seconds. Traffic grows by 12.5%, to 90%. What happens to the wait?</summary>
<p>It rises to 0.9 seconds, more than double, for a 12.5% rise in load. The wait is proportional to ρ/(1 − ρ), which is 4 at 80% and 9 at 90%.</p>
</details>

<details class="check">
<summary>Why does s/√n give far too small an error bar for the average wait from one long queue simulation?</summary>
<p>The formula assumes the n samples are independent. Successive waits are almost identical, so the run holds far fewer independent pieces of information than n. Use independent replications, or batch means with batches much longer than the correlation between samples lasts.</p>
</details>

<details class="check">
<summary>You run 50 independent replications from an empty system without discarding a warm-up period, and get a tight confidence interval. What is wrong with it?</summary>
<p>It is tight around a biased value. Every replication includes the untypically quiet start, so every average is pulled low. Replication reduces random scatter and does nothing about a bias shared by all replications.</p>
</details>
