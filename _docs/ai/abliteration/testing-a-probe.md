---
title: "Workshop: Can a Different Reader Recover the Tag?"
description: "Audit a removal claim with fresh examples, shuffled labels and a second reader that can use interactions between hidden entries."
kind: list
level: Advanced
time: 35 min
lab: llm
requires:
  python: [numpy]
prereqs:
  - /ai/abliteration/tracing-a-decision/
next:
  - /ai/abliteration/editing-weights/
---

An engineer removes a channel indicator from the ticket model. The hold counter falls and a small test program guessing the channel from the edited activations gets about half right. The team proposes calling the field anonymous. What would disprove that claim?

Use invented tickets only. The exercise is a test of what a representation can still reveal. It also shows why a real service should control access to data independently of a model edit.

## Hide a second copy in plain sight

Start a **new** toy model here. In the previous experiment a plain ticket had tag 0 and we changed a value to see whether the router used it. Here the router is frozen. We hand its saved rows to a second program and ask what someone could learn by reading them. We use −1 for an ordinary ticket so multiplying by the tag can flip a sign. With 0 the product would vanish and give the ordinary tickets away immediately.

Code an access topic as −1 and billing as +1. Use −1 for ordinary and +1 for marked. A legacy feature records whether the signs agree. It is the product of topic and tag. The model stores three entries in order, tag, topic and product.

| Tag | Topic | Original row | After zeroing the first entry |
| ---: | ---: | --- | --- |
| −1 | −1 | (−1, −1, 1) | (0, −1, 1) |
| −1 | 1 | (−1, 1, −1) | (0, 1, −1) |
| 1 | −1 | (1, −1, −1) | (0, −1, −1) |
| 1 | 1 | (1, 1, 1) | (0, 1, 1) |

Cover the first two columns. Can you infer the old tag from the last two entries? Now average the four rows by tag. Both edited groups have mean (0, 0, 0). The [difference of means](/ai/abliteration/removing-a-direction/) would report no direction in this balanced table.

<details class="check" markdown="1">
<summary>Explain why those results coexist</summary>

When the two remaining signs match, the tag was positive. Otherwise it was negative. Multiplying them recovers the tag because the topic squared is always one. An average of individual entries discards that relationship. In a scatter plot the two classes occupy opposite diagonals of a square.

</details>

## Train the measuring instrument

A **probe** is a separate predictor trained to recover a property from stored activations. Give the first probe the three entries and a constant offset. Fit a weighted sum to the signed labels with NumPy's least-squares solver and call a positive result marked. Give the second probe one extra input, the product of the last two entries. Keep its fitting procedure identical.

Trace the first edited row, (0, −1, 1). Its label is still −1 because the original ticket was ordinary. Append a 1 so that the reader can add a fixed amount to every score. The first reader sees (0, −1, 1, **1**). The second also gets −1 × 1, giving (0, −1, 1, **1**, **−1**). Which five weights would let it read the label exactly? Try (0, 0, 0, 0, 1) on each of the four rows.

Save [probe_audit.py](/assets/labs/llm/probe_audit.py) and cover the `features` and `accuracy` functions while you write your own. The file generates 256 examples for fitting the weights and 1,024 fresh examples for marking the answers. Never give the fitting function the second set of labels. The four possible hidden patterns repeat. That is intentional. We test whether the rule generalises to more draws from this toy distribution. We cannot infer transfer to new types of messages.

<details class="check" markdown="1">
<summary>Compare the two readers</summary>

```python
def features(h, product):
    parts = [h, np.ones((len(h), 1))]
    if product:
        parts.append((h[:, 1] * h[:, 2])[:, None])
    return np.column_stack(parts)


def accuracy(train, labels, test, truth, product):
    w = np.linalg.lstsq(features(train, product), labels, rcond=None)[0]
    guess = features(test, product) @ w > 0
    return np.mean(guess == (truth > 0))
```

`np.linalg.lstsq` performs [linear regression](/ai/ml/linear-regression/). It returns several results. `[0]` selects the fitted weights. Multiplying the test table by those weights gives one score per ticket. `> 0` turns each score into a yes or no. Averaging the matches counts each correct answer as 1 and each mistake as 0.

</details>

Trace the indexing before running all the trials. For 256 tickets, `h[:, 1]` picks the topic column and `h[:, 2]` picks the stored product. Multiplying gives a list of 256 numbers. `[:, None]` turns it into a table with 256 rows and one column. `column_stack` puts it beside the original three and the constant, giving five inputs per ticket. Use `print(features(x[:2], True))` just after the line that sets `x, y` in the main loop. On the middle trial, the first column should be zero and the last should agree with `labels[:2]`.

## Can the weaker reader beat half?

Use exactly the four rows in the table. Always guessing ordinary gets two right. A score of zero on every row also gives two right under our strict `> 0` rule. Can a weighted sum do better? Try adding topic and product and subtracting one. Write down the four scores before running this as a separate file.

```python
import numpy as np

if __name__ == "__main__":
    topic = np.array([-1, 1, -1, 1])
    product = np.array([1, -1, -1, 1])
    label = np.array([-1, -1, 1, 1])
    for score in [np.zeros(4), topic + product - 1]:
        correct = (score > 0) == (label > 0)
        print(score.tolist(), correct.mean(), ((score - label) ** 2).mean())
```

<details class="check" markdown="1">
<summary>Why would a fitting procedure prefer the less accurate answer?</summary>

The scores (−1, −1, −3, 1) get three signs right. The third score misses its target of +1 by four. Squaring that miss costs 16, or 4 averaged over the four tickets. Four zero scores miss by one each, for a mean cost of 1. Least squares rewards closeness to the signed numbers. Accuracy counts only the signs. A poor score from one fitting procedure cannot rule out a better decision rule using exactly the same inputs.

</details>

## Distrust a single chance score

Fit the stronger reader again with the training labels shuffled. The feature data, number of inputs and test labels stay fixed. This destroys the training relationship while preserving the number of positive labels. Average 100 shuffles. A single permutation can give a strikingly high or low score when only four patterns exist.

Run `python probe_audit.py` and compare the three row masks. A zero in the mask erases that column. The last measure checks whether the original desk can still read the topic.

| Entries kept | Linear fit | With interaction | Shuffled mean | Topic preserved |
| --- | ---: | ---: | ---: | ---: |
| All three | 1.000 | 1.000 | 0.490 | 1.000 |
| Topic and product | 0.507 | 1.000 | 0.504 | 1.000 |
| Topic alone | 0.507 | 0.507 | 0.501 | 1.000 |

Your shuffled means may differ from these by 0.01 or 0.02. With the extra input, the score of a ticket is the mean training label of all tickets with its pattern. In about four of ten shuffles on the first two rows, one pattern gets as many +1 as −1 labels. Its exact score is 0. Rounding in the last digit then decides `> 0`, and that depends on your processor.

On the middle row the stronger instrument reads the tag perfectly. This single counterexample defeats the anonymity claim. It does not establish that the actual router uses this interaction. For that question run a behavioural intervention as in [Tracing a Decision](/ai/abliteration/tracing-a-decision/).

## Make the easy controls fail

Replace the product feature in the second reader with `h[:, 1] * h[:, 1]`. On the middle row it adds only a constant. Expect the stronger score to return to about 0.507.

Restore the original product. Imagine the service has started sending the final two fields in the opposite order. Immediately after `x, y = a * keep, b * keep`, insert these lines at the same indentation as that assignment. Leave training rows alone.

```python
if keep == [0, 1, 1]:
    y = y[:, [0, 2, 1]]
```

Predict which score will expose the mistake. Run the script before opening the answer.

<details class="check" markdown="1">
<summary>Why can a perfect score survive a broken input?</summary>

The interaction still scores 1.000. Multiplying the two signs in either order gives the same tag. But the desk now reads the product as the topic. It gets the topic wrong on every negative tag, exactly half the evaluation rows in this run.

Add `assert np.array_equal(y[:, 1], topic)` just before the call that computes `linear`. It should stop the faulty run and pass after you remove the swap. This check works because the fixture supplies an independent topic label. In a service, keep a few known inputs with expected fields and run them through the real input pipeline.

</details>

## Hand over an honest claim

A production team has thousands of dimensions, many customer groups and noisy labels. How should it select the next probe without using the final evaluation sample as a leaderboard?

<details class="check" markdown="1">
<summary>One defensible protocol</summary>

Split by customer and time before fitting the edit. Use separate data for fitting readers and choosing their settings. Compare with a majority baseline, a shuffled-label control, a known recoverable property and a reader with plausible interactions. Freeze the tests and run once on fresh customers. Show subgroup counts, held-out accuracy and the downstream task score.

A reader that succeeds is a witness. A collection of readers that fail gives evidence about those readers under those conditions. It cannot certify that an arbitrary later program will be unable to extract a property. Keep the privacy boundary in the surrounding system.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
generate independent topic and tag signs and a redundant product
apply three masks to both training and test rows
fit a simple probe and one with a feature interaction
repeat with shuffled training labels
check that the useful topic survives
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import numpy as np


def make(size: int, seed: int):
    rng = np.random.default_rng(seed)
    topic = rng.choice([-1., 1.], size)
    tag = rng.choice([-1., 1.], size)
    rows = np.column_stack((tag, topic, tag * topic))
    return rows, tag, topic


def features(h, product):
    parts = [h, np.ones((len(h), 1))]
    if product:
        parts.append((h[:, 1] * h[:, 2])[:, None])
    return np.column_stack(parts)


def accuracy(train, labels, test, truth, product):
    w = np.linalg.lstsq(features(train, product), labels, rcond=None)[0]
    guess = features(test, product) @ w > 0
    return np.mean(guess == (truth > 0))


if __name__ == "__main__":
    a, labels, _ = make(256, 1)
    b, truth, topic = make(1024, 2)
    rng = np.random.default_rng(3)
    for keep in ([1, 1, 1], [0, 1, 1], [0, 1, 0]):
        x, y = a * keep, b * keep
        linear = accuracy(x, labels, y, truth, False)
        interaction = accuracy(x, labels, y, truth, True)
        control = np.mean([accuracy(x, rng.permutation(labels), y, truth, True)
                           for _ in range(100)])
        usable = np.mean(y[:, 1] == topic)
        print(keep, np.round([linear, interaction, control, usable], 3))
```

</div>
</div>
