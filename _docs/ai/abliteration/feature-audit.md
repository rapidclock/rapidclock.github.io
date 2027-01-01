---
title: "Workshop: Did the Feature Cause the Change?"
description: "Train a sparse autoencoder on a pretrained block. Separate the effect of losing a feature from the error made by rebuilding the activation."
kind: list
level: Advanced
time: 50 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/abliteration/returning-signal/
  - /ai/images/pytorch/
next:
  - /ai/abliteration/reproducing-superposition/
---

A team selects the hidden unit with the largest absolute difference in average strength between singular and plural nouns. They remove it from a reconstruction of the blank's activation and the model loses a correct pair. They call it “the singular neuron”. You have time for two more runs. What would you ask for?

Reuse [agreement.py](/assets/labs/llm/agreement.py), [erase.py](/assets/labs/llm/erase.py) and the [small pretrained model](/ai/abliteration/pretrained-model/). Save [dictionary.py](/assets/labs/llm/dictionary.py) alongside them. Run `python dictionary.py` on four artificial patterns before trying `python dictionary.py --local`.

## Why invent extra units?

A single number inside a model can respond to unrelated patterns. This is called **polysemanticity**. If an activation has room for 128 coordinates, a network can still represent many more patterns by sharing those coordinates. This is one form of [superposition](/ai/frontier/interpretability-and-safety/). It works best when only a few patterns are needed together.

Consider a hidden row with two entries. A billing signal contributes (1, 0), an access signal contributes (0, 1) and a third feature contributes (1, 1). Seeing (1, 1) could mean the third feature alone or the first two together. A preference for fewer active features picks the third explanation. Is it necessarily true?

A **sparse autoencoder** learns a dictionary of possible contributions. An encoder reads an activation and assigns a nonnegative strength to each dictionary entry. A decoder adds up the entries multiplied by their strengths. We reward a close reconstruction and charge for active strengths. The ambiguity above remains. Finding a compact explanation is the start of an investigation.

## Train on activations, without noun labels

Use exactly the original 24 development sentences with “here”. Read the blank after block 0, subtract the average development row and train only the sparse autoencoder. The model stays frozen. With 256 entries and just 24 training rows we have deliberately made it easy to memorise. Our job is to catch an overconfident interpretation.

Draw the shapes. The encoder takes 128 numbers to 256. A ReLU replaces negative values by zero. Each decoder row is a 128-number contribution, also called an atom. The product of a 24 by 256 table and a 256 by 128 table must reconstruct 24 rows.

Why constrain the length of each atom? Try doubling a decoder row and halving the corresponding code value. The output remains identical. The charge for that value halves. The model can cheat unless we control the scale.

<details class="check" markdown="1">
<summary>Implement the two costs and control the scale</summary>

```python
def train(h: torch.Tensor, width: int, penalty: float, seed: int):
    torch.manual_seed(seed)
    centre = h.mean(0)
    x = h - centre
    encoder = nn.Linear(x.shape[1], width)
    atoms = nn.Parameter(torch.randn(width, x.shape[1]))
    opt = torch.optim.Adam([*encoder.parameters(), atoms], lr=0.01)
    for _ in range(400):
        code = F.relu(encoder(x))
        reconstruction = code @ F.normalize(atoms, dim=1)
        loss = (reconstruction - x).square().sum(1) + penalty * code.sum(1)
        opt.zero_grad()
        loss.mean().backward()
        opt.step()
    return centre, encoder.requires_grad_(False), F.normalize(atoms.detach(), dim=1)
```

We normalise each decoder row on every forward pass. The sum of the positive strengths is an L1 penalty, a price for using the dictionary. A higher price can switch off many units. A unit that never activates on this training set is called dead on this set. It might fire on a different distribution.

</details>

## Choose a candidate before testing

Compute each unit's average strength on the singular development rows and on the plural rows. Choose the largest absolute difference. This is the first use of the labels for feature selection. An absolute difference could prefer either form. Inspect its sign before naming the unit.

Evaluate on different nouns with “on the road”. Count the average number of active units. Compare the length of the reconstruction error over the whole batch with the length of the centred batch itself. A value of one would be as much error as simply returning the training centre for every test row.

| Penalty | Selected index | Dead on training | Average active on test | Relative error |
| --- | ---: | ---: | ---: | ---: |
| 0 | 168 | 0 | 108.6 | 0.987 |
| 0.1 | 62 | 92 | 74.5 | 0.835 |
| 1 | 114 | 216 | 53.0 | 0.861 |

These are reference values for seed 1 on one CPU. Training amplifies rounding, so on another processor the dead counts can move by one or two, a barely active unit can fall silent and near ties further down can swap places. Even the best of these reconstructions leaves a large error. How can 53 entries be active on average when only 40 ever fired during training at penalty one? Check which dataset each count describes. At least 13 of the 53 active entries on average must come from the 216 that were quiet on the training rows. “Dead” here describes only what we observed in one sample.

## Separate the two interventions

Before making an intervention, print the signed difference and the number of nonzero activations in each group.

```python
        print(float(gap[j]), int((codes[::2, j] > 0).sum()), int((codes[1::2, j] > 0).sum()))
```

At penalty 0.1 the selected unit fired on one of twelve singular examples and two of twelve plurals. Mean strengths were about 0.00015 and 0.35658 respectively. The gap was **negative**. The team's “singular neuron” label was premature. Two strong responses can dominate a mean. Inspect the words that triggered them before naming the feature.

The original activation is the reconstruction plus whatever the dictionary missed. Suppose the original is (4, 2), the reconstruction (3, 2) and the chosen contribution (0, 1). Compute all four possible rows.

| Experiment | Row | What changed? |
| --- | --- | --- |
| Original | (4, 2) | Nothing |
| Rebuilt | (3, 2) | Discarded the error |
| Drop | (3, 1) | Discarded error and contribution |
| Keep error | (4, 1) | Subtracted only the contribution |

To estimate an effect inside the reconstructed model compare Drop with Rebuilt. To estimate the effect of subtracting that vector from the actual model compare Keep error with Original. A nonlinear next block can respond differently in the two settings.

{% include drill.html id="dictionary-control" %}

Write the four replacement expressions before looking at `inspect` below. Use the same rows, fitted encoder and hook location each time. Compare pair accuracy and changes to the unrestricted top word separately.

<details class="check" markdown="1">
<summary>Interpret the 0.1 run</summary>

Original gets 10 pairs right. Rebuilt gets 11 and changes five top words. Drop gets 10 and changes four top words relative to Original. Keep error gets 10 and changes no top words. A loss of one pair inside the reconstruction has not established a loss of one pair in the original network.

Even matching counts can hide swaps. Save the prediction vectors and compare them element by element. A stable winning word can conceal a large change to its lead. Bring back the continuous gap from [the head experiment](/ai/abliteration/attention-heads/) too.

</details>

## Try to earn a feature name

1. Refit with seeds 2 and 3. Should you compare unit 62 across all the dictionaries?
2. Read the five highest scoring inputs and five counterexamples using a new frame. Could the unit be responding to the last letter or to particular words?
3. Hold nouns fixed and change only the frame. Then hold the frame fixed and change only the nouns. Which change hurts reconstruction more?

<details class="check" markdown="1">
<summary>Design a defensible replication</summary>

Unit numbers can permute between fits. Match by activation patterns on a separate alignment set, then check those matches on new examples. Keep a record of unmatched units. One dictionary can split one pattern over several entries. Matching the best of hundreds of units on the eventual test would bias the result.

For the third question add two test batches, `batch(tok, "the {} [MASK] here .")[24:]` and `batch(tok, "the {} [MASK] on the road .")[:24]`. Reuse the same centre and dictionary. Score both against their own unedited baselines. Because the original experiment changed both factors, that first table alone cannot tell you which one caused the failure.

A study intended to support a general claim needs far more diverse activations, held-out contexts, stable feature matches and evidence from interventions. Document a failure to find a reliable feature as carefully as a success.

</details>

**Hint.** Refit once per seed. Use the selected unit from that fit for all three comparisons. Sort the new activations without selecting a new unit.

<details class="check" markdown="1">
<summary>Reproduce a feature report and look for counterexamples</summary>

Try this inside `inspect` in a scratch copy, immediately after `_, h = run(model, x[:24], lambda v: v)` and **outside** the penalty loop. The three evaluation batches change nouns only, frame only, then both with a new suffix.

```python
    for seed in (1, 2, 3):
        c, encoder, atoms = train(h[0], 256, 0.1, seed)
        codes = F.relu(encoder(h[0] - c))
        gap = codes[::2].mean(0) - codes[1::2].mean(0)
        j = int(gap.abs().argmax())
        print("seed and selected unit", seed, j)
        for rows in (x[24:], batch(tok, "the {} [MASK] on the road .")[:24],
                     batch(tok, "the {} [MASK] still here .")[24:]):
            v = run(model, rows, lambda t: t)[1][0]
            code = F.relu(encoder(v - c))
            print(float((c + code @ atoms - v).norm() / (v - c).norm()))
        strength = code[:, j]
        for k in strength.argsort(descending=True):
            print(tok.convert_ids_to_tokens(int(rows[k, 2])), float(strength[k]))
```

I get indices 62, 124 and 20. With only the nouns changed the relative errors are 0.797, 0.793 and 0.806. With only the frame changed they are 0.725, 0.714 and 0.729. By this ratio changing nouns hurts more in every run. The error itself says the opposite. Its length is about 17 for the new nouns and 18 for the new frame with each seed. The new frame lies farther from the training centre, 24.6 against 21.5 for the whole batch, so its ratio divides by more. Print both lengths before you rank two changes. For comparison, scoring the original training rows gives about 0.028 for seed 1.

For “still here” the top five for seed 1 are teachers, students, teacher, players and student. Five challenges to a simple “ends in s” interpretation are teacher and student firing strongly, flowers and ships scoring zero and friends scoring only 0.075. The seed-2 selection never fires on this batch. A common index or a confident feature name would conceal these failures.

To check the four interventions, form `rebuilt = c + test_code @ atoms` and `part = test_code[:, j:j+1] * atoms[j]`. Keep the singleton column to multiply each row by its own strength. Supply `v`, `rebuilt`, `rebuilt - part` and `v - part` in order. Save `z[:, verbs[0]] - z[:, verbs[1]]` and `z.argmax(1)` for each. Compare rows 3 against 2 and 4 against 1 of this experiment list. The first comparison measures the effect inside a lossy reconstruction.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
train a dictionary on frozen development activations
select a unit using development labels
measure sparsity and reconstruction on shifted data
remove the contribution with and without reconstruction error
compare each edit with its own control
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import sys

import torch
from torch import nn
from torch.nn import functional as F

from agreement import batch, load, report
from erase import run


def train(h: torch.Tensor, width: int, penalty: float, seed: int):
    torch.manual_seed(seed)
    centre = h.mean(0)
    x = h - centre
    encoder = nn.Linear(x.shape[1], width)
    atoms = nn.Parameter(torch.randn(width, x.shape[1]))
    opt = torch.optim.Adam([*encoder.parameters(), atoms], lr=0.01)
    for _ in range(400):
        code = F.relu(encoder(x))
        reconstruction = code @ F.normalize(atoms, dim=1)
        loss = (reconstruction - x).square().sum(1) + penalty * code.sum(1)
        opt.zero_grad()
        loss.mean().backward()
        opt.step()
    return centre, encoder.requires_grad_(False), F.normalize(atoms.detach(), dim=1)


def inspect(tok, model) -> None:
    x = batch(tok, "the {} [MASK] here .")
    _, h = run(model, x[:24], lambda v: v)
    test = batch(tok, "the {} [MASK] on the road .")[24:]
    base, hidden = run(model, test, lambda v: v)
    verbs = [tok.vocab[w] for w in ("is", "are")]
    for penalty in [0., 0.1, 1.]:
        c, encoder, atoms = train(h[0], 256, penalty, 1)
        codes = F.relu(encoder(h[0] - c))
        gap = codes[::2].mean(0) - codes[1::2].mean(0)
        j = int(gap.abs().argmax())
        v = hidden[0]
        test_code = F.relu(encoder(v - c))
        rebuilt = c + test_code @ atoms
        contribution = test_code[:, j:j + 1] * atoms[j]
        relative = (rebuilt - v).norm() / (v - c).norm()
        print(penalty, j, int((codes.max(0).values == 0).sum()),
              round(float((test_code > 0).float().sum(1).mean()), 1), round(float(relative), 3))
        for name, replacement in [("original", v), ("rebuilt", rebuilt),
                                  ("drop", rebuilt - contribution), ("keep_error", v - contribution)]:
            z, _ = run(model, test, lambda _: replacement)
            print(name, report(z[:, verbs]), int((z.argmax(1) != base.argmax(1)).sum()))


if __name__ == "__main__":
    torch.set_num_threads(1)
    if "--local" in sys.argv:
        inspect(*load())
    else:
        x = torch.eye(4).repeat(3, 1)
        centre, enc, atoms = train(x, 16, 0.1, 1)
        built = centre + F.relu(enc(x - centre)) @ atoms
        assert (built - x).norm() < (x - centre).norm()
        torch.testing.assert_close(atoms.norm(dim=1), torch.ones(16))
        print("Dictionary rehearsal passed. Use --local for BERT.")
```

</div>
</div>
