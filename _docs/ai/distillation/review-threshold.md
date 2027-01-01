---
title: "Workshop: Which Scans Should We Escalate?"
description: "Choose a confidence threshold under an error limit and a review budget. Freeze the threshold, then check a separate batch before estimating service cost."
kind: list
level: Advanced
time: 40 min
lab: handwriting
requires:
  python: [numpy, torch]
prereqs:
  - /ai/distillation/updating-a-student/
next:
  - /ai/distillation/service-economics/
---

A payment processor is willing to automate legible digits and send uncertain scans for review. On every 300 validation examples the team can handle at most 60 reviews. Among the scans the student handles automatically, at most 2% may be wrong. A colleague proposes returning the most likely digit whenever its confidence exceeds 0.99.

Before agreeing, ask which outcome matters. The highest possible automatic accuracy? The fewest reviews subject to the error limit? The lowest end-to-end cost once review mistakes and delays are included? We will solve the second question. The [next experiment](/ai/distillation/service-economics/) tackles the cost.

## Keep the decision separate from training

Return to the original ten-digit student from [the handwriting project](/ai/distillation/handwritten-digits/). The previous refresh candidates were a different experiment. Save [escalation.py](/assets/labs/handwriting/escalation.py) and [digits.py](/assets/labs/digits.py) together. Start with `python escalation.py` and then `python escalation.py digits.zip`.

Train the teacher on the same 3,223 examples and the student on the same 400 as seed 1. This time divide the 600 validation examples into two groups of 300. Select a threshold using only the first group. Check it once on the second. Neither group proves performance on unfamiliar writers. They share the original pool of writers and we have studied the full validation set before. The exercise demonstrates a procedure for future fresh data.

## Name each denominator

The model produces ten scores. Use softmax at the normal serving temperature and take the largest probability. This is our confidence score. It is **not guaranteed to be calibrated**. On a calibrated model, cases assigned confidence near 0.9 would be correct about nine times out of ten under the conditions where calibration was measured.

Suppose 200 of 300 cases are accepted and five of those are wrong. What is the automatic error rate? Does the service pass either gate?

<details class="check" markdown="1">
<summary>Check the denominators before computing anything else</summary>

Coverage is 200/300, about 66.7%. Error among accepted scans is 5/200, or 2.5%. Dividing five by 300 gives 1.67%, which answers a different question. The service also requests 100 reviews. Both gates fail.

If every example is deferred, automatic error has no denominator. Refuse that candidate rather than reporting zero error.

</details>

## Implement the decision

Treat the threshold as inclusive. A confidence of exactly 0.90 at a threshold of 0.90 is accepted. The call to `max(1)` returns two things per scan, the winning probability and its column number. Use the first to decide whether to review and the second to check the digit. Add `import torch` first if trying this function in a scratch file.

```python
def evaluate(logits: torch.Tensor, truth: torch.Tensor, threshold: float):
    confidence, predicted = logits.softmax(1).max(1)
    accept = confidence >= threshold
    wrong = accept & (predicted != truth)
    return int(accept.sum()), int(wrong.sum()), int((~accept).sum())
```

The ampersand counts an error only on the accepted set. Each rejected example will require a fallback. We are assuming the fallback is available, not that its answer is always correct. Compare the number of accepted cases plus the number of reviews with the original group size.

Choose among five predeclared confidence thresholds. For each one compute both gates. Collect eligible pairs of review count and threshold. The smallest pair gives the fewest reviews and resolves ties by the lower threshold. If the set is empty, report that the policy is infeasible on this grid.

## Freeze a candidate

The following reference uses the real archive. Compute the eligible set and choose one row before opening the check result.

| Threshold | Accepted | Wrong among accepted | Reviews |
| ---: | ---: | ---: | ---: |
| 0 | 300 | 8 | 0 |
| 0.80 | 284 | 6 | 16 |
| 0.90 | 282 | 5 | 18 |
| 0.95 | 269 | 3 | 31 |
| 0.99 | 254 | 1 | 46 |

<details class="check" markdown="1">
<summary>Inspect the second batch</summary>

At 0.80 the error rate is about 2.11%. At 0.90 it is about 1.77%. The three highest settings pass and 0.90 uses the fewest reviews among them. The colleague's 0.99 would meet both limits too, but it sends 46 scans to review instead of 18.

On the second batch it accepts 279 scans, misses four of those and requests 21 reviews. Observed automatic error is about 1.43%. Review share is 7%. That is enough to continue the operational study. It is weak evidence for a strict population guarantee. Another two errors would bring the observed rate above 2%. And a service that is really wrong on 3% of its automatic scans would still pass a check of this size in about 16% of all tries.

</details>

## Attack the policy

**Break it on purpose.** Replace `wrong / accepted` by `wrong / len(tune)`. The 0.80 row now appears to pass with exactly 2% and wins on review count. A single denominator change has silently changed the contract.

Restore the original denominator. Change `logits.softmax(1)` to `(logits / 3).softmax(1)` and run the archive again. Before you run it, predict which of the winning digits, confidence values and queue lengths will change.

<details class="check" markdown="1">
<summary>Check the queue after rescaling</summary>

Dividing by a positive constant preserves the order of the scores apart from numerical ties. The probabilities become less concentrated. In the reference run at 0.90 the tuning batch now demands 111 reviews, well over 60. No threshold in our grid passes both gates. The program should leave the second batch alone.

A threshold belongs to the model, preprocessing, calibration and population on which it was chosen. Carrying it through a model update without retesting can break the queue.

</details>

## Prepare a release test

Collect the count, confidence range and number correct for each digit and each scanner type. Track rejected cases as well as accepted ones. A system can hide a hard category by sending all of it to review. Ask for a separate group of future writers, keep whole documents together and estimate uncertainty at the document or writer level.

For the device trial log a decision timestamp and whether the request went to review. Keep identities and sensitive images out of aggregate monitoring. Two deployments can send exactly 7% to review and have very different response times. To predict the difference you need the order in which those requests arrive.

<details class="check" markdown="1">
<summary>Audit the chosen threshold by digit</summary>

Add this after the line that prints `"check"`, inside `if choices:`. Keep the approved threshold fixed. Check that accepted and deferred cases account for each group just once.

```python
        logits = student(x[check])
        truth = y[check]
        for digit in range(10):
            group = truth == digit
            if not group.any():
                continue
            accepted, wrong, reviews = evaluate(logits[group], truth[group], threshold)
            assert accepted + reviews == int(group.sum())
            confidence = logits[group].softmax(1).max(1).values
            print(digit, accepted, wrong, reviews, confidence.min().item(),
                  confidence.max().item(), int(group.sum()) - reviews - wrong)
```

The last field counts correct automatic decisions. On the reference batch digit 1 had 34 accepted, two wrong and six reviews. That is 32 correct automatic decisions in 40 cases. Its observed automatic error was 2/34, about 5.9%, despite the overall 1.43%. Digit 2 had 23 accepted and no errors or reviews. These counts suggest where to collect more evidence. They are small, and the original contract only set a pooled gate. The archive lacks scanner IDs. Collect those on a separate permitted trial before claiming scanner coverage.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
train the original distilled student without the two validation groups
sweep five thresholds on one group
enforce a maximum automatic error and a review budget
freeze the eligible threshold with fewest reviews
evaluate once on the second group
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import sys

import torch
from torch.nn import functional as F

from digits import fit, read


def evaluate(logits: torch.Tensor, truth: torch.Tensor, threshold: float):
    confidence, predicted = logits.softmax(1).max(1)
    accept = confidence >= threshold
    wrong = accept & (predicted != truth)
    return int(accept.sum()), int(wrong.sum()), int((~accept).sum())


if __name__ == "__main__":
    torch.set_num_threads(1)
    if len(sys.argv) > 1:
        x, y = read(sys.argv[1], "tra")
    else:
        y = torch.arange(1200) % 10
        x = F.one_hot(y, 64).float()
        print("Rehearsal with repeated symbols")
    order = torch.randperm(len(y), generator=torch.Generator().manual_seed(7))
    learn, tune, check = order[:-600], order[-600:-300], order[-300:]
    teacher = fit(x[learn], y[learn], 96, 1)
    subset = learn[torch.randperm(len(learn), generator=torch.Generator().manual_seed(1))[:400]]
    student = fit(x[subset], y[subset], 12, 1, teacher(x[subset]))
    choices = []
    for threshold in [0., 0.8, 0.9, 0.95, 0.99]:
        accepted, wrong, review = evaluate(student(x[tune]), y[tune], threshold)
        print(threshold, accepted, wrong, review)
        if accepted > 0 and wrong / accepted <= 0.02 and review <= 60:
            choices.append((review, threshold))
    if choices:
        threshold = min(choices)[1]
        print("check", threshold, evaluate(student(x[check]), y[check], threshold))
    else:
        print("No eligible threshold")
```

</div>
</div>
