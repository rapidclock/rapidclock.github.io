---
title: "Project: Can a Better Teacher Make a Worse Listener?"
description: "Train on real speech and handwritten digits with a synthetic pairing. Separate gains from a second input from gains that survive in the student."
kind: list
level: Advanced
time: 65 min
lab: llm
requires:
  python: [numpy, torch]
prereqs:
  - /ai/distillation/spoken-digits/
next:
  - /ai/distillation/updating-a-student/
---

The office will fund a second input if the device gets better at recognising speech. On the first trial a teacher hearing speech and seeing handwriting gets **64 more answers right** than a teacher hearing speech alone. Does that justify paying for the images?

This is **multimodal distillation**. The teacher combines evidence from two kinds of input. The deployed student receives only one. We have real recordings and real images, but no slip was written by the person making the corresponding recording. We will construct a deliberately favourable **synthetic pairing** by digit. This lets us investigate an idealised training signal. It cannot measure how often a real slip matches a real utterance.

## Assemble the experiment

Put [fusion.py](/assets/labs/llm/fusion.py), [spoken.py](/assets/labs/llm/spoken.py) and [digits.py](/assets/labs/digits.py) in the same experiment folder. Reuse the `fsdd` folder from [spoken digits](/ai/distillation/spoken-digits/) and `digits.zip` from [the handwriting project](/ai/distillation/handwritten-digits/). Use Python with PyTorch and NumPy. Do not combine the two archives for redistribution. Their licences and attributions are separate.

The examples assume a separate experiment folder containing all three scripts. If you work in a checkout, `digits.py` lives one directory above the other two. On Linux or macOS run `PYTHONPATH=.. python fusion.py` from `assets/labs/llm` and use absolute paths to the data for the full run.

Run `python fusion.py` first. This uses repeated one-hot symbols. Every student can solve the rehearsal using the hard labels alone. Even a corrupted teacher can appear harmless. Passing the rehearsal tests that the arrays connect. It says very little about transferring knowledge.

## Pair by meaning and retain an audit trail

For each digit we have 225 training recordings and 45 development recordings. Choose 270 distinct images of that digit from the UCI training archive. In each digit's shuffled image list give the first 225 to training and reserve the next 45 for a diagnostic. Keep the original UCI test archive closed.

Write a function returning images in audio order. Start with a vector of empty image indices. For each digit find the audio slots and the eligible image indices. Sample without replacement. Why would shuffling two arrays with the same seed fail to align them?

<details class="check" markdown="1">
<summary>Protect both the class and the identity</summary>

```python
def pair(y, images, labels, seed):
    rng = torch.Generator().manual_seed(seed)
    ids = torch.empty_like(y)
    for digit in range(10):
        source = torch.where(labels == digit)[0]
        slots = torch.where(y == digit)[0]
        assert len(source) >= len(slots)
        ids[slots] = source[torch.randperm(len(source), generator=rng)[:len(slots)]]
    assert ids.unique().numel() == len(y) and torch.equal(labels[ids], y)
    return images[ids]
```

The same permutation preserves any disagreement already present. The digit check catches wrong classes. The uniqueness check catches a different error, such as one thumbnail repeated for every seven. In a real ingestion job store both source IDs, the join rule and the split with the alignment. Content duplicates can still have different row IDs.

The diagnostic images use the known development labels to simulate **correctly matched slips**. They are an artificial source of information for the teacher comparison. They must never enter the audio student or determine training choices. The training rows come first in the concatenation so later diagnostic slots cannot change their assignments.

</details>

## Separate input quality from transfer quality

The audio teacher reads 96 features. Join 64 pixels from the slip to obtain 160 inputs for a second teacher. Train each on all 2,250 examples using 64 hidden units. Equal width leaves a parameter difference. Calculate it before attributing a gain to the images.

For each seed take the same 200 training recordings for all five students. Give every student 12 hidden units and the same initial weights. The first learns from labels. The other four mix labels and teacher probabilities at temperature two. Write the five guide tables in order.

| Student | What the teacher sees when supplying targets |
| --- | --- |
| Labels | No teacher |
| Audio | Correct sound |
| Joint | Correct sound and matched image |
| Wrong image | Correct sound with a permuted image |
| Wrong target | Correctly matched inputs, then permute the entire teacher output rows |

<details class="check" markdown="1">
<summary>Inspect what each permutation changes</summary>

```python
    idx = torch.randperm(len(y), generator=rng)[:200]
    x, key = a[idx], y[idx]
    fused = joint(both[idx])
    order = torch.randperm(len(idx), generator=rng)
    wrong_input = joint(torch.cat([x, pic[idx][order]], 1))
    guides = [None, sound(x), fused, wrong_input, fused[order]]
    models = [fit(x, key, 12, seed, g) for g in guides]
```

The wrong-image condition disrupts one input. The wrong-target condition assigns the entire answer to a different training row. Some permuted rows can still describe the right digit by coincidence. Measure the surviving agreement with `(key == key[order]).float().mean()`.

In the three reference runs 7.5%, 12% and 9.5% of these shuffled labels still matched. The joint teacher has 64 × 64 = 4,096 extra input weights. For an additional capacity control give a third teacher 64 columns of independent noise. Train it from scratch. Shuffling only at evaluation instead measures how the already trained model relies on the input.

</details>

<details class="check" markdown="1">
<summary>Fit the extra-input control without changing the original student sample</summary>

Insert this inside `study` after `joint = fit(both, y, 64, seed)`. A separate generator leaves the later draw of 200 training recordings unchanged. The evaluation noise comes from a new draw.

```python
    noise = torch.Generator().manual_seed(91)
    a_plus = torch.cat([a, torch.randn(len(a), 64, generator=noise)], 1)
    b_plus = torch.cat([b, torch.randn(len(b), 64, generator=noise)], 1)
    extra = fit(a_plus, y, 64, seed)
    print("noise", int((extra(b_plus).argmax(1) == truth).sum()))
```

The extra-input teacher got 328, 318 and 309 of 450 in the three runs. The matched teacher beats those counts in every run. Noise can itself make learning harder and these random columns have a different scale from ink. This control weakens the explanation that adding any 64 inputs would suffice. It cannot establish that a real-world slip will help the audio student.

</details>

## Measure the teacher first

Run `python fusion.py fsdd/recordings digits.zip`. Keep the earlier speaker split. These are counts out of 450 for the two teachers and a diagnostic that shuffles only the evaluation images after training.

| Seed | Audio | Joint, matched | Joint, shuffled |
| --- | ---: | ---: | ---: |
| 1 | 302 | 366 | 289 |
| 2 | 306 | 367 | 284 |
| 3 | 344 | 356 | 272 |

If the joint model ignored the pixels, shuffling them could not move its predictions. In this run the teacher benefits from the synthetic pairing. Would the improvement be larger or smaller if the device had access to the slip? That would be a different deployment with a different input contract.

## Measure the student separately

All five students take the exact same 450 **audio-only** inputs. In each row compute how many recordings the joint student fixed and broke relative to the audio-guided student. Can you reconstruct those two counts from the accuracies alone?

| Seed | Labels | Audio | Joint | Wrong image | Wrong target |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 320 | 324 | 320 | 317 | 91 |
| 2 | 267 | 296 | 281 | 273 | 93 |
| 3 | 236 | 241 | 232 | 271 | 126 |

<details class="check" markdown="1">
<summary>Make the funding decision</summary>

The totals give only the difference. Compare the two Boolean correctness vectors row by row. The joint student fixes 22 and breaks 26 in seed 1, fixes 6 and breaks 21 in seed 2, fixes 12 and breaks 21 in seed 3.

Decline the proposed image budget on these results. The joint teacher can use a clue the student never receives. This is one possible explanation. Extra parameters, differing confidence and an unlucky subset are alternatives. Even the wrong-image student wins on seed 3. Investigate across additional held speakers and separate the subset seed from the initialisation seed before treating the ordering as stable.

</details>

## Transfer the design to language

Replace the proposed slip with a transcript. A transcript saying “seven” effectively gives away the answer. If all it contains is the target digit, compare against supervised labels before paying for a language model. Now consider a transcription of the **surrounding** conversation with the number redacted. Specify which words could resolve an ambiguity and when that context would be available. Include a text-only teacher and a control with transcripts shuffled within a speaker.

Hand another engineer a diagram showing the information available at training, validation and serving. Mark every arrow that must be absent from the deployed model. In the [next study](/ai/distillation/updating-a-student/) the information disappears for a different reason. Old examples may no longer be available when the model changes.

<details class="check" markdown="1">
<summary>Example handover for a speech service</summary>

```text
Training      permitted speech + earlier redacted context → teacher → targets
              same speech + targets + checked digit → student update
Validation    unseen speech → frozen student → compare with checked digit
Serving       live speech → frozen student → digit or local review
```

“Please repeat the double digit from the last box” might distinguish a repeated answer from an unrelated sound. A correction written after the operator sees the right answer arrives too late. Reject it at ingestion. Compare the context-only teacher, speech teacher and combined teacher on the same rows, then repeat with context shuffled within each speaker. If the context-only model is nearly perfect, first check for leaked answers. Verify that removing the transcript reader and teacher from the serving bundle leaves every student prediction unchanged.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
pair real recordings with distinct images by digit under an explicit simulation
train an audio teacher and an audio plus image teacher
distil into identical audio students with two broken-join controls
compare paired gains and losses on a speaker excluded from training
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import sys

import torch
from torch.nn import functional as F

from digits import read
from spoken import fit, read_audio


def pair(y, images, labels, seed):
    rng = torch.Generator().manual_seed(seed)
    ids = torch.empty_like(y)
    for digit in range(10):
        source = torch.where(labels == digit)[0]
        slots = torch.where(y == digit)[0]
        assert len(source) >= len(slots)
        ids[slots] = source[torch.randperm(len(source), generator=rng)[:len(slots)]]
    assert ids.unique().numel() == len(y) and torch.equal(labels[ids], y)
    return images[ids]


def study(a, y, b, truth, images, labels, seed):
    rng = torch.Generator().manual_seed(seed)
    joined = pair(torch.cat([y, truth]), images, labels, seed)
    pic, check = joined[:len(y)], joined[len(y):]
    both = torch.cat([a, pic], 1)
    sound = fit(a, y, 64, seed)
    joint = fit(both, y, 64, seed)
    if len(b) == 450:
        swapped = check[torch.randperm(len(check), generator=torch.Generator().manual_seed(7))]
        predictions = [sound(b), joint(torch.cat([b, check], 1)), joint(torch.cat([b, swapped], 1))]
        print("teachers", [int((z.argmax(1) == truth).sum()) for z in predictions])
    idx = torch.randperm(len(y), generator=rng)[:200]
    x, key = a[idx], y[idx]
    fused = joint(both[idx])
    order = torch.randperm(len(idx), generator=rng)
    wrong_input = joint(torch.cat([x, pic[idx][order]], 1))
    guides = [None, sound(x), fused, wrong_input, fused[order]]
    models = [fit(x, key, 12, seed, g) for g in guides]
    hits = torch.stack([m(b).argmax(1) == truth for m in models])
    fixed = int((~hits[1] & hits[2]).sum())
    broke = int((hits[1] & ~hits[2]).sum())
    counts = hits.sum(1).tolist()
    assert fixed - broke == counts[2] - counts[1]
    print(seed, counts, fixed, broke)


if __name__ == "__main__":
    torch.set_num_threads(1)
    if len(sys.argv) == 3:
        a, y, b, truth = read_audio(sys.argv[1])
        images, labels = read(sys.argv[2], "tra")
        for seed in (1, 2, 3):
            study(a, y, b, truth, images, labels, seed)
    elif len(sys.argv) == 1:
        y = torch.arange(300) % 10
        a = F.one_hot(y, 96).float()
        labels = torch.arange(330) % 10
        study(a, y, a[:30], y[:30], F.one_hot(labels, 64).float(), labels, 1)
    else:
        raise SystemExit("Pass both the recordings folder and digits.zip")
```

</div>
</div>
