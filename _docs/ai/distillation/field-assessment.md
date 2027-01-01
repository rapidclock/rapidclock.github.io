---
title: "Independent Project: The Noisy Device"
description: "Diagnose an unfamiliar failure in real speech, adapt a published method and defend a release under strict teacher, memory, latency and privacy limits."
kind: list
level: Advanced
time: 75 min
lab: llm
requires:
  python: [numpy, torch]
prereqs:
  - /ai/distillation/release-workshop/
  - /ai/distillation/spoken-digits/
  - /ai/abliteration/paired-audit/
next:
  - /ai/capstone/the-model/
---

Your client reads digits into a device. A new electrical component introduces a steady whine. The team has a good recogniser in the office and a smaller one on the device. Both work in quiet rooms. You have one week to decide whether to change the incoming signal, intervene inside the model, train a replacement or pause the rollout.

This is the final independent project for [Model Abliteration](/ai/abliteration/) and [Model Distillation](/ai/distillation/). The starter supplies data, baseline training and instrumentation. You own the explanation, the candidate, the tests and the release decision. Plan 12–18 hours of implementation and review beyond this briefing. A well-supported decision to stop earns full credit.

## Accept the brief

Use the [Free Spoken Digit Dataset](https://github.com/Jakobovski/free-spoken-digit-dataset/tree/26eb9aaf76e81b692f806f9140c2d2777410d7a1) and environment from [spoken digits](/ai/distillation/spoken-digits/). Retain the creators' attribution and [CC BY-SA 4.0 terms](https://creativecommons.org/licenses/by-sa/4.0/). Put [field_trial.py](/assets/labs/llm/field_trial.py) beside [spoken.py](/assets/labs/llm/spoken.py). Work with a clean copy of the pinned recordings. All interference is added in memory.

The client supplies the following contract for this exercise. Freeze it in your release note.

| Resource or gate | Contract |
| --- | --- |
| Training | 300 labelled recordings selected by the starter. Transformations of those recordings are allowed. |
| Teacher | One archived ten-score response per selected recording, 300 responses total. No new teacher queries for your candidate. |
| Storage | At most 6,000 bytes of deployed model and fitted preprocessing numbers together |
| Accuracy | At least 250 clean and 225 noisy correct out of 300 in each condition |
| Regression | For each speaker the clean correct count may fall by at most two relative to the original distilled student |
| Latency | At most 10 ms at the 95th percentile for local single-recording processing, waveform in memory to decision |
| Privacy | No recordings, embeddings or token-level traces sent off the device during inference |

Test the speaker rule before training. Suppose the original student gets 44 of one speaker’s 50 recordings right. A candidate fixes three mistakes and breaks five correct decisions. It now gets 42 right, exactly on the allowed boundary. A count of 41 would fail even if another speaker gained ten. Report the three fixes and five regressions separately. The net count alone hides how many recordings changed. Fifty recordings per speaker also leave much room for luck. We trained the original recipe again from 39 other starting seeds and only 8 of those students passed this rule. So a failed gate alone does not show that a new method hurts a speaker. Train both recipes with several seeds before you explain a loss.

The teacher and the feature normalisation statistics are supplied infrastructure. The starter reconstructs them from the larger training pool so the experiment can be replayed. Teacher evaluation on the client’s development and final recordings is a separate benchmark run by the evaluator. Only its aggregate metrics may be used in the comparison. Once you have saved the 300 selected rows, their labels, teacher responses and normalisation statistics, separate provisioning from student training. Guard your candidate code against reading other labels. Rerunning an archive must not produce a different 300-row sample.

The 6,000-byte allowance covers learned numbers, including any new fitted filter coefficients. Report the separate runtime, working memory and executable size. The service currently costs 0.003 per request. A device answer costs 0.0007, each permitted manual review adds 0.018 and monitoring costs 60 per month. Training costs 900 once. Forecast 120,000 requests monthly for six months. Private audio cannot leave the device for review. State what a local review would require.

## Qualify the instrument

Run `python field_trial.py`. The repeated-symbol check should produce no changes between identical inputs. From a clean experiment directory run the following commands in order.

```bash
python field_trial.py fsdd/recordings --prepare
python field_trial.py fsdd/recordings
```

The first command provisions the study once. It refuses to replace existing files. Keep both outputs together and use only your own trusted files. The second loads frozen weights, reads only development recordings and never runs the optimiser. To verify this boundary, make a copy of the script where the first line of `provision` raises an exception. Repeating the second command must still work.

- `training.pt` holds the selected 300 recording IDs, normalised features, labels, archived teacher scores, means and scales. Load it with `torch.load("training.pt", map_location="cpu", weights_only=True)`. For waveform augmentation use only the files named by `ids`, appending `.wav`. Never pass filenames to the student as features.
- `baselines.pt` belongs to the independent evaluator. It holds the frozen parameters of all three comparison models. Your candidate training code receives only the training archive and permitted waveforms.

Use these partitions instead of the earlier held-speaker split.

- Takes 5–44 supply 2,400 recordings to the teacher. The starter chooses 300 for each student.
- Takes 45–49 supply 300 development recordings, with 50 per speaker.
- Takes 0–4 remain sealed for the final run. This follows the dataset's designated test split.

Every evaluation utterance gets one noisy counterpart. The added sinusoid has frequency 1,000 Hz and peak amplitude one tenth of that recording's peak. This models one controlled disturbance. A microphone in the field can also clip, change gain or pick up multiple sources. These results concern familiar speakers making different recordings. They cannot establish performance on a new population.

Inspect the baseline output. The reference CPU run gives the following counts. If your output differs, record your own results and reconcile split counts before investigating prediction differences.

| Model | Payload bytes | Clean | Noisy | Fixed by noise | Broken by noise | Changed prediction |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Teacher | 28,200 | 286 | 60 | 4 | 230 | 243 |
| Labels | 5,944 | 253 | 56 | 4 | 201 | 241 |
| Distilled | 5,944 | 259 | 64 | 4 | 199 | 235 |

Why do 235 changes produce only 203 transitions between correct and wrong? Why is the 56-byte margin relevant even to a candidate that changes no model weights? Write your answers before opening the check.

<details class="check" markdown="1">
<summary>Reconcile the accounting</summary>

An answer can change from one wrong digit to another. For the student 235 − 4 − 199 = 32 changes do exactly that. The model contains 1,294 float32 parameters. Add 96 means and 96 standard deviations to reach 5,944 bytes. Fourteen more float32 values would use all the remaining space. A new table of 96 learned offsets would exceed it.

</details>

## Investigation 1. Locate the failure

Write two explanations before examining individual bands. One might involve a localised change in the input. Another might involve the normalisation of the entire recording. Design an experiment where the two predict different measurements. Retain the same utterances and record changes in both directions.

Use at least one intervention at the input and one inside the student. For each include an unchanged pass, a matched control, a restoration check and a measure of collateral loss on clean speech. Write down the exact module and position where you intervene. Show a result that could have falsified your preferred explanation.

<details class="check" markdown="1">
<summary>Open only after recording an independent diagnostic</summary>

In a copy of the starter, insert this diagnostic inside the loop in `evaluate`, immediately after the call to `report`. The guard restricts it to the original distilled student on development data, even if you change the order of the models. The grouped features have shape (300, 16, 6).

```python
        if label == "student" and not final:
            for bands in ([3], [4], [3, 4], [10, 11]):
                patch = b.view(-1, 16, 6).clone()
                patch[:, bands] = a.view(-1, 16, 6)[:, bands]
                recovered = model(patch.flatten(1)).argmax(1)
                patch[:, bands] = 0
                blanked = model(patch.flatten(1)).argmax(1)
                print(bands, int((recovered == truth).sum()), int((blanked == truth).sum()))
```

Replacing bands three and four with their clean counterparts raised the correct answers from 64 to 257 in our run. Replacing bands ten and eleven left them at 64. Setting bands three and four to zero in the **standardised** representation gave 230. Why might a tone falling at the end of band three also affect band four? Inspect the tapered frequency window in the [signal lab](/ai/distillation/spoken-digits/).

A paired clean donor is an experimental instrument. The live service cannot retrieve the original clean version of an incoming utterance. Apply the same blanking rule to clean speech too. In the reference run it left 230 clean successes and lost nine for one speaker, failing two gates. A system that uses the test condition label to decide has received extra information.

</details>

## Investigation 2. Build competing remedies

Compare an inexpensive signal-processing rule, a model intervention and a student trained with the archived targets. Keep the original label-only baseline. Use the same training recordings, template for scoring and timing boundary. If you augment waveforms, record which teacher response belongs to each new row and defend reusing that target.

Select **one unfamiliar research paper** on robustness, feature editing or teacher supervision. Read the methods before looking at an implementation. Identify one falsifiable claim, translate a key operation into a small unit test, reproduce a reported comparison at an affordable scale and list all deviations. Change one assumption to propose an improvement. Use a fresh development condition, such as a different tone, to see whether the improvement generalises. Keep the fixed client test unchanged.

For every attempt record the seed, code revision, data identifiers, target source, configuration, training time, payload and both quality counts. Keep failed candidates. Identify one candidate that looks better under an aggregate metric and explain the result by speaker or digit. If no such reversal occurs, give the comparisons you checked.

## Investigation 3. Make a decision another person can rerun

Freeze the candidate before running `python field_trial.py fsdd/recordings --final` on your extended driver. The supplied driver scores only the baselines until you add your candidate. Load your saved candidate separately inside `evaluate` and invoke `report` on it. Run training in a separate program before this step. Keep a common reporting function. Fit nothing on this run. Record paired losses per speaker, then rerun the chosen artifact through the real input path for latency. The starter precomputes features, so timing the classifier alone cannot establish the client latency gate.

Keep two comparisons separate. The starter’s `fixed` and `broke` describe what adding noise does to **one model**. The regression gate compares **two models on the same clean recordings**. Save the original student’s clean predictions before scoring the candidate. Pair by recording ID in the evaluator, outside the model. For each speaker verify that original correct plus fixes minus regressions equals candidate correct. Shuffling the file order must leave the result unchanged after joining by ID.

For a waveform repair, branch inside `load` after constructing each raw signal and its noisy copy, before `features`. Keep the untouched pair for the baselines. Run the same candidate function separately on each signal without giving it the condition, filename or other member of the pair. Include any extra fitted preprocessing values in the payload printed by `report`. The starter counts only the model state and the original means and scales.

Estimate how often you can afford review. Determine whether paying back training within six months is possible. Rehearse [rollback](/ai/distillation/canary-release/) with an intentionally failed version. State who can stop the deployment, what they see and which version takes over.

<details class="check" markdown="1">
<summary>Check the economics independently</summary>

With no referrals the variable saving is 120,000 × 0.0023 = 276 per month. Monitoring leaves 216. Repaying 900 in six months needs 150 per month. That leaves 66 for reviews, at most 3,666 whole reviews per month, about 3.06%. At 4% the 4,800 reviews cost 86.40. The remaining 129.60 falls short. A gate on the fraction correct cannot tell you the actual referral rate.

If the local review process cannot meet the privacy rule, a favourable calculation still cannot authorise it.

</details>

## Defend the result

Give a colleague the following files. A solo learner should try the same handover in a new folder a day later, using only the submitted instructions.

| Evidence | A reviewer must be able to do this |
| --- | --- |
| Run manifest and permitted data recipe | Recreate the split and check that exactly 300 teacher rows crossed the boundary |
| Experiment log and paper note | Identify the competing explanations, recreate one intervention and challenge the claimed improvement |
| Candidate and tests | Load it without teacher access, corrupt one input and verify the expected fallback |
| Per-example decisions and timing method | Recompute the overall and worst-speaker gates, payload and end-to-end percentile |
| One-page decision | Recover the budget, uncertainties, stop conditions and rollback owner without reading the training code |

The project is complete when another engineer can reproduce the decision, point to a rejected alternative and change one limit without retraining. If the implementation uses sealed labels, an unavailable input or a second unrecorded teacher call, return to the experiment design. If the work is sound and no model passes, submit a hold decision with the cheapest experiment that could change it.

## Worked solution for independent review

Keep your own submission and prediction before opening the answer. A different remedy or a decision to stop can satisfy the brief. Compare how the evidence supports each decision. The example below leaves the starter unchanged and keeps the solution in a second file.

<details class="check" markdown="1">
<summary>1. Reproduce the investigation and locate the failure</summary>

Save [field_solution.py](/assets/labs/llm/field_solution.py) beside `spoken.py`, `field_trial.py` and the two archives from `--prepare`. Use your own local files. Run the following from the same folder.

```bash
python field_solution.py
python field_solution.py --train
python field_solution.py fsdd/recordings
```

The first command checks that the mask changes only twelve entries of an all-ones row, that a known second tone survives the filter and that silence triggers a request to record again. The second trains one challenger from `training.pt`. It needs no recordings or teacher checkpoint. The third compares candidates on development data, once at 1,000 Hz and once at 1,250 Hz. It writes a local decision file per frequency. The files open in exclusive mode. Move previous results into a separate run folder before repeating a step.

Before reading the data, verify which twelve inputs the mask affects. Save this separate check as `test_bands.py` beside the solution. Run `python test_bands.py`. It needs no archive. A passing run prints the two affected band numbers. If your code removes twelve entries starting one position too late, a count alone would still pass.

```python
import torch
from field_solution import mask

if __name__ == "__main__":
    source = torch.ones(1, 96)
    changed = mask(source).reshape(16, 6)
    expected = torch.ones(16, 6)
    expected[3:5] = 0
    torch.testing.assert_close(changed, expected)
    assert source.min().item() == 1
    print(torch.where(changed.sum(1) == 0)[0].tolist())  # [3, 4]
```

**Competing explanations.** If the main problem is a narrow tone, replacing a small group of features should recover most decisions. If normalisation has damaged the whole word, a local replacement may recover very few. The earlier clean-donor test raised the correct answers from 64 to 257 with bands 3 and 4. With bands 10 and 11 they stayed at 64. The 1,000 Hz tone sits at bin 32. Tapering a finite window spreads some energy into its neighbours, including bin 33 in the next group.

**Inside the network.** Follow `edit`. The first layer reads 96 columns. Band 3 starts at column 18 and band 4 ends at 29. Zero just those columns in a copy of the first layer's weights. All twelve hidden units now ignore those measurements. The bias is untouched. Giving the original network zeros at those inputs should produce the same scores. The program checks this equivalence, edits two distant bands as a control and checks the untouched network again.

| Development candidate | Clean | Noisy at 1,000 Hz | What the comparison tests |
| --- | ---: | ---: | --- |
| Label student | 253 | 56 | Performance without the teacher |
| Original distilled student | 259 | 64 | Starting point |
| Ignore bands 3 and 4 | 230 | 230 | Whether those columns carry the disturbance |
| Ignore bands 10 and 11 | 236 | 66 | Whether dropping any twelve columns helps |
| Train with masked copies | 255 | 77 | Whether the student learns to cope with missing bands |
| Remove the tone before computing features | 259 | 259 | Whether the useful content in those bands can be retained |

The targeted edit improves the sum of clean and noisy successes from 323 to 460. Yet clean performance falls below 250. For speaker `nicolas` it falls from 43 to 34. A check of the combined count would reward a broken candidate.

</details>

<details class="check" markdown="1">
<summary>2. Compare a research idea with an input repair</summary>

For a paper note, consider the frequency masking operation in [SpecAugment, Section 2](https://arxiv.org/abs/1904.08779). A useful prediction for this device is that exposure to missing frequency bands during training will help on noisy words. Hold the student, seed, labels, optimiser and number of updates fixed. Compare ordinary training with training that adds a masked copy of every row.

Look at `train_candidate`. Every original row occurs first, followed by the masked block in the same order. So rows 7 and 307 use the same label and archived teacher scores. `repeat(2, 1)` repeats the whole score table in that order. The working assumption is that the spoken digit has not changed. If removing a band destroys the only distinguishing sound, the target may be impossible to predict from that copy.

This small adaptation uses fixed adjacent bands, standardised pooled inputs, a digit classifier and a doubled batch. The paper studies speech recognition with randomly chosen masks and other augmentations. Here the noisy count rises from 64 to 77, far below 225. To control for the larger batch, replace `mask(data["x"])` with `data["x"]` in a new run. Duplicating every row equally should leave the mean training signal unchanged apart from numerical variation. For a closer reproduction, vary mask location as in the paper and compare on a matching speech task. Record these differences with your result.

**Alternative.** Instead of discarding an entire band, subtract only the repeated sound. Read `remove_tone` in three steps. Generate two versions of the expected tone starting a quarter cycle apart. Fit how much of each is present in this single waveform. Subtract their combined contribution and pass the remaining waveform through the original feature extractor. Two starting points let us handle a tone that begins partway through a cycle. The two fitted amounts are temporary per-request values. The device stores no new learned table. The filter runs on every recording, even a clean one.

Try to falsify this explanation. In `evaluate` the second development run generates 1,250 Hz interference while the repair still removes 1,000 Hz. Clean stays at 259 and noisy falls to 51. This candidate depends on knowing the frequency. A follow-up could select among a few measured frequencies using only the incoming audio. Freeze that selection rule and test on new recordings, including clean speech that naturally contains a strong tone.

</details>

<details class="check" markdown="1">
<summary>3. Check the frozen decision and write the release note</summary>

Choose the fixed 1,000 Hz input repair with the original distilled checkpoint for the stated contract. Save the script revision, checkpoint identity, seed, training log and development files. Once frozen, run `python field_solution.py fsdd/recordings --final`. This path never trains, loads no masked challenger and evaluates only the specified disturbance. The baseline driver is still available separately.

In the reference run, `report` printed 5,944 bytes, 258 clean and 258 noisy successes. The per-speaker clean counts in printed order were 43, 42, 45, 40, 47 and 41. All six speakers had zero clean fixes and zero clean losses against the original. The second pass visits files in reverse order and looks up predictions by recording ID. A positional comparison would silently pair different people.

Open `decisions-final-1000.csv` locally. Count matches between `truth` and each prediction column. For regressions count rows where `original_clean` equals the label and `clean` differs. Reverse the conditions for fixes. To check the timing, sort each of the last two columns numerically and read the 285th duration. The reference CPU took about 0.53 ms clean and 0.51 ms noisy at that percentile. Each timed call starts with one waveform in memory and ends with the digit. File reading, simulated interference and logging are outside that boundary.

**Example decision.** Pass the specified offline study. Keep the live rollout on hold pending measurements on the actual device. Confirm how stable the electrical frequency is, record peak working memory and runtime size, and exercise the privacy boundary with an outbound recorder. The local evaluator writes identifiers for auditing. Deploy only the signal repair, preprocessing numbers and student. Keep the evaluator, archives and logs off the serving path.

**Rollback rehearsal.** Replay the failed band edit as a shadow version. Its clean count of 230 must stop promotion. Require the release owner to restore the approved local bundle, including the previous preprocessing, and replay a known clean fixture. Treat silence or an invalid waveform as a request to record again. If local retry or authorised on-device review is unavailable, stop the transaction. Sending audio away would violate the contract. Recompute payback from the observed local review rate using the earlier 3,666-review limit. That limit includes 900 for training. This repair trains nothing, so if the student is already paid for, the device still saves money below 12,000 reviews a month.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
reserve official test recordings and pair the other evaluation utterances with noisy copies
fit preprocessing on training data and provision 300 teacher responses
measure fixed baselines with identical pairs and per-speaker counts
extend the driver independently and defend one frozen decision
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import sys
import wave
from pathlib import Path

import numpy as np
import torch
from torch.nn import functional as F

from spoken import features, fit


def load(folder, part):
    rows = []
    for path in sorted(Path(folder).glob("*.wav")):
        digit, speaker, index = path.stem.split("_")
        take = int(index)
        split = "learn" if 5 <= take < 45 else ("final" if take < 5 else "dev")
        if split != part:
            continue
        with wave.open(str(path), "rb") as f:
            assert (f.getnchannels(), f.getframerate(), f.getsampwidth()) == (1, 8000, 2)
            raw = np.frombuffer(f.readframes(f.getnframes()), dtype="<i2").copy()
        signal = torch.tensor(raw, dtype=torch.float32)
        clean = features(signal)
        noisy = None
        if part != "learn":
            tone = torch.sin(2 * torch.pi * 1000 * torch.arange(len(signal)) / 8000)
            noisy = features(signal + 0.1 * signal.abs().max() * tone)
        rows.append((clean, noisy, int(digit), speaker, path.stem))
    assert len(rows) == (2400 if part == "learn" else 300)
    x, noise, y, names, ids = zip(*rows)
    assert len(set(ids)) == len(ids)
    if part == "learn":
        return torch.stack(x), torch.tensor(y), ids
    return torch.stack(x), torch.stack(noise), torch.tensor(y), names


def provision(folder):
    x, y, names = load(folder, "learn")
    mu, sigma = x.mean(0), x.std(0).clamp_min(1e-4)
    x = (x - mu) / sigma
    ids = torch.randperm(len(y), generator=torch.Generator().manual_seed(12))[:300]
    teacher = fit(x, y, 64, 1)
    guide = teacher(x[ids])
    archive = dict(mu=mu, sigma=sigma, x=x[ids], y=y[ids], guide=guide,
                   ids=[names[i] for i in ids.tolist()])
    models = {"teacher": teacher, "labels": fit(x[ids], y[ids], 12, 1),
              "student": fit(x[ids], y[ids], 12, 1, guide)}
    with Path("training.pt").open("xb") as f:
        torch.save(archive, f)
    with Path("baselines.pt").open("xb") as f:
        torch.save({k: v.state_dict() for k, v in models.items()}, f)


def evaluate(folder, final):
    data = torch.load("training.pt", map_location="cpu", weights_only=True)
    models = torch.load("baselines.pt", map_location="cpu", weights_only=True)
    a, b, truth, names = load(folder, "final" if final else "dev")
    a, b = [(v - data["mu"]) / data["sigma"] for v in (a, b)]
    for label, state in models.items():
        width = 64 if label == "teacher" else 12
        model = torch.nn.Sequential(torch.nn.Linear(96, width), torch.nn.ReLU(),
                                    torch.nn.Linear(width, 10))
        model.load_state_dict(state)
        print(label)
        report(model.eval().requires_grad_(False), a, b, truth, names)


def report(model, clean, noisy, truth, speakers):
    first, second = [model(t).argmax(1) for t in (clean, noisy)]
    old, new = first == truth, second == truth
    fixes = int((~old & new).sum())
    breaks = int((old & ~new).sum())
    assert int(new.sum() - old.sum()) == fixes - breaks
    payload = sum(t.numel() * t.element_size() for t in model.state_dict().values())
    print("bytes", payload + 2 * 96 * 4, "correct", int(old.sum()), int(new.sum()),
          "fixed", fixes, "broke", breaks, "flips", int((first != second).sum()))
    for name in sorted(set(speakers)):
        mask = torch.tensor([s == name for s in speakers])
        print(name, int(old[mask].sum()), int(new[mask].sum()), int(mask.sum()))


if __name__ == "__main__":
    torch.set_num_threads(1)
    if len(sys.argv) == 1:
        y = torch.arange(300) % 10
        x = F.one_hot(y, 96).float()
        report(fit(x, y, 12, 1), x, x, y, ["fixture"] * len(y))
    elif "--prepare" in sys.argv:
        if "--final" in sys.argv:
            raise ValueError("Provision before evaluation")
        provision(sys.argv[1])
    else:
        evaluate(sys.argv[1], "--final" in sys.argv)
```

</div>
</div>
