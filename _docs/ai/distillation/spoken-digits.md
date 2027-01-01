---
title: "Project: What Can the Student Hear?"
description: "Turn real speech into a fixed-size input. Check the signal processing with a known frequency, then measure errors on an unfamiliar voice."
kind: list
level: Advanced
time: 55 min
lab: llm
requires:
  python: [numpy, torch]
prereqs:
  - /ai/distillation/privileged-inputs/
next:
  - /ai/distillation/voice-and-ink/
---

A branch office wants to recognise spoken digits on a device. At training time it could also show a model a handwritten slip. In the [privileged-input experiment](/ai/distillation/privileged-inputs/) three small notes did not help. A whole handwritten digit carries far more evidence, so the question is worth asking again. First build the recogniser that never sees the slip. Without this baseline any improvement from a bigger teacher could be mistaken for an improvement from images.

Use [spoken.py](/assets/labs/llm/spoken.py) in your PyTorch and NumPy environment. The first run uses a generated test signal. The second reads real speech. You need no microphone.

## Locate one sound in the file

A digital recording is a list of air-pressure measurements relative to a reference level. At 8,000 samples per second, a tone repeating 1,000 times each second completes one cycle every eight samples. Count the cycles in 256 samples. If a frequency bin counts complete cycles in that window, which bin should carry the strongest response?

<details class="check" markdown="1">
<summary>Follow the tone into the feature table</summary>

There are 32 cycles. The bin spacing is 8,000 / 256 = 31.25 Hz. Bin 32 corresponds to 1,000 Hz. The program drops bin zero and groups the rest in eights. Bins 1–8 go to group zero. Bins 25–32 go to group three.

A speech signal changes as a word unfolds. A single spectrum for the whole word would lose the difference between a hiss at the start and a hiss at the end. Slide the window by 80 samples, or ten milliseconds, and keep one column per window. This creates a **spectrogram** after we take the squared magnitude of each frequency coefficient.

</details>

## Construct the 96 inputs

Before copying the function, trace the shapes for exactly 8,000 samples. Windows are 256 samples wide, start 80 apart and must finish inside the recording. There are 97 complete windows. Each has 129 nonnegative frequency bins including zero.

```python
def features(samples):
    signal = torch.as_tensor(samples, dtype=torch.float32)
    if signal.ndim != 1 or len(signal) < 256 or not signal.abs().max():
        raise ValueError("Expected at least 256 non-silent mono samples")
    signal = signal / signal.abs().max()
    z = torch.stft(signal, 256, 80, window=torch.hann_window(256),
                   center=False, return_complex=True)
    bands = z[1:].abs().square().reshape(16, 8, -1).mean(1).log1p()
    return F.adaptive_avg_pool1d(bands, 6).flatten()
```

Read one line at a time.

1. Divide by peak magnitude. This makes the representation insensitive to simply turning the volume down. Reject silence before division.
2. The Hann window tapers the edges. The [short-time Fourier transform](https://docs.pytorch.org/docs/stable/generated/torch.stft.html) measures the strength and phase of each frequency in each window. We keep energy and discard phase.
3. Average eight neighbouring energies at a time. `log1p` applies the natural logarithm to one plus the value. This compresses very large differences and maps zero to zero.
4. Pool the time axis into six regions using adaptive average pooling. The regions can overlap at their boundaries. The result is 16 rows by six columns even if the speaker takes twice as long. Flatten that table for a small classifier.

Run `python spoken.py`. The tone should land in group three. Halving its amplitude must leave the features unchanged within the test tolerance.

**Break it on purpose.** Delete the peak normalisation. The frequency check should still pass. The gain check now fails. Explain why the transform cannot remove a recording device's background noise by scaling alone. A nearly silent recording can amplify the noise along with the word.

<details class="check" markdown="1">
<summary>Why does the gain check fail?</summary>

Without the division the quieter copy still repeats every eight samples, so it peaks in the same band. Its values are smaller, so the energy measurements differ. Restore the division. If you halve the volume of a word **and** a hiss together, dividing by the new peak boosts both again. Their relative levels stay the same. A location check alone cannot tell you whether the input scale is right.

</details>

## Acquire the speech and define a split

Use the [Free Spoken Digit Dataset from Jackson and contributors](https://github.com/Jakobovski/free-spoken-digit-dataset/tree/26eb9aaf76e81b692f806f9140c2d2777410d7a1) under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Record attribution and the revision. Check sharing terms before redistributing audio or adaptations. With Git installed, run these commands once from your experiment folder.

```bash
git clone https://github.com/Jakobovski/free-spoken-digit-dataset.git fsdd
git -C fsdd checkout --detach 26eb9aaf76e81b692f806f9140c2d2777410d7a1
```

There are six speakers, ten words per speaker and fifty recordings of each word. The upstream test takes are numbered 0–4. Leave them untouched. We will conduct a separate **development** experiment within takes 5–49. Hold out every remaining recording by `theo`. How many training and validation examples do you expect? Why is this different from randomly picking 450 files?

<details class="check" markdown="1">
<summary>Inspect the reader before training</summary>

Five speakers supply 5 × 10 × 45 = 2,250 training rows. One speaker supplies 450 validation rows. A random split would usually place each speaker on both sides. A recogniser could exploit microphone and voice patterns that do not carry to another speaker.

The file `7_jackson_32.wav` supplies a target, a speaker group and a take index. **Only the waveform** enters the model. Feeding a whole filename through a text encoder would disclose the label. Even estimating the average and spread of the 96 columns on all recordings would let the held-out voice influence preprocessing. Use only training rows for those statistics.

</details>

## Read a per-digit error report

Run `python spoken.py fsdd/recordings`. Train a classifier with one 64-unit hidden layer on all 2,250 rows. This is our audio-only teacher. The reference run gets 302 of 450 right. The printed vector gives correct predictions out of 45 for digits zero through nine.

```text
[12, 32, 20, 34, 25, 41, 36, 35, 26, 41]
```

A report showing only 67.1% would hide the 12/45 for zero. Before adding a modality, find which wrong word most often replaces zero. Insert the following immediately after calculating `right`.

```python
        errors = (truth == 0) & right.logical_not()
        print(torch.bincount(model(b[errors]).argmax(1), minlength=10))
```

In the reference run 16 of the 33 missed zeros became ones. The next most common wrong answer was seven, with eight.

Change the held speaker and rerun the training from scratch. Recompute normalisation too. Report a row per speaker. Six speakers still provide very little evidence about a new population. Draw no conclusions about groups of people from these six voices.

The [next project](/ai/distillation/voice-and-ink/) fixes the held speaker and asks if a teacher seeing handwriting can improve the much smaller model that only hears speech.

<details class="check" markdown="1">
<summary>Repeat the study for all six voices</summary>

In a copy of `spoken.py` change the first line of the reader to `def read_audio(folder, held_name="theo"):` and the condition in `group` to `if (s == held_name) == held`. Keep the default in place for callers in the next lesson. Replace the body of the final `if len(sys.argv) == 2:` with this loop.

```python
        for name in ["george", "jackson", "lucas", "nicolas", "theo", "yweweler"]:
            a, y, b, truth = read_audio(sys.argv[1], name)
            model = fit(a, y, 64, 1)
            correct = model(b).argmax(1) == truth
            print(name, len(y), len(truth), int(correct.sum()))
```

Rerun `python spoken.py fsdd/recordings`. In that order I got 202, 317, 197, 246, 302 and 321 correct. Every line should have 2,250 training and 450 validation examples. Calling the reader inside the loop recomputes each column's mean and scale with the current speaker excluded. Calling `fit` inside the loop gives each split a fresh model. Reusing the previous model would let it remember a person who used to be in training.

The reference 302 is one of six results. A deployment claim based on that voice alone would hide the 197 result. Before drawing conclusions about the cause, inspect per-digit errors and recording conditions. Each change of speaker also changes the training population.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
verify a known frequency and sensitivity to gain
decode mono PCM files and discard the official test takes
hold out one whole voice and normalise from the remaining speakers
fit an audio teacher and inspect mistakes by digit
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import sys
import wave
from pathlib import Path

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F


def features(samples):
    signal = torch.as_tensor(samples, dtype=torch.float32)
    if signal.ndim != 1 or len(signal) < 256 or not signal.abs().max():
        raise ValueError("Expected at least 256 non-silent mono samples")
    signal = signal / signal.abs().max()
    z = torch.stft(signal, 256, 80, window=torch.hann_window(256),
                   center=False, return_complex=True)
    bands = z[1:].abs().square().reshape(16, 8, -1).mean(1).log1p()
    return F.adaptive_avg_pool1d(bands, 6).flatten()


def read_audio(folder):
    rows = []
    for path in sorted(Path(folder).glob("*.wav")):
        digit, speaker, take = path.stem.split("_")
        if int(take) < 5:
            continue
        with wave.open(str(path), "rb") as f:
            assert (f.getnchannels(), f.getframerate(), f.getsampwidth()) == (1, 8000, 2)
            data = np.frombuffer(f.readframes(f.getnframes()), dtype="<i2").copy()
        rows.append((speaker, features(data), int(digit)))

    def group(held):
        chosen = [(v, d) for s, v, d in rows if (s == "theo") == held]
        x, y = zip(*chosen)
        return torch.stack(x), torch.tensor(y)

    a, y = group(False)
    b, truth = group(True)
    assert len(y) == 2250 and len(truth) == 450
    mu, scale = a.mean(0), a.std(0).clamp_min(1e-4)
    return (a - mu) / scale, y, (b - mu) / scale, truth


def fit(x, y, width, seed, guide=None):
    torch.manual_seed(seed)
    model = nn.Sequential(nn.Linear(x.size(1), width), nn.ReLU(), nn.Linear(width, 10))
    opt = torch.optim.AdamW(model.parameters(), lr=0.01)
    for _ in range(80):
        z = model(x)
        loss = F.cross_entropy(z, y)
        if guide is not None:
            loss = 0.5 * loss + 2 * F.kl_div((z / 2).log_softmax(1),
                                             (guide / 2).softmax(1), reduction="batchmean")
        opt.zero_grad()
        loss.backward()
        opt.step()
    return model.eval().requires_grad_(False)


if __name__ == "__main__":
    torch.set_num_threads(1)
    t = torch.arange(8000) / 8000
    sample = torch.sin(2 * torch.pi * 1000 * t)
    x = features(sample).view(16, 6)
    assert int(x.mean(1).argmax()) == 3
    torch.testing.assert_close(features(sample / 2), x.flatten())
    if len(sys.argv) == 2:
        a, y, b, truth = read_audio(sys.argv[1])
        model = fit(a, y, 64, 1)
        right = model(b).argmax(1) == truth
        print(a.shape, b.shape, int(right.sum()))
        print(torch.bincount(truth[right], minlength=10).tolist())
    else:
        print("Tone and gain checks passed. Supply the recordings directory.")
```

</div>
</div>
