---
title: "Project: When Only the Teacher Gets the Notes"
description: "Give a teacher a second source of evidence, then remove it from the device. Test whether the student benefits and what a mismatched join does to training."
kind: list
level: Advanced
time: 40 min
lab: handwriting
requires:
  python: [numpy, torch]
prereqs:
  - /ai/distillation/handwritten-digits/
next:
  - /ai/distillation/spoken-digits/
---

The scanner team has changed the device. It can transmit only a four-by-four thumbnail. During training, the annotation service also has three notes about ink placement. At serving time those notes will be missing. Should you invest in them?

This is **learning with privileged information**. The teacher gets extra evidence while the student learns. If a task can only be solved by reading that evidence, the student has a hard limit. If the evidence helps the teacher explain useful patterns that are visible in the thumbnail, the student might still improve. We can test both the promise and the risk.

## Make the missing input concrete

Save [digits.py](/assets/labs/digits.py) from [the handwriting project](/ai/distillation/handwritten-digits/) and [extra_view.py](/assets/labs/handwriting/extra_view.py) together. Reuse that project's Python environment and `digits.zip`. The command `python extra_view.py` creates repeated block patterns for an offline rehearsal. For real handwriting run `python extra_view.py digits.zip`.

The public dataset contains images and labels. It has no annotation notes. We generate three binary attributes from the original eight-by-eight image. No digit label is used to create them.

1. Is there more ink above the middle than below it?
2. Is there more ink to the left than to the right?
3. Do the four central pixels have mean ink greater than 0.5 on the scaled image?

The teacher receives the thumbnail and these three fields. The student receives only the thumbnail. Decide which questions a student could answer exactly from its own input.

<details class="check" markdown="1">
<summary>Trace each field through averaging</summary>

The first two totals align with the boundaries of the two-by-two blocks. Summing the top two thumbnail rows and multiplying by four recovers the original top total. Left and right work the same way. These attributes can make information easier to use without adding new information.

The central pixels cross four different blocks. Moving a dot from a central pixel to another pixel within the same block preserves the thumbnail and can change the centre flag. Imagine the four central pixels all equal one and all other entries zero. Move each dot one pixel diagonally outwards within its own block. Both thumbnails are identical but the third note flips.

</details>

## Build two views of each record

```python
def views(pixels: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
    grid = pixels.reshape(-1, 1, 8, 8)
    small = F.avg_pool2d(grid, 2).flatten(1)
    top = grid[:, :, :4].sum((1, 2, 3))
    bottom = grid[:, :, 4:].sum((1, 2, 3))
    left = grid[:, :, :, :4].sum((1, 2, 3))
    right = grid[:, :, :, 4:].sum((1, 2, 3))
    centre = grid[:, :, 3:5, 3:5].mean((1, 2, 3))
    tags = torch.stack([top > bottom, left > right, centre > 0.5], 1)
    return small, tags.float()
```

Check the shapes for a batch of ten. The low-resolution view has shape (10, 16) and the notes (10, 3). The helper from `digits.py` expects 64 inputs. Append zero columns to both representations so we can reuse its training procedure. This keeps the layer dimensions constant across comparisons. This experiment saves input information, not model bytes. An actual compact implementation could remove the unused columns.

<details class="check" markdown="1">
<summary>Build two different images the student cannot distinguish</summary>

After the `views` function, try this in a scratch copy. Indices start at zero. In each image every affected two-by-two block has one white pixel, but only the first image puts those pixels in the centre.

```python
images = torch.zeros(2, 8, 8)
images[0, 3:5, 3:5] = 1
for row in [2, 5]:
    for col in [2, 5]:
        images[1, row, col] = 1
small, notes = views(images.flatten(1))
torch.testing.assert_close(small[0], small[1])
print(notes.tolist())
```

Expect `[[0.0, 0.0, 1.0], [0.0, 0.0, 0.0]]`. Both images balance left against right and top against bottom. Only the teacher can tell which image has a filled centre. Giving a student more copies of this pair cannot recover the missing distinction.

</details>

## Separate the value of the teacher from the value of the notes

Reuse the official training file and reserve the same 600 validation images as before. Keep the official test file closed. Train two width-96 teachers on the remaining 3,223 examples, one for each view. Construct four width-12 students on the same 400 selected images per seed.

| Student | Signals available in training | Input at evaluation |
| --- | --- | --- |
| Baseline | Labels | Thumbnail |
| Assisted | Labels and the teacher with notes | Thumbnail |
| Same view | Labels and the teacher without notes | Thumbnail |
| Broken join | Labels and the wrong rows of the teacher with notes | Thumbnail |

Which difference actually estimates the contribution of the notes? What would the comparison with the baseline include as well?

<details class="check" markdown="1">
<summary>Check the controlled comparison</summary>

Compare Assisted against Same view. Both have a larger teacher trained on more images. Comparing Assisted only with Baseline changes the extra information, teacher capacity and training data together.

For the broken join rotate the teacher rows by one while leaving the images and labels fixed. It preserves the target shape, the distribution of classes and the total number of examples. It breaks their identity.

</details>

## Read a result that changes with the seed

Run the real study. Each count is the number correct out of 600 validation examples. The generated rehearsal may give all four students perfect scores. It checks only that the pipeline runs on a very easy input.

| Seed | Teacher with notes | Teacher without | Baseline | Assisted | Same view | Broken join |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 575 | 573 | 534 | 535 | 529 | 416 |
| 2 | 573 | 573 | 536 | 538 | 537 | 406 |
| 3 | 576 | 574 | 543 | 533 | 536 | 417 |

In two runs the extra-view student wins against the same-view student, by six and one images. In the third it loses by three. Three runs cannot settle that. Put `range(1, 31)` into the seed loop and it wins about as often as it loses, with an average about two images lower. These notes do not earn their cost. The largest and most consistent movement is the penalty for mismatched rows. Spend engineering time on validating the join before approving a new annotation budget.

## Transfer to images and text

Suppose the second input becomes a human description of the original page, as in a [vision-language model](/ai/multimodal/). The three synthetic bits gave us an unusually clean alignment. A real caption can refer to the wrong crop, mention the label directly or have been created after the business outcome was known.

Design the new ingestion test. Pair by a stable document identifier, crop coordinates and version. Hold out entire documents and writers. For each example record whether the description was available before the prediction. Compare image-only, description-only and joint teachers. Check a shuffled-description control separately from a shuffled-target control. The first corrupts teacher input. The second corrupts the teacher-to-student link.

<details class="check" markdown="1">
<summary>What can never be transferred perfectly?</summary>

Give two records identical thumbnails and different labels that can be resolved only by reading the descriptions. A deterministic thumbnail student must give the same answer on both. The teacher's extra evidence can improve its own decisions while the student remains unable to separate them. Consider a review path or a higher-resolution input when this distinction matters.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
make a thumbnail and three independently computed attributes per scan
train one teacher with the attributes and one without
compare four students using identical thumbnail rows
rotate the soft targets to simulate a broken join
score all candidates on the reserved validation images
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import sys

import torch
from torch.nn import functional as F

from digits import fit, read


def views(pixels: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
    grid = pixels.reshape(-1, 1, 8, 8)
    small = F.avg_pool2d(grid, 2).flatten(1)
    top = grid[:, :, :4].sum((1, 2, 3))
    bottom = grid[:, :, 4:].sum((1, 2, 3))
    left = grid[:, :, :, :4].sum((1, 2, 3))
    right = grid[:, :, :, 4:].sum((1, 2, 3))
    centre = grid[:, :, 3:5, 3:5].mean((1, 2, 3))
    tags = torch.stack([top > bottom, left > right, centre > 0.5], 1)
    return small, tags.float()


def study(x: torch.Tensor, y: torch.Tensor, v: torch.Tensor,
          truth: torch.Tensor, seed: int) -> None:
    low, notes = views(x)
    tiny, test_notes = views(v)
    # The 64-input training helper accepts padded vectors.
    student_x = F.pad(low, (0, 48))
    student_v = F.pad(tiny, (0, 48))
    guide_x = F.pad(torch.cat([low, notes], 1), (0, 45))
    guide_v = F.pad(torch.cat([tiny, test_notes], 1), (0, 45))
    teacher = fit(guide_x, y, 96, seed)
    ablated = fit(student_x, y, 96, seed)
    rows = torch.randperm(len(y), generator=torch.Generator().manual_seed(seed))[:400]
    targets = teacher(guide_x[rows])
    baseline = fit(student_x[rows], y[rows], 12, seed)
    assisted = fit(student_x[rows], y[rows], 12, seed, targets)
    same_view = fit(student_x[rows], y[rows], 12, seed, ablated(student_x[rows]))
    broken = fit(student_x[rows], y[rows], 12, seed, targets.roll(1, 0))
    counts = [int((m(student_v).argmax(1) == truth).sum())
              for m in (baseline, assisted, same_view, broken)]
    print(seed, int((teacher(guide_v).argmax(1) == truth).sum()),
          int((ablated(student_v).argmax(1) == truth).sum()), counts)


if __name__ == "__main__":
    torch.set_num_threads(1)
    if len(sys.argv) == 2:
        x, y = read(sys.argv[1], "tra")
    else:
        y = torch.arange(1200) % 10
        x = torch.eye(16)[y].view(-1, 4, 4).repeat_interleave(2, 1).repeat_interleave(2, 2)
        x = x.flatten(1)
        print("Rehearsal on generated blocks")
    order = torch.randperm(len(y), generator=torch.Generator().manual_seed(7))
    a, v = order[:-600], order[-600:]
    for seed in (1, 2, 3):
        study(x[a], y[a], x[v], y[v], seed)
```

</div>
</div>
