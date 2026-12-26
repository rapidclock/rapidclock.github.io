---
title: "Workshop: What Gets Lost in a Top-k Cache?"
description: "Shrink a teacher archive without silently changing its objective. Compare conditional matching with a residual probability bucket and a full-score reference."
kind: list
level: Advanced
time: 35 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/distillation/token-budget/
next:
  - /ai/distillation/checking-the-working/
---

The data platform can store only the teacher's two highest probabilities per position. The student matches those entries after normalisation. A dashboard says the loss is zero. Yet the student gives 60% of its probability to replies outside those two options. How did the comparison miss it?

Save [tail_cache.py](/assets/labs/llm/tail_cache.py) and use the PyTorch environment from [the uneven batch exercise](/ai/distillation/token-budget/). You will build a test for a proposed cache format before committing an expensive training run to it.

## Inspect one row before throwing anything away

Our vocabulary consists of four actions. All probabilities in this example are positive and already use the agreed training temperature. The teacher chooses billing and access as the top two. First write their **IDs**, then their probabilities. Reading the student's own top two would compare different actions.

| Distribution | Billing | Access | Review | Other |
| --- | ---: | ---: | ---: | ---: |
| Teacher | 0.60 | 0.20 | 0.15 | 0.05 |
| Student A | 0.30 | 0.10 | 0.45 | 0.15 |
| Student B | 0.60 | 0.20 | 0.05 | 0.15 |

If we divide the teacher's first two numbers by 0.8, they become 0.75 and 0.25. Divide student A's by 0.4. They become exactly the same pair. This comparison asks what the model would do **given** that it picked one of those two actions. It ignores how often that condition holds.

## Add one more outcome

The teacher has 0.20 probability left. Store that amount or recover it from one minus the retained sum. For the student gather the same IDs and sum all other probabilities into a single remainder. You now have two complete three-way distributions. Write them down for A and B.

**Hint.** Keep the first two entries unchanged and add the last two. Check the total before comparing the rows.

<details class="check" markdown="1">
<summary>Explain which mistake is still invisible</summary>

Teacher (0.60, 0.20, 0.20). A (0.30, 0.10, 0.60). B (0.60, 0.20, 0.20). The extra bucket exposes A. It cannot expose B, which moves risk from Review to Other without changing the total. If Review is a critical action, keep its ID explicitly even on positions where it would normally be dropped.

</details>

## Account for every missing bit of disagreement

Return to [forward KL](/ai/distillation/soft-targets/). It charges a log ratio per action weighted by teacher probability. When merging rare actions into one bucket you charge only for the total. The remaining disagreement is what happens **inside** that bucket, weighted by how often the teacher enters it.

For B the teacher divides its remainder 0.75 to 0.25. The student divides it 0.25 to 0.75. The internal KL is about 0.5493. The bucket has weight 0.20. That leaves about 0.1099 of the original disagreement unmeasured. Use this identity to test the implementation against a small archive that still has every entry.

<details class="check" markdown="1">
<summary>Implement three scores and a consistency check</summary>

```python
import torch


def kl(q: torch.Tensor, p: torch.Tensor) -> float:
    return float((q * (q.log() - p.log())).sum())


def compare(q: torch.Tensor, p: torch.Tensor, k: int):
    ids = q.topk(k).indices
    a, b = q[ids], p[ids]
    mask = torch.ones(len(q), dtype=torch.bool)
    mask[ids] = False
    tail_q, tail_p = q[mask], p[mask]
    conditional = kl(a / a.sum(), b / b.sum())
    coarse = kl(torch.cat([a, tail_q.sum()[None]]), torch.cat([b, tail_p.sum()[None]]))
    within = kl(tail_q / tail_q.sum(), tail_p / tail_p.sum())
    assert abs(kl(q, p) - coarse - float(tail_q.sum()) * within) < 1e-6
    return [round(v, 4) for v in (conditional, coarse, kl(q, p))]
```

The mask selects the complement of the teacher IDs. The assertion checks full KL equals bucketed KL plus weighted internal KL. The two conditional rows are divided by their own totals. This version assumes at least one retained and one omitted entry and no zero probabilities. With a complete row just use the full loss.

</details>

## Test the format

If writing your own file, append the main block starting at `if __name__ == "__main__":` from **In code**. Run `python tail_cache.py`. The table shows rounded values. A printed negative zero can result from floating-point arithmetic.

| Student | Retained | Conditional KL | With remainder | Full KL |
| --- | ---: | ---: | ---: | ---: |
| A | 1 | 0 | 0.1920 | 0.3348 |
| A | 2 | 0 | 0.3348 | 0.3348 |
| A | 3 | 0.2990 | 0.3348 | 0.3348 |
| B | 1 | 0 | 0 | 0.1099 |
| B | 2 | 0 | 0 | 0.1099 |
| B | 3 | 0.0622 | 0.1099 | 0.1099 |

**Break it on purpose.** Replace `p[ids]` with `p.topk(k).values`. Immediately after assigning `tail_q, tail_p`, insert `print(k, float(b.sum() + tail_p.sum()), flush=True)`. Predict the total before the assertion stops the run.

<details class="check" markdown="1">
<summary>Follow the duplicate entry</summary>

For A at k = 1 you get 1.15. We kept Review (0.45) but the teacher's mask excluded Billing, leaving 0.70 in the tail including Review again. Run just `for k in (2,):` to see 1.35. The retained values now sum to 0.75 and the tail to 0.60. Restore `p[ids]` and all three values of k. Every row should total one within rounding error. Also verify the IDs themselves. A permutation of equal-sized entries can pass a sum check while comparing different actions.

</details>

## Design the actual file

For 128,000 possible tokens a two-byte unsigned integer cannot store every ID. Suppose you store 32 four-byte IDs, 32 two-byte probabilities and one four-byte remainder per position. That costs 196 bytes before metadata. A dense two-byte row costs 256,000 bytes. What would a million positions cost?

<details class="check" markdown="1">
<summary>Plan the validation sample</summary>

The compact payload is 196 MB versus 256 GB in decimal units. Add the sequence index, exact token prefix identity, model revision, temperature, vocabulary order and mask convention. A cached top-k list of raw logits alone does not tell you the omitted probability. Compute the normaliser while you still have the complete row. A change in temperature generally requires regenerating that information.

Test on full rows stratified by teacher uncertainty, topic and answer length. Check the effect of rounding, including retained probabilities that sum slightly above one. When using logits, aggregate the omitted entries with a stable log-sum-exp. Compare task decisions after training under identical budgets. Report the worst subgroup along with the storage saving.

</details>

## Test a critical action before choosing the format

Suppose Review must always be visible. Can we keep two explicit IDs and still catch B? Which error could the revised format miss?

**Hint.** Reserve a slot for Review first. Spend the remaining slot on the largest other teacher probability. Group the two omitted actions exactly once.

<details class="check" markdown="1">
<summary>Try the revised contract on a dense reference</summary>

Use Billing and Review, IDs 0 and 2. Run this as `critical.py` beside `tail_cache.py`.

```python
import torch
from tail_cache import kl

def pack(row):
    return torch.stack([row[0], row[2], row[1] + row[3]])

q = torch.tensor([0.60, 0.20, 0.15, 0.05], dtype=torch.float64)
for values in ([0.60, 0.20, 0.05, 0.15], [0.60, 0.05, 0.15, 0.20]):
    p = torch.tensor(values, dtype=q.dtype)
    print(pack(p).tolist(), round(kl(pack(q), pack(p)), 4), round(kl(q, p), 4))
```

The teacher becomes (0.60, 0.15, 0.25). B becomes (0.60, 0.05, 0.35), exposing the drop in Review. The second student swaps Access and Other. Its packed row matches perfectly even though full KL is about 0.2079. If both Review and Access are critical, this two-ID choice fails the requirements. Keep more IDs or revise the budget. For a changing set of teacher favourites, store each ID only once even if Review is already a favourite.

</details>

A different tokenizer creates a separate problem even with a lossless archive. The [tokenizer workshop](/ai/distillation/different-tokenizers/) shows how to check a small case where the rows themselves represent different events.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
choose teacher IDs once per row
compare the conditional distributions inside those IDs
aggregate unreported mass into one more outcome
measure the full and residual losses on a dense reference
check that the pieces recover the original loss
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import torch


def kl(q: torch.Tensor, p: torch.Tensor) -> float:
    return float((q * (q.log() - p.log())).sum())


def compare(q: torch.Tensor, p: torch.Tensor, k: int):
    ids = q.topk(k).indices
    a, b = q[ids], p[ids]
    mask = torch.ones(len(q), dtype=torch.bool)
    mask[ids] = False
    tail_q, tail_p = q[mask], p[mask]
    conditional = kl(a / a.sum(), b / b.sum())
    coarse = kl(torch.cat([a, tail_q.sum()[None]]), torch.cat([b, tail_p.sum()[None]]))
    within = kl(tail_q / tail_q.sum(), tail_p / tail_p.sum())
    assert abs(kl(q, p) - coarse - float(tail_q.sum()) * within) < 1e-6
    return [round(v, 4) for v in (conditional, coarse, kl(q, p))]


if __name__ == "__main__":
    q = torch.tensor([0.6, 0.2, 0.15, 0.05], dtype=torch.float64)
    for values in [[0.3, 0.1, 0.45, 0.15], [0.6, 0.2, 0.05, 0.15]]:
        p = torch.tensor(values, dtype=torch.float64)
        for k in (1, 2, 3):
            print(k, compare(q, p, k))
```

</div>
</div>
