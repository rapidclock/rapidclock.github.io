---
title: "Project: A Classifier in 90 Bytes"
description: "Compress a distilled classifier into a real binary file. Measure quantisation error, prune weights and benchmark the actual inference path."
kind: list
level: Advanced
time: 45 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/distillation/student-capacity/
next:
  - /ai/distillation/transfer-pipeline/
---

A customer offers 128 bytes of persistent storage for the learned parameters of the writing assistant. Their application can run simple arithmetic but cannot ship a tensor framework. Your student has 158 weights and biases. Even at one byte each it misses the limit. Where else can you save space?

Use the folder from [the teacher project](/ai/distillation/pretrained-teacher/). Keep [agreement.py](/assets/labs/llm/agreement.py), [pupil.py](/assets/labs/llm/pupil.py), [pack_student.py](/assets/labs/llm/pack_student.py) and [serve_suffix.py](/assets/labs/llm/serve_suffix.py) together. The last file contains the reader for our little file format. In a checkout these are in `assets/labs/llm`.

Run `python pack_student.py` for a label-based rehearsal using PyTorch. With the downloaded checkpoint beside the files, run `python pack_student.py --local`. Only add `--save` later when you want to create a file.

## Save the decision first

The student produces two scores. If the first score is 7.1 and the second is 7.3, the answer is “are”. If both scores fall by 7, the answer is unchanged. We only need the second score **minus** the first. This sign convention makes a positive value class 1. The first BERT investigation used the opposite convention, positive for “is”.

A linear layer multiplies each input by a weight and adds a bias. Subtract the two rows of weights and the two biases once. At inference we can compute one score directly. With tied scores the original `argmax` picked the first entry, so use a strict greater-than test.

Try it for a model with just two input entries. Its first output uses weights (2, 1) and bias 1. Its second uses (4, −1) and bias 2. Does (1, 1) choose “are”?

<details class="check" markdown="1">
<summary>Check the exact compression</summary>

The original scores are 4 and 5. The difference model uses weights (2, −2) and bias 1, giving 1. The answer is “are”. This reduction leaves 78 weights and one bias. Stored as 32-bit floats that is still 316 bytes.

</details>

## Trade precision for bytes

Take weights −0.64, 0.126 and 1.27. Use the largest absolute value divided by 127 as a shared unit. It is 0.01 here. Store the nearest signed integers −64, 13 and 127. Later the reader can reconstruct 0.13 in place of 0.126. That rounding is **quantisation**. Keep the bias and the scale in full precision.

What happens if every weight is zero? The scale would be zero. Use one instead. Every integer stays zero and the bias decides the answer.

| Field | Encoding | Bytes |
| --- | --- | ---: |
| Version | Four characters END1 | 4 |
| Scale | Little-endian float32 | 4 |
| Bias | Little-endian float32 | 4 |
| Weights | 78 signed bytes | 78 |
| Total | | 90 |

Python's `struct` format `<4sff78b` encodes those fields in that order. The leading character fixes byte order and removes platform-specific padding. A version change is required if you reverse the letter order or flip the outcome convention even when the length stays the same.

## Compare pruning on the same model

**Weight pruning** sets some weights to zero. Start with those of smallest absolute value. A rarely used weight can be critical to a particular word, so this is a hypothesis to test. Implement `pack`. Work with a fresh difference vector so each setting starts from the same trained model.

<details class="check" markdown="1">
<summary>Check what is rounded and when</summary>

```python
def pack(net, prune: int) -> bytes:
    weight, bias = net.weight.detach(), net.bias.detach()
    w = weight[1] - weight[0]
    b = float(bias[1] - bias[0])
    w[w.abs().argsort()[:prune]] = 0
    scale = float(w.abs().max()) / 127 or 1.
    codes = (w / scale).round().clamp(-127, 127).int()
    return struct.pack(FORMAT, b"END1", scale, b, *codes.tolist())
```

Each run chooses its scale after pruning. `argsort` returns the indices in order of magnitude. Taking the first zero indices leaves the vector untouched. The representable values are symmetric about zero even though a signed byte also has room for −128.

</details>

## Set a numerical alarm

The suffix encoding activates at most three weights, one for each letter. Rounding a weight to the nearest unit changes it by at most half a unit. With no pruning the total error in the gap should stay below 1.5 units plus a little floating-point tolerance. A gap much farther from zero than that cannot flip just because of this rounding.

Write an assertion on the **largest** absolute score change across cases. Averages can hide a single reversed sign. Then count formerly wrong decisions that became correct, and formerly correct ones that broke. Use the same model and same 24 held-out words for every setting.

<details class="check" markdown="1">
<summary>Read the checkpoint run</summary>

The winner-trained student with seed 1 got 22 of 24 words right before packing. Each row compares directly with this original.

| Weights removed | File bytes | Fixed | Broke | Largest absolute gap change |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 90 | 0 | 0 | 0.0297 |
| 39 | 90 | 0 | 0 | 0.1365 |
| 70 | 90 | 0 | 10 | 6.0890 |

The offline rehearsal uses reviewed labels, so expect a different baseline of 23. In either experiment zeros occupy exactly as many bytes as other values. A sparse format could save space only after accounting for indices and the work to find them.

</details>

## Measure the code you plan to ship

The reader can skip building the 78-element input. Look up at most three integer weights and add them. Multiply the sum by the shared scale once. An integer accumulator for three signed values must represent at least −381 through 381. An eight-bit accumulator would overflow.

Read `measure`. Ten warm-up passes precede 200 timed passes. Each pass scores the whole list. Sorting the durations, the 190th observation is the nearest-rank 95th percentile. Python indexes it at 189. These are microseconds **per batch**. Time spent reading the file, queuing, identifying the subject and preparing the list is outside this measurement. Do not publish a device latency claim from a development laptop.

**Break it on purpose.** In a scratch copy of the reader reverse the suffix order by deleting `[::-1]`. Run the packer again. The file is still 90 bytes. The unpruned score comparison should now fail. This test checks the agreement between two implementations, which the file header alone cannot do.

## Hand off an artefact

Run `python pack_student.py --local --save` once. The program writes only the unpruned version to `endings.bin` and refuses to overwrite an existing file. Without the checkpoint, `python pack_student.py --save` creates the rehearsal version. Label which one you used. Keep the training scripts for the [archive project](/ai/distillation/transfer-pipeline/). Set aside a separate copy of this file and the standard-library reader for [shadow replay](/ai/distillation/shadow-replay/).

Before continuing, design an alternative encoding for 39 surviving weights. One byte for each index plus one for each value costs 78 bytes before the header. A ten-byte bitmap plus 39 values costs 49, but needs a way to locate a particular letter. Which would you choose if the customer later lowered the limit to 64 bytes? Include lookup time and the version header in your answer.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
fit the same student using teacher winners or an offline fixture
form a single difference row and optionally prune it
round to signed bytes and write a versioned header
read the bytes back through the production scorer
compare every gap with the original model and benchmark batches
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import statistics
import struct
import sys
import time
from pathlib import Path

import torch

from pupil import PAIRS, batch, features, fit, load
from serve_suffix import FORMAT, unpack


def pack(net, prune: int) -> bytes:
    weight, bias = net.weight.detach(), net.bias.detach()
    w = weight[1] - weight[0]
    b = float(bias[1] - bias[0])
    w[w.abs().argsort()[:prune]] = 0
    scale = float(w.abs().max()) / 127 or 1.
    codes = (w / scale).round().clamp(-127, 127).int()
    return struct.pack(FORMAT, b"END1", scale, b, *codes.tolist())


def measure(gap, words: list[str]) -> tuple[float, float]:
    for _ in range(10):
        for w in words:
            gap(w)
    times = []
    for _ in range(200):
        start = time.perf_counter_ns()
        for w in words:
            gap(w)
        times.append((time.perf_counter_ns() - start) / 1000)
    return statistics.median(times), sorted(times)[189]


def compare(net, words: list[str]) -> None:
    z = net(features(words))
    ref = z[:, 1] - z[:, 0]
    truth = torch.arange(len(words)) % 2
    original = (ref > 0) == truth
    print("float", int(original.sum()), len(words))
    for prune in (0, 39, 70):
        data = pack(net, prune)
        gap = unpack(data)
        approx = torch.tensor([gap(w) for w in words])
        now = (approx > 0) == truth
        print(prune, len(data), int((now & ~original).sum()), int((original & ~now).sum()),
              round(float((ref - approx).abs().max()), 4))
        if prune == 0:
            scale = struct.unpack(FORMAT, data)[1]
            assert (ref - approx).abs().max() <= 1.5 * scale + 1e-5
            print("batch us", measure(gap, words))
            if "--save" in sys.argv:
                assert len(data) == 90
                with Path("endings.bin").open("xb") as file:
                    file.write(data)


if __name__ == "__main__":
    torch.set_num_threads(1)
    words = PAIRS.split()
    x = features(words[:24])
    y = torch.arange(24) % 2
    if "--local" in sys.argv:
        tok, model = load()
        ids = batch(tok, "the {} [MASK] here .")[:24]
        teacher = model(ids).logits[:, 3, [tok.vocab["is"], tok.vocab["are"]]]
    else:
        teacher = torch.eye(2)[y]
        print("Rehearsal with label targets")
    compare(fit(x, y, teacher, "winner", 1), words[24:])
```

</div>
</div>
