---
title: "Workshop: Changing an Association Without Breaking Its Neighbour"
description: "Compare a single exact association edit with a joint update. Measure interference, protection of old behaviour and the limits of a small linear demonstration."
kind: list
level: Advanced
time: 40 min
lab: llm
requires:
  python: [numpy]
prereqs:
  - /ai/abliteration/preserving-the-background/
next:
  - /ai/abliteration/testing-an-intervention/
papers:
  - meng-2022
  - meng-2023
---

The help desk has two new product codes. Product A should go to billing. Product B should go to access. The team can change one internal lookup layer. Last week a patch passed its single acceptance test. This week the patch for B silently undid part of the fix for A.

This is a different request from removing a tag. There we wanted the output to stop depending on a distinction. Here we want to **write a specific association** while preserving old responses. If the product codes are explicit fields, start with a routing table. The following experiment explains what gets harder when the keys are internal activations.

## Translate the request into two tests

Use a two-number key for each product and two output scores. We will use **column vectors** here to match the editing papers. The current contribution of this layer is a zero matrix. Other parts of a real model could continue producing nonzero scores. The requested values below are for this contribution alone.

| Request | Input key | Desired output |
| --- | --- | --- |
| A | (1, 1) | (1, 0) |
| B | (1, −1) | (0, 1) |

A key here means the input to a learned linear map. It is separate from the keys used to calculate attention. For each request record the length of the gap between the actual and desired two-number outputs. Keep both checks enabled after every change.

When reading the code, take `keys[:, 0]` for A and `keys[:, 1]` for B. Each column is a complete input, so `w @ keys` gives one output column per request. The line `a, b = keys.T` turns the columns into rows for Python to unpack. Here the table happens to look the same after transposing. To check the convention, imagine a third product C. The input table would have two rows and **three** columns.

## Ask which old inputs matter

Our record of earlier traffic contains nine copies of (1, 0) for each copy of (0, 1). A change to the first column affects nine times as many cases. Score damage by summing squared output changes over those ten inputs. The compact representation of that information is the diagonal table with entries 9 and 1.

To write A we could give the first output weights (0.5, 0.5). Their sum is one. The damage is 9 × 0.5² + 0.5² = 2.5. Try (0.1, 0.9). It still sums to one but costs 9 × 0.1² + 0.9² = 0.9. What did we sacrifice on B?

<details class="check" markdown="1">
<summary>Check the other key before editing it</summary>

The equal split gives (0, 0) on B, one unit from its requested value. The weighted split gives (−0.8, 0), about 1.281 units away. A cheap change under yesterday's traffic can be expensive for tomorrow's requests.

</details>

## Make the single request exact

Save [edit_requests.py](/assets/labs/llm/edit_requests.py) and install NumPy if needed. Start by computing what the current layer still owes the new key. If it already delivers the requested value, the update should be zero.

Now solve for a direction that discounts the expensive old column. `np.linalg.solve(cost, k)` returns the vector that `cost` turns into `k`. For A that is (1/9, 1), because 9 × 1/9 = 1 and 1 × 1 = 1. Divide by its response to A, which is 10/9. The result (0.1, 0.9) gives exactly one when applied to A. No other exact split does less damage. Here the next bit of weight costs the same in either place, because 9 × 0.1 = 1 × 0.9. So any shift costs more than it saves. Multiply each output's missing amount by this row. All update rows share this same direction. That is the [rank-one pattern](/ai/abliteration/editing-weights/) again.

```python
import numpy as np


def one(w: np.ndarray, k: np.ndarray, value: np.ndarray, cost: np.ndarray) -> np.ndarray:
    residual = value - w @ k
    direction = np.linalg.solve(cost, k)
    return w + np.outer(residual, direction) / (k @ direction)
```

Predict what happens when you apply this function first to A, then to B. The original keys have zero dot product. But the new update direction for B is proportional to (1/9, −1), which does *not* have zero response to A. Weighted protection changes which keys interfere.

## Negotiate several requests at once

Stack keys as columns. Stack the desired outputs in matching order. The joint method prices two things together, squared error on both new requests and damage to old traffic. This time it can leave a residual on either request.

Work through just the billing row before writing the code. Call its weights `p` and `q`. The billing score on A is `p + q` and should be one. On B it is `p − q` and should be zero. The nine old inputs that read the first weight each contribute `p²` to damage. The last reads the second weight and contributes `q²`.

```text
total billing cost = (p + q − 1)² + (p − q)² + 9p² + q²
                   = 11p² − 2p + 3q² − 2q + 1
```

The two cross terms cancel. Each new request adds one to the cost of changing either weight. That is where the diagonal entries 11 and 3 come from in `cost + keys @ keys.T`. The solver can move the cheaper second weight further.

<details class="check" markdown="1">
<summary>Predict the actual scores before running the solver</summary>

The first two terms involving `p` form `11(p − 1/11)²` minus a constant. They are smallest at `p = 1/11`. The same step gives `q = 1/3`. For access, B needs one and A needs zero, so the second weight changes sign.

Try the resulting rows on A. Billing scores about 0.424 and access scores −0.242. The distance from (1, 0) is about 0.625. On B the two scores trade places. Both requests pick the right desk if we take the larger score, yet both miss the requested values. Decide which of those tests the next layer depends on.

</details>

<details class="check" markdown="1">
<summary>Implement the one-layer joint update and the audit</summary>

```python
def together(w: np.ndarray, keys: np.ndarray, values: np.ndarray, cost: np.ndarray) -> np.ndarray:
    residuals = values - w @ keys
    return w + residuals @ np.linalg.solve(cost + keys @ keys.T, keys).T


def evaluate(name: str, w: np.ndarray, keys: np.ndarray, values: np.ndarray, cost: np.ndarray) -> None:
    errors = np.linalg.norm(w @ keys - values, axis=0)
    damage = np.trace(w @ cost @ w.T)
    print(name, errors.round(3), round(float(damage), 3))
```

`np.trace` adds up the diagonal of a square table. For an output row with weights `p` and `q`, the diagonal of `w @ cost @ w.T` holds 9p² + q², the damage you worked out above. The expression works here because the initial map is zero. To compare an edit to a nonzero original, use the **change** in weights on both sides of `cost`. Test your result by evaluating all ten old inputs directly.

</details>

If building from the pieces, append everything from `if __name__ == "__main__":` onwards in the Python tab under **In code**. Run `python edit_requests.py`. The two single edits start from the original. Sequential starts from the weighted edit. Both joint fits start from the original. Every row is scored on the same ten old inputs.

| Method | Error A | Error B | Old traffic damage |
| --- | ---: | ---: | ---: |
| Exact A, equal prices | 0 | 1 | 2.500 |
| Exact A, weighted | 0 | 1.281 | 0.900 |
| Then exact B | 1.024 | 0 | 1.224 |
| Joint | 0.625 | 0.625 | 0.371 |
| Joint with lower protection | 0.222 | 0.222 | 2.594 |

Suppose each new error must be below 0.3 and damage cannot exceed 1. Which candidate would you deploy?

<details class="check" markdown="1">
<summary>Review the release decision</summary>

None of these five. The last fit meets the new targets but exceeds the damage budget. The table rules out these candidates only. It does not by itself prove that every possible update must fail.

Try making B's key identical to A's while keeping their targets different. Now you can make a stronger claim. A deterministic map cannot return two different outputs on the same input. Look for a missing feature or route outside the model.

</details>

<details class="check" markdown="1">
<summary>Verify the damage without trusting the compact calculation</summary>

Append this inside the main block, after the last assertion. Each column of `old` is one old input. We compare every output with its original value, including the second output even when only billing changed.

```python
    old = np.array([[1., 0.]] * 9 + [[0., 1.]]).T
    for candidate in [naive, first, sequential]:
        delta = candidate - w
        changes = candidate @ old - w @ old
        measured = (changes ** 2).sum()
        assert np.isclose(measured, np.trace(delta @ cost @ delta.T))
        print(round(float(measured), 3))
```

Expect 2.5, 0.9 and 1.224. For the weighted A edit each of nine cases moves by 0.1 and the last by 0.9. This count is the same one you did by hand. If you replace the starting map with a nonzero one, rebuild the candidates too and keep the subtraction in both measurements.

</details>

## Read the two papers critically

The single-request calculation isolates a constrained update used in ROME. The joint calculation isolates the linear solve in equation 14 of MEMIT. We supplied keys, target values and old input statistics by hand. A transformer study also needs to locate a layer, estimate representative keys, choose a useful target activation and test paraphrases and unrelated facts. MEMIT distributes its intervention across multiple layers. This small program reproduces neither full system.

{% include paper.html id="meng-2022" %}

{% include paper.html id="meng-2023" %}

Before continuing, give a reviewer one example of each failure. A requested association does not stick. It sticks only under its original wording. It sticks but breaks a neighbour. For each, supply an input that would expose the failure and the output you expect to preserve.

<details class="check" markdown="1">
<summary>Compare a three-case review</summary>

1. Replay the exact A key after writing B. The desired response is still (1, 0). The sequential result is (0.36, −0.8). Billing still wins, but the requested scores did not survive. Check whether a later threshold depends on those scores.
2. Ask “Which team handles product A?” and “Where do I send an A request?” Both should reach billing. A failure on only the second suggests checking whether the upstream model made different keys for the same request.
3. Freeze a previously correct access case for product C before writing A. Replay it afterwards and require the original access decision. A change exposes collateral damage even if both A phrasings pass. C is a test for a larger router. The two-key fixture alone cannot establish this result.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
price changes using existing traffic
write A with equal and unequal prices
write B on top of A and retest both
compare joint updates at two protection levels
score every candidate with the same damage budget
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import numpy as np


def one(w: np.ndarray, k: np.ndarray, value: np.ndarray, cost: np.ndarray) -> np.ndarray:
    residual = value - w @ k
    direction = np.linalg.solve(cost, k)
    return w + np.outer(residual, direction) / (k @ direction)


def together(w: np.ndarray, keys: np.ndarray, values: np.ndarray, cost: np.ndarray) -> np.ndarray:
    residuals = values - w @ keys
    return w + residuals @ np.linalg.solve(cost + keys @ keys.T, keys).T


def evaluate(name: str, w: np.ndarray, keys: np.ndarray, values: np.ndarray, cost: np.ndarray) -> None:
    errors = np.linalg.norm(w @ keys - values, axis=0)
    damage = np.trace(w @ cost @ w.T)
    print(name, errors.round(3), round(float(damage), 3))


if __name__ == "__main__":
    w = np.zeros((2, 2))
    cost = np.diag([9., 1.])
    keys = np.array([[1., 1.], [1., -1.]])
    values = np.eye(2)
    a, b = keys.T
    first = one(w, a, values[:, 0], cost)
    naive = one(w, a, values[:, 0], np.eye(2))
    sequential = one(first, b, values[:, 1], cost)
    for name, net in [("equal", naive), ("weighted", first), ("sequential", sequential),
                      ("joint", together(w, keys, values, cost)),
                      ("lighter", together(w, keys, values, 0.1 * cost))]:
        evaluate(name, net, keys, values, cost)
    np.testing.assert_allclose(first @ a, values[:, 0], atol=1e-12)
    np.testing.assert_allclose(sequential @ b, values[:, 1], atol=1e-12)
    assert not np.allclose(sequential @ a, values[:, 0])
```

</div>
</div>
