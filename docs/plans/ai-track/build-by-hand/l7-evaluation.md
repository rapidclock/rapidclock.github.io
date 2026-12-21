# Build it by hand: L7. Evaluating models

Program: `code/l7_evaluation.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A fraud detector's scorecard that shows why accuracy can be useless, and the three numbers to report in its place.

**Before you start.** [NumPy for this track](m0-numpy.md), builds 2 and 7.

## Build 1: Four outcomes, three rates

A fraud model's every decision lands in one of four boxes: fraud flagged (true positive), honest payment flagged (false positive), fraud missed (false negative), honest payment passed (true negative).

```python
def report(name: str, truth: np.ndarray, flagged: np.ndarray) -> None:
    tp = int(np.sum(flagged & truth))             # fraud we caught
    fp = int(np.sum(flagged & ~truth))            # honest payments we blocked
    fn = int(np.sum(~flagged & truth))            # fraud we missed
    accuracy = np.mean(flagged == truth)
    precision = tp / (tp + fp) if tp + fp else 0.0   # of those flagged, how many were fraud?
    recall = tp / (tp + fn) if tp + fn else 0.0      # of the fraud, how much did we flag?
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    print(f"{name:22s} accuracy={accuracy:.3f} precision={precision:.2f} recall={recall:.2f} F1={f1:.2f}")
```

`flagged & truth` is True where both arrays are True; `~` flips True and False. **Precision** asks: of the payments I flagged, how many really were fraud? **Recall** asks: of the real fraud, how much did I catch? **F1** combines the two and is high only when both are.

## Build 2: Rare events and a scoring model

```python
rng = np.random.default_rng(0)
n = 10_000
truth = rng.random(n) < 0.01                  # 1% of payments are fraud
# A model's fraud score: higher for fraud, with overlap.
score = np.where(truth, rng.normal(0.7, 0.15, n), rng.normal(0.3, 0.15, n))
```

One payment in a hundred is fraud. The model gives each payment a score, higher for fraud on average, with overlap between the two groups, as any real model has.

## Build 3: Compare thresholds

A score becomes a decision when you pick a **threshold**: flag everything above it.

```python
report("flag nothing", truth, np.zeros(n, dtype=bool))
for threshold in (0.5, 0.65, 0.8):
    report(f"flag if score > {threshold}", truth, score > threshold)
```

The first row is a "model" that never flags anything. It is 99% accurate and catches no fraud at all.

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
flag nothing           accuracy=0.991 precision=0.00 recall=0.00 F1=0.00
flag if score > 0.5    accuracy=0.910 precision=0.08 recall=0.89 F1=0.15
flag if score > 0.65   accuracy=0.985 precision=0.32 recall=0.58 F1=0.41
flag if score > 0.8    accuracy=0.993 precision=0.80 recall=0.22 F1=0.35
```

As the threshold rises, precision goes up and recall goes down. There is no setting that maximises both; the right one depends on what each kind of mistake costs.

**Break it on purpose.** Change `truth = rng.random(n) < 0.01` to `truth = rng.random(n) < 0.5` and run it again. These lines change:

```text
flag nothing           accuracy=0.501 precision=0.00 recall=0.00 F1=0.00
flag if score > 0.5    accuracy=0.911 precision=0.91 recall=0.91 F1=0.91
flag if score > 0.65   accuracy=0.808 precision=0.98 recall=0.63 F1=0.77
flag if score > 0.8    accuracy=0.629 precision=1.00 recall=0.26 F1=0.41
```

With half the payments fraudulent, accuracy becomes informative again and "flag nothing" scores 50%. Accuracy misleads specifically when the classes are **imbalanced**, which describes most problems worth solving.

## Take it further

- Sweep the threshold from 0 to 1 in a hundred steps and record precision and recall at each. Plotting one against the other gives the **precision-recall curve**.
- Put a price on each error (say, a missed fraud costs 500 and a blocked honest payment costs 5) and find the threshold with the lowest total cost.
- Compute precision at threshold 0.65 on 200 payments instead of 10,000, with ten different seeds. How much does it jump around? G6 returns to this.
