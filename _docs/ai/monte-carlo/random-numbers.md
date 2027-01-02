---
title: "Where Random Numbers Come From"
description: "Every Monte Carlo result rests on a stream of numbers that a deterministic machine produced by arithmetic. Build three generators by hand, watch a famous one fail, and learn the working rules for seeds, reproducible runs and parallel streams."
level: Intermediate
time: 25 min
math: true
prereqs:
  - /ai/monte-carlo/estimating-by-sampling/
  - /ai/monte-carlo/error-and-sample-size/
next:
  - /ai/monte-carlo/sampling-from-distributions/
papers:
  - marsaglia-1968
  - oneill-2014
  - salmon-2011
---

## The problem

You split a simulation across four worker processes to get four times the samples. Each worker estimates π from 100,000 points, and you average the four results. Here are the four estimates:

```text
4 workers, one seed  [3.1446 3.1446 3.1446 3.1446]  spread 0.0000
```

They are identical. Every worker was given the same starting value, so every worker threw the same 100,000 points. You have 100,000 samples, not 400,000, and an error bar computed from the pooled data would be half as wide as it should be. Nothing crashed and no warning was printed.

This is the mild version of the problem. In the severe version, the numbers within a *single* stream are related to each other in a way that no quick look reveals. IBM shipped such a generator in the 1960s, it was copied into other systems for a decade, and an unknown number of published simulations used it.

A computer follows instructions exactly. It has no dice. Every "random" number in every simulation on these pages is the output of a short piece of arithmetic that would give the same answer again if asked the same way.

So the question for this page: **how does arithmetic produce numbers that are random enough to trust, how do you tell when they are not, and how do you handle them so that runs are repeatable and parallel workers are truly independent?**

## Building the idea

### Step 1: A recipe that looks random

Pick three whole numbers: a multiplier *a*, an increment *c* and a modulus *m*. Start from any number *x* below *m*. To get the next number, multiply by *a*, add *c*, divide by *m* and keep the remainder:

$$x \leftarrow (a \cdot x + c) \bmod m$$

Do it by hand with a = 5, c = 3, m = 16, starting from 7. Then 5 × 7 + 3 = 38, and 38 leaves remainder 6 when divided by 16. Next, 5 × 6 + 3 = 33, remainder 1. Then 8, then 11.

```text
toy generator    [6, 1, 8, 11, 10, 5, 12, 15, 14, 9, 0, 3, 2, 13, 4, 7, 6, 1, 8, 11]
```

The sequence hops around with no obvious pattern. Dividing each value by 16 gives fractions between 0 and 1 that could pass, at a glance, for random draws.

Four words describe any such recipe.

- The rule is a **pseudorandom number generator**: "pseudo" because nothing about it is random.
- The number it carries from one step to the next is its **state**.
- The state you start it from is the **seed**. The same seed always gives the same sequence.
- This recipe is the oldest kind still in use, a **linear congruential generator**, proposed by Derrick Lehmer in 1949.

### Step 2: It must repeat, and it can be much worse

Look at the 17th number above. It is 6 again, and from there the sequence is the first 16 numbers over again, forever.

That was unavoidable. The state is a number from 0 to 15, so there are only 16 possible states, and the rule sends each state to exactly one next state. As soon as a state recurs, everything after it recurs. The length of the loop is the generator's **period**, and it can never be longer than the number of possible states.

It can be much shorter, depending on the constants:

```text
period           16 with a=5 c=3; 1 with a=6 c=3; 4 with a=5 c=0
```

With a = 5 and c = 3 the generator visits all 16 values before repeating. With a = 6 it falls onto a single value and stays there. With c = 0 it cycles among four. The constants are everything, and choosing them is a matter of number theory, never of taste.

A simulation that draws more numbers than the period is reusing its samples. A period of 16 is a toy. A period of two billion sounded vast in 1970 and is a few seconds of work today.

### Step 3: A long period is not enough

Scale the same recipe up: m = 2³¹, a = 65,539, c = 0. This is **RANDU**, distributed by IBM for its System/360 computers. Its period is about 537 million, and its outputs pass the obvious checks.

The table below runs four generators through four tests, on 30,000 outputs each. The second generator is the example printed in the C language standard (taken before its output step, which Step 4 explains). The other two come later.

```text
generator    mean    pair test  longest run  planes
RANDU        0.5033      56.5        30000      15
C example    0.4999      69.3            1   29962
PCG32        0.4989      47.5           17   29973
NumPy        0.4988      60.0           15   29958
```

Take the columns one at a time.

**Mean.** Uniform numbers between 0 and 1 should average 0.5. All four do.

**Pair test.** Cut the unit square into an 8 by 8 board and count how many successive pairs (first output, second output) land in each of the 64 cells. If the pairs fill the square evenly, the counts should be nearly equal. The number shown measures how unequal they are, and for a good generator it is around 63, give or take 11. (It is the chi-square statistic of statistics textbooks: for each cell take (count − expected count)², divide by the expected count, and add up the 64 results. When the pairs are evenly spread its average is one less than the number of cells.) All four pass.

So far RANDU looks healthy.

**Longest run.** Turn each output into a coin flip by asking whether the whole number is odd or even. In 30,000 fair flips the longest streak of identical results should be about 15. RANDU's longest streak is 30,000: every output is odd. The C example's longest streak is 1: odd, even, odd, even, without exception.

Both failures have the same cause. When *m* is a power of two, the lowest binary digit of the state follows its own tiny cycle of length 1 or 2, the next digit a cycle of at most 4, and so on. Only the high digits are any good. Programs that wrote `rand() % 2` on such a generator were flipping a coin that strictly alternated.

**Planes.** Take three successive outputs *a*, *b*, *c* and compute 9a − 6b + c. For random numbers this takes a different value for nearly every triple, and three of the generators give nearly 30,000 distinct values. RANDU gives 15.

The reason is one line of arithmetic. RANDU's multiplier is 2¹⁶ + 3, and squaring it gives 6 × (2¹⁶ + 3) − 9 plus a multiple of 2³¹. So each output is locked to the previous two:

$$x_{k+2} = 6\,x_{k+1} - 9\,x_k \pmod{2^{31}}$$

Geometrically: plot each triple as a point in a cube. The points do not fill the cube. They all lie on 15 flat, parallel sheets, with empty space between. The visual below lets you turn the cube until the sheets line up.

Does it matter? Ask RANDU a question that depends on where triples fall:

```text
RANDU  share with fractional part below 0.5: 1.000   (true value 0.500)
PCG32  share with fractional part below 0.5: 0.503   (true value 0.500)
```

A correct generator answers 0.5. RANDU answers 1.000, with every appearance of confidence. That question was built to expose the flaw, and most simulations will not hit it so squarely. But a simulation that uses three numbers per trial (a point in space, say) is sampling from 15 sheets while believing it samples a volume, and nobody can say in advance how much its particular answer leans on the difference.

George Marsaglia proved in 1968 that *every* generator of this multiply-and-remainder kind puts its points on parallel planes. Good constants give thousands of planes packed tightly. RANDU's constants give 15.

### Step 4: What modern generators change

Three ideas separate a current generator from RANDU.

1. **A much larger state.** With 128 binary digits of state the period is beyond anything a computer can exhaust, and 64 is enough for one ordinary run.
2. **Scrambled output.** Do not hand out the state itself. Hand out a jumbled function of it, built mostly from the trustworthy high digits. The C standard's example does a simple version (it discards the low 16 digits), which is why its raw state failed above.
3. **Heavy testing.** Candidates are run through batteries of statistical tests (Step 5) before anyone depends on them.

**PCG32**, published by Melissa O'Neill in 2014, is the first idea and the second in a dozen lines. Its state advances by the same multiply-and-add recipe as Step 1, with 64 binary digits. Its output takes the high digits of the state, folds them together, and then rotates the result by an amount chosen by the *top* five digits, so that the state's own best bits decide how the output is jumbled. The PCG32 row of the table is that generator, written by hand in this page's program. It passes all four columns.

The generators you will meet in practice:

| Generator | Where it is the default | What to know |
| --- | --- | --- |
| **PCG64** | NumPy's `default_rng()` | The 128-bit relative of PCG32. Period 2¹²⁸. A good general choice. |
| **Mersenne Twister** | Python's `random` module, R, MATLAB, NumPy's older `np.random.seed` interface, PyTorch on the CPU | From 1998. Period 2¹⁹⁹³⁷ − 1 and a 2.5-kilobyte state. It fails a few demanding tests of bit-level structure. Fine for most simulation, though no longer the generator anyone would design. |
| **Philox, Threefry** | TensorFlow, JAX, PyTorch on the GPU | **Counter-based**: the *n*-th number is a scrambling function applied directly to (key, n), with no state carried along. Any worker can compute any part of the stream, which suits GPUs and clusters. |
| **Xoshiro256++** | Julia | Small and fast, with a 256-bit state. |

You should not write your own generator for real work. The point of building one here is to know what a seed, a state and a period are when a library's documentation mentions them, and to know what kind of failure to suspect.

### Step 5: What "random enough" means

No test can show that a sequence is random. A test can only show that it is *not*, by finding a pattern.

Every test has the same form. Choose a quantity whose behaviour under true randomness is known (the mean, the evenness of pair counts, the longest run). Compute it on the generator's output. If the result is one that true randomness would produce less than, say, once in a billion tries, the generator fails. The four columns above are four small tests, and RANDU passed two of them. That is the uncomfortable lesson: passing tests proves little. Only the tests a generator fails tell you something definite.

Serious testing uses published batteries. **TestU01**, by Pierre L'Ecuyer and Richard Simard, applies about a hundred tests in its largest suite, BigCrush, and consumes hours of output. **PractRand** keeps testing ever longer streams, into terabytes, until something breaks or patience runs out. A new generator is expected to survive these. (The older Mersenne Twister fails two tests of BigCrush, both about the structure of its bits, and is still fine for most simulation.)

"Random enough for simulation" means: no test that resembles anything a simulation might compute can tell the stream from true randomness. It does not mean unpredictable. That is a separate, stronger property, and Step 7 covers it.

### Step 6: Seeds, repeatable runs and parallel workers

Determinism is the generator's most useful feature, once you manage it.

```text
same seed twice      3.15316 3.15316
4 workers, one seed  [3.1446 3.1446 3.1446 3.1446]  spread 0.0000
4 workers, spawned   [3.142  3.15   3.136  3.1382]  spread 0.0053
```

**Same seed, same answer.** Two runs seeded with 2026 agree to the last digit. This is what lets you reproduce a bug, compare two versions of a model on identical inputs, and let a colleague check your number.

**Same seed in every worker, same answer in every worker.** The second line is this page's opening failure: four workers, one seed, four copies of one result.

**Spawned streams.** The third line fixes it. `SeedSequence(2026).spawn(4)` derives four child seeds from one parent by a hashing process designed to make the resulting streams unrelated. The four estimates now differ, with a spread of 0.005, which is what four independent runs of this size should show. Since NumPy 1.25 a generator can do the same thing itself: `rng.spawn(4)` returns four independent child generators.

The working rules, in NumPy's terms:

1. Create one generator at the top of the program with `np.random.default_rng(seed)` and pass it down to every function that needs randomness. Avoid the older global `np.random.seed(...)`: any library call can disturb a global stream.
2. Never re-create the generator inside a loop. Re-seeding with the same value replays the same numbers, and re-seeding from the clock makes runs unrepeatable.
3. For parallel work, spawn one child per worker from a single parent seed. Do not seed workers with the time (two that start in the same second are twins). Do not use seed + worker number either, not even in NumPy: worker 1 of the run with seed 2026 and worker 0 of the run with seed 2027 get the same stream, so two runs that should check each other share most of their numbers. If a worker knows only its number and the seed, `default_rng([worker, seed])` is safe.
4. Record the seed with the result. A number you cannot regenerate is a number you cannot debug.
5. When a result matters, run it under several seeds. If the conclusion changes with the seed, your error bar was telling you so.

### Step 7: Random for simulation is not random for secrets

A simulation needs numbers with no detectable pattern. A password reset token needs numbers nobody can *guess*, even someone who has seen earlier ones. Generators built for the first purpose fail the second completely.

```text
predicted next output 850994577, actual 850994577
```

Given three successive outputs of the C example generator, the program recovers the hidden increment and predicts the fourth output exactly. A Mersenne Twister takes more work, but 624 outputs reveal its entire state, and with it every future number.

This has been exploited. In 1999 a security team showed that the shuffling code of an online poker site seeded its generator from the number of milliseconds since midnight. That allows only 86.4 million possible shuffles. After seeing their own two cards and the first cards on the table, the team's program could identify which shuffle was in play and know every other player's hand.

For anything an adversary would benefit from predicting (tokens, keys, lottery draws, shuffles for money), use the operating system's cryptographic generator: in Python, the `secrets` module. It mixes in physical unpredictability gathered by the machine, such as the timing of hardware events, and it is designed so that outputs reveal nothing about the state. It is slower, which is why simulations do not use it, and it cannot be seeded, which is why they could not use it anyway.

## What people get wrong

- **"I set the seed, so my results are reliable."** A seed makes results *repeatable*. A wrong answer repeats just as faithfully.
- **"A different seed for each worker is obviously independent."** It depends on how the library turns seeds into states. With a weak seeding scheme, seeds 1, 2, 3 give overlapping or related streams. Use the library's spawning mechanism, which exists for this purpose.
- **"More random is better, so I reseed often."** Reseeding does not add randomness. It restarts a deterministic sequence from a state you chose, usually a worse one.
- **"The numbers looked random when I printed some."** RANDU's look random. Its lowest digit is stuck, every output being odd, and its famous flaw is invisible in single fractions and in pairs: it appears only in triples.
- **"`random.random()` is fine for generating a session key."** It is a Mersenne Twister, built for simulation and predictable from its outputs.
- **"The seed is a tuning knob."** Trying seeds until the result looks good is choosing the result. A well-built experiment gives the same conclusion under any seed.

## Try it yourself

{% include viz.html type="rng-lattice" %}

Each dot is built from successive outputs of the chosen generator. The visual opens on RANDU's triples, seen from an angle at which nothing looks wrong.

1. Press **Turn to 0°**. The cloud collapses into 15 stripes: you are looking along the sheets, edge on.
2. Drag **Turn the cube** back and forth near 0°. The pattern is visible only within a few degrees. From anywhere else the flaw is hidden, which is how it survived for years.
3. Set **Plot** to *Pairs, on a square* with RANDU still chosen. The pairs look fine. A test in two dimensions would pass this generator.
4. Choose the **Toy** generator and look at its pairs. Five lines: its multiplier is 5.
5. Choose **PCG32**, set **Plot** back to *Triples, in a cube* and turn the cube through every angle. No stripes appear.

## Build it by hand

**What you will have at the end.** Three generators written from their definitions (a general linear congruential generator, RANDU as a special case, and PCG32), four statistical tests, and experiments on seeding and predictability.

**Before you start.** Python's `%` gives the remainder after division, `>>` and `<<` shift a number's binary digits right and left, `^` is exclusive-or, and `&` keeps only the digits that are 1 in both numbers. Python integers never overflow, so the program applies a mask to keep 64 digits where a real implementation would rely on the machine's word size.

### Build 1: The recipe from Step 1

```python
import numpy as np

MASK64 = (1 << 64) - 1


def lcg(seed: int, a: int, c: int, m: int):
    """Linear congruential generator: multiply, add, keep the remainder. Yields whole numbers from 0 to m - 1."""
    x = seed
    while True:
        x = (a * x + c) % m
        yield x
```

A Python generator function (`yield`) is a natural fit: it keeps `x` between calls, which is exactly what "state" means.

```python
def randu(seed: int):
    """IBM's RANDU, shipped in the 1960s: m = 2**31, a = 65539, c = 0."""
    return lcg(seed, 65539, 0, 2**31)


def c_rand(seed: int):
    """The example generator printed in the C language standard, before its output step."""
    return lcg(seed, 1103515245, 12345, 2**31)
```

```python
def period(a: int, c: int, m: int, seed: int) -> int:
    """How many steps before the generator returns to a state it has been in."""
    seen = {}
    x = seed
    for step in range(m + 1):
        if x in seen:
            return step - seen[x]
        seen[x] = step
        x = (a * x + c) % m
    return m
```

`period` walks the sequence, remembering the step at which it first saw each state. When a state comes round again, the difference between the two step numbers is the loop length.

### Build 2: PCG32

```python
def pcg32(seed: int, stream: int = 54):
    """PCG32: a 64-bit generator of the same kind, with its output scrambled. Yields whole numbers below 2**32."""
    increment = ((stream << 1) | 1) & MASK64
    state = (increment + seed) & MASK64
    state = (state * 6364136223846793005 + increment) & MASK64
    while True:
        old = state
        state = (old * 6364136223846793005 + increment) & MASK64
        mixed = (((old >> 18) ^ old) >> 27) & 0xFFFFFFFF      # fold the high bits down
        turn = old >> 59                                      # the top 5 bits choose a rotation
        yield ((mixed >> turn) | (mixed << (-turn & 31))) & 0xFFFFFFFF
```

`MASK64`, from the top of the program, is a row of 64 ones in binary, and `& MASK64` cuts a number down to its lowest 64 bits. The line that updates `state` is Step 1's recipe with a 64-bit multiplier. The next three lines are the output scramble: fold the high digits down with a shift and an exclusive-or, use the top five digits (`old >> 59`, a number from 0 to 31) as a rotation amount, and rotate the 32-bit result by that much. The `stream` argument selects the increment, and different increments give different sequences from the same seed.

### Build 3: Four tests

```python
def take(generator, n: int, m: int) -> tuple[np.ndarray, np.ndarray]:
    """The next n outputs, as whole numbers and as fractions between 0 and 1."""
    whole = np.array([next(generator) for _ in range(n)], dtype=np.int64)
    return whole, whole / m
```

```python
def longest_run(bits: np.ndarray) -> int:
    """Length of the longest stretch of identical values."""
    best = run = 1
    for previous, current in zip(bits[:-1], bits[1:]):
        run = run + 1 if current == previous else 1
        best = max(best, run)
    return best


def pair_table_error(u: np.ndarray, cells: int = 8) -> float:
    """Chi-square statistic for successive pairs on a cells-by-cells board: about cells**2 - 1 when all is well."""
    pairs = u[: len(u) // 2 * 2].reshape(-1, 2)
    row = np.minimum((pairs[:, 0] * cells).astype(int), cells - 1)
    col = np.minimum((pairs[:, 1] * cells).astype(int), cells - 1)
    counts = np.bincount(row * cells + col, minlength=cells * cells)
    expected = len(pairs) / cells**2
    return float(np.sum((counts - expected) ** 2 / expected))


def planes(u: np.ndarray) -> int:
    """Count the distinct values of 9a - 6b + c over successive triples (a, b, c). Random triples give thousands."""
    combo = 9 * u[:-2] - 6 * u[1:-1] + u[2:]
    return len(np.unique(np.round(combo, 6)))


def report(name: str, generator, m: int, n: int = 30_000) -> None:
    whole, u = take(generator, n, m)
    print(f"{name:12s} {u.mean():.4f}  {pair_table_error(u):8.1f}  {longest_run(whole % 2):11d}  {planes(u):6d}")
```

`pair_table_error` is a **chi-square statistic**: for each cell, the squared gap between the observed and expected count, divided by the expected count, summed over cells. If the pairs fall evenly, it comes out near the number of cells minus one.

### Build 4: The experiments

```python
toy = lcg(seed=7, a=5, c=3, m=16)
print("toy generator   ", [next(toy) for _ in range(20)])
print("period          ", period(5, 3, 16, 7), "with a=5 c=3;", period(6, 3, 16, 7), "with a=6 c=3;", period(5, 0, 16, 7), "with a=5 c=0")
```

```python
print("\ngenerator    mean    pair test  longest run  planes")
report("RANDU", randu(1), 2**31)
report("C example", c_rand(1), 2**31)
report("PCG32", pcg32(42), 2**32)
numpy_whole = np.random.default_rng(42).integers(0, 2**32, size=30_000)
report("NumPy", iter(numpy_whole.tolist()), 2**32)
```

The last two lines put NumPy's own generator through the same tests, by drawing whole numbers below 2³² and feeding them in.

```python
reference = pcg32(42)
print("\nPCG32 first outputs:", " ".join(f"{next(reference):08x}" for _ in range(4)))
```

```python
# A question RANDU answers wrongly: how often is the fractional part of 9a - 6b + c below one half?
for name, generator, m in (("RANDU", randu(1), 2**31), ("PCG32", pcg32(42), 2**32)):
    _, u = take(generator, 30_000, m)
    combo = 9 * u[:-2:3] - 6 * u[1:-1:3] + u[2::3]
    print(f"{name:6s} share with fractional part below 0.5: {np.mean(np.round(combo, 6) % 1 < 0.5):.3f}   (true value 0.500)")
```

```python
def pi_estimate(rng: np.random.Generator, n: int = 100_000) -> float:
    x, y = rng.random(n), rng.random(n)
    return 4 * float(np.mean(x * x + y * y <= 1))

print("\nsame seed twice     ", pi_estimate(np.random.default_rng(2026)), pi_estimate(np.random.default_rng(2026)))
same = [pi_estimate(np.random.default_rng(0)) for _ in range(4)]
print("4 workers, one seed ", np.round(same, 4), " spread", f"{np.std(same):.4f}")
children = np.random.SeedSequence(2026).spawn(4)
spawned = [pi_estimate(np.random.default_rng(child)) for child in children]
print("4 workers, spawned  ", np.round(spawned, 4), " spread", f"{np.std(spawned):.4f}")
```

```python
# Predictability: three outputs of an LCG with known a and m are enough to produce every later one.
stream = c_rand(seed=123456789)
first, second, third = next(stream), next(stream), next(stream)
c_found = (second - 1103515245 * first) % 2**31
guess = (1103515245 * third + c_found) % 2**31
print(f"\npredicted next output {guess}, actual {next(stream)}")
```

The generator's rule is second = a × first + c (mod m). With *a* and *m* public, one subtraction recovers *c*, and then the rule itself produces the next value.

### Check it

Run the complete program. It prints:

```text
toy generator    [6, 1, 8, 11, 10, 5, 12, 15, 14, 9, 0, 3, 2, 13, 4, 7, 6, 1, 8, 11]
period           16 with a=5 c=3; 1 with a=6 c=3; 4 with a=5 c=0

generator    mean    pair test  longest run  planes
RANDU        0.5033      56.5        30000      15
C example    0.4999      69.3            1   29962
PCG32        0.4989      47.5           17   29973
NumPy        0.4988      60.0           15   29958

PCG32 first outputs: a15c02b7 7b47f409 ba1d3330 83d2f293
RANDU  share with fractional part below 0.5: 1.000   (true value 0.500)
PCG32  share with fractional part below 0.5: 0.503   (true value 0.500)

same seed twice      3.15316 3.15316
4 workers, one seed  [3.1446 3.1446 3.1446 3.1446]  spread 0.0000
4 workers, spawned   [3.142  3.15   3.136  3.1382]  spread 0.0053

predicted next output 850994577, actual 850994577
```

- The toy sequence matches the hand calculation in Step 1: 6, 1, 8, 11.
- The line of four hexadecimal numbers is the check that the hand-written PCG32 is the real one. `a15c02b7 7b47f409 ba1d3330 83d2f293` are the first outputs of the reference implementation for seed 42 and stream 54.
- RANDU fails two columns out of four. The hand-built PCG32 and NumPy's generator are indistinguishable in all four.

**Break it on purpose.** Remove PCG32's scramble. Replace its final `yield` line with `yield old & 0xFFFFFFFF`, which hands out the low 32 digits of the state unaltered. The PCG32 row becomes:

```text
PCG32        0.5005      55.5            1   29968
```

Mean, pair test and planes still pass. The longest run is 1: the lowest digit alternates, exactly as in the C example. The 64-bit state and the excellent multiplier were not enough. What makes this generator good is the three-line scramble, and above all its decision to build the output from the high digits.

### Take it further

1. **Your turn.** A linear congruential generator has m = 2³² and you use `x % 6 + 1` to roll a die. What will be wrong with the rolls? *Answer: the remainder mod 6 depends partly on the lowest binary digit, which alternates, so odd and even faces strictly alternate. Use the high digits: `int(x / m * 6) + 1`.*
2. Find by search all multipliers *a* (with c = 3, m = 16) that give the full period of 16. *They are 1, 5, 9 and 13: the ones for which a − 1 is divisible by 4.* What is wrong with a = 1? *It only counts up in steps of 3.*
3. Add the Mersenne Twister to the battery through `np.random.Generator(np.random.MT19937(42))`. Does any of the four tests catch it? *No. The longest run is 24 with this seed, which looks like a catch. It is luck: one seed in about 560 does that, and seeds 1 to 4 give 12 to 16. Before you blame a generator, repeat the test with other seeds.*
4. Write the middle-square method John von Neumann used in the 1940s: square a four-digit number, pad the square to eight digits, and keep the middle four. Find its period from several seeds. *Every seed ends in a loop of one or four numbers, after at most 107 steps. 1234 reaches 0 after 56 steps and stays there.*
5. Generate four spawned streams and four streams seeded 0, 1, 2, 3 with `default_rng`, and compare the correlation between every pair of streams. *With 100,000 numbers each, all twelve lie between −0.007 and 0.007. That is noise, also for the seeds 0 to 3: NumPy mixes its seeds well. The danger of such seeds is using one of them twice, as rule 3 of Step 6 says.*

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
linear congruential generator:
    state = seed
    each call:
        state = (a * state + c) mod m
        return state / m                 # a fraction in [0, 1)

better generator (PCG):
    state: 64 binary digits, advanced as above
    output = scramble(high digits of state)

one program, many workers:
    parent  = seed_sequence(one recorded number)
    workers = parent.spawn(count)        # unrelated streams
    each worker: rng = generator(its own child)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Where random numbers come from: three generators built by hand, and the tests that tell them apart."""
import numpy as np

MASK64 = (1 << 64) - 1


def lcg(seed: int, a: int, c: int, m: int):
    """Linear congruential generator: multiply, add, keep the remainder. Yields whole numbers from 0 to m - 1."""
    x = seed
    while True:
        x = (a * x + c) % m
        yield x


def randu(seed: int):
    """IBM's RANDU, shipped in the 1960s: m = 2**31, a = 65539, c = 0."""
    return lcg(seed, 65539, 0, 2**31)


def c_rand(seed: int):
    """The example generator printed in the C language standard, before its output step."""
    return lcg(seed, 1103515245, 12345, 2**31)


def pcg32(seed: int, stream: int = 54):
    """PCG32: a 64-bit generator of the same kind, with its output scrambled. Yields whole numbers below 2**32."""
    increment = ((stream << 1) | 1) & MASK64
    state = (increment + seed) & MASK64
    state = (state * 6364136223846793005 + increment) & MASK64
    while True:
        old = state
        state = (old * 6364136223846793005 + increment) & MASK64
        mixed = (((old >> 18) ^ old) >> 27) & 0xFFFFFFFF      # fold the high bits down
        turn = old >> 59                                      # the top 5 bits choose a rotation
        yield ((mixed >> turn) | (mixed << (-turn & 31))) & 0xFFFFFFFF


def take(generator, n: int, m: int) -> tuple[np.ndarray, np.ndarray]:
    """The next n outputs, as whole numbers and as fractions between 0 and 1."""
    whole = np.array([next(generator) for _ in range(n)], dtype=np.int64)
    return whole, whole / m


def period(a: int, c: int, m: int, seed: int) -> int:
    """How many steps before the generator returns to a state it has been in."""
    seen = {}
    x = seed
    for step in range(m + 1):
        if x in seen:
            return step - seen[x]
        seen[x] = step
        x = (a * x + c) % m
    return m


def longest_run(bits: np.ndarray) -> int:
    """Length of the longest stretch of identical values."""
    best = run = 1
    for previous, current in zip(bits[:-1], bits[1:]):
        run = run + 1 if current == previous else 1
        best = max(best, run)
    return best


def pair_table_error(u: np.ndarray, cells: int = 8) -> float:
    """Chi-square statistic for successive pairs on a cells-by-cells board: about cells**2 - 1 when all is well."""
    pairs = u[: len(u) // 2 * 2].reshape(-1, 2)
    row = np.minimum((pairs[:, 0] * cells).astype(int), cells - 1)
    col = np.minimum((pairs[:, 1] * cells).astype(int), cells - 1)
    counts = np.bincount(row * cells + col, minlength=cells * cells)
    expected = len(pairs) / cells**2
    return float(np.sum((counts - expected) ** 2 / expected))


def planes(u: np.ndarray) -> int:
    """Count the distinct values of 9a - 6b + c over successive triples (a, b, c). Random triples give thousands."""
    combo = 9 * u[:-2] - 6 * u[1:-1] + u[2:]
    return len(np.unique(np.round(combo, 6)))


def report(name: str, generator, m: int, n: int = 30_000) -> None:
    whole, u = take(generator, n, m)
    print(f"{name:12s} {u.mean():.4f}  {pair_table_error(u):8.1f}  {longest_run(whole % 2):11d}  {planes(u):6d}")


def main() -> None:
    toy = lcg(seed=7, a=5, c=3, m=16)
    print("toy generator   ", [next(toy) for _ in range(20)])
    print("period          ", period(5, 3, 16, 7), "with a=5 c=3;", period(6, 3, 16, 7), "with a=6 c=3;", period(5, 0, 16, 7), "with a=5 c=0")

    print("\ngenerator    mean    pair test  longest run  planes")
    report("RANDU", randu(1), 2**31)
    report("C example", c_rand(1), 2**31)
    report("PCG32", pcg32(42), 2**32)
    numpy_whole = np.random.default_rng(42).integers(0, 2**32, size=30_000)
    report("NumPy", iter(numpy_whole.tolist()), 2**32)

    reference = pcg32(42)
    print("\nPCG32 first outputs:", " ".join(f"{next(reference):08x}" for _ in range(4)))

    # A question RANDU answers wrongly: how often is the fractional part of 9a - 6b + c below one half?
    for name, generator, m in (("RANDU", randu(1), 2**31), ("PCG32", pcg32(42), 2**32)):
        _, u = take(generator, 30_000, m)
        combo = 9 * u[:-2:3] - 6 * u[1:-1:3] + u[2::3]
        print(f"{name:6s} share with fractional part below 0.5: {np.mean(np.round(combo, 6) % 1 < 0.5):.3f}   (true value 0.500)")

    def pi_estimate(rng: np.random.Generator, n: int = 100_000) -> float:
        x, y = rng.random(n), rng.random(n)
        return 4 * float(np.mean(x * x + y * y <= 1))

    print("\nsame seed twice     ", pi_estimate(np.random.default_rng(2026)), pi_estimate(np.random.default_rng(2026)))
    same = [pi_estimate(np.random.default_rng(0)) for _ in range(4)]
    print("4 workers, one seed ", np.round(same, 4), " spread", f"{np.std(same):.4f}")
    children = np.random.SeedSequence(2026).spawn(4)
    spawned = [pi_estimate(np.random.default_rng(child)) for child in children]
    print("4 workers, spawned  ", np.round(spawned, 4), " spread", f"{np.std(spawned):.4f}")

    # Predictability: three outputs of an LCG with known a and m are enough to produce every later one.
    stream = c_rand(seed=123456789)
    first, second, third = next(stream), next(stream), next(stream)
    c_found = (second - 1103515245 * first) % 2**31
    guess = (1103515245 * third + c_found) % 2**31
    print(f"\npredicted next output {guess}, actual {next(stream)}")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Machine learning.** Weight initialisation, data shuffling, dropout, and sampling from a language model all draw from a seeded generator. "Results over 5 seeds" in a paper is Step 6's fifth rule. JAX goes further and has no hidden generator state at all: every random call takes an explicit key, and you split keys the way this page spawns streams.
- **Games and procedural worlds.** Minecraft builds an entire world from one seed, and players share seeds to share worlds: repeatability used as a feature.
- **Testing.** Property-based testing tools and fuzzers print the seed of a failing run so that the failure can be replayed.
- **Science at scale.** Climate ensembles and particle-physics simulations run thousands of parallel streams, and counter-based generators such as Philox suit them.
- **Security.** Session tokens, encryption keys and nonces come from the operating system's cryptographic generator. Cloudflare famously feeds one of its entropy sources from a camera pointed at a wall of lava lamps.
- **Before computers.** In 1955 the RAND Corporation published a book titled *A Million Random Digits*, generated by an electronic roulette wheel, so that scientists could run sampling experiments by reading down a page.

### The papers

{% include paper.html id="marsaglia-1968" %}

{% include paper.html id="oneill-2014" %}

{% include paper.html id="salmon-2011" %}

## Limits

- **Every pseudorandom generator has structure.** The question is whether your computation can feel it. Generators that pass the large test batteries have not been caught by any simulation-like computation, which is evidence, not proof.
- **Bit-for-bit repeatability is fragile.** The same seed can give different results across library versions, across hardware, or when the order of operations changes in parallel code. Pin versions when exact reproduction matters.
- **A seed fixes the stream, not the experiment.** If a code change makes one function draw an extra number, every later draw shifts and the comparison between old and new runs is no longer like for like. The cure is to give each part of a model its own spawned stream, as Step 6 did for parallel workers: `arrivals, services = rng.spawn(2)`. [Variance Reduction](/ai/monte-carlo/variance-reduction/) shows what depends on it.
- **Uniform numbers are only the raw material.** Turning them into exponential waits, bell-curve noise or correlated inputs is [the next page](/ai/monte-carlo/sampling-from-distributions/).
- **True randomness exists but is slow.** Hardware sources and the operating system's pool are used to seed generators and to make secrets, not to run simulations.

## Check yourself

<details class="check">
<summary>A generator's state is a 32-bit number. What is the longest period it can possibly have, and why?</summary>
<p>2³², about 4.3 billion. The next state is a function of the current one, so once a state recurs the sequence repeats, and there are only 2³² states to visit.</p>
</details>

<details class="check">
<summary>Your simulation gives the same result every time you run it. A colleague says that means there is a bug. Is there?</summary>
<p>Not necessarily. A generator with a fixed seed replays the same stream by design. It would be a bug only if you intended different draws each time, for example across workers or repeated experiments, and were reusing one seed.</p>
</details>

<details class="check">
<summary>Why did RANDU survive simple tests such as "is the mean 0.5?" and "are pairs spread evenly?"</summary>
<p>Its defect is a relation between three successive outputs. Single values and pairs are spread evenly, so tests in one and two dimensions pass. The points only collapse onto 15 planes when plotted three at a time.</p>
</details>

<details class="check">
<summary>You launch 100 cloud jobs, each seeding its generator with the current time in seconds. What can go wrong, and what should you do?</summary>
<p>Jobs that start within the same second get identical seeds and produce identical samples, so the pooled result has fewer independent samples than you think. Choose one parent seed, spawn 100 child seeds from it, and give each job its own child.</p>
</details>

<details class="check">
<summary>What is the difference between a counter-based generator and one like PCG, and why does it matter on a GPU?</summary>
<p>PCG must be stepped from one state to the next, so number one million requires passing through the first 999,999 (or a special jump). A counter-based generator computes the n-th number directly from a key and n. Thousands of GPU threads can each compute their own numbers with no shared state and no coordination.</p>
</details>

<details class="check">
<summary>Why is a generator that passes every statistical test still unsuitable for making passwords?</summary>
<p>Statistical tests check for patterns in the output. They do not check whether someone who sees a few outputs can work out the state. A simulation generator can be perfectly even and fully predictable. Secrets need a cryptographic generator, where past outputs reveal nothing about future ones.</p>
</details>
