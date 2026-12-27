---
title: "Synthetic Data Engineering"
description: "Build and verify a corpus, train five small transformers per seed and find a missing skill that survives a perfect accuracy check."
level: Advanced
time: 75 min
lab: llm
requires:
  python: [torch, numpy]
prereqs:
  - /ai/llms/training-data/
  - /ai/llms/model-pre-training/
next:
  - /ai/llms/evaluating-llms/
  - /ai/capstone/the-data/
  - /ai/distillation/auditing-a-corpus/
papers:
  - eldan-2023
  - finke-2025
  - lee-2025
---

## The problem

A fictional weather service uses eight sensor codes. Codes 0 and 1 mean `ice`. Everything from 2 through 7 means `dry`. A software migration lost every report with code 1. A colleague generates 32 new reports and volunteers to verify them. You receive 28 reports, all correct.

Open the file. Find a single report that teaches the model what to print after `E 1` and a space. There isn't one. The generator made exactly the mistake you wanted the model to overcome. The verifier removed every trace of it.

How do you build a corpus that teaches the missing case, check that it transfers to new sites and decide whether generating text was worth the cost?

## Building the idea

**What changed since [the optimiser experiment](/ai/llms/training-dynamics/)?** We keep the [Lab 3 decoder and packing rules](/ai/llms/model-pre-training/#lab-3-can-you-trust-a-packed-batch) and start each model with fresh parameters. We replace the earlier `east reports fog.` examples with a fictional sensor archive. A digit here is a category code. Later, in the Chicago workshop, a signed number is a temperature measurement. The two tasks need different rules.

Follow one record throughout this page. A **writer** proposes `E 1 dry`. A **verifier** checks that claim against the sensor specification. A **student** is the decoder trained on the resulting corpus. Their three scores answer different questions. Did the writer propose a true fact? Did the verifier keep the right examples? Did the student learn to handle the same reading at a site it never saw? The original four failed generations are valuable evidence even if none is fit to train on.

### Step 1: Choose the missing experience

**Synthetic data** is material you generate with a program, a model or both. Imagine three ways to extend a weather archive.

| Missing experience | What to generate | What could go wrong |
| --- | --- | --- |
| A rare combination of known facts | Simulate a sensor reading and compute the label from a specification | A wrong specification makes every answer consistently wrong |
| A familiar fact in unfamiliar language | Give a writer a source record and ask for a bulletin, a table and a short note | A rewrite can quietly change units or omit a warning |
| Explanations that connect scattered facts | Retrieve permitted source passages and generate a short worked example with references | A plausible conclusion can depend on an unsupported step |

Start with the cheapest method whose answers you can check. Here a rule can write the entire document. Using a large model for the sensor code buys nothing. For a bulletin, let a program own the quantities and ask a model to vary the wording. For open-ended explanations, budget human review before promising a corpus size.

Our decoder reads the whole document `E 1 ice`. It must predict the site, spaces, number, label and end marker. That is **pre-training**. If you supply the prefix and charge loss only on the answer, you have changed the objective. If you also have the teacher's probability distribution, you can train against that richer signal through [distillation](/ai/distillation/). Record both how the data was made and which tokens count.

### Step 2: Design the exam before writing the first prompt

Draw a grid with four sites down the side and eight readings across. One cell is one underlying fact. A paraphrase and a translation of that fact belong to the same **family**. Which unit should be new on the exam?

For this exercise, reserve entire sites. A to D supply the old archive. E to H supply new training material. I to L are validation. M to P are for a final check. Only E to H enter the candidate generator. We separately construct the held-out reports from the specification. The reading rule is shared. This measures transfer to unfamiliar site letters. To test new rules you would have to reserve whole rule systems.

For a real archive, cluster by original source, including mirrored pages and revisions, before splitting. A useful identity is a parent record plus its time and version. Propagate its split to every descendant, including translations, prompts, retrieved passages and retries. Build the generation retrieval index from training sources alone. Keep validation and test examples out of prompt demonstrations, vocabulary training and filter development. Compare generated material against protected evaluation content again before packing. A teacher may have encountered a public exam during its own training. Record that uncertainty and include fresh independently authored cases.

Write two acceptance tests before you generate.

1. **Data test.** Every site and reading combination intended for training has a verified answer. Count unique keys after deduplication. A single wrong retained label fails.
2. **Model test.** On unfamiliar sites, require the average loss for reading 1 and for other readings each to stay below 0.7 nats in both field orders for every training seed. This illustrative threshold is close to the cost of guessing between the two label initials. In service you would set it from an operational error budget and measure actual missed warnings too.

### Step 3: Preserve the unsuccessful attempts

The generator uses `n == 0` where the specification says `n < 2`. Both rules agree on seven readings out of eight. At four sites that gives 28 correct and four wrong. A report-level pass rate of 87.5% hides a pass rate of zero on the one missing case.

Keep a **provenance** record, the history of how a document came to exist. Here is one minimal pair of attempts. Keep this ledger separate from the text used to train the model.

```text
attempt   family    split   writer      text       verifier   result       replaces
e1-a      E/1       train   rule-v1     E 1 dry    spec-v2    wrong        -
e1-b      E/1       train   spec-v2     E 1 ice    spec-v2    corrected    e1-a
```

The correction is produced by the same specification that accepts it. We trust that specification by construction. In deployment test it against independent reference cases, including boundary values, and sample corrected rows for review. An acceptance rate of 100% against the writer's own rule tells you only that the implementations agree.

For a model writer, keep the approved source identifier and licence, model revision and usage terms, template version, retrieval snapshot and source IDs, language, sampling settings, seed where supported, output digest, reviewer, rejection reason, cost and token counts. Retain raw responses only where permitted, with controlled access and deletion dates. A seed alone may fail to reproduce a hosted response. Keep enough lineage to remove descendants when a source is withdrawn and to identify affected training shards and checkpoints.

### Step 4: Give a model writer room to vary the right things

Suppose we now want bulletins. First choose a cell from a plan covering readings, sites, languages and formats. Asking a model to “write 1,000 diverse reports” lets the writer decide the frequency of rare cases. Make that decision yourself. For the selected cell, use a prompt like this with approved, fictional data.

```text
Source record  E | reading 1 | ice | 06:00 UTC
Write a one-sentence bulletin for the morning shift.
Include the site, reading, condition and time exactly once.
Use only the supplied facts. If a field is missing return INCOMPLETE.
Return the sentence and a separate list of the fields you used.
```

A response might say “At 06:00 UTC site E recorded 1 degree and reported ice.” Reject it. A sensor code acquired a temperature unit. A second response, “At 06:00 UTC, site E reported ice on reading 1,” preserves the facts. Check the sentence against the original record. A perfect list of fields can accompany an incorrect sentence. Remove metadata, prompt boilerplate and answer keys from the final document unless they belong in the target format.

**Temperature** controls how strongly sampling favours likely words. Dividing logits by a smaller positive temperature makes the largest values more dominant. **Top-p sampling** retains a set of likely tokens whose cumulative probability reaches a chosen share and samples from that set after renormalising. Narrow choices can make every report begin the same way. Wider choices can invent details. Try two settings on the same cells. Measure verified unique families, repeated openings and unsupported claims per thousand attempts.

**Try sampling on paper.** Suppose the next word is `ice` with probability 0.60, `dry` with 0.30 and `unknown` with 0.10. With top-p set to 0.8, sort by probability and keep the shortest prefix reaching 0.8. The first two cover 0.90. Divide their probabilities by 0.90, giving 2/3 and 1/3. With temperature 0.5 alone, dividing the logits by 0.5 is equivalent to squaring the original probabilities and normalising. The chance of `ice` becomes `0.36 / (0.36 + 0.09 + 0.01) ≈ 0.783`. If the correct word had been `unknown`, truncation would have made it impossible and cooling would have made it less likely. Coverage starts at generation.

Generating several attempts and keeping one that passes is **rejection sampling** with a verifier. If each independent attempt succeeds with probability 0.5, three tries give a chance of `1 − 0.5³ = 87.5%` of at least one success. Our broken generator has probability zero on code 1. A thousand retries still give zero. Cap retries, report exhausted families and switch the failing method. A best-of-several judge can select fluent but false text more consistently as the candidate pool grows. Check the winner against evidence.

### Step 5: Audit the verifier

Start with a strict parser, permitted source and split checks. Then test the claim. For quantities, recompute from inputs and check units. For explanations, verify intermediate steps and look for unsupported additions. For prose, ask independent reviewers to label a stratified sample including rare languages, rejected outputs and disagreements. Blind them to the generator. An automatic judge trained on similar text can share the writer's blind spots. Check its errors against those reviewers by group.

Imagine a separate audit of 100 candidates. Reviewers say 80 are correct. The verifier accepts 76 good rows and four bad ones. It rejects four good rows and 16 bad ones.

- **Precision** asks how many accepted rows are correct, here 76/80 or 95%.
- **Recall** asks how many good rows survive, also 76/80. If all four good rejections belong to one five-row language group, its recall may be just 20%.
- **Coverage** asks which required cases have any verified example. In our weather archive precision and recall on the generator's correct outputs are both 100% after filtering. Coverage of readings is only 7/8.

**Audit what the filter hides.** Suppose you have review time for 20 of those 100 examples. Draw ten from the 80 accepts and ten from the 20 rejects. If nine accepted examples and two rejected examples are correct, your best simple estimate is `80 × 9/10 + 20 × 2/10 = 76` good candidates. Pooling the reviews as `11/20 = 55%` would give the smaller rejected group too much weight. This is **stratified sampling**. Deliberately review rare groups, then use their actual sizes to estimate totals. Ten reviews per group leave substantial uncertainty. Report the counts as well as the percentages.

If nobody reviewed rejected outputs, you could estimate precision but you could not tell how many valid rows were thrown away. If the writer never attempted reading 1, even a review of every candidate would miss the omission. Compare the surviving keys against the independent plan.

Deduplicate exact and [near copies](/ai/llms/training-data/#step-5-remove-near-copies) within and across sources. Use a second key for meaning, such as the original sensor event. Two different sentences can describe the same event. Two nearly identical sentences can differ in a vital minus sign. Group for inspection before deleting. Compare distributions of topics, lengths, languages, templates, rare facts and parent counts **after** filtering and tokenisation.

### Step 6: Price the replacement

Suppose 1,000 attempts each consume 200 input tokens and produce 100 output tokens. Verification passes 600 and deduplication leaves 480 documents. At 80 usable training targets each, that buys 38,400 distinct scored positions before repetition. Generating one retained target took about 2.60 output tokens plus 5.21 prompt tokens. Prices per token may differ. Add retrieval, verification, review, storage and rejected attempts. At a total cost of $96 that is $2.50 per thousand retained targets.

Now suppose the original corpus is 10 million targets. A 10-million-target run at 20% synthetic needs 2 million synthetic draws. This tiny pool would be sampled about 52 times on average. At the same budget compare repeating existing data, generating more independent families and lowering the share. Count actual scored targets by source. A 50/50 split by document count with synthetic documents three times longer spends 75% of the tokens on them.

### Step 7: Decide when to mix it in

Consider two schedules for a 10-million-target pilot that can afford one million verified synthetic draws. Use 10% throughout, or use none for the first eight million targets and 50% for the last two million. Both total one million. The second concentrates the exercise when the model may already understand ordinary prose. It also displaces half the general material just before evaluation.

Fork both from the same starting state and fix the learning-rate schedule in targets. Include a third branch that keeps the original source throughout. Save checkpoints before the switch, midway through the final stretch and at the end. Score generated tasks, human examples of the same skills and unrelated general text at each point. If the late branch improves only on a repeated template, vary the format. If general skills deteriorate, try more replay. If you also change the cooldown, run the missing combinations before crediting the data. [Olmo 3’s midtraining study](https://arxiv.org/abs/2512.13961) provides a larger setting in which to ask these questions.

## What people get wrong

- **“Every answer passed, so the students can learn every case.”** Report the empty cells of the coverage grid alongside accepted accuracy.
- **“A second model checked the first one.”** Measure their shared errors against independent evidence. Changing the prompt alone need not change the blind spot.
- **“Ten paraphrases give ten independent tests.”** Keep them together. Estimate uncertainty across source families and across training runs separately.
- **“The generated documents reduced loss.”** Compare on the same external text. Predictable templates can lower training loss without improving the decisions users care about.

## Try it yourself

{% include viz.html type="synthetic-coverage" %}

1. With **Policy** set to **Accept all**, find all four incorrect cells. Raise **Copies per report** to 10. How many correct readings did you gain?
2. Choose **Verify**. Accuracy reaches 100%. Explain why the corpus still fails the data test.
3. Choose **Verify and repair**. Reduce **Copies per report** to 1. Count the original facts you would retain after removing repeated rows.

## Build it by hand

Save [packed_pretrain.py](/assets/labs/packed_pretrain.py) and [synthetic_reports.py](/assets/labs/synthetic_reports.py) together. The latter is the complete program below. Use the same [Python and PyTorch setup](/ai/llms/model-pre-training/#lab-3-can-you-trust-a-packed-batch). It runs locally without an API key, a model download or a real weather archive.

```bash
python synthetic_reports.py
python synthetic_reports.py --device cpu
```

The first command chooses an available GPU or falls back to CPU. Use the second for the reference backend. Train each recipe from scratch with each of three seeds. Keep the training order paired where possible.

### Build 1: Write the fault before the filter

```python
TRAIN = tuple("EFGH")
VALID = "IJKL"
TEST = "MNOP"


def truth(reading):
    return "ice" if reading < 2 else "dry"


def candidates():
    for site in TRAIN:
        for n in range(8):
            yield site, n, "ice" if n == 0 else "dry"
```

Enumerate the grid explicitly. Before running, write down the result of both functions at 0, 1 and 2. These boundary checks are more informative than drawing three typical examples at random.

### Build 2: Account for each rejected attempt

```python
def screen(rows):
    accepted, missing, seen = [], [], set()
    audit = Counter()
    for site, n, word in rows:
        key = site, n
        if site not in TRAIN or n not in range(8):
            audit["outside"] += 1
        elif word != truth(n):
            audit["wrong"] += 1
            missing.append(key)
        elif key in seen:
            audit["duplicate"] += 1
        else:
            audit["kept"] += 1
            seen.add(key)
            accepted.append((site, n, word))
    return accepted, missing, audit
```

Check the split before looking at correctness. A wrong answer does not reserve its key. A later correct answer can still enter. Here each key is generated once, so rejected keys are missing. With retries, compute missing keys as the planned set minus the final accepted set. A generator that never attempts code 1 would otherwise escape detection.

### Build 3: Give every recipe the same bill

```python
rows = a.sample(base, 3) + b.sample(extra, 3)
swap = varied and step % 2 == 1
docs = [f"{n} {s} {w}" if swap else f"{s} {n} {w}" for s, n, w in rows]
batches.append(pack(docs, device))
```

Two separate random streams keep the original three draws fixed when the extra pool changes size. Each seven-byte document contributes eight targets including end. Six documents occupy 54 positions with start and end markers. At 48 targets per update for 128 updates each model spends 6,144 targets. We train every byte. The model never sees the audit counters.

A batch contains three base and three extra draws. Within each pool the program samples three distinct keys on that step. Across steps a key can return. For repaired, four of the 32 extra keys contain reading 1. The expected number of such reports is `128 × 3 × 4/32 = 48`. That gives about 48 first-letter decisions on this missing case out of 6,144 targets. With filtering alone the count is exactly zero. Record the realised count as well. A larger pool does not automatically buy more practice at the same budget.

| Extra pool | What changed | Comparison to make |
| --- | --- | --- |
| Repeat | Draw again from A to D | What does simply spending the budget buy? |
| Raw | Use all 32 candidate reports | What does the broken writer teach? |
| Filtered | Keep 28 verified candidates | What remains missing? |
| Repaired | Compute correct labels for all 32 keys | Compare with raw for a paired label correction |
| Varied | Use the repaired pool and swap site and reading in the whole batch on alternate updates | Does spending half the budget on a second order help both? |

Raw and repaired have exactly the same ordered keys. Filtered changes the sampler as well as the labels available. Comparing raw with filtered alone cannot isolate why behaviour changed. Varied changes the order in both source pools. It tests exposure to a known second format. Reserve a third format if you want to claim transfer to unseen formats.

### Build 4: Score the decision

```text
position   0 1 2 3 4 5 6 7 8
input      S I _ 1 _ i c e E
target     I _ 1 _ i c e E -
```

Underscores denote spaces. The score at position four predicts the first letter of the condition. Successive reports start nine positions apart. Select positions 4, 13, 22 and 31. Use the whole vocabulary of 258 possibilities. The model can waste probability on anything, including another space.

```python
losses.append(F.cross_entropy(logits[4::9], targets[4::9]).item())
```

Print reading 1 separately. The remaining column averages the seven other readings, including reading 0. If the business cares about missed ice warnings, inspect 0 separately too. When the format changes length, derive target positions from the byte offsets instead of reusing this stride.

### Check it

- Expect 28 kept and four wrong. The program adds a duplicate and a validation site in an isolated test and checks that both are caught.
- **Break it on purpose.** Change the verifier to `reading == 0`, duplicating the writer's mistake. It claims all 32 are good. The independent check of missing keys fails. If you also used that wrong rule for evaluation, a broken model could look excellent.
- Compare repaired and varied at seed 0 below. Before reading the changed-order score, predict which recipe wins on the original format.

### Take it further

1. A generator silently omits code 1. Design a check that still fails if the expected rejection count is unknown.
2. Compare 25%, 50% and 75% synthetic targets without changing the number of examples per update or the total budget.
3. Replace one field order with a third format the model has never seen. Keep its length unchanged.

<details class="check" markdown="1">
<summary>Hints and solutions</summary>

1. Construct `planned = {(s, n) for s in TRAIN for n in range(8)}`. Compare it with `{(s, n) for s, n, _ in good}`. The difference must include each site's missing reading. Check for extra keys too.
2. Across two updates there are twelve slots. Use one then two synthetic slots for 25%, three then three for 50%, and four then five for 75%. Alternate which update receives the larger share. Hold the labels, format policy and network seeds fixed. Count actual draws by key.
3. Replace the first space with a slash, for example `I/1 ice`. Position four still predicts the condition. Compare against `I 1 ice` on validation before committing to a final test. This tests a separator change only.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
reserve sites, generate the training grid and audit the attempts
form repeated, unchecked, verified and corrected pools
for each pool and format policy:
    draw six reports per pack with fixed random streams
    for each initialisation:
        train a fresh decoder for 128 steps
        score the condition on new sites in both field orders
        report reading 1 separately from the others
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Save alongside packed_pretrain.py. All records are fictional."""
import argparse
import random
from collections import Counter

import torch
from torch.nn import functional as F

from packed_pretrain import (choose_device, count, device_arg, fresh, gradients,
                             pack)

TRAIN = tuple("EFGH")
VALID = "IJKL"
TEST = "MNOP"


def truth(reading):
    return "ice" if reading < 2 else "dry"


def candidates():
    for site in TRAIN:
        for n in range(8):
            yield site, n, "ice" if n == 0 else "dry"


def screen(rows):
    accepted, missing, seen = [], [], set()
    audit = Counter()
    for site, n, word in rows:
        key = site, n
        if site not in TRAIN or n not in range(8):
            audit["outside"] += 1
        elif word != truth(n):
            audit["wrong"] += 1
            missing.append(key)
        elif key in seen:
            audit["duplicate"] += 1
        else:
            audit["kept"] += 1
            seen.add(key)
            accepted.append((site, n, word))
    return accepted, missing, audit


def pools():
    base = [(s, n, truth(n)) for s in "ABCD" for n in range(8) if n != 1]
    raw = list(candidates())
    good, missing, audit = screen(raw)
    print("Audit:", dict(audit))
    assert screen(raw + [raw[0], ("I", 0, "ice")])[2] == audit + Counter(duplicate=1, outside=1)
    fixed = [(s, n, truth(n)) for s, n, _ in raw]
    assert screen(fixed)[2] == Counter(kept=32)
    assert set(missing) == {(s, 1) for s in TRAIN}
    return base, {"repeat": base, "raw": raw, "filtered": good, "repaired": fixed, "varied": fixed}


def stream(base, extra, device, varied):
    a, b = random.Random(15), random.Random(16)
    batches = []
    for step in range(128):
        rows = a.sample(base, 3) + b.sample(extra, 3)
        swap = varied and step % 2 == 1
        docs = [f"{n} {s} {w}" if swap else f"{s} {n} {w}" for s, n, w in rows]
        batches.append(pack(docs, device))
    assert all(count(batch) == 48 for batch in batches)
    return batches


@torch.no_grad()
def score(model, sites, device, swap):
    model.eval()
    losses = []
    for n in range(8):
        docs = [f"{n} {s} {truth(n)}" if swap else f"{s} {n} {truth(n)}" for s in sites]
        ids, pos, mask, targets = pack(docs, device)
        logits = model(ids, pos, mask)
        # Each report occupies nine positions. Column four predicts i or d.
        losses.append(F.cross_entropy(logits[4::9], targets[4::9]).item())
    return losses[1], (sum(losses) - losses[1]) / 7


def main():
    parser = argparse.ArgumentParser()
    device_arg(parser)
    parser.add_argument("--test", choices=["repeat", "raw", "filtered", "repaired", "varied"])
    args = parser.parse_args()
    torch.set_num_threads(1)
    device = choose_device(args.device)
    base, sources = pools()
    sites = TEST if args.test else VALID
    print(device, sites, "seed  reading-1  others  changed-1  changed-others")
    for name, extra in sources.items():
        if args.test and name != args.test:
            continue
        batches = stream(base, extra, device, name == "varied")
        for seed in range(3):
            torch.manual_seed(seed)
            model, opt = fresh(device)
            for batch in batches:
                gradients(model, [batch], 48)
                torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0, error_if_nonfinite=True)
                opt.step()
            values = score(model, sites, device, False) + score(model, sites, device, True)
            print(f"{name:9} {seed}", *(f"{v:.3f}" for v in values))


if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### “The filtered set is perfect and the model still fails”

Here is a CPU run on validation sites I to L. The program labels the changed field order `changed`. The table calls it `swapped`. These are natural-log losses for the condition's first byte. Expect some variation across installations. Each row uses a fresh model. Lower is better.

```text
recipe    seed    1   others   swapped-1  swapped-others
repeat    0 5.834 0.018 3.738 0.578
repeat    1 3.891 0.037 4.021 0.615
repeat    2 1.852 0.431 1.853 0.431
raw       0 6.107 0.020 3.675 0.577
raw       1 3.343 0.098 3.130 0.257
raw       2 2.002 0.434 2.002 0.433
filtered  0 5.989 0.018 3.680 0.574
filtered  1 2.177 0.029 3.543 0.726
filtered  2 1.814 0.435 1.814 0.435
repaired  0 0.051 0.020 2.852 0.687
repaired  1 0.242 0.057 3.358 0.531
repaired  2 1.522 0.453 1.535 0.456
varied    0 0.719 0.212 0.836 0.312
varied    1 0.065 0.029 0.067 0.029
varied    2 1.608 0.444 1.587 0.427
```

At seed 0 the filtered model scores 0.018 on the seven other readings and 5.989 on reading 1. Convert loss to a geometric mean probability with `exp(−loss)`. The latter is about 0.25%. The repaired model at the same seed reaches 0.051, roughly 95% probability. In the raw versus repaired pair we changed the four wrong labels and kept the sampled keys fixed. The improvement on reading 1 in the original order appears at all three seeds. Its size varies greatly.

### “It works until the customer changes the export format”

At seed 0, switching the field order raises the repaired model's loss on 1 from 0.051 to 2.852. Varied reduces the changed-order loss to 0.836 but gives up performance on the original. At seed 1 the varied model passes all four thresholds. At seed 2 no recipe passes.

**Decision.** No recipe passes the predeclared model test across seeds. Leave M to P sealed. A promising next experiment is to compare longer runs for repaired and varied, alongside a repeated-data control with the same added targets. Plot both orders against targets. If all columns are poor together on seed 2, inspect [training dynamics](/ai/llms/training-dynamics/) before attributing it to the writer. If only code 1 lags, measure its realised frequency and try a controlled increase.

Once a recipe passes on validation, use the program's `--test` option with its name, for example `python synthetic_reports.py --test varied` if varied qualifies. This retrains only that recipe on the same three seeds and changes the evaluation sites. Lock the code and settings first. For a production decision add a blind test on human reports, run the old model on the same examples and report differences by independent source family. These toy sites all follow the same rule and cannot establish real-world reliability.

### “Each generation sounds cleaner, but uncommon examples disappear”

Suppose an unusual construction occurs once in 100 documents. Even a perfect sampler drawing 100 independent documents has probability `0.99¹⁰⁰ ≈ 37%` of missing it entirely. Train the next writer solely on that sample and it may have little reason to produce the construction. A quality filter favouring familiar phrasing can intensify the loss. Repeated training on generated material can progressively distort the distribution, a failure called **model collapse**.

Run a three-generation experiment. Keep one untouched human reference set for measurement. Start each branch with the same permitted training archive. At each generation train a fresh writer on one of three sources.

- **Replacement.** Use only outputs from the previous writer.
- **Accumulation.** Keep the original archive and add each generation. Sample from the growing pool under a fixed training budget. Log the declining original share.
- **Anchored mixture.** Reserve a fixed share of draws for original documents. Generate specifically for underrepresented cells and cap descendants per family.

Hold training targets and evaluation prompts fixed. Track unique parents, rare constructions, near copies, source shares, loss on original writing and factual errors by generation. Also run an original-only control. Compare [recursive replacement experiments](https://doi.org/10.1038/s41586-024-07566-y) with [experiments retaining original data](https://arxiv.org/abs/2404.01413). The distinction between replacing and retaining the archive is essential to interpreting those results. One round of reviewed synthetic examples does not establish a trend across generations.

**Continue with [Lab 4](/ai/llms/model-pre-training/#lab-4-what-did-the-model-learn-from-six-winters)** if you have only used the fictional archive. After measuring the value of a sign, budgeting the run and comparing optimisers, come back below with the Chicago files.

## Workshop: Let two models write the tags

Our first writer always failed on reading 1. A trained writer can make a subtler mistake. Two copies of the same architecture may agree because they both learned the wrong clue. Now replace the faulty function with two actual language models. Make them predict text, save their mistakes and decide whether to use any of it.

Use the [three Chicago files from Lab 4](/ai/llms/model-pre-training/#lab-4-what-did-the-model-learn-from-six-winters), <a href="/assets/labs/report_writer.py" download>report_writer.py</a>, PyTorch and NumPy. The program trains the writers locally from random weights. The sensor values are real. The report format and temperature categories are our own. This is a controlled experiment in **generating part of a document**, with an unusually strong baseline. A single comparison with zero can produce the right answer.

### Draw a boundary around what each model knows

| Years | Days | How the lab uses them |
| --- | --- | --- |
| 2018–20 | 1,096 | Give the writers complete reports, including the correct tags. Keep these as the students' original source. |
| 2021–22 | 730 | Give writers only dates and temperatures. Save proposals before looking up the answer. |
| 2023 | 365 | Compare the students on identical reference reports. Never draw a generation prompt from this year. |

This intentionally makes less data available to the writers than the model in Lab 4 saw. Loading the Lab 4 final checkpoint would leak the answers for 2021–22. Check the first 1,096 rows yourself. The year 2020 has 366 days. Never split a source by multiplying the number of years by 365 without checking.

Use a fresh journal and pause on purpose.

```bash
python report_writer.py --journal chicago.db --stop-after 3
python report_writer.py --journal chicago.db --audit-only
python report_writer.py --journal chicago.db
```

The default chooses a GPU when available. Append `--device cpu` to **each** command for the reference backend. The first run commits three chunks of 64 attempts. The second resumes the unfinished work. The third reads the completed archive and trains students. With no journal path the database exists only in memory. A persistent journal can be reused for several mixture experiments. Keep it outside source control.

### Follow an attempt from prompt to verdict

Read `fit` and `generate` in the download. Two writers train for 80 updates on the same batches with seeds 0 and 1. Each gets two draws per prompt. Pick one real example.

```text
date and measured low       20210111,-55
prefix given to the writer  20210111 low -055␠
writer 0, draw 0            109 105 108 100 257    mild END
writer 1, draw 0             99 111 108 100 257    cold END
writer 0, draw 1             99 111 108 100 257    cold END
writer 1, draw 1             99 111 108 100 257    cold END
```

The visible space symbol marks one ordinary trailing space. The temperature is −5.5 °C. The first well-formed candidate is wrong. The first two writers disagree. An independent check finds the correct answer in the pool. The example comes from the CPU run. Sampling and training can change across versions and devices.

Trace the first draw. The writer receives the start token and 18 text bytes. Take the 258 logits at the final prefix position, divide by 0.85, apply softmax and sample one token. Append that token to the prefix. To produce the second letter, use the **sampled** first letter. Repeat until there are five output tokens. This fixed-size task requires four text bytes followed by END. An early END, a different word or an extra space fails the format check. A variable-length writer would stop at END and enforce a maximum length separately.

Why save the actual IDs? Consider `108 105 108 99 257` from a second draw on 2 January. That spells `lilc`. A cleanup step that snaps any unknown string to the nearest allowed answer would quietly change the writer's measured reliability. Preserve the raw proposal, record the rejection and evaluate any repair as a separate policy.

### Recover without giving a difficult prompt extra votes

The journal uses the triple `(writer, draw, day)` as a unique key. Each chunk is one transaction. A process stopping before commit leaves the chunk to retry. A stop after commit lets the next process skip it. The generator uses a seed derived from writer, draw and chunk start. Reordering completed chunks does not consume another chunk's random numbers. Changing chunk boundaries can change samples.

SQLite is a database stored in one file. A **transaction** commits all writes in a group together or leaves none of them visible. After the first command, use the Python prompt in your lab directory to inspect the journal without installing another application.

```python
import sqlite3

db = sqlite3.connect("file:chicago.db?mode=ro", uri=True)
print(db.execute("SELECT COUNT(*) FROM attempts").fetchone()[0])
db.close()
```

Opening read-only makes a misspelled filename fail instead of creating an empty database. Exit the prompt, run the second command in the terminal, then repeat the check. You can also pass each of the following queries to `db.execute` before closing the database and print `.fetchall()` to see every row. The first query should give 192 after the intentional pause and 2,920 after resuming. The last query should return no rows once generation finishes. A completely missing day would evade the last query. Also compare against the 730 planned dates, as `audit` does when it looks up each expected key.

```sql
SELECT COUNT(*) FROM attempts;
SELECT writer, draw, tokens FROM attempts
WHERE day = '20210111' ORDER BY draw, writer;
SELECT day, COUNT(*) FROM attempts
GROUP BY day HAVING COUNT(*) <> 4;
```

The recipe records the dataset digest, code digest, PyTorch version, backend and sampling temperature. When a partially completed writer is rebuilt, its weights must match the saved digest. If a device gives a different result, use a fresh journal. At scale store the actual immutable checkpoint so restarting does not require retraining. The demo assumes one producer. For concurrent workers, lease a chunk with an expiry, write results under their unique keys and atomically record completion. A key prevents duplicate rows. It cannot refund a remote generation request made twice after a timeout.

**Break one assumption.** Rerun the second command with `--temperature 1.2` against `chicago.db`. The recipe check should refuse to mix the trials. Give the new temperature its own file. Compare malformed strings, false labels and missing cold days before comparing student losses.

### Build six counterfactual training sets

There are `730 × 2 × 2 = 2,920` attempts. On the reference run 2,845 passed format and fact checks, 42 were malformed and 33 were well formed but wrong. Accuracy among well-formed attempts is `2,845 / 2,878 ≈ 98.85%`. That denominator hides the malformed outputs. It also counts four answers to the same question. Collapse the attempts to one training document per day **after** measuring writer quality.

| Pool | Selection rule | Days available in the new period | Below-zero days represented | Wrong tags retained |
| --- | --- | --- | --- | --- |
| repeat | Draw extra examples from the original archive | 0 | 0 | 0 |
| first | First well-formed attempt in draw then writer order | 730 | 197 | 16 |
| agree | Both first draws must be valid and identical | 696 | 186 | 0 |
| verified | Keep one if any proposal matches the measured sign | 730 | 197 | 0 |
| corrected | Take exactly the first pool's days and correct every label | 730 | 197 | 0 |
| rule | Write the correct answer directly for every planned date | 730 | 197 | 0 |

The agreement rule loses 34 days, including 11 below zero. Its perfect retained accuracy is an observation about this sample. If two writers trained on the same faulty targets, agreeing could mean repeating the same error. Try changing the teachers' training rule for exactly-zero readings while keeping the independent verifier unchanged. Review disagreement and agreement separately on those boundary cases.

There is a useful surprise in the last three rows. Every date had at least one well-formed attempt and at least one correct attempt. In this strict format exactly one document is valid per date. **The three datasets are byte-for-byte identical.** With the same sampler and seed their student results should coincide. Generating 14,600 output tokens plus two teacher training runs bought no examples the rule could not provide. For this task, ship the rule if all you need is the tag. The point of training a student here is to learn how to evaluate an expensive proposal.

### Spend a fixed mixture budget

A student starts from fresh weights for each seed, takes 120 steps with eight documents each and scores `120 × 8 × 23 = 22,080` targets. The default batch draws four original reports and four from the selected pool. Two independent random streams keep original draws fixed across pools at a given share. Repeat the experiment at two and six extra slots.

```bash
python report_writer.py --journal chicago.db --extra 2
python report_writer.py --journal chicago.db --extra 6
```

Four extra slots give 480 draws. These reports include measured prefixes. Only four of the 23 targets in a generated document are tag letters. Across the whole run that is `480 × 4 / 22,080 ≈ 8.7%` generated **text bytes** among scored targets. Counting the generated END raises it to 10.9%. The percentage of documents containing generated material is 50%. Give the denominator whenever you report a synthetic share.

Here are means of the three printed CPU validation losses and the worst first-letter loss on below-zero days for the verified recipe. Your exact samples may differ.

| Extra slots | Repeat | First | Agree | Verified | Worst cold loss for verified |
| --- | --- | --- | --- | --- | --- |
| 2 of 8 | 0.909 | 0.829 | 0.790 | 0.828 | 0.050 |
| 4 of 8 | 0.955 | 0.780 | 0.811 | 0.778 | 0.245 |
| 6 of 8 | 0.894 | 0.754 | 0.758 | 0.754 | 0.061 |

What claim can this evidence support?

- **Repeat versus first** changes both which years the model reads and where labels come from. The common prefix `202` is more frequent in the new period. Predicting 2023 dates can get cheaper just from that. Even repeat changes across rows because changing the split between the two samplers changes the realised order and repeats.
- **First versus corrected** changes only wrong tags at matched keys. At four slots, mean loss changes from 0.780 to 0.778. For seed 0 the cold loss changes from 0.058 to 0.051. Present the paired numbers before attributing an improvement to label repair.
- **Verified versus rule** isolates the value of generation when coverage is complete. A tie here is the expected result. A large difference would send us back to the data and sampler checks.
- **Agree versus verified** changes both the selected dates and their sampling frequencies. At six slots, agreement's worst cold loss reaches 0.673 despite zero retained label errors. Inspect the missing days and training variability before blaming the agreement test.

For the next pilot, mask just the date targets during evaluation and rescore the remaining bytes while retaining dates as input. Compare with training on all the newer prefixes but no tag loss. If you change training masks, renormalise by the actual scored count and record both processed and scored positions. These checks separate learning the archive's format from learning a new label.

### Feed a writer its descendants

Now try the failure discussed above. Keep all 730 measurement prompts fixed. Start from the first well-formed pool. Train a fresh student, let it write a single new answer per prompt and discard malformed strings. No factual correction occurs between rounds. The next student reads those answers. Compare replacing the entire batch with descendants against reserving four slots for original reports.

```bash
python report_writer.py --journal chicago.db --generations
python report_writer.py --journal chicago.db --generations --chain-seed 2
```

The journal covers the initial teacher archive. Each invocation recomputes the three student rounds. Within each chain the student initialisation seed stays fixed. The sampling seeds change by round. The table gives the number of wrong labels in each incoming pool and the final student's cold loss on the original validation set.

| Initialisation | Original slots | Round 1 | Round 2 | Round 3 | Final cold loss |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 16/730 | 4/726 | 3/727 | 0.082 |
| 0 | 4 | 16/730 | 4/728 | 2/724 | 0.039 |
| 2 | 0 | 16/730 | 3/721 | 3/718 | 0.036 |
| 2 | 4 | 16/730 | 83/723 | 330/726 | 0.672 |

In the last chain, errors compound despite replay. In the others, the count falls. Each round starts again from all measurement prompts, so a day absent from one pool can reappear. We have held the input distribution externally fixed. This tests recursive **label errors**. It cannot demonstrate that rare topics vanish from freely generated text. To investigate that, let the model generate prompts too and track independent family counts against a frozen reference.

Before drawing a general conclusion, add a control that resets the extra pool to the original 730 documents each round. Repeat with independent initialisation and generation seeds. Log how many distinct dates actually get drawn, the confusion matrix around zero and the first round where the two policies separate. A fixed replay percentage offers no guarantee on its own.

### Turn the exercise into a useful writing task

Keep the measurements and replace the four-byte tag with a short natural-language report. Give each writer the same approved record and ask for a sentence. Retain the numeric rule as a fact checker. Have an independent reviewer audit a stratified sample for contradictions, invented observations, changed units and awkward phrasing. Accept multiple wordings of a fact while limiting how many descendants of one day enter training.

The fixed 22-byte loader will no longer work. Use [Lab 3's variable-length packs](/ai/llms/model-pre-training/#lab-3-can-you-trust-a-packed-batch), allocate by scored targets and compare with a template-only writer and permitted human reports. Reserve new stations and human-authored text for a blind evaluation. A useful submission includes the source manifest, a raw failed attempt with its verdict, the number of independent families retained, matched training bills and a decision about whether the generated language earns its cost.

**Move from fixed reports to ordinary language.** [Run Lab 6](/ai/llms/model-pre-training/#lab-6-can-a-transformer-beat-a-table) on unmodified chapters first. Keep the baseline BPB, the number of bits the model spends per predicted byte. The next experiment needs that comparison.

## Workshop: Plant a copying task in prose

A support agent reads a long note, then needs to reproduce a reference number exactly. You have lots of ordinary prose and very few examples of this operation. Could you teach it by inserting made-up references? Start with the smallest version where you can check the answer perfectly.

Use [Lab 6's files and chapter split](/ai/llms/model-pre-training/#lab-6-can-a-transformer-beat-a-table). Keep the unedited validation chapters. Their score will tell you what ordinary next-byte prediction costs after the intervention.

### Write the contract before generating rows

Take a 65-byte window. Put `@2` in positions 55 and 56, then `#2` at 63 and 64. Count from zero. The tail could read `@2garden#2`. Check the distance by counting. Six letters and the query marker sit between the two digits, so the gap is eight. At the query `#`, the correct next byte is whatever followed `@`.

The generator overwrites bytes so every branch has the same length. Four rows of each eight-row batch get this treatment. Use each of 0, 1, 2 and 3 once. The other four rows stay intact. All next-byte targets still participate, including the abrupt transitions into and out of the edits.

Check the generator independently of the code that wrote it. A reviewer who knows only the row can locate the unique `@` and `#`, read the byte following each, compare them and subtract the marker indices to recover the gap. Reject missing, reversed or repeated markers and out-of-range digits. Now change just the final 2 to 3. A check for valid digits will pass a wrong answer. A check for equality will catch it.

This experiment works at the byte level. Overwriting can break a UTF-8 character or cut a word in half. For a readable corpus, edit a parsed field or a whole text span, encode it again, recompute the target offsets and check that truncation kept both reference and query. Save the parent document, window offset, transformation version, chosen value and verifier verdict. Split parents first so that siblings never cross the train and validation boundary.

### Run a sequence of controlled comparisons

```bash
python prose_lab.py pg11.txt --schedule flat --seed 0
```

All five branches inherit the same 160 plain updates. Each gets another 160 updates on the same underlying windows. The printed BPB always comes from **unedited** prose. Evaluate copying separately by taking each of 32 distinct validation windows in this edition and making four versions, one per digit. Count a window only if all four predictions are right. A model that always guesses 2 gets one answer right in every group and scores zero groups.

| Policy | Gap in bytes from clue digit to answer | Answer index | Answer weight | What changed from the previous row? |
| --- | --- | --- | --- | --- |
| `plain` | None | None | 1 | Original text |
| `near` | 8 | 64 | 1 | Added edits |
| `weighted` | 8 | 64 | 32 | Same bytes, changed objective |
| `varied` | 8, 32, 56 | 64 | 32 | Moved clue |
| `moving` | 8, 32, 56 | 40, 56, 64 when feasible | 32 | Moved query too |

At gap 56 the last policy always uses index 64. The program cycles combinations by update. This creates a relationship between batch order and task difficulty. To check it, shuffle the same list of combinations with a second recorded seed. Preserve the text draw and the number of examples of every kind.

### Is half the corpus synthetic?

Half the **rows** have edits. Only 16 of 512 targets are overwritten and just four are copied answers. The independent source count has not increased at all. Even the 16-byte count misses an effect. A replacement changes the prefix for later predictions. Compute the [effective share of the loss](/ai/llms/training-dynamics/#workshop-when-does-copying-emerge) before comparing this mixture with another team's “50% synthetic” run.

| CPU seed 0 | Natural BPB | Gap 8 groups | Gap 56 groups | Gap 56 with distraction |
| --- | --- | --- | --- | --- |
| Plain | 3.362 | 0 | 0 | 0 |
| Near | 3.416 | 0 | 0 | 0 |
| Weighted | 3.452 | 32 | 0 | 0 |
| Varied | 3.443 | 29 | 30 | 7 |
| Moving | 3.427 | 32 | 32 | 8 |

**Make a release decision.** Suppose you require at least 28 of 32 groups at both distances and with a distracting number, and at most 0.08 extra bits per byte over plain text at the same seed. If the program reports fewer than 32 distinct windows, gather more text before applying this rule. Moving costs 0.065 extra and clears both clean tests. It fails the [distraction test](/ai/llms/advanced-pre-training/#workshop-can-the-model-find-the-right-clue). None qualifies. A perfect generator supplied valid labels while leaving a shortcut available.

**Design the next generation.** Add a second unmarked digit to half the edited training rows. Balance all 16 pairs of correct and distracting digits across a block of updates, including equal pairs. Vary which digit comes first and avoid both marker spans. Compare with a control that overwrites the same extra position with a letter. Check coverage after filtering and report each order separately. Reserve new positions and real, permitted notes for evaluation. A learner who can retrieve a single digit has yet to demonstrate copying a multi-digit identifier with leading zeros or declining to guess when the reference is absent.

**Continue to [the training trace](/ai/llms/training-dynamics/#workshop-when-does-copying-emerge)** to find out whether a zero group count means nothing was learned. Then [move the clue and add a distraction](/ai/llms/advanced-pre-training/#workshop-can-the-model-find-the-right-clue).

## Where it shows up

In the [story capstone](/ai/capstone/the-data/) the corpus itself was generated. Try a smaller version of a production data decision. Sample stories by opening phrase, measure repeated openings after deduplication, then rewrite a limited share of training stories from approved plot outlines. Keep source families together. Compare equal-token runs on new story families and separately on permitted human-written stories. Audit whether the rewrites preserved names, causal order and endings.

For a different application, compare [Cosmopedia](https://huggingface.co/datasets/HuggingFaceTB/cosmopedia) with [Phi-4's technical report](https://arxiv.org/abs/2412.08905). Pick one synthetic source from each. Identify what supplies the facts, what selects the topics and what the report discloses about quality control. Mark unknowns explicitly. Propose a replacement experiment against the strongest available real-data baseline. Count the cost of generating and reviewing the losing variants too.

## The papers

Read these as three questions. What can a small model learn from a narrow corpus? What happens if you control the generation recipe? Which apparently helpful property actually explains the result?

{% include paper.html id="eldan-2023" %}

{% include paper.html id="finke-2025" %}

{% include paper.html id="lee-2025" %}

## Limits

The first lab uses fictional sites. The Chicago workshop uses observed temperatures, a fixed template and a label rule we supplied. A reference function gives unambiguous answers. Real text may admit many correct answers and the source itself may be incomplete. Require a way to abstain, preserve disagreements and sample failures for human review. The loss on the first byte cannot tell you whether the rest of the sentence is accurate.

## Check yourself

<details class="check">
<summary>Which comparison separates access to newer dates from the value of a neural writer?</summary>
<p>Give both writers the same newer dates. Compare verified continuations with direct rule outputs under the same sampling schedule and cost the generation separately.</p>
</details>

<details class="check">
<summary>Can the journal be reused after changing the sampling temperature?</summary>
<p>Use a new journal for changed generation settings. Changing only the student mixture can reuse the original attempts.</p>
</details>

<details class="check">
<summary>Why could a verifier with perfect precision and recall still fail the data test?</summary>
<p>It can accept every correct proposal and reject every incorrect one while the writer never proposes a correct example of a required case. Measure coverage against a plan defined independently of the candidates.</p>
</details>

<details class="check">
<summary>What does the raw versus repaired comparison isolate?</summary>
<p>The sites, readings, ordering, initialisation and scored target counts are paired. The wrong labels change. Filtering instead also changes which keys are drawn and how often.</p>
</details>

<details class="check">
<summary>How many independent source facts do 200 translations of one report give you?</summary>
<p>One. They can teach linguistic variation. Keep them on the same side of the split and group them when estimating uncertainty about new facts.</p>
</details>

<details class="check">
<summary>All seeds improve on generated validation but regress on human bulletins. What next?</summary>
<p>Hold the deployment decision. Inspect format, language, error categories and source overlap. Compare a smaller synthetic share and a matched real-only control on the same human validation families. Reserve fresh human test cases for the final choice.</p>
</details>
