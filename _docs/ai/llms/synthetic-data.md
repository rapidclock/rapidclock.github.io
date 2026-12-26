---
title: "Synthetic Data Engineering"
description: "Build and verify a corpus, train five small transformers per seed and find a missing skill that survives a perfect accuracy check."
level: Advanced
time: 42 min
lab: llm
requires:
  python: [torch]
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

Generating several attempts and keeping one that passes is **rejection sampling** with a verifier. If each independent attempt succeeds with probability 0.5, three tries give a chance of `1 − 0.5³ = 87.5%` of at least one success. Our broken generator has probability zero on code 1. A thousand retries still give zero. Cap retries, report exhausted families and switch the failing method. A best-of-several judge can select fluent but false text more consistently as the candidate pool grows. Check the winner against evidence.

### Step 5: Audit the verifier

Start with a strict parser, permitted source and split checks. Then test the claim. For quantities, recompute from inputs and check units. For explanations, verify intermediate steps and look for unsupported additions. For prose, ask independent reviewers to label a stratified sample including rare languages, rejected outputs and disagreements. Blind them to the generator. An automatic judge trained on similar text can share the writer's blind spots. Check its errors against those reviewers by group.

Imagine a separate audit of 100 candidates. Reviewers say 80 are correct. The verifier accepts 76 good rows and four bad ones. It rejects four good rows and 16 bad ones.

- **Precision** asks how many accepted rows are correct, here 76/80 or 95%.
- **Recall** asks how many good rows survive, also 76/80. If all four good rejections belong to one five-row language group, its recall may be just 20%.
- **Coverage** asks which required cases have any verified example. In our weather archive precision and recall on the generator's correct outputs are both 100% after filtering. Coverage of readings is only 7/8.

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
python3 synthetic_reports.py
python3 synthetic_reports.py --device cpu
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

Here is a CPU run on validation sites I to L. These are natural-log losses for the condition's first byte. Expect some variation across installations. Each row uses a fresh model. Lower is better.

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

Once a recipe passes on validation, use the program's `--test` option with its name, for example `python3 synthetic_reports.py --test varied` if varied qualifies. This retrains only that recipe on the same three seeds and changes the evaluation sites. Lock the code and settings first. For a production decision add a blind test on human reports, run the old model on the same examples and report differences by independent source family. These toy sites all follow the same rule and cannot establish real-world reliability.

### “Each generation sounds cleaner, but uncommon examples disappear”

Suppose an unusual construction occurs once in 100 documents. Even a perfect sampler drawing 100 independent documents has probability `0.99¹⁰⁰ ≈ 37%` of missing it entirely. Train the next writer solely on that sample and it may have little reason to produce the construction. A quality filter favouring familiar phrasing can intensify the loss. Repeated training on generated material can progressively distort the distribution, a failure called **model collapse**.

Run a three-generation experiment. Keep one untouched human reference set for measurement. Start each branch with the same permitted training archive. At each generation train a fresh writer on one of three sources.

- **Replacement.** Use only outputs from the previous writer.
- **Accumulation.** Keep the original archive and add each generation. Sample from the growing pool under a fixed training budget. Log the declining original share.
- **Anchored mixture.** Reserve a fixed share of draws for original documents. Generate specifically for underrepresented cells and cap descendants per family.

Hold training targets and evaluation prompts fixed. Track unique parents, rare constructions, near copies, source shares, loss on original writing and factual errors by generation. Also run an original-only control. Compare [recursive replacement experiments](https://doi.org/10.1038/s41586-024-07566-y) with [experiments retaining original data](https://arxiv.org/abs/2404.01413). The distinction between replacing and retaining the archive is essential to interpreting those results. One round of reviewed synthetic examples does not establish a trend across generations.

## Where it shows up

In the [story capstone](/ai/capstone/the-data/) the corpus itself was generated. Try a smaller version of a production data decision. Sample stories by opening phrase, measure repeated openings after deduplication, then rewrite a limited share of training stories from approved plot outlines. Keep source families together. Compare equal-token runs on new story families and separately on permitted human-written stories. Audit whether the rewrites preserved names, causal order and endings.

For a different application, compare [Cosmopedia](https://huggingface.co/datasets/HuggingFaceTB/cosmopedia) with [Phi-4's technical report](https://arxiv.org/abs/2412.08905). Pick one synthetic source from each. Identify what supplies the facts, what selects the topics and what the report discloses about quality control. Mark unknowns explicitly. Propose a replacement experiment against the strongest available real-data baseline. Count the cost of generating and reviewing the losing variants too.

## The papers

Read these as three questions. What can a small model learn from a narrow corpus? What happens if you control the generation recipe? Which apparently helpful property actually explains the result?

{% include paper.html id="eldan-2023" %}

{% include paper.html id="finke-2025" %}

{% include paper.html id="lee-2025" %}

## Limits

The lab's archive, writer and held-out sites are all fictional. A reference function gives unambiguous answers. Real text may admit many correct answers and the source itself may be incomplete. Require a way to abstain, preserve disagreements and sample failures for human review. The loss on the first byte cannot tell you whether the rest of the sentence is accurate.

## Check yourself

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
