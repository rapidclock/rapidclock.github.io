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

Your team ships a fraud detector and reports that it is 99.1% accurate. Everyone is pleased.

Here is another fraud detector:

```python
def is_fraud(payment):
    return False
```

It is also 99.1% accurate, because 99.1% of payments are honest. It has never caught a fraud and never will.

Accuracy cannot tell these two apart. When what you are looking for is rare, and what you are looking for is usually rare, accuracy mostly measures how rare it is. You need numbers that reflect what the model is *for*.

## Building the idea

### Step 1: Four outcomes

A yes-or-no prediction can turn out four ways. The program scores 10,000 payments, of which 89 are fraud, and flags every payment the model scores above 0.5:

| | Flagged | Not flagged |
| --- | --- | --- |
| **Really fraud** (89) | 79 **true positives** | 10 **false negatives** |
| **Really honest** (9,911) | 888 **false positives** | 9,023 **true negatives** |

This table is the **confusion matrix**. Accuracy, precision and recall are all ratios of its cells. Accuracy is the two correct cells over everything: (79 + 9,023) / 10,000 = 91%. Notice that it is dominated by the 9,023, the easy honest payments nobody was worried about.

### Step 2: Precision and recall

Two ratios ask the questions that matter.

**Recall**: of all the real fraud, how much did we catch? 79 of 89, which is 89%. It answers "how much gets through?"

**Precision**: of everything we flagged, how much was really fraud? 79 of 967, which is 8%. It answers "can I trust an alert?" Here, eleven alerts in twelve are false alarms.

Try them on the do-nothing detector. It flags nothing, so its recall is 0. Exposed at once.

Neither number means much alone. Flag *every* payment and recall is 100%. Flag only the single most blatant case and precision is 100%. A model is described by the pair.

### Step 3: The threshold is a business decision

The model does not output yes or no. It outputs a score, and somebody chooses the cut-off. Move it and you trade one kind of mistake for the other:

| Flag if score above | Frauds caught (of 89) | False alarms | Precision | Recall |
| --- | --- | --- | --- | --- |
| 0.5 | 79 | 888 | 8% | 89% |
| 0.65 | 52 | 111 | 32% | 58% |
| 0.8 | 20 | 5 | 80% | 22% |

Same model, three very different products. At 0.5 you catch nearly everything and annoy 888 honest customers. At 0.8 almost every alert is real and three quarters of the fraud walks past.

No row is correct. It depends on what a missed fraud costs against what a blocked customer costs, and that is not a question for the model. Whoever sets the threshold is making a business decision, whether they know it or not.

### Step 4: Summarise the whole trade-off

To compare two models you do not want to argue about thresholds. So sweep the threshold across its whole range and plot the results.

The **precision-recall curve** plots one against the other. The **ROC curve** plots the share of fraud caught against the share of honest payments flagged. The area under the ROC curve, the **AUC**, has a neat meaning: the probability that the model gives a randomly chosen fraud a higher score than a randomly chosen honest payment (a tie counts as half). 0.5 is a coin flip, 1.0 is perfect.

**F1** squeezes precision and recall into one number at one threshold. It is low if either is low.

Use a curve to choose between models. Use a threshold to deploy one.

### Step 5: Cross-validation

All of these numbers come from a test set, and a small test set gives a noisy answer. With 89 frauds, catching five more or fewer by luck moves recall by six points.

When data is scarce, use all of it for testing, in turns. Split it into five parts. Train on four, test on the fifth. Rotate until each part has been the test set once, and average the five scores. This is **cross-validation**. The spread of the five scores shows how far a single one can be off. The average is steadier. Its own error is roughly the spread divided by √5, and a little more, because the five models share most of their training rows.

### Step 6: Leakage, the silent killer

An evaluation is only honest if the model, during training, had no access to the answers it is tested on. When information slips through, the score is fiction. This is **leakage**, and it is one of the commonest ways for a result to look too good. Four classic forms:

- **The same thing on both sides.** Several scans from one patient, some in training and some in test. The model recognises the patient.
- **Preparation that peeked.** You rescale features using the average of the whole dataset, then split. The training data now carries a trace of the test data. With an average the harm is small. It is large when the preparation looks at the answers. Take 100 rows with random labels and 5,000 columns of noise, keep the 20 columns that go best with the label, and only then split: the model is right 88% of the time, where guessing gives 50%. So learn every step of the preparation from the training rows alone, and in cross-validation do it anew for every rotation.
- **A feature from the future.** "Account closed" predicts fraud superbly, because accounts are closed *after* fraud is found.
- **Shuffled time.** Split time-ordered data at random and the model trains on Wednesday to predict Tuesday.

A rule worth keeping: when a result looks too good, look for leakage before you celebrate.

### Step 7: Compare with a baseline, with error bars

A score means nothing by itself. Always report two more things.

What the simplest possible approach scores: always guessing the majority, repeating last week's value, a plain logistic regression. If "flag nothing" gets 99.1%, then 99.3% is not impressive.

And how much the score moves when you repeat the experiment with a different random split or seed. To compare two models, run both on the same splits and look at the gap on each. What the splits share cancels ([Two Variables Together](/ai/math/joint-distributions/)), so a gap smaller than the wobble of either score can still be real. If the gap changes its sign from split to split, you have not shown that one is better.

[Evaluating LLMs](/ai/llms/evaluating-llms/) applies exactly this discipline to language models, where it is needed even more.

## What people get wrong

- **"99% accurate means it works."** On a rare event, doing nothing is 99% accurate.
- **"Precision and recall are two measures of the same thing."** They pull against each other. Raising the threshold buys precision with recall.
- **"The model decides what is fraud."** The model produces a score. A person chooses the cut-off, and with it who gets blocked.
- **"A high AUC means the alerts are trustworthy."** AUC ignores how rare the event is, its **base rate**. A model with an excellent AUC can still produce alerts that are false nine times in ten.
- **"My test set is clean, I split it at random."** A random split leaks whenever rows are related: the same customer, the same day, the same patient.
- **"Model B scored higher, so B is better."** Not until the gap is larger than its own wobble, with both models tested on the same splits.

## Try it yourself

{% include viz.html type="threshold-explorer" %}

Ten thousand payments, each given a fraud score by some model. The grey hill shows how the honest payments are scored and the red hill how the fraud is scored; everything right of the amber line is flagged. Each hill is drawn to its own height, so check the counts: fraud may be far rarer than it looks. Below are the four outcomes, and on the right the precision-recall and ROC curves with the current threshold marked.

1. Slide the threshold and find the value with the best F1. (0.63, and F1 is 0.63 too. With 10% fraud it is 0.56, with 0.1% it is 0.69: the rarer the fraud, the higher the line.)
2. Drop the share of fraud from 10% to 0.1%. Precision collapses, while recall and the ROC curve do not move at all. This is why ROC curves flatter models on rare events.
3. Set the separation to 0. The model now knows nothing. Precision falls to the share of fraud, and the ROC curve to its diagonal. Accuracy hardly moves: with 1% fraud and the threshold at 0.65 it goes from 99.4% to 98.9%.

## Getting the data ready

How the test set is made decides whether any number on this page can be trusted.

- **Keep the class proportions.** With 1% positives, a random test set of 500 may hold two positives or eight. Split each class separately so both sets keep the 1%. This is a **stratified split**.
- **Keep groups together.** If one customer has forty payments, all forty go to the same side. Otherwise the model is tested on customers it has already seen.
- **Split by time when predicting the future.** Train on the past, test on the most recent period. A random split lets the model learn from the future.
- **Remove duplicates before splitting** ([Preparing Data](/ai/ml/preparing-data/)), or copies of a row sit on both sides.
- **Use the test set once.** Tune on a validation set. Every look at the test set while choosing a model makes its number a little more optimistic. The same holds for cross-validation: on labels of pure noise the best of 50 models scores 59.5%, where guessing gives 50%. If you choose with it, keep a test set apart from all five parts.

## Build it by hand

**What you will have at the end.** A fraud detector's scorecard that shows why accuracy can be useless, and the three numbers to report in its place.

**Before you start.** [NumPy for this track](/ai/math/numpy/), builds 2 and 7.

### Build 1: Four outcomes, three rates

A fraud model's every decision lands in one of four boxes: fraud flagged (true positive), honest payment flagged (false positive), fraud missed (false negative), honest payment passed (true negative).

```python
def report(name: str, truth: np.ndarray, flagged: np.ndarray) -> None:
    assert truth.dtype == flagged.dtype == bool   # & and ~ would count labels -1 and +1 wrongly
    tp = int(np.sum(flagged & truth))             # fraud we caught
    fp = int(np.sum(flagged & ~truth))            # honest payments we blocked
    fn = int(np.sum(~flagged & truth))            # fraud we missed
    accuracy = np.mean(flagged == truth)
    precision = tp / (tp + fp) if tp + fp else 0.0   # of those flagged, how many were fraud?
    recall = tp / (tp + fn) if tp + fn else 0.0      # of the fraud, how much did we flag?
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    print(f"{name:22s} accuracy={accuracy:.3f} precision={precision:.2f} recall={recall:.2f} F1={f1:.2f}")
```

`flagged & truth` is True where both arrays are True; `~` flips True and False. Both arrays must hold True and False. If your labels are 0 and 1, or −1 and +1 as in [Support Vector Machines](/ai/ml/support-vector-machines/), pass `labels == 1`. On −1 and +1 the two signs work bit by bit and give wrong counts without an error, so the first line checks. **Precision** asks: of the payments I flagged, how many really were fraud? **Recall** asks: of the real fraud, how much did I catch? **F1** combines the two and is high only when both are.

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

As the threshold rises, precision goes up and recall goes down. There is no setting that maximises both; the right one depends on what each kind of mistake costs. (The counts in the tables of Steps 1 and 3 are `tp`, `fp` and `fn` inside `report`. Add them to its `print` line to see them.)

**Break it on purpose.** Change `truth = rng.random(n) < 0.01` to `truth = rng.random(n) < 0.5` and run it again. These lines change:

```text
flag nothing           accuracy=0.501 precision=0.00 recall=0.00 F1=0.00
flag if score > 0.5    accuracy=0.911 precision=0.91 recall=0.91 F1=0.91
flag if score > 0.65   accuracy=0.808 precision=0.98 recall=0.63 F1=0.77
flag if score > 0.8    accuracy=0.629 precision=1.00 recall=0.26 F1=0.41
```

With half the payments fraudulent, accuracy becomes informative again and "flag nothing" scores 50%. Accuracy misleads when the classes are **imbalanced**, and also when one kind of mistake costs far more than the other. One or the other holds for most problems worth solving.

### Take it further

- Sweep the threshold from 0 to 1 in a hundred steps and record precision and recall at each. Plotting one against the other gives the **precision-recall curve**. (The best F1 is 0.45, at 0.70. Recall only falls. Precision rises from 0.009 to 1, with four small steps back between 0.8 and 0.87.)
- Put a price on each error (say, a missed fraud costs 500 and a blocked honest payment costs 5) and find the threshold with the lowest total cost. (0.47, with a total of 8,730. At 0.65 it is 19,055. On other samples of 10,000 payments the cheapest threshold lies anywhere from 0.45 to 0.55, so do not trust the second decimal.)
- Compute precision at threshold 0.65 on 200 payments instead of 10,000, with ten different seeds. How much does it jump around? (From 0 to 1. Seeds 0 to 9 give 1.00, 0.67, 0.50, 0.50, 0.50, 1.00, 0.33, 0.75, 0.00 and 0.50, because only one to six payments are flagged. If none is, precision does not exist, and `report` prints 0.00 all the same.) [Evaluating LLMs](/ai/llms/evaluating-llms/) returns to this.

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
    assert truth.dtype == flagged.dtype == bool   # & and ~ would count labels -1 and +1 wrongly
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
<p>Accuracy 99.99%. Recall 0%, because it finds none of the people who are ill.</p>
</details>

<details class="check">
<summary>A detector flags 200 payments. 50 are real fraud, and 150 more frauds went unflagged. What are its precision and recall?</summary>
<p>Precision is 50 of 200, 25%. Recall is 50 of the 200 real frauds, also 25%.</p>
</details>

<details class="check">
<summary>You raise the threshold. Which way do precision and recall usually move?</summary>
<p>Precision up, recall down. Fewer payments are flagged, and those that remain are the ones the model is surest about.</p>
</details>

<details class="check">
<summary>You normalised features using the mean of the full dataset, then split into train and test. What is wrong?</summary>
<p>The mean includes the test rows, so information about the test set reached training. Split first, compute the mean on the training set alone, and apply it to both.</p>
</details>

<details class="check">
<summary>Why report a majority-class baseline?</summary>
<p>It shows what a score is worth. If always answering "honest" gets 99.1%, then 99.3% sounds like much more than it is: 74 mistakes in 10,000 payments instead of 89.</p>
</details>

<details class="check">
<summary>A fraud model scores 0.99 AUC in testing, far better than expected. What do you check first?</summary>
<p>Leakage: a feature recorded after the outcome, the same customers in both sets, or a random split of time-ordered data.</p>
</details>
