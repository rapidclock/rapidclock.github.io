---
title: "Project: A Student That Forgets"
description: "Add five classes to an existing digit recogniser. Compare new-only training, old-output distillation and a replay buffer, then catch a misleading retention test."
kind: list
level: Advanced
time: 50 min
lab: handwriting
requires:
  python: [numpy, torch]
prereqs:
  - /ai/distillation/privileged-inputs/
next:
  - /ai/distillation/review-threshold/
---

A scanner originally recognised digits zero through four. The customer now wants all ten. The team reports that its student kept 288 correct answers on the original cases, exactly as many as before. Support logs show that old forms are suddenly unreadable. Both observations can be true.

This time the old student becomes a teacher. **Continual distillation** uses its predictions to help a new version preserve behaviour while learning from new data. The failure we want to catch is **catastrophic forgetting**, a sharp drop on previously learnt tasks after an update.

## Reconstruct the incident

Use the eight-by-eight input from [the original handwriting study](/ai/distillation/handwritten-digits/). Save [digits.py](/assets/labs/digits.py) and [update_digits.py](/assets/labs/handwriting/update_digits.py) in the same folder. Run `python update_digits.py` with PyTorch and NumPy to check the plumbing on repeated symbols. For the real study use `python update_digits.py digits.zip`. From a checkout the equivalent command inside `assets/labs` is `python -m handwriting.update_digits digits.zip`.

Keep the first experiment's fixed 600 validation examples. Of these, 293 have old labels and 307 have new labels. Keep the official test writers aside. On the remaining training data, use old digits to train a width-12 network with ten outputs. The five new columns exist from the start, but have never been correct labels. They have received gradients as competing alternatives.

Make a frozen copy of this model and check its predictions before any updates. Write down a rule for accepting the new version. For this exercise require at least 280 correct answers in **each** group when **all ten options compete**.

## Design a test the production service would pass

Consider an old example labelled 3. On an update the model gives digit 3 a score of 6, digit 8 a score of 8 and every other class a score below 5. The monitoring code deletes the five new columns first. What will it report? What will the actual scanner print?

<details class="check" markdown="1">
<summary>Implement both evaluations</summary>

The restricted check prints 3 and declares success. The scanner prints 8. Keep the restricted score as a diagnostic. Never use it as the acceptance test for a device that has to choose among all ten digits.

```python
import copy
import sys

import torch
from torch.nn import functional as F

from digits import fit, read


def measure(net: torch.nn.Module, x: torch.Tensor, y: torch.Tensor) -> list[int]:
    z = net(x)
    old = y < 5
    right = z.argmax(1) == y
    restricted = z[old, :5].argmax(1) == y[old]
    return [int(right[old].sum()), int(right[~old].sum()), int(restricted.sum())]
```

The first two counts measure actual decisions. The third asks whether old knowledge still produces the right ranking *within* the old group. If the second group were numbered from zero again after slicing the output, its local indices would need converting back to actual digit IDs.

</details>

## Give every candidate the same starting point

Use a deep copy for every experiment. Keep the ten outputs, optimiser settings and number of refresh steps fixed. A joint baseline trained from scratch on all available data is a separate reference. It uses the original training schedule. It answers what you could do if you still had the full archive.

| Candidate | Old data used during refresh | Extra training target |
| --- | --- | --- |
| New only | None | None |
| Old columns | Frozen teacher evaluated on new images | Its distribution over the first five classes |
| Replay | Ten stored examples per old digit | Correct labels on those 50 stored images |

Read the second row carefully. The old model has never been trained to recognise digit 8. Its scores on an 8 can still say which old shapes it resembles. Are those relationships enough to preserve answers on actual old images?

<details class="check" markdown="1">
<summary>Train the three refresh candidates</summary>

```python
def refresh(old: torch.nn.Module, x: torch.Tensor, y: torch.Tensor,
            keep: torch.Tensor, mode: str) -> torch.nn.Module:
    new = copy.deepcopy(old).requires_grad_()
    opt = torch.optim.AdamW(new.parameters(), lr=0.01)
    recent = y >= 5
    current = x[recent]
    target = old(current)[:, :5].detach()
    for _ in range(240):
        z = new(current)
        loss = F.cross_entropy(z, y[recent])
        if mode == "old_columns":
            loss = loss + 4 * F.kl_div(F.log_softmax(z[:, :5] / 2, 1),
                                       F.softmax(target / 2, 1), reduction="batchmean")
        if mode == "replay":
            loss = loss + F.cross_entropy(new(x[keep]), y[keep])
        opt.zero_grad()
        loss.backward()
        opt.step()
    return new.eval().requires_grad_(False)
```

The new-only term uses all ten columns. The soft term applies only to the five old columns after dividing both sets of scores by two. Multiplying by four follows the [soft-target lesson](/ai/distillation/soft-targets/). The replay version adds a separate mean over the 50 remembered cases. It gives those cases substantial collective weight instead of diluting them in the much larger new batch. It also spends extra compute.

</details>

## Run the incident and locate the failure

If you built the functions yourself, append the main block starting at `if __name__ == "__main__":` from **In code**. Run `python update_digits.py digits.zip` beside the archive. Here are results from one CPU run with seed 1. Reproducing the ordering is more informative than matching a last digit across different PyTorch builds.

| Model | Old correct / 293 | New correct / 307 | Old with only five choices / 293 |
| --- | ---: | ---: | ---: |
| Before | 288 | 0 | 288 |
| Joint reference | 286 | 290 | 289 |
| New only | 1 | 279 | 157 |
| Old columns | 21 | 297 | 288 |
| Replay | 257 | 295 | 287 |

The old-column student still ranks the true old digit first among old options in 288 cases. It actually wins in only 21. In 267 cases the old winner loses to a new digit. Why could the old-column loss allow that?

<details class="check" markdown="1">
<summary>Construct an invisible failure</summary>

Subtract 100 from all five old scores and leave the five new ones unchanged. Normalising within the old group gives exactly the same distribution. Its soft loss cannot see that all five have become much less competitive. Training on new labels can reward just such a change. The loss also observes only new images, so there are two different limitations.

</details>

## Debug the training history

Change 240 refresh steps to 60. In the reference run the old-column student scored 284 old and 52 new. Replay scored 282 old and 54 new. Stopping earlier can make retention look good simply because the model has barely learnt the new task. Plot both counts over time before choosing an update schedule.

**Break it on purpose.** Replace `copy.deepcopy(old)` with `old`. The candidates now share a mutable model. Even the order in which you run them matters. The final untouched-teacher check should fail. In production store a separate immutable checkpoint and test loading it in a clean process.

## Decide what to release

Only the joint reference passes both gates in this run. If policy prevents retention of the full archive, it is not an available deployment option. The best refresh on one axis is still ineligible if it fails the other. Hold the rollout and collect evidence for a new design.

Try one change per experiment. Vary the replay budget, add a calibration batch containing both periods or require an explicit review when the two groups are close. Record the cost and authorisation for any retained examples. Use a fresh selection split for tuning and a final independent set after freezing your design.

<details class="check" markdown="1">
<summary>How would you investigate a second release?</summary>

Freeze old, new and mixed cohorts with timestamps. Keep a confusion table with all ten output labels. In a language service use old and new task families instead of digit IDs. Monitor traffic mix separately from within-family regressions. Version the teacher, student, replay sample and thresholds. Route a small eligible shadow sample through both versions and test rollback before exposing users.

</details>

<details class="check" markdown="1">
<summary>Work through one proposed repair and its cost</summary>

Restore `copy.deepcopy(old)` and 240 steps. Keep the seed, validation rows and optimiser fixed. Find the line that builds `keep`. For each old label `nonzero()` locates its examples, `flatten()` turns the positions into a list of indices and `[:10]` keeps the first ten. Change just that slice to `[:20]` and then `[:40]`. Rerun `python update_digits.py digits.zip` after each change.

| Examples per old digit | Stored images | Old correct | New correct | Old correct with restricted choices |
| ---: | ---: | ---: | ---: | ---: |
| 10 | 50 | 257 | 295 | 287 |
| 20 | 100 | 268 | 291 | 288 |
| 40 | 200 | 277 | 288 | 288 |

Moving from 50 to 200 images recovers 20 net old answers and costs seven new ones. The last candidate still falls three short on old digits. Holding 200 scaled rows as 64 four-byte numbers each would cost 51,200 bytes before labels and metadata. That is training storage. The deployed model is unchanged in size. Retain the data only if authorised.

For a training trace, repeat the same **fresh** fit at 60, 120, 180 and 240 steps. Put the step count on the horizontal axis and draw separate old and new series using the first two counts. Draw a line at 280. A point above it on one curve alone cannot justify release.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
train an original five-class service with ten output slots
keep a frozen teacher and a tiny authorised replay buffer
start each refresh from the same weights
evaluate old and new cases with all ten classes competing
compare the misleading restricted score and confirm the teacher stayed frozen
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import copy
import sys

import torch
from torch.nn import functional as F

from digits import fit, read


def refresh(old: torch.nn.Module, x: torch.Tensor, y: torch.Tensor,
            keep: torch.Tensor, mode: str) -> torch.nn.Module:
    new = copy.deepcopy(old).requires_grad_()
    opt = torch.optim.AdamW(new.parameters(), lr=0.01)
    recent = y >= 5
    current = x[recent]
    target = old(current)[:, :5].detach()
    for _ in range(240):
        z = new(current)
        loss = F.cross_entropy(z, y[recent])
        if mode == "old_columns":
            loss = loss + 4 * F.kl_div(F.log_softmax(z[:, :5] / 2, 1),
                                       F.softmax(target / 2, 1), reduction="batchmean")
        if mode == "replay":
            loss = loss + F.cross_entropy(new(x[keep]), y[keep])
        opt.zero_grad()
        loss.backward()
        opt.step()
    return new.eval().requires_grad_(False)


def measure(net: torch.nn.Module, x: torch.Tensor, y: torch.Tensor) -> list[int]:
    z = net(x)
    old = y < 5
    right = z.argmax(1) == y
    restricted = z[old, :5].argmax(1) == y[old]
    return [int(right[old].sum()), int(right[~old].sum()), int(restricted.sum())]


if __name__ == "__main__":
    torch.set_num_threads(1)
    if len(sys.argv) == 2:
        x, y = read(sys.argv[1], "tra")
    else:
        y = torch.arange(1000) % 10
        x = F.one_hot(y, 64).float()
        print("Pipeline check with repeated symbols")
    order = torch.randperm(len(y), generator=torch.Generator().manual_seed(7))
    split = 600 if len(y) == 3823 else 200
    a, v = order[:-split], order[-split:]
    inputs, labels = x[a], y[a]
    old_rows = labels < 5
    keep = torch.cat([(labels == i).nonzero().flatten()[:10] for i in range(5)])
    print("old, new", int((y[v] < 5).sum()), int((y[v] >= 5).sum()))
    old = fit(inputs[old_rows], labels[old_rows], 12, 1)
    before = old(x[v]).clone()
    print("before", measure(old, x[v], y[v]))
    print("joint", measure(fit(inputs, labels, 12, 1), x[v], y[v]))
    for mode in ("new_only", "old_columns", "replay"):
        net = refresh(old, inputs, labels, keep, mode)
        print(mode, measure(net, x[v], y[v]))
    torch.testing.assert_close(before, old(x[v]))
```

</div>
</div>
