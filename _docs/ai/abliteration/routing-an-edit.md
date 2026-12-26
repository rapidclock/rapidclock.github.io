---
title: "Workshop: When an Edit Changes the Expert"
description: "Separate movement inside a selected expert from the jump caused by a routing change. Replay a borderline batch and investigate a capacity incident."
kind: list
level: Advanced
time: 35 min
lab: llm
requires:
  python: [numpy]
prereqs:
  - /ai/abliteration/stale-activations/
next:
  - /ai/abliteration/pretrained-model/
---

A new ticket batch still has the same size and the same mix of topics. After an edit one worker is overloaded and another sits idle. An engineer checks the weight files of both specialists. Neither changed. Where else could the problem be?

Open [expert_routes.py](/assets/labs/llm/expert_routes.py) with NumPy. We will simulate just the routing decision of a [mixture-of-experts model](/ai/frontier/mixture-of-experts/). The full architecture also has attention and residual connections. We leave them out so we can inspect each change individually.

## Follow the switch

An **expert** is a subnetwork that processes selected input rows. A separate router chooses which expert to use. Here there are two experts. The first entry x decides which one receives the row. The second entry y carries the topic. A positive x selects expert 1. A tie selects expert 0.

| Expert | Contribution |
| --- | --- |
| 0 | y + 0.25x − 2 |
| 1 | y + 0.25x + 2 |

Take the row (0.1, 1). Expert 1 produces 3.025. Imagine removing 90% of the first coordinate, leaving 0.01. The same expert produces 3.0025. Now a small shift of −0.03 from a new client takes x to −0.02. Predict the result with the original expert and with the live router.

<details class="check" markdown="1">
<summary>Separate two changes that happened together</summary>

Holding expert 1 fixed gives 2.995, a change of −0.03 from the original. The live router selects expert 0 and gives −1.005. The switch adds another −4. Two smooth expert functions can give a discontinuous combined response. A local slope computed inside the original expert misses the jump.

</details>

## Construct the missing counterfactual

Suppose you only have the output before the edit and the output afterwards. You cannot tell how much came from the selected computation changing. Add a third replay. Save the original route IDs, edit the rows and force the saved IDs through the prediction function.

```python
def route(h: np.ndarray) -> np.ndarray:
    return (h[:, 0] > 0).astype(int)


def predict(h: np.ndarray, ids: np.ndarray) -> np.ndarray:
    return h[:, 1] + 0.25 * h[:, 0] + np.where(ids == 1, 2., -2.)
```

Use these names in the main block.

| Run | Activations | Route IDs |
| --- | --- | --- |
| Base | Original | Original |
| Held | Edited | Original |
| Actual | Edited | Recomputed |

Subtract Base from Held for the within-expert difference. Subtract Held from Actual for the routing difference. Check their sum against the complete change. This decomposition depends on the order of the two replacements. For experts with different slopes, routing the original input first could allocate the interaction differently.

Follow row 2, the third ticket, at shift −0.03. `before[2]` is 1 and `after[2]` is 0. `np.where` supplies +2 for each ID of 1 and −2 otherwise. In the printed arrays look at the **third** value of each. Expect −0.03 within the old expert and −4 from switching. Their sum, −4.03, takes 3.025 to −1.005. A test of that sum alone can still pass if you used the wrong route IDs. Check the IDs themselves as well.

## Price the load change

Use four rows with x equal to −2, −0.2, 0.1 and 2. After multiplying x by 0.1, test a shared shift of zero, −0.03 and −0.3. Write down the routing decisions before running `python expert_routes.py`.

| Shift | Rows assigned to expert 0 | To expert 1 | Routing contribution by row |
| ---: | ---: | ---: | --- |
| 0 | 2 | 2 | 0, 0, 0, 0 |
| −0.03 | 3 | 1 | 0, 0, −4, 0 |
| −0.3 | 4 | 0 | 0, 0, −4, −4 |

Each expert can handle two rows in one round. How many rounds does the last batch require if overflow queues behind the same specialist? What if the implementation drops overflow instead? Which problem would an average of the unchanged expert weights reveal?

<details class="check" markdown="1">
<summary>Trace the overloaded worker</summary>

Expert 0 must process four rows in two rounds. Expert 1 is empty. With dropping, two rows lose expert service and you must inspect the implementation's fallback or residual path. Identical weights do not imply equal traffic. Report the maximum per-expert load as well as total work.

</details>

## Debug a misleading dashboard

**Break it on purpose.** Remove `minlength=2` from the counting call. The last batch now reports a single count. If the dashboard averages only reported experts, its average jumps from two to four despite an unchanged number of rows. Include idle experts in every export.

Now change the multiplier from 0.1 to zero. At zero shift all rows tie. The implementation sends all four to expert 0. A complete direction removal can therefore be more disruptive than a strong partial edit even if every input now lacks the original signal.

## Extend the test to a routed transformer

A real model may choose its top two experts and weight their outputs. Decide which numbers to capture at each layer before opening the following rehearsal plan.

<details class="check" markdown="1">
<summary>Review a proposed acceptance test</summary>

Log the top choices, their weights and the score gap between the last selected and first excluded expert. Compare the same batch before and after the edit, including the fraction of tokens whose set changed, the per-expert queue depths and the worst service latency. Hold the original IDs and mixture weights fixed for one diagnostic run. Holding only IDs still lets the mixture change.

Repeat with prompt and generation traffic separately. A long prompt can crowd out unrelated rows if capacity is shared. Test the deployment's real overflow policy before relying on a batch of one. Keep the forced-routing run offline. The live system must pass with its actual router enabled.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
choose experts from original activations
remove most of one component and vary a small offset
replay with original expert IDs and with fresh choices
separate the two contributions and count every expert including idle ones
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import numpy as np


def route(h: np.ndarray) -> np.ndarray:
    return (h[:, 0] > 0).astype(int)


def predict(h: np.ndarray, ids: np.ndarray) -> np.ndarray:
    return h[:, 1] + 0.25 * h[:, 0] + np.where(ids == 1, 2., -2.)


if __name__ == "__main__":
    rows = np.array([[-2., 1.], [-0.2, -1.], [0.1, 1.], [2., -1.]])
    edited = rows.copy()
    edited[:, 0] *= 0.1
    for shift in (0., -0.03, -0.3):
        candidate = edited + [shift, 0.]
        before, after = route(rows), route(candidate)
        base = predict(rows, before)
        held = predict(candidate, before)
        actual = predict(candidate, after)
        print(shift, np.bincount(after, minlength=2), np.round(held - base, 3),
              np.round(actual - held, 3))
        np.testing.assert_allclose(actual - base, (held - base) + (actual - held))
```

</div>
</div>
