---
title: "Evaluating Models"
description: "Accuracy is the first number people quote and often the wrong one. Learn the four outcomes of a yes-or-no prediction, how a threshold trades one kind of mistake for another, and the ways an evaluation quietly lies."
level: Beginner
time: 15 min
prereqs:
  - /ai/ml/logistic-regression/
next:
  - /ai/llms/evaluating-llms/
---

## The problem

Your fraud model is 99.1% accurate. So is a program that prints "not fraud" for every payment, because 99% of payments are honest. Accuracy cannot tell the two apart. You need measurements that reflect what the model is for.

## Building the idea

### Step 1: Four outcomes

Every yes-or-no prediction is a true positive (fraud, flagged), false positive (honest, flagged), false negative (fraud, missed) or true negative. The 2×2 table of counts is the **confusion matrix**. Everything else is a ratio of its cells.

### Step 2: Precision and recall

**Precision**: of everything flagged, how much was really fraud? It answers "can I trust an alert?" **Recall**: of all the fraud, how much did we flag? It answers "how much gets through?" The do-nothing model has recall 0, which exposes it at once.

### Step 3: The threshold is a business decision

The model outputs a score; you choose the cut-off. In the program, flagging scores above 0.5 catches 89% of fraud but only 8% of alerts are real. At 0.8, 80% of alerts are real but 78% of fraud slips past. No threshold is correct in general; it depends on what a missed fraud costs against what a blocked customer costs.

### Step 4: Summarise the whole trade-off

Sweep the threshold and plot precision against recall, or true-positive rate against false-positive rate (the **ROC curve**; the area under it, AUC, is the chance the model scores a random positive above a random negative). **F1** is a single number combining precision and recall at one threshold. Use a curve to compare models and a threshold to deploy one.

### Step 5: Cross-validation

With little data, one train/test split is a noisy estimate. Split the data into five parts, train on four and test on the fifth, rotate, and average the five scores.

### Step 6: Leakage, the silent killer

If information from the test set, or from the future, reaches training, the score is fiction. Classic forms: the same patient in both sets; scaling features using statistics of the whole dataset; a feature that is recorded only after the outcome is known ("account closed" predicting fraud); random splits of time-ordered data. When a result looks too good, look for leakage first.

### Step 7: Compare with a baseline, with error bars

Always report what the simplest possible approach scores (majority class, last week's value, logistic regression), and how much the score moves between runs. [Evaluating LLMs](/ai/llms/evaluating-llms/) applies the same discipline to LLMs.

## Try it yourself

{% include viz.html type="threshold-explorer" %}

Ten thousand payments, each given a fraud score by some model. The grey hill shows how the honest payments are scored and the red hill how the fraud is scored; everything right of the amber line is flagged. Each hill is drawn to its own height, so check the counts: fraud may be far rarer than it looks. Below are the four outcomes, and on the right the precision-recall and ROC curves with the current threshold marked.

1. Slide the threshold and find the value with the best F1.
2. Drop the share of fraud from 10% to 0.1%. Precision collapses, while recall and the ROC curve do not move at all. This is why ROC curves flatter models on rare events.
3. Set the separation to 0. The model now knows nothing, and every metric falls to what guessing would give.

## Getting the data ready

How the test set is made decides whether any number on this page can be trusted.

- **Keep the class proportions.** With 1% positives, a random test set of 500 may hold two positives or eight. Split each class separately so both sets keep the 1%. This is a **stratified split**.
- **Keep groups together.** If one customer has forty payments, all forty go to the same side. Otherwise the model is tested on customers it has already seen.
- **Split by time when predicting the future.** Train on the past, test on the most recent period. A random split lets the model learn from the future.
- **Remove duplicates before splitting** ([Preparing Data](/ai/ml/preparing-data/)), or copies of a row sit on both sides.
- **Use the test set once.** Tune on a validation set. Every look at the test set while choosing a model makes its number a little more optimistic.

## Build it by hand

**What you will have at the end.** A fraud detector's scorecard that shows why accuracy can be useless, and the three numbers to report in its place.

**Before you start.** [NumPy for this track](/ai/math/numpy/), builds 2 and 7.

### Build 1: Four outcomes, three rates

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

### Build 2: Rare events and a scoring model

```python
rng = np.random.default_rng(0)
n = 10_000
truth = rng.random(n) < 0.01                  # 1% of payments are fraud
# A model's fraud score: higher for fraud, with overlap.
score = np.where(truth, rng.normal(0.7, 0.15, n), rng.normal(0.3, 0.15, n))
```

One payment in a hundred is fraud. The model gives each payment a score, higher for fraud on average, with overlap between the two groups, as any real model has.

### Build 3: Compare thresholds

A score becomes a decision when you pick a **threshold**: flag everything above it.

```python
report("flag nothing", truth, np.zeros(n, dtype=bool))
for threshold in (0.5, 0.65, 0.8):
    report(f"flag if score > {threshold}", truth, score > threshold)
```

The first row is a "model" that never flags anything. It is 99% accurate and catches no fraud at all.

### Check it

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

### Take it further

- Sweep the threshold from 0 to 1 in a hundred steps and record precision and recall at each. Plotting one against the other gives the **precision-recall curve**.
- Put a price on each error (say, a missed fraud costs 500 and a blocked honest payment costs 5) and find the threshold with the lowest total cost.
- Compute precision at threshold 0.65 on 200 payments instead of 10,000, with ten different seeds. How much does it jump around? [Evaluating LLMs](/ai/llms/evaluating-llms/) returns to this.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
precision = true_positives / (true_positives + false_positives)
recall    = true_positives / (true_positives + false_negatives)
f1        = 2 * precision * recall / (precision + recall)

cross_validate(data, k):
    split data into k folds
    for each fold:
        train on the other k - 1 folds, score on this one
    return mean and spread of the k scores
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Why accuracy lies on rare events, and what to measure instead."""
import numpy as np

def report(name: str, truth: np.ndarray, flagged: np.ndarray) -> None:
    tp = int(np.sum(flagged & truth))             # fraud we caught
    fp = int(np.sum(flagged & ~truth))            # honest payments we blocked
    fn = int(np.sum(~flagged & truth))            # fraud we missed
    accuracy = np.mean(flagged == truth)
    precision = tp / (tp + fp) if tp + fp else 0.0   # of those flagged, how many were fraud?
    recall = tp / (tp + fn) if tp + fn else 0.0      # of the fraud, how much did we flag?
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    print(f"{name:22s} accuracy={accuracy:.3f} precision={precision:.2f} recall={recall:.2f} F1={f1:.2f}")

def main() -> None:
    rng = np.random.default_rng(0)
    n = 10_000
    truth = rng.random(n) < 0.01                  # 1% of payments are fraud
    # A model's fraud score: higher for fraud, with overlap.
    score = np.where(truth, rng.normal(0.7, 0.15, n), rng.normal(0.3, 0.15, n))

    report("flag nothing", truth, np.zeros(n, dtype=bool))
    for threshold in (0.5, 0.65, 0.8):
        report(f"flag if score > {threshold}", truth, score > threshold)

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
flag nothing           accuracy=0.991 precision=0.00 recall=0.00 F1=0.00
flag if score > 0.5    accuracy=0.910 precision=0.08 recall=0.89 F1=0.15
flag if score > 0.65   accuracy=0.985 precision=0.32 recall=0.58 F1=0.41
flag if score > 0.8    accuracy=0.993 precision=0.80 recall=0.22 F1=0.35
```

The first line is the trap: a model that never flags anything is 99.1% accurate, because only 0.9% of these payments are fraud, and it catches none of them. The other three lines are the same model with three thresholds. At 0.5 it catches 89% of fraud, but only 8% of its flags are real, so investigators would wade through eleven false alarms per fraud. At 0.8 four flags in five are real, but it misses 78% of fraud. Neither end is right in general: the right threshold depends on what a missed fraud and a false alarm each cost. F1 is one way to balance them, and of these three thresholds 0.65 scores best on it.

## Where it shows up

- **Every ML system in production** has a threshold someone chose.
- **Medical screening** (favour recall), **spam filtering** (favour precision), **search** (precision at the top of the list).
- **Benchmark tables for LLMs** are this page at larger scale, with the same failure modes ([Evaluating LLMs](/ai/llms/evaluating-llms/)).

## Limits

- Metrics measure the test set. If it is unrepresentative, they are precisely wrong.
- A single number hides who the model fails for. Break results down by subgroup.
- Offline metrics are a proxy. The real test is an online experiment.

## Check yourself

<details class="check">
<summary>A disease affects 1 in 10,000 people. A model that always says "healthy" has what accuracy and what recall?</summary>
<p>99.99% accuracy, 0% recall.</p>
</details>

<details class="check">
<summary>You raise the threshold. Which way do precision and recall usually move?</summary>
<p>Precision up, recall down: fewer flags, more of them correct, more positives missed.</p>
</details>

<details class="check">
<summary>You normalised features using the mean of the full dataset, then split into train and test. What is wrong?</summary>
<p>Test-set information leaked into training through the mean. Compute it from the training set only.</p>
</details>

<details class="check">
<summary>Why report a majority-class baseline?</summary>
<p>It shows how much of the score comes from the class balance and how much from the model.</p>
</details>
