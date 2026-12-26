---
title: "Workshop: Does the Student Need an Assistant?"
description: "Diagnose a disappointing transfer by varying capacity and teacher confidence separately. Measure the cost of adding an intermediate model."
kind: list
level: Advanced
time: 35 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/distillation/pretrained-teacher/
next:
  - /ai/distillation/packing-a-student/
---

The [small student](/ai/distillation/pretrained-teacher/) disappointed us. A teammate proposes a bigger model in between. If an expert cannot explain a subject to a newcomer, perhaps someone who learnt it recently can help. Before paying for another training run, turn that story into a testable prediction.

## Name three different failures

Take the difference between the two teacher scores for a training example. Suppose it is 2. A student giving scores 8 and 6 expresses the same preference as a teacher giving 3 and 1. Comparing individual scores would charge it for a harmless offset. Comparing the two gaps costs zero.

Now imagine the teacher gives a gap of 2 for lens and −2 for hens. Both words end in ens. Our [student representation](/ai/distillation/pretrained-teacher/) is identical on those words. Write down one possible student gap and the two absolute errors.

<details class="check" markdown="1">
<summary>What could a larger student repair?</summary>

A constant gap of zero gives errors 2 and 2. A constant gap of 1 gives errors 1 and 3. Any shared value between −2 and 2 has mean absolute error 2. No extra hidden units can distinguish identical inputs.

If inputs are distinguishable but a single layer cannot combine their features appropriately, a hidden layer may help. If a network could fit them but the optimiser stopped too soon, more steps or a better schedule may help. These are three separate causes, missing inputs, limited capacity and incomplete optimisation.

</details>

## Compare direct and staged transfer

A **teacher assistant** is an intermediate model trained to imitate the teacher. Its predictions become targets for the final student. Use [capacity.py](/assets/labs/llm/capacity.py) with [pupil.py](/assets/labs/llm/pupil.py) and [agreement.py](/assets/labs/llm/agreement.py). Keep all three beside `tiny/`. Run `python capacity.py` for a repeated-pattern rehearsal and `python capacity.py --local` for the checkpoint study.

```text
BERT ───────────────────────────> linear student
BERT ──> 16 hidden units ───────> linear student
```

The assistant has 78 × 16 + 16 + 16 × 2 + 2 = 1,298 parameters. Both final students have 158. Only one of them is deployed. Cache the original teacher scores once. Both routes receive the same training words. Reset the seed when constructing each student. The staged route costs another 100 updates for its assistant.

Write `compare` before opening the implementation. For all three models report the mean absolute difference from the **original teacher's** training gaps and the number of correct evaluation pairs. Comparing the staged student only with its assistant would conceal information lost at the first handoff.

<details class="check" markdown="1">
<summary>How to compute the two quantities</summary>

```python
def compare(x: torch.Tensor, teacher: torch.Tensor, end: int) -> None:
    y = torch.arange(len(x)) % 2
    for seed in [1, 2, 3]:
        def train(target: torch.Tensor, width: int):
            return fit(x[:end], y[:end], target[:end], "soft", seed, width)

        assistant = train(teacher, 16)
        hints = assistant(x[:end])
        direct = train(teacher, 0)
        staged = train(hints, 0)
        results = []
        for net in [assistant, direct, staged]:
            fit_error = (net(x[:end]) - teacher[:end]).diff(dim=1).abs().mean()
            pairs = report(net(x[end:]))[1]
            results.append((round(float(fit_error), 3), pairs))
        print(seed, results)
```

The difference of the two score vectors followed by `diff` subtracts adjacent entries. This uses the reverse gap sign for both models. The absolute value makes the result identical. The number is a diagnostic. The learner still optimises KL, which weights discrepancies differently.

</details>

## Predict what sharpening will change

Multiply every teacher logit by five. A teacher giving 2 and 1 now gives 10 and 5. Its winning class and accuracy are unchanged. Its distribution becomes more concentrated. For a fixed distillation temperature, the targets now behave more like winning labels. This lets us vary confidence without changing which word the teacher chooses.

Before running, decide what would count as a win. For the same final size, require a reliable increase in held-out correct pairs to justify extra training. Use the numbers below to read one run, then inspect the others.

| Seed 1 | Teacher scale | Training gap error | Correct evaluation pairs |
| --- | ---: | ---: | ---: |
| Assistant | 1 | 0.030 | 10 |
| Direct | 1 | 0.087 | 7 |
| Staged | 1 | 0.087 | 7 |
| Assistant | 5 | 0.602 | 10 |
| Direct | 5 | 4.433 | 10 |
| Staged | 5 | 4.429 | 10 |

Within each scale the assistant fits the training gaps more closely. The staged run buys no additional correct pairs. At scale one the two final students score 7, 5 and 5 across the seeds. At scale five both score 10 each time. The scale changes the units of the target as well as its confidence, so avoid ranking the two scales solely by absolute gap error.

## Try to disprove your diagnosis

1. Does the assistant simply need more time? Increase only its training steps. Add a `steps` argument to `fit` in a copy of `pupil.py` and pass it only for positive width. Record both the training gap and the downstream result.
2. Is the student short of capacity? Give both routes the same larger final width. Keep an eye on parameter count. Try the lens/hens collision again.
3. Could a different teacher help? Make a teacher that gives the same gap magnitude for every example and uses the reviewed class to set the sign. What evidence would that introduce?

<details class="check" markdown="1">
<summary>Interpret a result without overclaiming</summary>

In a CPU check with 500 updates only for the assistant, its seed 1 gap error at scale one fell from 0.030 to 0.026. Both final students still got 7, 5 and 5 pairs correct. If longer training closes the fit gap but leaves evaluation unchanged, a better fit alone did not fix transfer. If increasing width helps, repeat with multiple initialisations and a matched training budget before attributing the gain. The collision is a fixed upper bound on that two-word challenge regardless of width.

A teacher made with reviewed labels has privileged information about its original errors. Include the original label-only model and a second control using the teacher's own winners at constant confidence. This separates corrected answers from changed confidence.

To compare compute fairly, give the direct route the extra budget as well. Equal update counts still need not cost the same. Time both on the target hardware. The current study answers whether an extra intermediate fit helped under this schedule. It cannot settle whether teacher assistants work in general.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
freeze teacher answers and vary confidence without changing winners
fit an assistant and cache its training predictions
train identical final students directly and through the assistant
measure training fit to the original teacher and held-out task quality
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import sys

import torch

from pupil import PAIRS, batch, features, fit, load, report


def compare(x: torch.Tensor, teacher: torch.Tensor, end: int) -> None:
    y = torch.arange(len(x)) % 2
    for seed in [1, 2, 3]:
        def train(target: torch.Tensor, width: int):
            return fit(x[:end], y[:end], target[:end], "soft", seed, width)

        assistant = train(teacher, 16)
        hints = assistant(x[:end])
        direct = train(teacher, 0)
        staged = train(hints, 0)
        results = []
        for net in [assistant, direct, staged]:
            fit_error = (net(x[:end]) - teacher[:end]).diff(dim=1).abs().mean()
            pairs = report(net(x[end:]))[1]
            results.append((round(float(fit_error), 3), pairs))
        print(seed, results)


if __name__ == "__main__":
    torch.set_num_threads(1)
    if "--local" in sys.argv:
        tok, model = load()
        ids = batch(tok, "the {} [MASK] here .")
        z = model(ids).logits[:, 3, [tok.vocab["is"], tok.vocab["are"]]]
        x = features(PAIRS.split())
        for factor in (1, 5):
            print("scale", factor)
            compare(x, z * factor, 24)
    else:
        features8 = features(["dog", "dogs", "cat", "cats"] * 2)
        compare(features8, torch.eye(2).repeat(4, 1), 4)
```

</div>
</div>
