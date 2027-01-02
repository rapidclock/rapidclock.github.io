---
title: "Simulating a System"
description: "The most widely used form of Monte Carlo: describe each uncertain input as a distribution, push thousands of draws through a model, and read the decision off the spread of results. Build a schedule-risk model and learn the four places such models go wrong."
level: Intermediate
time: 25 min
math: true
prereqs:
  - /ai/monte-carlo/sampling-from-distributions/
  - /ai/monte-carlo/error-and-sample-size/
next:
  - /ai/monte-carlo/simulating-processes/
papers:
  - savage-2002
---

## The problem

You are planning a release. There are seven tasks. For each, the team gives a most likely duration, and you add them up along the plan:

```text
design 5  ->  backend 12  \                  security 3   \
              frontend 10 /  integration 4 -> load test 4 /  launch prep 2
```

Backend and frontend run side by side, so that stage takes the longer of the two, 12 days. The same goes for the security review and the load test, 4 days. The total is 5 + 12 + 4 + 4 + 2 = 27 working days. You tell the business 27 days.

Every number in that sum was the team's honest best guess. Nobody padded and nobody was optimistic.

By the end of this page you will have simulated this plan 200,000 times, and it finishes within 27 days in **2.5%** of them. The typical outcome is 34 days. A promise the business can rely on four times in five is 38 days.

The single-number plan was not slightly off. It named an outcome that almost never happens, using only reasonable inputs.

So the question for this page: **when a result depends on several uncertain inputs, how do you find the whole range of outcomes and their chances, and which inputs are responsible?**

## Building the idea

### Step 1: Give each input a range

Ask the team for three numbers per task instead of one: the duration if things go well, the most likely duration, and the duration if things go badly.

| Task | Optimistic | Most likely | Pessimistic |
| --- | --- | --- | --- |
| Design | 3 | 5 | 10 |
| Backend | 8 | 12 | 25 |
| Frontend | 6 | 10 | 18 |
| Integration | 3 | 4 | 9 |
| Security review | 2 | 3 | 8 |
| Load test | 2 | 4 | 7 |
| Launch prep | 1 | 2 | 4 |

Look at the backend row. It can finish 4 days early or 13 days late. Every row leans the same way. A task cannot take less than zero time, and there are many more ways for work to go wrong than to go unusually well.

Three numbers are not yet a distribution. The simplest curve that fits them is a triangle: zero at the optimistic value, rising in a straight line to a peak at the most likely value, falling in a straight line to zero at the pessimistic value. This is the **triangular distribution**, and `rng.triangular(low, likely, high)` draws from it.

A lopsided triangle's average is not at its peak. It is the average of the three corners. For the backend that is (8 + 12 + 25) / 3 = 15 days, three more than the "most likely" 12. **The most likely value of a quantity with a long right tail is less than its average**, and the plan was built entirely out of most likely values.

### Step 2: Run the plan many times

The model is the arithmetic you already did by hand: add along the plan, taking the larger of the two side-by-side tasks at each fork. One **trial** draws a duration for every task and computes the finish day. Do it 200,000 times.

```text
plan from most likely values   27.0 days
plan from average values       33.0 days
independent tasks            mean  34.1   P50  33.9   P80  37.6   P95  41.3   on plan   2.5%
```

Three numbers, and the gaps between them have different causes.

**From 27 to 33: lopsided inputs.** Replace each most likely value by the task's average and redo the hand calculation. The plan becomes 33 days. Six days of the shortfall come from nothing more than using peaks where averages were needed.

**From 33 to 34.1: the forks.** Even with averages for inputs, the hand calculation is still a day short of the true mean. The cause is the `max`. Backend averages 15 days and frontend 11.3, so the hand calculation takes 15 for that stage. But in the trials where frontend happens to run longer than backend, the stage takes *frontend's* time, which is more than backend's. The stage can only ever be made longer by the second task, never shorter. So the average of the larger is more than the larger of the averages.

This second effect has a name, the **flaw of averages**: putting average inputs into a model does not give the average output, unless the model is a straight line in its inputs: sums and fixed multiples. (One exception is a product of independent inputs, as in exercise 1.) Any `max`, `min`, `if`, capacity limit or deadline breaks it. Most real models are full of them.

**The spread.** The mean is not what you would promise anyway. Half of all trials finish by day 33.9, the median or **P50**. Four in five finish by day 37.6, the **P80**. Nineteen in twenty finish by day 41.3, the **P95**. Which of these to quote depends on what being late costs. The single number 27 could never express that choice.

### Step 3: Inputs that move together

Step 2 drew every task independently. That assumes that when the backend overruns, the frontend is no more likely to. In practice tasks share causes: the requirements were vague, two engineers left, the test environment is unreliable. A bad project is bad everywhere.

Model the shared cause directly. For each trial, draw one **common factor**, a multiplier near 1, and stretch every task in that trial by it. Here the factor is lognormal with median 1 and spread 0.2, so in a typical bad trial everything takes about 20% longer and in a typical good one about 20% less.

```text
independent tasks            mean  34.1   P50  33.9   P80  37.6   P95  41.3   on plan   2.5%
with a shared factor         mean  34.8   P50  33.9   P80  41.2   P95  49.7   on plan  16.4%
```

The median has not moved at all: 33.9 both times. The P95 has gone from 41 days to almost 50. (The mean creeps up from 34.1 to 34.8, because a factor with median 1 that can stretch further than it can shrink averages 1.02.)

When tasks are independent, their surprises partly cancel: one runs long, another runs short. A shared cause removes the cancelling, because the surprises now arrive together. The middle of the distribution is unaffected and the tails stretch, in both directions. The chance of making the 27-day plan went *up* too, from 2.5% to 16%, because a uniformly good project is also possible now.

Assuming independence is the most common way a simulation understates risk. It is also the most comfortable assumption to make, since it needs no extra numbers. If you remember one thing from this page, make it this: **ask what the inputs have in common.**

### Step 4: Things that may or may not happen

Some uncertainty is not a range. It is an event. Suppose there is a 1 in 10 chance that the security review finds a blocker, and fixing it takes somewhere between 5 and 20 days, most likely 10.

In each trial, flip a weighted coin. If the event happens, draw its cost and add it.

```text
shared factor and blocker    mean  36.0   P50  34.9   P80  43.1   P95  52.5   on plan  14.7%
```

The median moved by one day. The P95 moved by three. Rare events barely touch the typical outcome and pile up among the bad ones: a blocker hits 10% of all trials, and 46% of those beyond the P95. So a plan judged by its P50 will hardly notice them, and a plan judged by its P95 will.

### Step 5: Which inputs matter?

A distribution of outcomes tells you how worried to be. It does not tell you what to do. For that you need to know which inputs drive the result. This is **sensitivity analysis**, and the trials you have already run contain the answer.

Two measurements, both computed from the independent run of Step 2:

```text
task          correlation with finish   on the critical path
design          0.36                    100.0%
backend         0.77                     78.8%
frontend        0.14                     21.2%
integration     0.32                    100.0%
security        0.19                     48.0%
load test       0.14                     52.0%
launch prep     0.15                    100.0%
```

**Correlation with the finish day** asks: across trials, when this task ran long, did the project run long? Backend's 0.77 says the project's fate is mostly backend's fate. Nothing else is above 0.4.

**On the critical path** asks: in what share of trials did this task actually determine the finish day? Tasks in sequence always do. Of the two build tasks, backend was the slower one in 79% of trials. Speeding up frontend can only help in the other 21%.

Now test a decision. Suppose an extra engineer could cap the worst case of one build task. Which one?

```text
cap backend worst at 16      mean  31.6   P50  31.5   P80  34.1   P95  36.5   on plan   5.2%
cap frontend worst at 12     mean  33.7   P50  33.4   P80  37.4   P95  41.2   on plan   4.1%
```

Capping backend's worst case at 16 days pulls the P80 from 37.6 to 34.1. Capping frontend's worst case, a similar-sized improvement to that task, moves the P80 from 37.6 to 37.4, which is nothing. The sensitivity table predicted both results.

A sorted bar chart of these correlations is one form of **tornado chart**, the standard way to present sensitivity to a decision-maker. (The classic form plots, for each input, how far the output swings when that input alone moves from its low value to its high one.) For models where inputs interact strongly, a more thorough method called **variance-based sensitivity** (or Sobol indices) apportions the output's variance among the inputs. The correlation table is the place to start.

### Step 6: The result is only as good as the ranges

One more run. Keep the same three numbers per task and change only the curve drawn through them. The **PERT distribution** is a smooth hump through the same three points that puts less weight near the extremes than a triangle does.

```text
PERT curves, independent     mean  30.8   P50  30.6   P80  33.6   P95  36.7   on plan  12.3%
```

Same optimistic, most likely and pessimistic values. The mean drops from 34.1 to 30.8 and the P95 from 41.3 to 36.7. Nothing about the project changed, only an assumption about curve shape that nobody on the team has an opinion about.

This is the sobering part of the method. The percentages in the output look precise, and they are precise *given the inputs*. [The standard error](/ai/monte-carlo/error-and-sample-size/) of these estimates is tiny. The uncertainty that matters is in the input distributions, and no number of trials reduces it.

Where input distributions come from, in decreasing order of trustworthiness:

1. **Data.** If you have records of how long similar tasks took, use them. Step 7 shows how.
2. **Reference classes.** How late have this team's last ten projects been, relative to plan? That ratio, applied to the current plan, is often a better forecast than any task-by-task model.
3. **Expert ranges.** The three-point estimates above. Their well-documented weakness is that people's ranges are too narrow. In calibration studies, the ranges that experts say they are 90% sure of contain the true value far less than 90% of the time, often closer to half. Widen the ranges, or better, check a team's past ranges against what happened.

Always rerun with the main assumptions changed, as this step did. If the decision survives, it is robust. If it flips, you have learned which assumption to go and investigate.

### Step 7: Inputs from records

Suppose the ticket tracker holds the durations of 40 past tasks about the size of the backend. That is better evidence than anybody's three guesses. There are three ways to turn 40 numbers into something you can draw from 200,000 times.

1. **Resample the records.** Draw one of the 40 values at random, with all 40 equally likely, every time you need a duration. It assumes nothing about shape. It is also the central move of [The Bootstrap](/ai/monte-carlo/bootstrap/), two pages on.
2. **Draw lines between the records.** Sort them and treat the sorted list as a table of the distribution: the smallest record sits at 0%, the largest at 100%, and the others are spaced evenly between. Then use the table lookup from [Sampling from Any Distribution](/ai/monte-carlo/sampling-from-distributions/): draw a uniform number and read across. The draws now fall between the records as well as on them.
3. **Fit a named shape.** For durations, sizes and delays, which cannot be negative and have a long right tail, the usual choice is the lognormal. Fitting it takes two numbers: the mean and the standard deviation of the *logarithms* of the records. Those are the two arguments of `rng.lognormal`.

Whichever you choose, print a few of its percentiles beside the records' own before using it. The program does this for 40 made-up records. Because they are made up, drawn from a known curve, the last row can show the truth as well, which you never have at work.

```text
40 recorded durations: smallest 4.6, largest 25.2 days
                           P50    P90    P99   beyond the largest record
the records themselves     12.3   16.6   24.9    0.00%
resample the records       12.2   16.5   25.2    0.00%
lines between records      12.3   16.5   24.9    0.00%
fitted lognormal           12.0   18.3   25.9    1.24%
the curve they came from   12.0   18.7   27.0    1.69%
```

All three agree with the records in the middle, and with the truth: about 12 days. They part company in the tail, which is where the decision is made.

Read the last column. The first two methods can never produce a value above the largest record, 25.2 days. The curve the records came from puts 1.7% of its tasks above that, about one task in sixty, and 40 records simply have not met one yet. **Records do not tell you how far beyond the largest value the next one can lie.** They do tell you how often to expect one. Each of 41 independent durations is equally likely to be the longest, so a new one beats all 40 records about once in 41 times, or 2.4%, whatever the shape of the curve. Resampling answers "never", and the fitted curve answers 1.2%. That figure comes from the shape you chose and not from the data: another long-tailed shape that fits the 40 records equally well could give a quite different answer. When the decision depends on the far tail, say which of the two assumptions the number rests on.

Putting the fitted curve in place of the backend's triangle changes the forecast:

```text
backend from the records     mean  32.6   P50  32.2   P80  35.8   P95  40.2   on plan   7.0%
```

The P80 is 35.8 days, against 37.6 from the three-point guess. Neither number is the right one in any absolute sense. But the 35.8 has 40 observations behind it, and the 37.6 has three guesses.

### Step 8: When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- several uncertain inputs combined by logic with forks, limits or conditions
- the decision depends on a tail or a threshold (a deadline, a budget, a capacity)
- you can describe the inputs' ranges and what they share
- you need to explain a risk to people who do not read formulas: a histogram does it

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- the model is pure addition of independent inputs: means and variances add, no simulation needed
- nobody can defend the input ranges: the output will be a precise picture of a guess
- the real uncertainty is in the model's structure (a task nobody listed), which no input range covers
- the system evolves through time with queues and feedback: that needs [the next page](/ai/monte-carlo/simulating-processes/)

</div>
</div>

## What people get wrong

- **"Our estimates are unbiased, so errors will average out."** Step 2 used unbiased-looking inputs and missed by seven days. Lopsided ranges and forks push every plan in the same direction: later.
- **"More trials make the forecast more accurate."** They make the *arithmetic* more accurate. The forecast's quality is the input ranges' quality.
- **"The mean is the forecast."** With the shared factor and the blocker, the mean is 36.0 days. Fifty-five percent of trials finish sooner than that, and one in twenty takes more than 52. A single number cannot carry both facts. Quote percentiles, and say which one.
- **"We don't know the correlation, so we left it at zero."** Zero is a number too, and usually the least plausible one. If you cannot estimate it, run with and without a shared factor and show both.
- **"P80 means we are 80% sure."** It means 80% of trials *of this model* finished by then. Risks that are not in the model are not in the percentage.
- **"The simulation says the project is fine."** A simulation is a way of working out the consequences of your assumptions. It does not check them.

## Try it yourself

{% include viz.html type="schedule-sim" %}

1. Press **Run 1 trial** a few times. Each press is one possible future: watch which of the side-by-side tasks ends up on the highlighted path, and where the finish day lands relative to the plan's marker.
2. Press **Run 2,000**. How much of the histogram is to the left of the plan?
3. Read the *critical* percentages under the build tasks. Which one would you spend money on?
4. Press **Clear**, set **Shared factor** to 0.2 and run 2,000 again. Compare the P50 and the P95 with the first run.
5. Turn on the **Risk event** and run again. The right-hand tail grows longer and heavier, and the P50 barely moves.

## Build it by hand

**What you will have at the end.** A schedule-risk model in about 110 lines: three-point inputs, a shared factor, a risk event, a sensitivity table, a what-if comparison, and an input built from records.

**Before you start.** Percentiles and lopsided curves from [Distributions as Curves](/ai/math/continuous-distributions/), and sampling from [the previous page](/ai/monte-carlo/sampling-from-distributions/).

### Build 1: The inputs and the model

```python
# Three-point estimates in working days: (optimistic, most likely, pessimistic).
TASKS = {
    "design":      (3, 5, 10),
    "backend":     (8, 12, 25),
    "frontend":    (6, 10, 18),
    "integration": (3, 4, 9),
    "security":    (2, 3, 8),
    "load test":   (2, 4, 7),
    "launch prep": (1, 2, 4),
}
```

```python
def finish_day(d: dict) -> np.ndarray:
    """The plan's logic. Backend and frontend run side by side, as do the security review and the load test."""
    build = np.maximum(d["backend"], d["frontend"])
    verify = np.maximum(d["security"], d["load test"])
    return d["design"] + build + d["integration"] + verify + d["launch prep"]
```

`finish_day` is the whole model: four additions and two maximums. It is written for arrays, so passing 200,000 durations per task computes 200,000 finish days at once. It works equally on single numbers, which is how the hand-calculated plans are produced below.

### Build 2: Draw the inputs

```python
def draw_durations(n: int, rng: np.random.Generator, tasks: dict = TASKS, shape: str = "triangular", shared: float = 0.0) -> dict:
    """n possible durations for every task. `shared` is the spread of a common factor that stretches all tasks together."""
    durations = {}
    for name, (low, likely, high) in tasks.items():
        if shape == "triangular":
            durations[name] = rng.triangular(low, likely, high, size=n)
        else:                                   # "pert": the same three points, with thinner tails
            a = 1 + 4 * (likely - low) / (high - low)
            b = 1 + 4 * (high - likely) / (high - low)
            durations[name] = low + (high - low) * rng.beta(a, b, size=n)
    if shared > 0:
        factor = rng.lognormal(mean=0.0, sigma=shared, size=n)      # one draw per trial, applied to every task
        durations = {name: d * factor for name, d in durations.items()}
    return durations
```

Each task gets an array of *n* possible durations. The `shared` branch draws one factor per trial and multiplies every task's array by the same factor array, which is what makes the tasks move together. The PERT branch turns the three points into the two shape numbers of a beta distribution, a flexible family of humps on a fixed interval, and rescales the draws from 0 to 1 onto the task's range.

### Build 3: Report percentiles

```python
def summarise(label: str, days: np.ndarray, plan: float) -> None:
    p50, p80, p95 = np.percentile(days, [50, 80, 95])
    print(f"{label:28s} mean {days.mean():5.1f}   P50 {p50:5.1f}   P80 {p80:5.1f}   P95 {p95:5.1f}   on plan {np.mean(days <= plan):6.1%}")
```

### Build 4: The runs

```python
rng = np.random.default_rng(0)
n = 200_000

likely = {name: np.array(float(points[1])) for name, points in TASKS.items()}
average = {name: np.array(sum(points) / 3) for name, points in TASKS.items()}
plan = float(finish_day(likely))
print(f"plan from most likely values   {plan:.1f} days")
print(f"plan from average values       {float(finish_day(average)):.1f} days")
```

```python
d = draw_durations(n, rng)
days = finish_day(d)
summarise("independent tasks", days, plan)
```

```python
summarise("with a shared factor", finish_day(draw_durations(n, rng, shared=0.2)), plan)
```

```python
blocked = rng.random(n) < 0.10                           # 1 time in 10 the security review finds a blocker
rework = np.where(blocked, rng.triangular(5, 10, 20, size=n), 0.0)
risky = finish_day(draw_durations(n, rng, shared=0.2)) + rework
summarise("shared factor and blocker", risky, plan)
```

`rng.random(n) < 0.10` is true in one trial in ten. `np.where` gives those trials a rework cost and the rest zero.

```python
summarise("PERT curves, independent", finish_day(draw_durations(n, rng, shape="pert")), plan)
```

### Build 5: Sensitivity and a what-if

```python
print("\ntask          correlation with finish   on the critical path")
critical = {
    "backend": d["backend"] >= d["frontend"], "frontend": d["frontend"] > d["backend"],
    "security": d["security"] >= d["load test"], "load test": d["load test"] > d["security"],
}
for name in TASKS:
    share = np.mean(critical[name]) if name in critical else 1.0
    print(f"{name:12s}  {np.corrcoef(d[name], days)[0, 1]:6.2f}                    {share:6.1%}")
```

```python
print()
for name, new_worst in (("backend", 16), ("frontend", 12)):
    low, mode, _ = TASKS[name]
    changed = dict(TASKS, **{name: (low, mode, new_worst)})
    summarise(f"cap {name} worst at {new_worst}", finish_day(draw_durations(n, rng, tasks=changed)), plan)
```

`dict(TASKS, **{name: ...})` copies the task table with one row replaced.

### Build 6: An input from records

```python
def from_records(records: np.ndarray, n: int, rng: np.random.Generator) -> dict:
    """Three ways to turn recorded values into n draws of an input."""
    resampled = rng.choice(records, size=n)                     # 1. draw the recorded values themselves
    ranked = np.sort(records)                                   # 2. the sorted records as a table: straight lines between them
    smoothed = np.interp(rng.random(n), np.linspace(0, 1, len(ranked)), ranked)
    logs = np.log(records)                                      # 3. a named shape: a lognormal from the mean and spread of the logs
    fitted = rng.lognormal(logs.mean(), logs.std(ddof=1), size=n)
    return {"resample the records": resampled, "lines between records": smoothed, "fitted lognormal": fitted}
```

`rng.choice(records, size=n)` picks *n* records with replacement. `np.interp(u, xs, ys)` reads a table by straight-line interpolation: here `xs` runs evenly from 0 to 1, `ys` is the sorted records, and `u` is a uniform draw, so a draw of 0.5 returns the middle record. `logs.std(ddof=1)` is the standard deviation with the n − 1 divisor from [Averages, Spread and Estimates](/ai/math/spread-and-estimates/).

```python
# Forty past backend-sized tasks. They are made up here, from a known curve, so that the truth can be printed beside the fits.
truth = np.random.default_rng(1)
records = np.round(truth.lognormal(np.log(12.0), 0.35, size=40), 1)
largest = records.max()
print(f"\n40 recorded durations: smallest {records.min():.1f}, largest {largest:.1f} days")
print("                           P50    P90    P99   beyond the largest record")
draws = from_records(records, n, rng)
rows = {"the records themselves": records, **draws, "the curve they came from": truth.lognormal(np.log(12.0), 0.35, size=n)}
for label, values in rows.items():
    p50, p90, p99 = np.percentile(values, [50, 90, 99])
    print(f"{label:25s} {p50:5.1f}  {p90:5.1f}  {p99:5.1f}   {np.mean(values > largest):6.2%}")

d = draw_durations(n, rng)
d["backend"] = draws["fitted lognormal"]
summarise("backend from the records", finish_day(d), plan)
```

At work the `records` line is replaced by a read from your own log. Look for zeros in it first. A ticket that was closed on the day it was opened may have a duration of 0, and 0 has no logarithm: a single one turns the fitted row and the forecast into `nan`. Count such tasks in hours or in fractions of a day. The second generator, `truth`, exists only so that the last row of the table can be printed.

### Check it

Run the complete program. It prints:

```text
plan from most likely values   27.0 days
plan from average values       33.0 days
independent tasks            mean  34.1   P50  33.9   P80  37.6   P95  41.3   on plan   2.5%
with a shared factor         mean  34.8   P50  33.9   P80  41.2   P95  49.7   on plan  16.4%
shared factor and blocker    mean  36.0   P50  34.9   P80  43.1   P95  52.5   on plan  14.7%
PERT curves, independent     mean  30.8   P50  30.6   P80  33.6   P95  36.7   on plan  12.3%

task          correlation with finish   on the critical path
design          0.36                    100.0%
backend         0.77                     78.8%
frontend        0.14                     21.2%
integration     0.32                    100.0%
security        0.19                     48.0%
load test       0.14                     52.0%
launch prep     0.15                    100.0%

cap backend worst at 16      mean  31.6   P50  31.5   P80  34.1   P95  36.5   on plan   5.2%
cap frontend worst at 12     mean  33.7   P50  33.4   P80  37.4   P95  41.2   on plan   4.1%

40 recorded durations: smallest 4.6, largest 25.2 days
                           P50    P90    P99   beyond the largest record
the records themselves     12.3   16.6   24.9    0.00%
resample the records       12.2   16.5   25.2    0.00%
lines between records      12.3   16.5   24.9    0.00%
fitted lognormal           12.0   18.3   25.9    1.24%
the curve they came from   12.0   18.7   27.0    1.69%
backend from the records     mean  32.6   P50  32.2   P80  35.8   P95  40.2   on plan   7.0%
```

- The plan from average values (33.0) can be checked by hand: 6 + 15 + 5.33 + 4.33 + 2.33, using the larger average at each fork.
- The simulated mean exceeds that by 1.1 days, which is the forks' contribution.
- The critical-path shares of each side-by-side pair add up to 100%.

**Break it on purpose.** In `draw_durations`, replace the two lines of the `shared` branch with one that draws a *separate* factor for each task:

```text
durations = {name: d * rng.lognormal(mean=0.0, sigma=shared, size=n) for name, d in durations.items()}
```

The shared-factor row becomes:

```text
with a shared factor         mean  35.4   P50  34.9   P80  39.7   P95  45.1   on plan   4.0%
```

The P95 fell from 49.7 to 45.1. Every task is still stretched or shrunk by about 20%, but no longer by a *common* factor, so the surprises partly cancel again. The code runs, the output looks plausible, and five days of tail risk have gone missing because a line was placed inside a loop instead of outside it. When a model is meant to have dependence, test for it: print the correlation between two tasks' durations.

### Take it further

1. **Your turn.** A service's monthly cloud bill is (requests) × (cost per request). Requests are triangular (80, 100, 150) million and cost per million is triangular (9, 10, 14) dollars, independent. Estimate the mean bill and the P90, and compare the mean with 100 × 10. *Answer: the mean is about 110 × 11 = 1,210 dollars (for independent inputs the mean of a product is the product of the means), against a "most likely" 1,000. The P90 is about 1,490.*
2. Add a rule that integration cannot start before day 20 because a dependency ships then. What happens to the mean, and to the value of speeding up the backend? (The mean rises from 34.1 to 34.9 days. Capping the backend at 16 now saves 1.8 days of the mean and not 2.5, because a build that is ready before day 20 waits.)
3. Replace the shared factor with two: one for engineering tasks and one for the review tasks. How does the P95 compare with one factor and with none? (About 41 days with none, 48 with two and 50 with one. The surprises of the two groups partly cancel.)
4. Compute the sensitivity table again under the shared factor. Why do all the correlations rise? (Backend goes from 0.77 to 0.85 and frontend from 0.14 to 0.63. The factor moves the finish day, and every task now carries it.)
5. Find the staffing decision. Each engineer-week spent on a task shortens its pessimistic value by one day. With four engineer-weeks to spend, which allocation minimises the P80? A pessimistic value may not fall below the most likely one, or NumPy stops with an error. (All four on the backend: the P80 falls from 37.6 to 35.8 days. Three there and one on design or integration comes within 0.03 days of that, so with 200,000 fresh trials for each allocation the winner changes with the seed.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
simulate(model, inputs, trials):
    for each trial:
        common = draw the shared factor          # one per trial
        for each input:
            value = draw from its distribution, adjusted by common
        if a risk event fires: add its cost
        outcome[trial] = model(values)
    report percentiles of outcome, and share past the threshold

sensitivity:
    for each input:
        correlation between that input's draws and the outcomes

always:
    rerun with the main assumptions changed
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Uncertain inputs through a model: when will the release ship, how sure are we, and what drives the answer?"""
import numpy as np

# Three-point estimates in working days: (optimistic, most likely, pessimistic).
TASKS = {
    "design":      (3, 5, 10),
    "backend":     (8, 12, 25),
    "frontend":    (6, 10, 18),
    "integration": (3, 4, 9),
    "security":    (2, 3, 8),
    "load test":   (2, 4, 7),
    "launch prep": (1, 2, 4),
}


def finish_day(d: dict) -> np.ndarray:
    """The plan's logic. Backend and frontend run side by side, as do the security review and the load test."""
    build = np.maximum(d["backend"], d["frontend"])
    verify = np.maximum(d["security"], d["load test"])
    return d["design"] + build + d["integration"] + verify + d["launch prep"]


def draw_durations(n: int, rng: np.random.Generator, tasks: dict = TASKS, shape: str = "triangular", shared: float = 0.0) -> dict:
    """n possible durations for every task. `shared` is the spread of a common factor that stretches all tasks together."""
    durations = {}
    for name, (low, likely, high) in tasks.items():
        if shape == "triangular":
            durations[name] = rng.triangular(low, likely, high, size=n)
        else:                                   # "pert": the same three points, with thinner tails
            a = 1 + 4 * (likely - low) / (high - low)
            b = 1 + 4 * (high - likely) / (high - low)
            durations[name] = low + (high - low) * rng.beta(a, b, size=n)
    if shared > 0:
        factor = rng.lognormal(mean=0.0, sigma=shared, size=n)      # one draw per trial, applied to every task
        durations = {name: d * factor for name, d in durations.items()}
    return durations


def summarise(label: str, days: np.ndarray, plan: float) -> None:
    p50, p80, p95 = np.percentile(days, [50, 80, 95])
    print(f"{label:28s} mean {days.mean():5.1f}   P50 {p50:5.1f}   P80 {p80:5.1f}   P95 {p95:5.1f}   on plan {np.mean(days <= plan):6.1%}")


def from_records(records: np.ndarray, n: int, rng: np.random.Generator) -> dict:
    """Three ways to turn recorded values into n draws of an input."""
    resampled = rng.choice(records, size=n)                     # 1. draw the recorded values themselves
    ranked = np.sort(records)                                   # 2. the sorted records as a table: straight lines between them
    smoothed = np.interp(rng.random(n), np.linspace(0, 1, len(ranked)), ranked)
    logs = np.log(records)                                      # 3. a named shape: a lognormal from the mean and spread of the logs
    fitted = rng.lognormal(logs.mean(), logs.std(ddof=1), size=n)
    return {"resample the records": resampled, "lines between records": smoothed, "fitted lognormal": fitted}


def main() -> None:
    rng = np.random.default_rng(0)
    n = 200_000

    likely = {name: np.array(float(points[1])) for name, points in TASKS.items()}
    average = {name: np.array(sum(points) / 3) for name, points in TASKS.items()}
    plan = float(finish_day(likely))
    print(f"plan from most likely values   {plan:.1f} days")
    print(f"plan from average values       {float(finish_day(average)):.1f} days")

    d = draw_durations(n, rng)
    days = finish_day(d)
    summarise("independent tasks", days, plan)

    summarise("with a shared factor", finish_day(draw_durations(n, rng, shared=0.2)), plan)

    blocked = rng.random(n) < 0.10                           # 1 time in 10 the security review finds a blocker
    rework = np.where(blocked, rng.triangular(5, 10, 20, size=n), 0.0)
    risky = finish_day(draw_durations(n, rng, shared=0.2)) + rework
    summarise("shared factor and blocker", risky, plan)

    summarise("PERT curves, independent", finish_day(draw_durations(n, rng, shape="pert")), plan)

    print("\ntask          correlation with finish   on the critical path")
    critical = {
        "backend": d["backend"] >= d["frontend"], "frontend": d["frontend"] > d["backend"],
        "security": d["security"] >= d["load test"], "load test": d["load test"] > d["security"],
    }
    for name in TASKS:
        share = np.mean(critical[name]) if name in critical else 1.0
        print(f"{name:12s}  {np.corrcoef(d[name], days)[0, 1]:6.2f}                    {share:6.1%}")

    print()
    for name, new_worst in (("backend", 16), ("frontend", 12)):
        low, mode, _ = TASKS[name]
        changed = dict(TASKS, **{name: (low, mode, new_worst)})
        summarise(f"cap {name} worst at {new_worst}", finish_day(draw_durations(n, rng, tasks=changed)), plan)

    # Forty past backend-sized tasks. They are made up here, from a known curve, so that the truth can be printed beside the fits.
    truth = np.random.default_rng(1)
    records = np.round(truth.lognormal(np.log(12.0), 0.35, size=40), 1)
    largest = records.max()
    print(f"\n40 recorded durations: smallest {records.min():.1f}, largest {largest:.1f} days")
    print("                           P50    P90    P99   beyond the largest record")
    draws = from_records(records, n, rng)
    rows = {"the records themselves": records, **draws, "the curve they came from": truth.lognormal(np.log(12.0), 0.35, size=n)}
    for label, values in rows.items():
        p50, p90, p99 = np.percentile(values, [50, 90, 99])
        print(f"{label:25s} {p50:5.1f}  {p90:5.1f}  {p99:5.1f}   {np.mean(values > largest):6.2%}")

    d = draw_durations(n, rng)
    d["backend"] = draws["fitted lognormal"]
    summarise("backend from the records", finish_day(d), plan)


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Large projects.** NASA requires its major projects to carry out a joint cost and schedule confidence analysis, a simulation of this kind over the whole project plan, and to budget to a stated confidence level instead of a single estimate.
- **Software delivery forecasting.** Instead of estimating tasks, sample from the team's own record of items finished per week to forecast when a backlog will be done. It needs no estimates at all, only history.
- **Insurance.** Catastrophe models simulate tens of thousands of possible years of hurricanes and earthquakes over a portfolio of insured buildings. Premiums and reserves are set from the tail percentiles of the simulated losses.
- **Election forecasts.** Forecasters draw a national polling error shared by all states (a common factor), then state-level errors, tens of thousands of times, and report the share of trials each candidate wins. The shared error is why state results are not treated as independent coin flips.
- **Weather.** Forecast centres run the same weather model dozens of times from slightly different starting conditions. "70% chance of rain" is, roughly, the share of runs in which it rained.
- **Retirement and financial planning.** Planning tools simulate thousands of possible market histories and report the share in which the money lasts.
- **Engineering tolerances.** Parts vary within their tolerances. Simulating an assembly of randomly drawn parts gives the share that will not fit, long before anything is manufactured.

### The papers

{% include paper.html id="savage-2002" %}

## Limits

- **Inputs dominate.** The method computes the consequences of stated assumptions exactly and cannot improve the assumptions. Step 6 moved the P95 by five days by changing a curve's shape.
- **Missing risks are invisible.** The output's tail only contains what someone thought to put in. Projects are usually sunk by the task that was not on the list.
- **Dependence is hard to elicit.** People can give ranges. Few can give correlations. A shared factor is a blunt, honest tool, and its size is itself a guess to be varied.
- **Static models ignore reaction.** Real managers respond to slippage by cutting scope or adding people. A model without those responses overstates the bad tail, and one with them is a different, harder model.
- **It answers "what might happen", not "what should we do".** Comparing a few options by rerunning, as in Step 5, works. Searching thousands of options needs the optimisation methods later in this section.

## Check yourself

<details class="check">
<summary>A task's three-point estimate is 4, 6 and 14 days. What is the average of its triangular distribution, and why is it not 6?</summary>
<p>(4 + 6 + 14)/3 = 8 days. The range extends much further above the most likely value than below it, so the long right side pulls the average up.</p>
</details>

<details class="check">
<summary>Two tasks run side by side. Each takes 10 days on average. Is the stage's average duration 10 days?</summary>
<p>No, it is more. The stage takes the larger of the two, and whenever either one runs long the stage runs long. Only if the two always took exactly as long as each other would it be 10.</p>
</details>

<details class="check">
<summary>Adding a shared factor left the P50 unchanged and raised the P95 sharply. Why did the middle not move?</summary>
<p>The factor has median 1, so in a typical trial it changes nothing. It makes all the tasks deviate in the same direction at once, which widens the spread of the total in both directions without shifting its centre.</p>
</details>

<details class="check">
<summary>A task has a high correlation with the finish day but is on the critical path in only 30% of trials. Is that possible?</summary>
<p>Yes. It can be the task that, when it goes badly, goes very badly: in the 30% of trials where it is critical, it produces the longest projects. Correlation picks up how much of the outcome's variation it explains, and criticality how often it matters at all. Look at both.</p>
</details>

<details class="check">
<summary>Your simulation's P90 is 45 days, with a standard error of 0.05 days. A stakeholder asks how sure you are about the 45. What do you say?</summary>
<p>That the 0.05 covers only the randomness of sampling. The 45 depends on the input ranges, the shape of the curves and the assumed dependence, and reasonable alternatives for those move it by days. Show the reruns.</p>
</details>

<details class="check">
<summary>When is a simulation unnecessary for adding up uncertain quantities?</summary>
<p>When the result is a plain sum of independent inputs and you only need its mean and spread: means add, and variances add, so both can be computed directly. Simulation earns its keep when there are forks, limits, conditions or dependence, or when you need percentiles of a lopsided result.</p>
</details>
