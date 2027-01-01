---
title: "Research Lab: When Can We Match Scores Directly?"
description: "Test a claim from the original distillation paper against automatic differentiation. Find where an approximation fails on the same language model with two different output spaces."
kind: list
level: Advanced
time: 35 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/distillation/shadow-replay/
next:
  - /ai/distillation/generative-student/
papers:
  - hinton-2015
---

A proposed training optimisation replaces soft-target distillation with a squared difference between the two models' scores. The author cites [Section 2.1 of Hinton, Vinyals and Dean](https://arxiv.org/abs/1503.02531). A pull request reviewer asks whether the change will train the same student. What evidence would you request?

This is a small research reproduction. You will test the update implied by one published claim using automatic differentiation. The [handwritten-digit study](/ai/distillation/handwritten-digits/) later in this section asks a separate question about actual task performance.

## Read the claim and find its conditions

Open the paper at “Matching logits is a special case of distillation”. Read equations 2 through 4 and the paragraph after them. Make two columns in your notes, one for what the authors assumed and one for what the proposed code actually does.

| Item to check | Why it matters |
| --- | --- |
| Same output classes in the same order | Entry-by-entry matching needs a shared interpretation. |
| Temperature high compared with score magnitudes | The approximation relies on the softened probabilities becoming fairly flat. |
| Separate centring per model and example | A common shift in the scores changes no probabilities. |
| Gradient scale | The paper describes an unscaled term. Our training loop uses the temperature squared multiplier. |

Before writing a program, challenge the proposed loss. Suppose the teacher scores are (3, 1) and the student's are (103, 101). What would each method ask the student to do?

<details class="check" markdown="1">
<summary>A counterexample that needs no data</summary>

Both models prefer the first output by two. Their temperature-scaled probabilities match at every shared positive temperature. A raw squared loss penalises a difference of 100 in each entry. Subtract each row's own mean first and both become (1, −1). A single mean over an entire batch would still allow different offsets on different examples to leak into the loss.

</details>

## Turn a limiting claim into a test

Reuse [the first-update calculation](/ai/distillation/soft-targets/). With the temperature multiplier, the exact soft-target slope is the temperature times the difference between the student and teacher probabilities. At sufficiently high temperature the paper predicts nearly the same update from the difference of the **centred scores divided by the class count**.

Treat the proposal as an implementation change. Pick a tolerance before looking at the result. For this exercise require the length of the error in the proposed gradient to be less than 5% of the length of the centred-score reference. This is a local engineering threshold we chose. It is not a published guarantee of model quality. When the reference is zero, compare absolute error instead.

Use [temperature_study.py](/assets/labs/llm/temperature_study.py) next to [agreement.py](/assets/labs/llm/agreement.py). Start with `python temperature_study.py`. It uses two invented rows in double precision. Record the first passing temperature among 1, 4, 16, 64 and 256.

## Check the measuring instrument

Implement the test before opening the result. Use the built-in gradient of cross-entropy for the actual update. Separately implement the exact slope from the earlier lesson. These two must agree before comparing either with the approximation. Sum across rows rather than averaging, because the reference gives the gradient of each example without a batch divisor.

<details class="check" markdown="1">
<summary>Compare the exact and approximate updates</summary>

```python
def centre(z: torch.Tensor) -> torch.Tensor:
    return z - z.mean(1, keepdim=True)


def study(teacher: torch.Tensor, student: torch.Tensor) -> None:
    n, classes = teacher.shape
    target = (centre(student) - centre(teacher)) / classes
    reference = target.norm()
    for t in (1, 4, 16, 64, 256):
        z = student.detach().requires_grad_()
        q = F.softmax(teacher / t, 1)
        loss = -(q * F.log_softmax(z / t, 1)).sum() * t ** 2
        actual, = torch.autograd.grad(loss, z)
        exact = t * (F.softmax(student / t, 1) - q)
        torch.testing.assert_close(actual, exact)
        error = (actual - target).norm()
        if reference == 0:
            print(t, "absolute", float(error))
            continue
        relative = error / reference
        shifted = student + torch.arange(n)[:, None] * 100.
        torch.testing.assert_close(centre(shifted), centre(student))
        print(t, round(float(relative), 6), float(relative) < 0.05)
```

The offset check gives each input a different shift. Replace `z.mean(1, keepdim=True)` with `z.mean()`, so that all rows share one mean. The offset assertion now fails on the two-row rehearsal. A single-row test could miss this bug.

The rehearsal's relative errors were 0.639285, 0.207273, 0.068914, 0.018534 and 0.004707. The first tested setting to pass was 64. We have not searched for the smallest passing value.

</details>

## Test a change in the output space

Use the [pretrained folder](/ai/abliteration/pretrained-model/) and run `python temperature_study.py --local`. Keep the first 24 sentences and the same checkpoint. Start a hypothetical student with tied zero scores. Test first just the two verb columns and then the entire vocabulary. Both experiments use the same underlying teacher activations.

| Temperature | Relative error for two words | Relative error for the full vocabulary |
| ---: | ---: | ---: |
| 1 | 0.290937 | 16.584744 |
| 4 | 0.027974 | 0.689699 |
| 16 | 0.001811 | 0.138582 |
| 64 | 0.000113 | 0.033429 |
| 256 | 0.000007 | 0.008291 |

At temperature four our implementation would pass the two-word check and fail the vocabulary check. The latter compares a sharply concentrated distribution with a broad field of alternatives. A relative error above one is possible. We are comparing vectors of updates, not measuring a probability.

**Break it on purpose.** Remove the multiplier `t ** 2` from the loss but leave the exact check unchanged. The check at temperature one still passes. The next one fails. Now use `exact = (F.softmax(student / t, 1) - q) / t` and print `float(actual.norm())` inside the loop. Observe how the unscaled update shrinks. Restore both lines before comparing with the scaled high-temperature reference.

<details class="check" markdown="1">
<summary>Test the proposed replacement loss itself</summary>

**Hint.** A library mean over all entries would also divide by the number of examples. Here we want the class mean **per example** and then the sum of those means. Halving the squared loss cancels the factor of two in its slope.

Save this as `substitute.py` next to `temperature_study.py` and `agreement.py`. Run `python substitute.py` without a checkpoint.

```python
import torch
from temperature_study import centre, study

teacher = torch.tensor([[3., 1., -2.], [-1., 2., 8.]], dtype=torch.float64)
student = torch.zeros_like(teacher, requires_grad=True)
difference = centre(student) - centre(teacher)
loss = 0.5 * difference.square().mean(dim=1).sum()
actual, = torch.autograd.grad(loss, student)
torch.testing.assert_close(actual, difference / teacher.shape[1])
for t in (1, 4, 16, 64, 256):
    plain = ((student.detach() / t).softmax(1) - (teacher / t).softmax(1)) / t
    print(t, round(float(plain.norm()), 6))
study(teacher[:, :2], teacher[:, :2] + 100)
```

The first assertion connects actual replacement code to the proposed gradient. Removing the half doubles every nonzero entry. At temperature four the unscaled gradient is one sixteenth of the scaled gradient **at that same temperature**. On the rehearsal, expect unscaled lengths of about 1.053, 0.146, 0.00983, 0.000606 and 0.000038. In the final two-column control the student's scores are large but differ from the teacher's only by a harmless offset. The routine should report absolute errors near zero. Using two columns here keeps the row means exactly representable. With three columns the tiny rounding difference after centring can leave a nonzero reference around machine precision. Dividing by it can produce a large relative error despite negligible absolute differences. A production check should define an absolute tolerance for this case. When checking a trained student, large differences **within** a row can still invalidate the approximation.

</details>

## Write a review that could change the decision

1. Would you approve a drop-in substitution at temperature four on a full vocabulary?
2. What important case did the all-zero student leave out?
3. How would you evaluate the proposed optimisation if both versions passed the gradient test?

**Hint.** Check the full-vocabulary column against the written 5% tolerance. Then ask what happens when a student already has a strong preference of its own.

<details class="check" markdown="1">
<summary>Suggested review</summary>

Reject the full-vocabulary substitution under this tolerance. At four, the two-word example alone is insufficient evidence. Repeat with early, middle and late student checkpoints. Keep the output vocabulary, prompt formatting, padding masks and class order identical. Report per-example outliers as well as the pooled score.

Benchmark the same training window on both paths and measure peak memory and time. Score complete held-out responses, including rare outcomes. A cheap update can still be a poor choice if it needs more steps or changes which difficult examples get attention.

In the replication note identify the section, the exact transformation tested, the chosen threshold, measured results and untested assumptions. A local gradient agreement study cannot reproduce the paper's end-to-end training results by itself.

</details>

{% include paper.html id="hinton-2015" %}

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
read teacher scores and start a student at equal scores
centre each example separately
compare automatic differentiation with the exact softened gradient
sweep the temperature and test the approximation
repeat with restricted and full output spaces
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import sys

import torch
from torch.nn import functional as F

from agreement import batch, load


def centre(z: torch.Tensor) -> torch.Tensor:
    return z - z.mean(1, keepdim=True)


def study(teacher: torch.Tensor, student: torch.Tensor) -> None:
    n, classes = teacher.shape
    target = (centre(student) - centre(teacher)) / classes
    reference = target.norm()
    for t in (1, 4, 16, 64, 256):
        z = student.detach().requires_grad_()
        q = F.softmax(teacher / t, 1)
        loss = -(q * F.log_softmax(z / t, 1)).sum() * t ** 2
        actual, = torch.autograd.grad(loss, z)
        exact = t * (F.softmax(student / t, 1) - q)
        torch.testing.assert_close(actual, exact)
        error = (actual - target).norm()
        if reference == 0:
            print(t, "absolute", float(error))
            continue
        relative = error / reference
        shifted = student + torch.arange(n)[:, None] * 100.
        torch.testing.assert_close(centre(shifted), centre(student))
        print(t, round(float(relative), 6), float(relative) < 0.05)


if __name__ == "__main__":
    torch.set_num_threads(1)
    teacher = torch.tensor([[3., 1., -2.], [-1., 2., 8.]], dtype=torch.float64)
    if "--local" in sys.argv:
        tok, model = load()
        x = batch(tok, "the {} [MASK] here .")[:24]
        z = model(x).logits[:, 3].double()
        print("two candidates")
        two = z[:, [tok.vocab["is"], tok.vocab["are"]]]
        study(two, torch.zeros_like(two))
        print("whole vocabulary")
        teacher = z
    study(teacher, torch.zeros_like(teacher))
```

</div>
</div>
