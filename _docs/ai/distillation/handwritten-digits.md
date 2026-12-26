---
title: "Project: Distil a Handwriting Classifier"
description: "Run four controlled training experiments on real handwritten digits. Hold out entire writers, inspect individual regressions and decide whether the teacher earned its cost."
kind: list
level: Advanced
time: 60 min
requires:
  python: [numpy, torch]
prereqs:
  - /ai/distillation/training-a-student/
  - /ai/images/pytorch/
  - /ai/ml/evaluating-models/
next:
  - /ai/distillation/missing-digit/
  - /ai/distillation/release-workshop/
---

A document scanner has room for 1,000 learned numbers. Your team already trained a good classifier with over 7,000. A partner can supply its predictions on 400 labelled images. Should you distil that model? What if the partner can also give you every original training label?

Here you leave the invented support desk. The data are handwritten digits from different people. A repeated experiment can change the answer even if you have made no programming mistake. The goal is a decision another engineer could reproduce.

## Run the pipeline before trusting it

Save [digits.py](/assets/labs/digits.py) or use `assets/labs/digits.py` in a checkout. In its directory use Python 3.11 or newer. If you already have a project environment with NumPy and PyTorch, skip the installation.

```bash
python -m pip install numpy torch
python digits.py
```

With no arguments it creates 100 artificial rows. Each is a row of 64 zeros with one entry set to one at the class index. There are just ten patterns and they repeat. You should see a line like `1 [20, 20, 20, 20] fixed 0 broke 0`. It shows that the data shapes, training and reporting work on an easy case. It says nothing about handwriting.

Download the [UCI Optical Recognition of Handwritten Digits archive](https://archive.ics.uci.edu/static/public/80/optical+recognition+of+handwritten+digits.zip) and save it as `digits.zip` beside the program. Leave it compressed. E. Alpaydin and C. Kaynak describe the data in [the UCI catalogue](https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits) and in `optdigits.names` inside the archive. No model weights or GPU are needed.

## Read one image as numbers

The original 32 by 32 picture was divided into 4 by 4 blocks. Each stored number counts ink pixels in one block, so it lies between 0 and 16. There are eight blocks across and eight down. One row contains 64 features followed by a digit label. See whether you can recognise the first training row from the pattern.

```text
 0  1  6 15 12  1  0  0
 0  7 16  6  6 10  0  0
 0  8 16  2  0 11  2  0
 0  5 16  3  0  5  7  0
 0  7 13  3  0  8  7  0
 0  4 12  0  1 13  5  0
 0  0 14  9 15  9  0  0
 0  0  6 14  7  1  0  0
```

The hollow centre belongs to a zero. Open `read`. Predict the shape of each returned tensor for `tra`. Check why the final column is separated **before** scaling. Treating the label as another input would let the network read the answer directly.

<details class="check" markdown="1">
<summary>Rebuild the loader in a fresh file</summary>

```python
"""Run with no arguments for a smoke test or with digits.zip for the study."""
import sys
from zipfile import ZipFile

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F


def read(path: str, part: str) -> tuple[torch.Tensor, torch.Tensor]:
    with ZipFile(path) as archive, archive.open("optdigits." + part) as f:
        rows = np.loadtxt(f, delimiter=",")
    assert rows.shape == (3823 if part == "tra" else 1797, 65)
    x = torch.tensor(rows[:, :-1], dtype=torch.float32) / 16
    return x, torch.tensor(rows[:, -1], dtype=torch.long)
```

The inputs have shape (3823, 64). The label vector has shape (3823,) and contains integer class IDs. `np.loadtxt` reads directly from an archive member. If the shape assertion fails, check the archive name and data source. The commonly used 1,797-row digits dataset by itself supplies only the test part of this experiment.

</details>

## Protect the question you want to answer

Thirty people supplied 3,823 training images. Thirteen **different** people supplied 1,797 test images. Deployment will see new people. If you mix both files and split randomly, you change the question to recognition of new examples that can come from familiar writers.

Inside the training file reserve 600 rows for validation using a fixed permutation. That leaves 3,223 rows to learn from. Writers can overlap between these internal subsets. We cannot estimate new-writer performance from that validation batch alone. Leave the official test file closed until the comparison is fixed.

Write your acceptance rule now. Here is an example you can challenge. The candidate must fit 1,000 parameters and improve on the best equally available small baseline in all three runs. Record which digits regress before deciding whether the losses are tolerable.

## Pay for the right comparison

All four classifiers use one hidden layer. Count the connections and the biases first. For width h, the first layer uses 64h + h numbers. The output uses 10h + 10. In total that is 75h + 10.

| Model, in printed order | Width | Parameters | Training examples | Supervision |
| --- | --- | --- | --- | --- |
| Teacher | 96 | 7,210 | 3,223 | Labels |
| Small baseline | 12 | 910 | 400 | Labels |
| Distilled | 12 | 910 | Same 400 | Labels and teacher scores |
| Full-data baseline | 12 | 910 | 3,223 | Labels |

The limit of 400 training labels applies per run. Evaluation uses separate labels and each seed selects a different subset. The teacher has seen the 400 rows. This is intentional. The student can benefit from the other 2,823 through the teacher's predictions. Beating the 400-label baseline could simply show that the extra data help. The full-data baseline tests the option of giving the student those data directly. This controls the available labels. It does not equalise training compute.

### Reconstruct one training run

Read `fit`. Write the two losses from memory. Which model must see T = 3? What is the multiplier on the unscaled KL term after mixing?

<details class="check" markdown="1">
<summary>Check the temperature and initialisation</summary>

```python
def fit(x: torch.Tensor, y: torch.Tensor, width: int, seed: int,
        guide: torch.Tensor | None = None) -> nn.Module:
    torch.manual_seed(seed)
    net = nn.Sequential(nn.Linear(64, width), nn.ReLU(), nn.Linear(width, 10))
    opt = torch.optim.AdamW(net.parameters(), lr=0.02)
    for _ in range(120):
        z = net(x)
        loss = F.cross_entropy(z, y)
        if guide is not None:
            soft = F.kl_div(F.log_softmax(z / 3, 1), F.softmax(guide / 3, 1),
                            reduction="batchmean")
            loss = 0.5 * loss + 0.5 * 9 * soft
        opt.zero_grad()
        loss.backward()
        opt.step()
    return net.eval().requires_grad_(False)
```

Both teacher and student logits are divided by three inside the [soft term](/ai/distillation/soft-targets/). The multiplier is 0.5 × 9 = 4.5. The label term has weight 0.5 and uses raw scores. Each of the 120 updates uses the whole selected batch. The same seed before each student construction gives identical starting weights. The trained teacher is frozen, and `teacher(a)` will be computed once.

</details>

### Record changed decisions

A model that fixes eleven images and breaks seven gains four. So does one that fixes four and breaks none. The risk can be very different if a specific digit is costly. Write a Boolean expression for the first count before opening the code.

<details class="check" markdown="1">
<summary>Compare the two students on exactly the same images</summary>

```python
def compare(x: torch.Tensor, y: torch.Tensor, v: torch.Tensor,
            truth: torch.Tensor, seed: int) -> None:
    teacher = fit(x, y, 96, seed)
    rows = torch.randperm(len(y), generator=torch.Generator().manual_seed(seed))
    subset = rows[:min(400, len(rows))]
    a, b = x[subset], y[subset]
    hard = fit(a, b, 12, seed)
    soft = fit(a, b, 12, seed, teacher(a))
    full = fit(x, y, 12, seed)
    models = [teacher, hard, soft, full]
    correct = [m(v).argmax(1) == truth for m in models]
    _, h, s, _ = correct
    gains, losses = int((s & ~h).sum()), int((h & ~s).sum())
    counts = [int(ok.sum()) for ok in correct]
    assert counts[2] - counts[1] == gains - losses
    print(seed, counts, "fixed", gains, "broke", losses)
```

The two masks h and s record whether each answer was correct. The assertion is a bookkeeping check. It catches a swapped sign in the counts. It cannot detect that an earlier loader silently reordered the labels, so keep examples and labels indexed together.

</details>

## Inspect validation before the final run

Run `python digits.py digits.zip`. Compare your counts with this CPU example. Versions and floating-point kernels can change the numbers. Check what changed across seeds before blaming the optimiser. Both the starting weights and the 400 selected rows change here.

```text
1 [585, 575, 579, 576] fixed 11 broke 7
2 [587, 552, 568, 581] fixed 18 broke 2
3 [583, 564, 576, 584] fixed 14 broke 2
```

In seed 1, the distilled student gains four correct answers out of 600 over the small baseline. Did it improve every digit? Insert this inside `compare` after `_, h, s, _ = correct` and rerun validation.

```python
    if seed == 1:
        for digit in range(10):
            group = truth == digit
            print(digit, int(group.sum()), int((group & h).sum()),
                  int((group & s).sum()))
```

<details class="check">
<summary>Two slices worth showing your team</summary>
<p>For 7, the correct count rose from 63 to 66 of 67. For 5 it fell from 62 to 60 of 63. Ask whether a regression on 5 matters to the product and inspect the individual scans. These small groups do not establish a population difference.</p>
</details>

## Make a prediction about new writers

Freeze your code, comparisons and criteria. Run `python digits.py digits.zip --final`. The training split is unchanged. Only the evaluation images change. The command repeats training so it can stand alone. Record your package versions, four counts and both disagreement counts for each seed.

<details class="check" markdown="1">
<summary>One measured result and two different decisions</summary>

```text
1 [1724, 1632, 1676, 1686] fixed 63 broke 19
2 [1725, 1628, 1673, 1690] fixed 63 broke 18
3 [1722, 1626, 1660, 1691] fixed 60 broke 26
```

With only 400 labels available to the student and a teacher already paid for, distillation improves the score in all three runs. For seed 1, 44 more correct answers out of 1,797 is about 2.45 percentage points. It still breaks 19 formerly correct predictions. Inspect them before approval.

With all training labels available, the equally small full-data baseline beats the distilled student in all three runs. Compare deployment size again. Both use 910 parameters. There is no device saving from choosing the weaker student here.

Do not count three runs as 5,391 independent handwriting samples. They share test images and writers. The 13 writers are a further limit. A deployment study should collect a fresh writer-labelled sample and [resample whole writers](/ai/monte-carlo/bootstrap/) to quantify uncertainty across people. These files do not include a writer ID in each 65-number row.

</details>

## Hand the study to another engineer

Return to validation for these follow-ups. A new result chosen after reading the official test needs another independent evaluation.

1. **Separate variation.** Fix the generator for `rows` to seed 1 and change only the initialisation. Then keep initialisation fixed and vary the subset. Give the team both ranges.
2. **Protect identity.** Construct a cache key for each prediction from the source split, row identifier, transform version, teacher checkpoint and class order. Shuffle a batch and check its joined predictions against a fresh teacher pass.
3. **Remove the data advantage.** Give the distilled student all 3,223 training examples too. What does that experiment answer? Which comparisons from the table should you keep?

<details class="check" markdown="1">
<summary>Implementation and interpretation</summary>

For the first test, keep the teacher fixed as well as the validation rows. Otherwise changing the seed at the top of `compare` changes the teacher's advice too. In a copy of `digits.py` replace the last two lines, the seed loop and its call to `compare`, with this block. Run **without** `--final`.

```python
        images, labels = x[learn], y[learn]
        teacher = fit(images, labels, 96, 1)
        for sample, start in [(1, 1), (1, 2), (1, 3), (2, 1), (3, 1)]:
            generator = torch.Generator().manual_seed(sample)
            ids = torch.randperm(len(labels), generator=generator)[:400]
            batch = images[ids]
            student = fit(batch, labels[ids], 12, start, teacher(batch))
            correct = student(v).argmax(1) == truth
            print(sample, start, int(correct.sum()))
```

The first three rows gave 579, 572 and 574. With the same 400 examples the range was 572–579. Read the first, fourth and fifth rows for the other comparison. They gave 579, 570 and 578, a range of 570–579. The first run is the shared reference. Both choices mattered here. Three trials cannot tell us which source of variation dominates in general.

Restore `digits.py`. For the second test put these lines inside `compare` before fitting the students. The local example uses row IDs as keys within one fixed dataset and teacher version.

```python
    scores = teacher(a)
    cache = {int(i): z for i, z in zip(subset, scores)}
    order = subset.flip(0)
    joined = torch.stack([cache[int(i)] for i in order])
    torch.testing.assert_close(joined, teacher(x[order]))
```

In a persistent cache, use a tuple such as `("optdigits.tra", int(learn[i]), "divide-by-16-v1", checkpoint_id, tuple(range(10)))`. Pass `learn` into `compare` as well. It maps local row i back to the original file. Use an immutable identifier for the saved teacher as `checkpoint_id`. Two runs can both have a row 17 but use different teachers or different permutations. A missing key should stop the run. To see the fault, try comparing the unshuffled `scores` directly with `teacher(x[order])`.

For the last comparison add `fit(x, y, 12, seed, teacher(x))` as a fifth entry of `models` and change the unpacking to `_, h, s, *_ = correct`. The comparison with `full` uses the same validation set. In the CPU run the fifth candidate got 582, 580 and 581 correct against 576, 581 and 584 for `full`. This tests whether teacher probabilities help when every row is already labelled. Keep the 400-row comparison separate because it answers a different business question.

</details>

## In code

The [downloadable program](/assets/labs/digits.py) and the complete example come from the same source. Run without an archive for the local rehearsal. Use `--final` only after choosing your experiment.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
without data, check the pipeline on repeated patterns
otherwise separate validation rows before training any model
for three starts, fit a large model on the learning rows
compare two identical small models on the same 400 rows
add a small model with all learning labels
report both corrected images and new mistakes
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Run with no arguments for a smoke test or with digits.zip for the study."""
import sys
from zipfile import ZipFile

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F


def read(path: str, part: str) -> tuple[torch.Tensor, torch.Tensor]:
    with ZipFile(path) as archive, archive.open("optdigits." + part) as f:
        rows = np.loadtxt(f, delimiter=",")
    assert rows.shape == (3823 if part == "tra" else 1797, 65)
    x = torch.tensor(rows[:, :-1], dtype=torch.float32) / 16
    return x, torch.tensor(rows[:, -1], dtype=torch.long)


def fit(x: torch.Tensor, y: torch.Tensor, width: int, seed: int,
        guide: torch.Tensor | None = None) -> nn.Module:
    torch.manual_seed(seed)
    net = nn.Sequential(nn.Linear(64, width), nn.ReLU(), nn.Linear(width, 10))
    opt = torch.optim.AdamW(net.parameters(), lr=0.02)
    for _ in range(120):
        z = net(x)
        loss = F.cross_entropy(z, y)
        if guide is not None:
            soft = F.kl_div(F.log_softmax(z / 3, 1), F.softmax(guide / 3, 1),
                            reduction="batchmean")
            loss = 0.5 * loss + 0.5 * 9 * soft
        opt.zero_grad()
        loss.backward()
        opt.step()
    return net.eval().requires_grad_(False)


def compare(x: torch.Tensor, y: torch.Tensor, v: torch.Tensor,
            truth: torch.Tensor, seed: int) -> None:
    teacher = fit(x, y, 96, seed)
    rows = torch.randperm(len(y), generator=torch.Generator().manual_seed(seed))
    subset = rows[:min(400, len(rows))]
    a, b = x[subset], y[subset]
    hard = fit(a, b, 12, seed)
    soft = fit(a, b, 12, seed, teacher(a))
    full = fit(x, y, 12, seed)
    models = [teacher, hard, soft, full]
    correct = [m(v).argmax(1) == truth for m in models]
    _, h, s, _ = correct
    gains, losses = int((s & ~h).sum()), int((h & ~s).sum())
    counts = [int(ok.sum()) for ok in correct]
    assert counts[2] - counts[1] == gains - losses
    print(seed, counts, "fixed", gains, "broke", losses)


if __name__ == "__main__":
    torch.set_num_threads(1)
    if len(sys.argv) == 1:
        rows = torch.arange(100) % 10
        pixels = F.one_hot(rows, 64).float()
        compare(pixels[:80], rows[:80], pixels[80:], rows[80:], 1)
    else:
        x, y = read(sys.argv[1], "tra")
        order = torch.randperm(len(y), generator=torch.Generator().manual_seed(7))
        learn, check = order[:-600], order[-600:]
        v, truth = x[check], y[check]
        if "--final" in sys.argv:
            v, truth = read(sys.argv[1], "tes")
        for seed in [1, 2, 3]:
            compare(x[learn], y[learn], v, truth, seed)
```

</div>
</div>
