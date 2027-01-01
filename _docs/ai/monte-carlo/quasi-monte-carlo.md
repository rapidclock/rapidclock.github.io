---
title: "Quasi-Monte Carlo"
description: "Random points clump and leave gaps, and that unevenness is the whole of Monte Carlo's error. Quasi-Monte Carlo replaces them with points built to be evenly spread at every sample size. Construct such a sequence by hand, measure the gain, restore the error bar that determinism takes away, and learn which problems benefit."
level: Advanced
time: 25 min
math: true
prereqs:
  - /ai/monte-carlo/error-and-sample-size/
  - /ai/monte-carlo/variance-reduction/
next:
  - /ai/monte-carlo/bayesian-inference/
papers:
  - paskov-1995
---

## The problem

Throw 256 random points into a square. They do not cover it evenly. Somewhere two points nearly coincide, and somewhere else a patch the size of a postage stamp has none. If you use the points to average a function, the function's values in the empty patch go unrepresented and its values under the cluster are counted twice.

That unevenness is not a side issue. It is the *entire* error of a Monte Carlo estimate. The 1/√n rate is a statement about how slowly random clumps and holes even out.

[Variance Reduction](/ai/monte-carlo/variance-reduction/) showed what evenness is worth. Stratifying a single input, one point per slice, cut the samples needed by a factor of two thousand. But full stratification means a grid. A grid with 10 slices per input needs 10^d points in *d* dimensions, which grows exponentially with *d*, and you must choose its size in advance and run all of it.

What you would like is a way of placing points that is nearly as even as a grid, works in many dimensions, and stays even if you stop at any point or keep going.

So the question for this page: **can points be spread more evenly than random ones without being a grid, and if they are not random, what happens to everything that depended on randomness?**

## Building the idea

### Step 1: Measure unevenness

First a way to say how uneven a set of points is. Take any box with one corner at the origin. If the points were perfectly spread, the share of points inside the box would equal the box's area. The worst mismatch you can find, over all such boxes, is the point set's **discrepancy**.

The program estimates it by trying four thousand boxes:

```text
unevenness of 256 points in a square: random 0.102   grid 0.056   Halton 0.015
the same with 200 points: random 0.083   Halton 0.020   (a 16 x 16 grid cannot stop at 200)
```

For 256 points in a square, the worst box is off by 10 percentage points for random points and by 5.6 for a 16 × 16 grid. The third number is the sequence this page builds, at 1.5.

Two things are odd about that line. A grid is supposed to be perfectly even, and it scores worse than something else. The reason is that a 16 × 16 grid has only 16 distinct horizontal positions: a box can gain or lose a whole column of 16 points by moving its edge a hair. And the second line shows the grid's other weakness. It has no entry for 200 points, because a square grid only exists for perfect squares.

### Step 2: A sequence that always fills the biggest gap

Start in one dimension. You want an endless sequence of numbers between 0 and 1 such that, wherever you stop, the points so far are evenly spread.

Think about what that requires. The first point should be in the middle: 1/2. The next two should split the two halves: 1/4 and 3/4. The next four should split the quarters: 1/8, 5/8, 3/8, 7/8. Each point goes into one of the largest remaining gaps, alternating sides so that neither half gets ahead.

There is a neat rule that produces exactly this order. Write the counting numbers in binary, and mirror the digits around the point:

| n | in binary | mirrored | value |
| --- | --- | --- | --- |
| 1 | 1 | 0.1 | 1/2 |
| 2 | 10 | 0.01 | 1/4 |
| 3 | 11 | 0.11 | 3/4 |
| 4 | 100 | 0.001 | 1/8 |
| 5 | 101 | 0.101 | 5/8 |
| 6 | 110 | 0.011 | 3/8 |

The last binary digit of *n* flips with every step, and after mirroring it is the *first* digit of the result, the one that decides left half or right half. So successive points alternate halves. The second-last digit, which changes every two steps, decides the quarter. Fast-changing digits control coarse position, and the sequence spreads itself out at every scale.

```text
base 2: [0.5    0.25   0.75   0.125  0.625  0.375  0.875  0.0625]
base 3: [0.333 0.667 0.111 0.444 0.778 0.222 0.556 0.889]
```

This is the **van der Corput sequence**. The second line is the same idea in base 3: write *n* in ternary and mirror. It cuts the interval into thirds, then ninths.

### Step 3: Several dimensions

For points in a square you need two coordinates. The natural attempt, van der Corput in base 2 for both, puts every point on the diagonal, since the two coordinates are equal.

Use a different base for each coordinate: base 2 for the first, base 3 for the second, base 5 for the third, and so on through the primes. Because the bases share no factors, the coordinates cycle at unrelated rhythms, and every combination of "which half" and "which third" comes up equally often. This is the **Halton sequence**. Sequences built to have small discrepancy are called **low-discrepancy sequences**, and using them in place of random numbers is **quasi-Monte Carlo**.

The name is misleading in one respect. Nothing about these points is random, or pretends to be. They would fail the tests of independence in [Where Random Numbers Come From](/ai/monte-carlo/random-numbers/) at once: successive values alternate between the two halves. They are not trying to imitate randomness. They are trying to beat it at the one thing an average needs, which is even coverage.

### Step 4: What it buys

Average a smooth function of five inputs whose true average is exactly 1, with random points and with Halton points. (The Halton points are given a random shift, explained in Step 5, so that a typical error can be measured for both.)

```text
smooth function, 5 inputs      typical error
  points      random       Halton      ratio
     256   6.96e-02    2.40e-02      2.9
   1,024   4.91e-02    6.22e-03      7.9
   4,096   1.67e-02    1.41e-03     11.8
  16,384   1.27e-02    4.94e-04     25.6
  65,536   4.78e-03    9.62e-05     49.7
```

Read down the two error columns. Each row has four times the points of the one above. On average the random error halves from row to row, the familiar 1/√n. The Halton error falls by a factor of four on average, close to 1/n. (Each error is measured over 20 tries only, so the single steps are uneven.)

The gap therefore *widens*. At 256 points Halton is three times as accurate. At 65,536 it is fifty times as accurate (32 to 58 times with other seeds), which random sampling could match only with 2,500 times as many points.

The theory behind this is one inequality: the integration error is at most (how wiggly the function is) × (the discrepancy of the points). For random points the discrepancy shrinks like 1/√n. For the best sequences it shrinks like

$$\frac{(\log n)^d}{n}$$

Nearly 1/n, spoiled by a power of log *n* that grows with the dimension *d*. For a long time that factor was read as a verdict: fine for a handful of dimensions, hopeless for dozens. Step 7 is about why that reading turned out to be wrong.

### Step 5: Getting the error bar back

There is a cost. Every error bar in this section came from the scatter of independent random samples. Halton points are neither independent nor random. Run the computation twice and you get the identical answer, and the formula s/√n applied to these points means nothing.

The repair is simple. Take the whole point set and slide it by one random offset, wrapping around at the edges of the cube (a point pushed past 1 re-enters at 0). The shifted set is essentially as evenly spread as before. But now it is random *as a whole*, and its estimate is an unbiased random quantity.

Do this with, say, 20 independent random offsets. You get 20 independent estimates. Their average is your answer, and their scatter gives an honest standard error, by the same replication argument as in earlier pages. This is **randomised quasi-Monte Carlo**.

```text
20 shifted copies of 4,096 Halton points: 1.00033 +/- 0.00044
the same 81,920 evaluations at random:    1.00411 +/- 0.00479
```

Twenty shifted copies of 4,096 Halton points give 1.00033 ± 0.00044. The same 81,920 function evaluations spent on random points give 1.004 ± 0.005. Both intervals contain the truth, and one is eleven times narrower.

Always use the randomised form. The shift itself costs nothing, and it gives back the two things determinism removed: an error estimate, and freedom from the bad luck of a function that happens to line up with the fixed points. Splitting the budget into 20 copies does cost some accuracy, and the Limits section says how much.

### Step 6: Halton's weakness, and Sobol points

The Halton sequence degrades as dimensions are added. Coordinate 21 uses base 73 and coordinate 22 uses base 79. The first 72 values in base 73 are simply 1/73, 2/73, 3/73, climbing steadily. The first values in base 79 are 1/79, 2/79, 3/79, climbing at almost the same pace.

```text
correlation between Halton coordinates 21 and 22: first 70 points 1.000, first 5,000 points 0.018
```

Over the first 70 points these two coordinates have a correlation of 1.000: plotted against each other they form a straight diagonal line. It takes thousands of points before the pattern dissolves. A function that depends on how those two inputs combine will be badly served.

Practical work therefore uses better constructions. The standard choice is the **Sobol sequence**. It works in base 2 for *every* coordinate and achieves independence between coordinates by rearranging the binary digits with a different fixed table for each dimension. It is not something to build by hand. Library versions cover thousands of dimensions and include a built-in randomisation called scrambling:

```text
from scipy.stats import qmc
sampler = qmc.Sobol(d=5, scramble=True, rng=0)
points = sampler.random_base2(m=12)       # 2**12 = 4,096 points in 5 dimensions
```

One practical rule comes with Sobol points: use a power of two of them. Their evenness guarantees hold exactly at 2, 4, 8, ... points, and a run of 1,000 can be noticeably worse than one of 1,024.

### Step 7: Which problems benefit

How large the gain is depends on the function.

```text
function                           random      Halton      ratio   (4,096 points)
smooth, 5 inputs                   2.04e-02    1.72e-03     11.9
yes/no, 5 inputs                   6.53e-03    2.35e-03      2.8
30 inputs, a few matter            4.66e-03    1.19e-04     39.0
30 inputs, all matter equally      4.74e-02    5.68e-02      0.8
```

**Smooth, few inputs.** A good case: 12 times more accurate at 4,096 points.

**A yes/no function.** The same five inputs, but the function is 1 or 0 according to whether their sum crosses a threshold. The gain falls to 2.8. Even coverage helps most when nearby points have nearby values. Across a cliff they do not, and what matters is how many points fall on each side of it, which even spreading controls less well. Probabilities are of this kind, and so is anything with an `if` that makes the result jump. (A kink without a jump, such as max(x − 3, 0), lies in between. With the sum of the five inputs as x its gain is about 5.)

**Thirty inputs, a few matter.** A function of 30 inputs in which the first has a strong effect, the second a quarter as strong, the third a ninth, and so on. The gain is 39, better than the five-input case.

**Thirty inputs, all matter equally.** Same form, but every input is as important as every other. The gain is 0.8: these Halton points are slightly *worse* than random, because of the defect in their later coordinates that Step 6 showed. Scrambled Sobol points from SciPy, run on the same function, manage a gain of about 1.7. Either way, the forty-fold gain of the row above is gone.

The last two rows are the modern understanding of the method in miniature. What limits quasi-Monte Carlo is not the nominal number of inputs. It is the **effective dimension**: how many inputs, and combinations of inputs, the function's variation really depends on. A low-discrepancy sequence is extremely even in its first few coordinates and in each small group of coordinates. If the function's variation lives there, the other dimensions hardly matter.

This is how the method arrived in practice. In 1995 Spassimir Paskov and Joseph Traub priced a mortgage-backed security whose value depended on 360 monthly interest rates, a 360-dimensional integral. By the (log n)^d reading, quasi-Monte Carlo should have been useless. It beat Monte Carlo decisively. The explanation, worked out two years later by Caflisch, Morokoff and Owen, was effective dimension: the value depends mostly on a few combinations of the 360 inputs, and hardly at all on the rest.

Two practical consequences follow. Put the most important inputs in the first coordinates of the sequence, where it is most even. And, where you can, reformulate the problem so that a few inputs carry most of the variation. [Project: Early Exercise and Risk](/ai/monte-carlo/project-early-exercise-and-risk/) does this for a simulated price path.

### Step 8: When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- the function is smooth, or nearly so, in its inputs
- a few inputs or combinations carry most of the variation
- each evaluation is expensive, so a tenfold accuracy gain is worth some care
- the simulation maps a fixed number of uniform inputs to one output

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- yes/no outputs and rare events: modest gain at best
- all of many inputs matter equally and interact
- the number of random draws per sample varies (rejection loops, random stopping times), so a sample is not a point in a fixed-dimensional cube
- samples must come from a Markov chain, as in the next part of this section

</div>
</div>

## What people get wrong

- **"Quasi-random numbers are a better kind of random number."** They are not random and must not be used where randomness is the point: shuffling, initialising weights, anything tested for independence.
- **"Use the points in any order, or skip around."** The evenness belongs to the first *n* points of the sequence taken together and to each coordinate's place in it. Using every tenth point, or assigning coordinates to inputs haphazardly, can destroy it.
- **"It cannot work in high dimensions because of (log n)^d."** That is a worst-case bound over all functions. Functions from applications usually have low effective dimension, and for them the bound is irrelevant.
- **"The usual standard error applies."** The points are dependent by design. Use several independent randomisations and compute the error from those.
- **"Any number of points will do."** For Sobol sequences, powers of two. Stopping at an arbitrary count gives up part of the guarantee.
- **"If it is better for smooth functions, it is better."** Check the gain on your own problem with a few randomisations, as the last table did. It ranges from fifty-fold to less than one.

## Try it yourself

{% include viz.html type="low-discrepancy" %}

The left panel shows the first *n* points of the chosen kind, with the worst box found shaded. The right panel shows integration error against the number of points for random and for Halton points.

1. With **Halton** chosen, drag **How many** slowly from 1 upward. Watch each new amber point land in a gap. Stop anywhere: the square is evenly covered.
2. Switch to **Random** at 64 points. Find a cluster and an empty patch. Compare the unevenness number with Halton's.
3. Switch to **Grid** and drag the count. The picture only changes at 4, 9, 16, 25.
4. On the right, compare the two lines' slopes. How many random points match the accuracy of 100 Halton points? (About 6,000. The line for random points ends at 4,096 and has not come down that far.)
5. Choose **Halton, coordinates 21 and 22** at 64 points, then drag to 400. This is the defect of Step 6.

## Build it by hand

**What you will have at the end.** The van der Corput and Halton sequences from their definitions, a measure of unevenness, random shifting for error bars, and experiments that show where the method wins and loses.

**Before you start.** Writing a number in another base: repeatedly take the remainder after division by the base (the last digit) and divide by the base (drop that digit). In NumPy, `%` and `//=` do this for a whole array at once.

### Build 1: The van der Corput sequence

```python
def van_der_corput(count: int, base: int = 2) -> np.ndarray:
    """Write 1, 2, 3, ... in the given base and mirror the digits around the point: 6 = 110 becomes 0.011."""
    n = np.arange(1, count + 1)
    result = np.zeros(count)
    place = 1.0 / base
    while n.any():
        result += (n % base) * place          # the last digit goes to the first place after the point
        n //= base
        place /= base
    return result
```

The loop peels off the last digit of every *n* at once and places it one position further right of the point each time round. It stops when every number has run out of digits.

### Build 2: Halton points and random shifts

```python
PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113]


def halton(count: int, dimensions: int) -> np.ndarray:
    """One van der Corput sequence per dimension, each in a different prime base."""
    return np.column_stack([van_der_corput(count, PRIMES[j]) for j in range(dimensions)])


def shifted(points: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Slide the whole point set by one random offset, wrapping round at the edges of the unit cube."""
    return (points + rng.random(points.shape[1])) % 1.0
```

`% 1.0` keeps the fractional part, which is the wrap-around: 0.9 shifted by 0.3 becomes 0.2.

### Build 3: Unevenness

```python
def unevenness(points: np.ndarray, rng: np.random.Generator, boxes: int = 4_000) -> float:
    """Largest gap found between a box's share of the points and its area, over many boxes anchored at the origin."""
    corners = rng.random((boxes, points.shape[1]))
    inside = (points[None, :, :] < corners[:, None, :]).all(axis=2).mean(axis=1)
    return float(np.max(np.abs(inside - corners.prod(axis=1))))
```

Each test box runs from the origin to a random corner. `points[None, :, :] < corners[:, None, :]` compares every point with every corner in every coordinate, and `.all(axis=2)` asks whether a point is inside a box in all coordinates.

### Build 4: Test functions

```python
from math import pi


def bumps(x: np.ndarray) -> np.ndarray:
    """A smooth test function whose average over the unit cube is exactly 1 in any number of dimensions."""
    return np.prod((pi / 2) * np.sin(pi * x), axis=1)


def corner(x: np.ndarray) -> np.ndarray:
    """A yes/no function: 1 when the coordinates add up to more than 60% of their maximum."""
    return (x.sum(axis=1) > 0.6 * x.shape[1]).astype(float)


def weighted(x: np.ndarray, strengths: np.ndarray) -> np.ndarray:
    """Average exactly 1. Input j matters in proportion to strengths[j]."""
    return np.prod(1 + strengths * (x - 0.5), axis=1)
```

`weighted` multiplies one factor per input. Each factor averages exactly 1, so the product does too. An input with a small strength barely changes its factor from 1.

### Build 5: A fair comparison

```python
def rms_errors(function, truth: float, n: int, dimensions: int, rng: np.random.Generator, repeats: int = 20) -> tuple[float, float]:
    """Typical error of plain Monte Carlo and of randomly shifted Halton points, over `repeats` tries each."""
    base = halton(n, dimensions)
    random_errors = [function(rng.random((n, dimensions))).mean() - truth for _ in range(repeats)]
    quasi_errors = [function(shifted(base, rng)).mean() - truth for _ in range(repeats)]
    return float(np.sqrt(np.mean(np.square(random_errors)))), float(np.sqrt(np.mean(np.square(quasi_errors))))
```

Both methods are tried 20 times, with fresh random points or a fresh shift, and the root-mean-square of the 20 errors is reported.

### Build 6: The experiments

```python
rng = np.random.default_rng(0)

print("base 2:", van_der_corput(8))
print("base 3:", np.round(van_der_corput(8, 3), 3))
```

```python
grid = np.stack(np.meshgrid((np.arange(16) + 0.5) / 16, (np.arange(16) + 0.5) / 16), axis=-1).reshape(-1, 2)
print(f"\nunevenness of 256 points in a square: random {unevenness(rng.random((256, 2)), rng):.3f}   grid {unevenness(grid, rng):.3f}   Halton {unevenness(halton(256, 2), rng):.3f}")
print(f"the same with 200 points: random {unevenness(rng.random((200, 2)), rng):.3f}   Halton {unevenness(halton(200, 2), rng):.3f}   (a 16 x 16 grid cannot stop at 200)")
```

`np.meshgrid` combines each of the 16 horizontal positions with each of the 16 vertical ones. `np.stack` and `reshape(-1, 2)` turn the result into a list of 256 points.

```python
print("\nsmooth function, 5 inputs      typical error")
print("  points      random       Halton      ratio")
for n in (256, 1_024, 4_096, 16_384, 65_536):
    random_error, quasi_error = rms_errors(bumps, 1.0, n, 5, rng)
    print(f"{n:8,d}   {random_error:.2e}    {quasi_error:.2e}   {random_error / quasi_error:6.1f}")
```

```python
estimates = [bumps(shifted(halton(4_096, 5), rng)).mean() for _ in range(20)]
print(f"\n20 shifted copies of 4,096 Halton points: {np.mean(estimates):.5f} +/- {np.std(estimates, ddof=1) / np.sqrt(20):.5f}")
plain = bumps(rng.random((20 * 4_096, 5)))
print(f"the same 81,920 evaluations at random:    {plain.mean():.5f} +/- {plain.std(ddof=1) / np.sqrt(len(plain)):.5f}")
```

```python
print("\nfunction                           random      Halton      ratio   (4,096 points)")
truth_corner = 27 / 120                                 # the exact chance that five uniform numbers total more than 3
for label, function, truth, d in (
    ("smooth, 5 inputs", bumps, 1.0, 5),
    ("yes/no, 5 inputs", corner, truth_corner, 5),
    ("30 inputs, a few matter", lambda x: weighted(x, 1 / np.arange(1, 31) ** 2), 1.0, 30),
    ("30 inputs, all matter equally", lambda x: weighted(x, np.full(30, 1.0)), 1.0, 30),
):
    random_error, quasi_error = rms_errors(function, truth, 4_096, d, rng, repeats=200)
    print(f"{label:32s}   {random_error:.2e}    {quasi_error:.2e}   {random_error / quasi_error:6.1f}")
```

The yes/no function's exact average is 27/120 = 0.225, the chance that five uniform numbers total more than 3. (It comes from a formula for sums of uniform numbers that this page does not need.) Each row's typical error is measured over 200 tries.

```python
late = halton(5_000, 22)[:, 20:22]                       # the 21st and 22nd coordinates: bases 73 and 79
print(f"\ncorrelation between Halton coordinates 21 and 22: first 70 points {np.corrcoef(late[:70].T)[0, 1]:.3f}, first 5,000 points {np.corrcoef(late.T)[0, 1]:.3f}")
```

### Check it

Run the complete program. It prints:

```text
base 2: [0.5    0.25   0.75   0.125  0.625  0.375  0.875  0.0625]
base 3: [0.333 0.667 0.111 0.444 0.778 0.222 0.556 0.889]

unevenness of 256 points in a square: random 0.102   grid 0.056   Halton 0.015
the same with 200 points: random 0.083   Halton 0.020   (a 16 x 16 grid cannot stop at 200)

smooth function, 5 inputs      typical error
  points      random       Halton      ratio
     256   6.96e-02    2.40e-02      2.9
   1,024   4.91e-02    6.22e-03      7.9
   4,096   1.67e-02    1.41e-03     11.8
  16,384   1.27e-02    4.94e-04     25.6
  65,536   4.78e-03    9.62e-05     49.7

20 shifted copies of 4,096 Halton points: 1.00033 +/- 0.00044
the same 81,920 evaluations at random:    1.00411 +/- 0.00479

function                           random      Halton      ratio   (4,096 points)
smooth, 5 inputs                   2.04e-02    1.72e-03     11.9
yes/no, 5 inputs                   6.53e-03    2.35e-03      2.8
30 inputs, a few matter            4.66e-03    1.19e-04     39.0
30 inputs, all matter equally      4.74e-02    5.68e-02      0.8

correlation between Halton coordinates 21 and 22: first 70 points 1.000, first 5,000 points 0.018
```

- The base-2 sequence matches the hand-built table: 0.5, 0.25, 0.75, 0.125, 0.625, 0.375.
- In the rate table the "ratio" column grows steadily: the two methods converge at different rates.
- The randomised quasi-Monte Carlo interval and the plain interval both contain 1.

**Break it on purpose.** In `halton`, replace `PRIMES[j]` with `PRIMES[0]`, so that every coordinate uses base 2. The rate table becomes:

```text
     256   6.96e-02    4.29e-01      0.2
   1,024   4.91e-02    5.34e-01      0.1
   4,096   1.67e-02    6.14e-01      0.0
```

The "Halton" error is about 0.5 and does not shrink with more points. All five coordinates of every point are now equal, so the points lie along the main diagonal of the cube and the function is being averaged over a line. Each coordinate on its own is still perfectly spread, which is why a check of single coordinates would have passed. Evenness in each dimension separately is not evenness in the space.

### Take it further

1. **Your turn.** You must estimate the mean of a simulation with 12 uniform inputs and a smooth output, and you can afford about 8,200 runs. Lay out a randomised quasi-Monte Carlo plan with an error bar. *Answer: 16 independent scramblings of 512 Sobol points each (16 × 512 = 8,192, with 512 a power of two). Compute the 16 means. Report their average, and their standard deviation ÷ √16 as the standard error. Assign the inputs you believe matter most to the first coordinates.*
2. Compute the first eight Halton points in bases 2 and 3 by hand and plot them. In which of the six 1/2 × 1/3 cells of the square does each of the first six land? (Each in a different one. Points 1 and 2 lie on a border. Count a border to the cell on its right or above it.)
3. Re-run the "few matter" function with the strengths reversed, so that the *last* inputs are the important ones. What happens to the gain, and why? (It falls from about 40 to about 1.5. The important inputs now use the coordinates with bases above 100, which are the least even ones.)
4. Add a third column to the rate table for Latin hypercube sampling from [Variance Reduction](/ai/monte-carlo/variance-reduction/). Where does it fall? (Not far below the random column: about two thirds of its error in every row. It spreads each input evenly and leaves the combinations to chance, so the 1/√n stays.)
5. Estimate π by the dart-throwing of the first page using Halton points. Is the gain closer to that of the smooth function or of the yes/no function? (It is the yes/no kind: about 6.6 at 4,096 darts. The table has 2.8 because its function has five inputs and this one has two. A smooth function of two inputs gains about 40.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
van_der_corput(n, base):
    write n in the base; reverse the digits; put them after the point

halton(n, d):
    coordinate j of point n = van_der_corput(n, j-th prime)

randomised quasi-Monte Carlo:
    points = first n of a low-discrepancy sequence      # n a power of 2 for Sobol
    for r in 1..R:                                      # R around 10 to 30
        shifted  = (points + one random offset) mod 1   # or a scrambled Sobol set
        estimate[r] = mean(f(shifted))
    answer = mean(estimate)
    error  = sd(estimate) / sqrt(R)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Quasi-Monte Carlo: points that are spread more evenly than random ones, and what that buys."""
from math import pi

import numpy as np

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113]


def van_der_corput(count: int, base: int = 2) -> np.ndarray:
    """Write 1, 2, 3, ... in the given base and mirror the digits around the point: 6 = 110 becomes 0.011."""
    n = np.arange(1, count + 1)
    result = np.zeros(count)
    place = 1.0 / base
    while n.any():
        result += (n % base) * place          # the last digit goes to the first place after the point
        n //= base
        place /= base
    return result


def halton(count: int, dimensions: int) -> np.ndarray:
    """One van der Corput sequence per dimension, each in a different prime base."""
    return np.column_stack([van_der_corput(count, PRIMES[j]) for j in range(dimensions)])


def shifted(points: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Slide the whole point set by one random offset, wrapping round at the edges of the unit cube."""
    return (points + rng.random(points.shape[1])) % 1.0


def unevenness(points: np.ndarray, rng: np.random.Generator, boxes: int = 4_000) -> float:
    """Largest gap found between a box's share of the points and its area, over many boxes anchored at the origin."""
    corners = rng.random((boxes, points.shape[1]))
    inside = (points[None, :, :] < corners[:, None, :]).all(axis=2).mean(axis=1)
    return float(np.max(np.abs(inside - corners.prod(axis=1))))


def bumps(x: np.ndarray) -> np.ndarray:
    """A smooth test function whose average over the unit cube is exactly 1 in any number of dimensions."""
    return np.prod((pi / 2) * np.sin(pi * x), axis=1)


def corner(x: np.ndarray) -> np.ndarray:
    """A yes/no function: 1 when the coordinates add up to more than 60% of their maximum."""
    return (x.sum(axis=1) > 0.6 * x.shape[1]).astype(float)


def weighted(x: np.ndarray, strengths: np.ndarray) -> np.ndarray:
    """Average exactly 1. Input j matters in proportion to strengths[j]."""
    return np.prod(1 + strengths * (x - 0.5), axis=1)


def rms_errors(function, truth: float, n: int, dimensions: int, rng: np.random.Generator, repeats: int = 20) -> tuple[float, float]:
    """Typical error of plain Monte Carlo and of randomly shifted Halton points, over `repeats` tries each."""
    base = halton(n, dimensions)
    random_errors = [function(rng.random((n, dimensions))).mean() - truth for _ in range(repeats)]
    quasi_errors = [function(shifted(base, rng)).mean() - truth for _ in range(repeats)]
    return float(np.sqrt(np.mean(np.square(random_errors)))), float(np.sqrt(np.mean(np.square(quasi_errors))))


def main() -> None:
    rng = np.random.default_rng(0)

    print("base 2:", van_der_corput(8))
    print("base 3:", np.round(van_der_corput(8, 3), 3))

    grid = np.stack(np.meshgrid((np.arange(16) + 0.5) / 16, (np.arange(16) + 0.5) / 16), axis=-1).reshape(-1, 2)
    print(f"\nunevenness of 256 points in a square: random {unevenness(rng.random((256, 2)), rng):.3f}   grid {unevenness(grid, rng):.3f}   Halton {unevenness(halton(256, 2), rng):.3f}")
    print(f"the same with 200 points: random {unevenness(rng.random((200, 2)), rng):.3f}   Halton {unevenness(halton(200, 2), rng):.3f}   (a 16 x 16 grid cannot stop at 200)")

    print("\nsmooth function, 5 inputs      typical error")
    print("  points      random       Halton      ratio")
    for n in (256, 1_024, 4_096, 16_384, 65_536):
        random_error, quasi_error = rms_errors(bumps, 1.0, n, 5, rng)
        print(f"{n:8,d}   {random_error:.2e}    {quasi_error:.2e}   {random_error / quasi_error:6.1f}")

    estimates = [bumps(shifted(halton(4_096, 5), rng)).mean() for _ in range(20)]
    print(f"\n20 shifted copies of 4,096 Halton points: {np.mean(estimates):.5f} +/- {np.std(estimates, ddof=1) / np.sqrt(20):.5f}")
    plain = bumps(rng.random((20 * 4_096, 5)))
    print(f"the same 81,920 evaluations at random:    {plain.mean():.5f} +/- {plain.std(ddof=1) / np.sqrt(len(plain)):.5f}")

    print("\nfunction                           random      Halton      ratio   (4,096 points)")
    truth_corner = 27 / 120                                 # the exact chance that five uniform numbers total more than 3
    for label, function, truth, d in (
        ("smooth, 5 inputs", bumps, 1.0, 5),
        ("yes/no, 5 inputs", corner, truth_corner, 5),
        ("30 inputs, a few matter", lambda x: weighted(x, 1 / np.arange(1, 31) ** 2), 1.0, 30),
        ("30 inputs, all matter equally", lambda x: weighted(x, np.full(30, 1.0)), 1.0, 30),
    ):
        random_error, quasi_error = rms_errors(function, truth, 4_096, d, rng, repeats=200)
        print(f"{label:32s}   {random_error:.2e}    {quasi_error:.2e}   {random_error / quasi_error:6.1f}")

    late = halton(5_000, 22)[:, 20:22]                       # the 21st and 22nd coordinates: bases 73 and 79
    print(f"\ncorrelation between Halton coordinates 21 and 22: first 70 points {np.corrcoef(late[:70].T)[0, 1]:.3f}, first 5,000 points {np.corrcoef(late.T)[0, 1]:.3f}")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Finance.** After the mortgage-security result above, quasi-Monte Carlo with Sobol points became a standard tool for pricing derivatives that depend on many dates or many assets.
- **Rendering.** Many production renderers draw their samples for pixel position, lens, time and light directions from Sobol or Halton sequences. Evenly spread samples give smoother images than random ones at the same count.
- **Hyperparameter search.** "Random search" over learning rates and layer sizes is often done with a Sobol sequence instead, so that a budget of 64 trials covers the search space without near-duplicate settings. Bayesian optimisation libraries use Sobol points for their initial trials.
- **Computer experiments.** Designs for expensive simulations (crash tests, climate models) use low-discrepancy points for the same reason they use Latin hypercubes, with the bonus that more runs can be added later.
- **Machine learning.** PyTorch ships a Sobol generator (`torch.quasirandom.SobolEngine`), used for lower-variance estimates of expectations inside training loops.

### The papers

{% include paper.html id="paskov-1995" %}

## Limits

- **The guarantee is asymptotic.** In very high dimensions with few points, a low-discrepancy set may be no better than random, and its low-dimensional projections can be worse (Step 6).
- **Smoothness is assumed.** Jumps and kinks cut the gain. Smoothing the function first, for example by conditioning (Step 5 of [Variance Reduction](/ai/monte-carlo/variance-reduction/)), can restore it.
- **Fixed dimension is assumed.** Each sample must be a function of a fixed list of uniform numbers. Simulations that loop a random number of times do not fit without redesign.
- **It does not combine with Markov chain sampling in any simple way,** so the methods of the next six pages are mostly outside its reach.
- **The error estimate costs accuracy.** Twenty sets of 4,096 points are less accurate than one set of 81,920. On this page's smooth function the difference is a factor of three to four, and it can reach √20 ≈ 4.5 when the error falls like 1/n. That is the price of knowing the error. With a tight budget use 5 to 10 randomisations instead of 20.

## Check yourself

<details class="check">
<summary>What is the 7th point of the base-2 van der Corput sequence? The 9th?</summary>
<p>7 is 111 in binary, mirrored 0.111 = 1/2 + 1/4 + 1/8 = 7/8. 9 is 1001, mirrored 0.1001 = 1/2 + 1/16 = 9/16.</p>
</details>

<details class="check">
<summary>Why does the Halton sequence use a different prime base for each coordinate?</summary>
<p>With the same base, the coordinates would be identical and all points would lie on a diagonal. Bases with no common factor make the coordinates cycle through their subdivisions independently, so every combination of cells in different coordinates is visited equally often.</p>
</details>

<details class="check">
<summary>Random points give an error of 0.01 at 10,000 points. Roughly what error at a million points? If quasi-Monte Carlo also gave 0.01 at 10,000 points and converged like 1/n, what would it give at a million?</summary>
<p>Random: a hundred times the points, a tenth of the error, 0.001. Quasi-Monte Carlo: a hundredth of the error, 0.0001.</p>
</details>

<details class="check">
<summary>You run a quasi-Monte Carlo estimate once with unshifted Sobol points and get 4.713. What can you say about its error?</summary>
<p>Nothing, from that run alone. The points are deterministic, so there is no scatter to measure. Repeat with ten or twenty independent scramblings and take the standard error of those results.</p>
</details>

<details class="check">
<summary>A 500-input model turns out to be well approximated by a sum of separate effects of single inputs, most of them small. Is quasi-Monte Carlo likely to help?</summary>
<p>Yes. A sum of one-input effects has effective dimension one in the sense that matters: each term depends on a single coordinate, and low-discrepancy sequences are extremely even in every single coordinate. The nominal 500 dimensions are not the obstacle.</p>
</details>

<details class="check">
<summary>Why is the gain smaller for estimating a probability than for averaging a smooth function?</summary>
<p>A probability is the average of a function that jumps between 0 and 1. Even spreading reduces error because nearby points have similar values. Along the boundary where the function jumps, they do not, so the error is governed by how points fall on either side of the boundary, which is closer to a counting problem than to a smooth average.</p>
</details>
