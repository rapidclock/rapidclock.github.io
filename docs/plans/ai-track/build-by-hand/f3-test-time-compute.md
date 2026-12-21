# Build it by hand: F3. Reasoning models

Program: `code/f3_test_time_compute.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** The arithmetic of "thinking longer" as majority voting, in one function, showing when extra compute buys accuracy and when it makes things worse.

**Before you start.** M3. Uses only Python's standard library.

## Build 1: The chance that the majority is right

One way to spend more compute on a question: sample several independent answers and take the most common. Compute spent while answering, not while training, is called **test-time compute**.

```python
def majority_correct(p: float, n: int) -> float:
    """Chance that more than half of n independent attempts are right,
    when each attempt is right with probability p (n odd)."""
    return sum(comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n // 2 + 1, n + 1))
```

If each attempt is right with probability `p`, the number of right answers among `n` follows the binomial distribution. `comb(n, k) * p**k * (1 - p)**(n - k)` is the chance of exactly `k` right; sum that over every `k` that is more than half.

## Build 2: Three models, four budgets

```python
def main() -> None:
    print("attempts   p=0.60   p=0.75   p=0.45")
    for n in (1, 5, 15, 41):
        print(f"{n:8d}   {majority_correct(0.60, n):.3f}    {majority_correct(0.75, n):.3f}    {majority_correct(0.45, n):.3f}")
```

One column per model: a single attempt right 60% of the time, 75% of the time, and 45% of the time. One row per number of attempts.

## Build 3: Count the cost

```python
print("Cost grows linearly with attempts. Accuracy climbs only if a single attempt beats a coin flip.")
```

Forty-one attempts cost forty-one times as much as one. For the 60% model that buys thirty points of accuracy, most of them from the first fifteen attempts; for the 75% model nearly all of the gain has arrived by fifteen. The gain per extra attempt shrinks quickly, which is why real systems choose the budget per question.

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
attempts   p=0.60   p=0.75   p=0.45
       1   0.600    0.750    0.450
       5   0.683    0.896    0.407
      15   0.787    0.983    0.346
      41   0.903    1.000    0.259
Cost grows linearly with attempts. Accuracy climbs only if a single attempt beats a coin flip.
```

A model right 60% of the time reaches 90% with 41 votes. One right 75% of the time is nearly perfect by 15. One right 45% of the time gets worse with every extra vote. More thinking amplifies whatever the single attempt tends towards.

**Break it on purpose.** Change `for k in range(n // 2 + 1, n + 1)` to `for k in range(n // 2, n + 1)` and run it again. These lines change:

```text
       1   1.000    1.000    1.000
       5   0.913    0.984    0.744
      15   0.905    0.996    0.548
      41   0.947    1.000    0.369
```

The sum now starts one too low, so it counts cases where the right answer did not have a majority. With a single attempt it reports 100% accuracy for every model, which is plainly impossible. Check formulas at the smallest case, where you know the answer without computing.

## Take it further

- Check the formula by simulation: draw 41 attempts at `p = 0.6` ten thousand times with `random.random()` and count majorities.
- Real attempts are not independent: a model that misreads a question tends to misread it every time. Simulate attempts that share a common mistake 30% of the time and see how much of the gain disappears.
- Voting needs answers that can be compared for equality. What would you do for an essay? (One answer: have a model judge or rank the candidates.)
- A reasoning model spends its extra compute differently, on one long chain of thought with self-correction. Write down what `p` and `n` correspond to in that setting, and where the analogy breaks.
