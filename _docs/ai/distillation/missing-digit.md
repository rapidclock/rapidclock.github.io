---
title: "Research Lab: The Digit the Student Never Saw"
description: "Reproduce the missing-three experiment on MNIST. Measure transfer, separate it from test-time score adjustment and challenge the mechanism with a shuffled control."
kind: list
level: Advanced
time: 75 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/distillation/handwritten-digits/
next:
  - /ai/distillation/device-budget/
---

Can a student recognise a handwritten three when there were **no threes in its training images**? And if it succeeds, how much did the engineer tuning its final scores teach it?

Read Section 3 of [Hinton, Vinyals and Dean](https://arxiv.org/abs/1503.02531). The [earlier reproduction](/ai/distillation/reproducing-distillation/) tested an approximation. Here we attempt a behavioural result on the same dataset as the authors. You will need a CPU, PyTorch and [missing_three.py](/assets/labs/llm/missing_three.py). Allow a few minutes and roughly a gigabyte or more of free memory. Keep the other handwriting archive separate. MNIST contains 28 × 28 images, unlike the 8 × 8 UCI digits.

## Register the claim before the first run

The authors report 133 errors on 1,010 test threes when threes were absent from the transfer set. Increasing the score for class three by 3.5 reduced those errors to 14. They chose the adjustment to optimise performance on the test set. For a prospective release, choose it on **validation** and keep test labels closed.

Write a prediction for each of three students. All have ten output scores and see the same images. The teacher **has** seen threes.

- Labels only. Class three is always a wrong answer during training.
- Soft targets only. An awkward two or five may still get a little probability on three. Could that tell the student which pen strokes matter?
- Shuffled soft targets. Randomly permute the probabilities for three across the training images. A few rows can keep their original value by chance. Preserve the ratios among the other nine probabilities.

Predict both performance before adjusting scores and performance after. A perfect score after studying labelled threes for calibration would be a very different claim from recognising them without any labelled examples.

## Write the replication ledger

| Choice | Original study | This CPU experiment |
| --- | --- | --- |
| Teacher | Two hidden layers of 1,200 with regularisation and translations | Two of 256, no translations or dropout |
| Student | Initial comparison uses two layers of 800. Omission paragraph does not restate the size. | Two hidden layers of 64 |
| Teacher training inputs | 60,000 | 55,000, reserving 5,000 for calibration |
| Transfer | Exclude threes in the omission experiment | Same exclusion, 49,348 rows in our split |
| Bias | Increase by 3.5 chosen against test performance | Choose on validation from 0 to 10 by halves |
| Additional control | Read the study for its comparisons | Shuffle the association with class three |

We fix temperature four for the soft targets, use eight epochs of Adam and initialise each student with seed seven. These are experimental choices. The goal is to test transfer and explain discrepancies. Do not expect the original error counts.

Run `python missing_three.py`. It rehearses the pipeline on repeated symbols. It checks no research claim. For the study run the following in an empty working folder with the program.

```bash
python missing_three.py --fetch
python missing_three.py --local
```

The first command downloads about 10 MB of compressed [MNIST](https://www.tensorflow.org/datasets/catalog/mnist) training data from the Google-hosted mirror into `mnist/`. The second reuses it. Both train from scratch. The script checks the compressed file digests and the IDX headers. If a digest fails, move the affected file aside and verify the source before fetching again. Leave `--final` off for now.

## Construct the negative control

Take a three-class row (0.6, 0.3, 0.1). Replace its final probability with 0.4. If you change nothing else, the sum becomes 1.3. What should the first two entries be to preserve their original odds?

<details class="check" markdown="1">
<summary>Test the shuffle on one row</summary>

They had total mass 0.9. Now they must share 0.6. Multiply by 0.6/0.9 to get (0.4, 0.2, 0.4). Do that across a complete table with ten columns, taking the replacement from column index 3.

```python
    q = (teacher(x[ids]) / 4).softmax(1)
    if (q[:, 3] >= 1).any():
        raise ValueError("No remaining probability to redistribute")
    shuffled = q.clone()
    mass = q[torch.randperm(len(q), generator=torch.Generator().manual_seed(8)), 3]
    shuffled *= ((1 - mass) / (1 - q[:, 3]))[:, None]
    shuffled[:, 3] = mass
    torch.testing.assert_close(shuffled.sum(1), torch.ones(len(ids)))
    torch.testing.assert_close(shuffled[:, 3].sort().values, q[:, 3].sort().values)
```

Sort the column for class three before and after the shuffle. Check that both give the same sequence. The shuffle preserves the frequency of large probabilities while breaking their assignment to specific images. It leaves other information in the remaining scores. It cannot remove every trace of what a three looks like. The calculation assumes the original probability stays below one. A saturated row needs explicit handling before division.

</details>

## Separate ranking from calibration

For one image let the best other score be 7.4 and the score for three be 5.0. An offset of three will promote three. On a different image where the scores are 8.7 and 5.0 it will leave the winner unchanged. Adding a constant can correct a systematic disadvantage. It cannot change the ordering of images by the gap between three and the best alternative.

Open `errors`. It returns all errors, errors on true threes and number of true threes. Clone the score table before each offset. **Break it on purpose.** Replace `adjusted = z.clone()` with `adjusted = z`. Evaluate two offsets on the same input in both orders. The second now includes the first. Write an assertion that the original table is unchanged after a call.

Before proceeding, recover the chosen offset for each model by taking the smallest total validation error, preferring the smaller offset for a tie. The reference validation set has 479 threes.

| Student | Errors before, all / threes | Offset | Errors after, all / threes |
| --- | --- | ---: | --- |
| Labels | 597 / 479 | 0 | 597 / 479 |
| Soft | 329 / 179 | 3 | 249 / 73 |
| Shuffled | 615 / 479 | 8 | 392 / 162 |

<details class="check" markdown="1">
<summary>Catch an accumulating offset and read the selection loop</summary>

Put these lines immediately after `z = student(x[val])` inside `study`. The saved copy gives you a clean starting point even with the deliberate bug.

```python
        saved = z.clone()
        errors(z, y[val], 1.)
        torch.testing.assert_close(z, saved)
        second = errors(z, y[val], 3.)
        assert second == errors(saved.clone(), y[val], 3.)
```

With the bug, the first check already fails. Ignoring it would test an offset of four when the log says three. Restore `clone()`. To unpack the one-line search, build a list of pairs `(number_wrong, offset)` for 0, 0.5, …, 10. Python compares the first numbers, then breaks ties with the second. For example `min([(250, 2.5), (249, 3.5), (249, 3.)])` selects (249, 3). These three pairs illustrate the rule. Read the measured winner for each model from the table above.

</details>

## Open the test once

Record the checkpoint recipe, selection rule, data digests and predictions before revealing the result. Run `python missing_three.py --fetch --final` to fetch the two smaller test files as well. The program finishes training and choosing offsets for **all three** students before opening the test files once. The complete procedure retrains deterministically in the reference CPU environment. Different kernels and PyTorch versions can move the counts. Compare validation results before interpreting the test.

<details class="check" markdown="1">
<summary>Compare the test ledger and compute the cost to other digits</summary>

| Student | All errors before → after | Three errors before → after |
| --- | --- | --- |
| Labels | 1,255 → 1,255 | 1,010 → 1,010 |
| Soft | 671 → 491 | 419 → 166 |
| Shuffled | 1,253 → 815 | 1,009 → 400 |

The soft student recognises 591 threes before calibration and 844 after. The other nine digits suffer 671 − 419 = 252 errors before and 491 − 166 = 325 after. We recovered 253 threes at a cost of 73 other errors. That exchange would need a different decision if misreading another digit cost much more.

Even the shuffled control recovers 610 threes after calibration. The probability assigned specifically to three cannot be the only possible source of information. The other scores, the remaining classes' visual structure and the labelled validation set all give the learner or engineer clues.

Your counts can differ a lot from these. With the same seeds on eight other processor settings the soft student missed 281 to 472 threes before calibration and 108 to 176 after it. The shuffled student missed at least 1,008 before and 529 to 762 after. The ranking was the same every time.

</details>

## Write a result a sceptic can check

State separately which qualitative finding held and which numerical result you missed. The soft student generalised beyond the classes in its transfer images. We did not reproduce the published 98.6% after adjustment. We changed several conditions together, so we cannot blame the difference on a smaller student alone.

Design the next replication. Pick one change, such as adding translated teacher inputs, specify the randomisation and freeze the competing prediction. Compare the same held-out images in pairs. Use a new evaluation protocol if the published test outcomes influenced the choice. Include the scripts, failures and unresolved assumptions with your report.

<details class="check" markdown="1">
<summary>Example replication plan to compare with yours</summary>

Predict that moving the teacher's training images one pixel left or right will reduce the student's missed threes **before** calibration. The competing prediction is that the effect comes entirely from calibration. Keep the original and translated arms on the same row IDs, initial weights, number of updates and transfer images. For each teacher minibatch select the direction with a separate generator seeded at 23. Clear the wrapped edge after moving pixels. Give both teachers unshifted images when generating targets.

First test an artificial dot at the departing edge. No ink should reappear on the opposite side. Log how often each direction was selected. Freeze a fresh evaluation split before training. Count threes fixed and broken on the same images, then count damage to other digits. If only the adjusted results improve, the proposed pre-calibration benefit has failed this test. A different teacher training schedule would need its own comparison.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
reserve calibration data and exclude threes from the transfer images
train a teacher on every digit and students with three kinds of target
verify the shuffled control and sweep a constant on validation
report unseen class gains and collateral errors on the frozen test
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import gzip
import hashlib
import struct
import sys
from pathlib import Path
from urllib.request import urlopen

import torch
from torch import nn
from torch.nn import functional as F

DIGESTS = {
    "train-images-idx3-ubyte.gz": "440fcabf73cc546fa21475e81ea370265605f56be210a4024d2ca8f203523609",
    "train-labels-idx1-ubyte.gz": "3552534a0a558bbed6aed32b30c495cca23d567ec52cac8be1a0730e8010255c",
    "t10k-images-idx3-ubyte.gz": "8d422c7b0a1c1c79245a5bcf07fe86e33eeafee792b84584aec276f5a2dbc4e6",
    "t10k-labels-idx1-ubyte.gz": "f7ae60f92e00ec6debd23a6088c31dbd2371eca3ffa0defaefb259924204aec6",
}


def data(part):
    def read(name, header):
        file = Path("mnist") / name
        if "--fetch" in sys.argv and not file.exists():
            file.parent.mkdir(exist_ok=True)
            with urlopen("https://storage.googleapis.com/cvdf-datasets/mnist/" + name, timeout=60) as f:
                raw = f.read()
            if hashlib.sha256(raw).hexdigest() != DIGESTS[name]:
                raise ValueError(name)
            with file.open("xb") as out:
                out.write(raw)
        raw = file.read_bytes()
        if hashlib.sha256(raw).hexdigest() != DIGESTS[name]:
            raise ValueError(name)
        content = gzip.decompress(raw)
        assert content.startswith(struct.pack(">" + "I" * len(header), *header))
        return torch.frombuffer(bytearray(content[4 * len(header):]), dtype=torch.uint8)

    n = 60000 if part == "train" else 10000
    x = read(part + "-images-idx3-ubyte.gz", (2051, n, 28, 28))
    y = read(part + "-labels-idx1-ubyte.gz", (2049, n))
    return x.view(n, 784).float() / 255, y.long()


def train(x, y, width, epochs, target=None):
    torch.manual_seed(7)
    net = nn.Sequential(nn.Linear(784, width), nn.ReLU(), nn.Linear(width, width),
                        nn.ReLU(), nn.Linear(width, 10))
    opt = torch.optim.Adam(net.parameters(), lr=0.002)
    for _ in range(epochs):
        for ids in torch.randperm(len(x)).split(256):
            z = net(x[ids])
            loss = F.cross_entropy(z, y[ids]) if target is None else 16 * F.kl_div(
                (z / 4).log_softmax(1), target[ids], reduction="batchmean")
            opt.zero_grad()
            loss.backward()
            opt.step()
    return net.eval().requires_grad_(False)


def errors(z, y, offset):
    adjusted = z.clone()
    adjusted[:, 3] += offset
    wrong = adjusted.argmax(1) != y
    return int(wrong.sum()), int((wrong & (y == 3)).sum()), int((y == 3).sum())


def study(x, y, epochs, final):
    order = torch.randperm(len(y), generator=torch.Generator().manual_seed(17))
    cut = len(order) // 12
    learn, val = order[cut:], order[:cut]
    teacher = train(x[learn], y[learn], 256, epochs)
    ids = learn[y[learn] != 3]
    assert not (y[ids] == 3).any()
    q = (teacher(x[ids]) / 4).softmax(1)
    if (q[:, 3] >= 1).any():
        raise ValueError("No remaining probability to redistribute")
    shuffled = q.clone()
    mass = q[torch.randperm(len(q), generator=torch.Generator().manual_seed(8)), 3]
    shuffled *= ((1 - mass) / (1 - q[:, 3]))[:, None]
    shuffled[:, 3] = mass
    torch.testing.assert_close(shuffled.sum(1), torch.ones(len(ids)))
    torch.testing.assert_close(shuffled[:, 3].sort().values, q[:, 3].sort().values)
    print("transfer rows", len(ids), "teacher", errors(teacher(x[val]), y[val], 0))
    selected = []
    for name, target in [("labels", None), ("soft", q), ("shuffled", shuffled)]:
        student = train(x[ids], y[ids], 64, epochs, target)
        z = student(x[val])
        _, offset = min((errors(z, y[val], k / 2)[0], k / 2) for k in range(21))
        print(name, errors(z, y[val], 0), offset, errors(z, y[val], offset))
        selected.append((name, student, offset))
    if final:
        test, key = data("t10k")
        for name, student, offset in selected:
            out = student(test)
            print("test", name, errors(out, key, 0), errors(out, key, offset))


if __name__ == "__main__":
    torch.set_num_threads(1)
    if "--local" in sys.argv or "--fetch" in sys.argv:
        study(*data("train"), 8, "--final" in sys.argv)
    else:
        y = torch.arange(600) % 10
        study(F.one_hot(y, 784).float(), y, 1, False)
```

</div>
</div>
