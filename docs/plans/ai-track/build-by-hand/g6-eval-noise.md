# Build it by hand: G6. Evaluating LLMs

Program: `code/g6_eval_noise.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A ten-line function that puts error bars on any benchmark score, and a table that shows how large a test set must be before a three-point lead means anything.

**Before you start.** L7. [NumPy for this track](m0-numpy.md), builds 2 and 7.

## Build 1: Resample the test set

A benchmark score is an average over a sample of questions. A different sample would give a different score. How different?

```python
def interval(correct: np.ndarray, rng: np.random.Generator, draws: int = 5000) -> tuple[float, float]:
    """Bootstrap: re-draw the test set from itself many times and see how the score moves."""
    n = len(correct)
    scores = correct[rng.integers(0, n, (draws, n))].mean(axis=1)
```

`correct` is an array of True and False, one entry per question. The **bootstrap**: treat the results you have as the whole population, draw a new test set of the same size from them with replacement (the same question may be drawn twice), and score it. Do that 5,000 times. `correct[rng.integers(0, n, (draws, n))]` builds all 5,000 resampled sets in one indexing operation, a `(5000, n)` array, and `.mean(axis=1)` scores each row.

## Build 2: Read off the middle 95%

```python
    return float(np.percentile(scores, 2.5)), float(np.percentile(scores, 97.5))
```

Sort the 5,000 scores in your head and cut off the lowest 2.5% and the highest 2.5%. What is left is a **confidence interval**: the range the score could plausibly have landed in with a different draw of questions. `np.percentile` finds the two cut points.

## Build 3: Two models, three test sizes

```python
def main() -> None:
    rng = np.random.default_rng(0)
    for n in (100, 1000, 10_000):
        # Two models whose true skill differs by 3 points: 72% vs 75%.
        a = rng.random(n) < 0.72
        b = rng.random(n) < 0.75
        lo_a, hi_a = interval(a, rng)
        lo_b, hi_b = interval(b, rng)
        overlap = "overlap" if lo_b <= hi_a and lo_a <= hi_b else "clearly apart"
        print(f"n={n:6d}  A={a.mean():.3f} [{lo_a:.3f}, {hi_a:.3f}]  B={b.mean():.3f} [{lo_b:.3f}, {hi_b:.3f}]  {overlap}")
```

Model B is truly three points better than model A. The table shows whether a test of each size can tell.

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
n=   100  A=0.640 [0.550, 0.730]  B=0.690 [0.600, 0.780]  overlap
n=  1000  A=0.699 [0.670, 0.728]  B=0.737 [0.710, 0.764]  overlap
n= 10000  A=0.718 [0.710, 0.727]  B=0.746 [0.738, 0.755]  clearly apart
```

With 100 questions the intervals are about nine points wide either side and overlap heavily. With 1,000 they still overlap. Only at 10,000 are the two models clearly apart.

**Break it on purpose.** Change `scores = correct[rng.integers(0, n, (draws, n))].mean(axis=1)` to `scores = correct[rng.integers(0, n, (draws, n // 10))].mean(axis=1)` and run it again. These lines change:

```text
n=   100  A=0.640 [0.300, 0.900]  B=0.690 [0.400, 1.000]  overlap
n=  1000  A=0.716 [0.630, 0.800]  B=0.743 [0.660, 0.830]  overlap
n= 10000  A=0.719 [0.692, 0.747]  B=0.753 [0.726, 0.779]  overlap
```

Each resample is now a tenth of the size of the real test set, so its average swings about three times more than it should and every interval comes out too wide. Even 10,000 questions no longer separate the two models. A resample must be the same size as the test set, so that the error bars reflect the amount of data you actually have.

## Take it further

- The two models here answered different random questions. When both answer the same questions, compare them question by question (a **paired** comparison): bootstrap the difference `b - a`. The interval is much tighter. Why?
- Work out the shortcut: for accuracy `p` on `n` questions the 95% interval is roughly `p ± 1.96 * sqrt(p * (1 - p) / n)`. Compare it with the bootstrap.
- A leaderboard shows 81.2 against 80.6 on 500 questions. Is that a difference?
- Models also vary from run to run. Score the same model five times with sampling on and include that spread.
