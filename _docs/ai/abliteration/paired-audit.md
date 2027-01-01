---
title: "Project: Can Another Engineer Verify the Edit?"
description: "Build a reusable paired evaluation harness, replay a release decision from saved measurements and investigate an unexplained behaviour on a new model."
kind: list
level: Advanced
time: 60 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/abliteration/fine-tuning-an-edit/
next:
  - /ai/distillation/soft-targets/
---

A manager sees the smaller gap after [fine-tuning](/ai/abliteration/fine-tuning-an-edit/) and asks you to certify the edit. The model owner wants to rerun the assessment after every update. Your colleague has the same checkpoint name but different predictions. Hand over enough of the experiment to settle the disagreement.

Build an **evaluation harness**, a program that applies the same cases, measurements and decision rules to every candidate. Use [paired_audit.py](/assets/labs/llm/paired_audit.py) beside [retune.py](/assets/labs/llm/retune.py), [story_model.py](/assets/labs/llm/story_model.py) and `story/`. The offline tests use PyTorch. For the full project use the environment from the previous lesson.

## Write the contract before the runner

Reuse the earlier six evaluation nouns. For each noun store the little/big gap before and after, the mean divergence from the original on its red and blue controls and how many of the two control winners changed. Lower gap is the target for this exercise. A row is a **noun**, including all its variants.

Suppose the first noun goes from 0.8 to 0.6 and the second from 0.1 to 0.2. Compute the mean of after minus before. Can we call it consistent improvement?

<details class="check" markdown="1">
<summary>Resample the two rows</summary>

The changes are −0.2 and +0.1, averaging −0.05. If you draw two rows with replacement, you can get the first twice, one of each in either order or the second twice. The four possible means are −0.2, −0.05, −0.05 and +0.1. With more rows, repeat such draws many times, sort the means and keep the middle 95%. That range is a [bootstrap](/ai/monte-carlo/bootstrap/) interval. One noun getting worse matters to the conclusion.

Resampling before and after separately could compare the new score for one noun with the old score for another. Resampling every prompt independently would let related variants count as independent evidence. Keep the full row together.

</details>

## Make failures executable

Before inspecting the reference, implement `assess(rows)`. For this rehearsal accept only if the upper end of the central 95% bootstrap interval for mean change is below zero, at most one of the twelve control winners changes, and mean control divergence is at most 0.02. Zero improvement fails. Use 2,000 draws of the original number of nouns, with replacement.

Write tests for the all-identical model, the boundary at one winner and the case where every noun improves but the control drift is 0.021. Reject repeated noun identifiers in the **source** table. Repetition inside a bootstrap draw is essential.

<details class="check" markdown="1">
<summary>Inspect the rule and try its boundaries</summary>

```python
def assess(rows):
    if not rows or len(set(r["noun"] for r in rows)) != len(rows):
        raise ValueError("Need unique noun pairs")
    delta = [r["after"] - r["before"] for r in rows]
    rng = random.Random(32)
    n = len(rows)
    means = sorted(sum(rng.choices(delta, k=n)) / n for _ in range(2000))
    flips = sum(r["flips"] for r in rows)
    drift = sum(r["drift"] for r in rows) / n
    return {"mean": sum(delta) / n, "interval": [means[49], means[1949]],
            "flips": flips, "drift": drift,
            "passes": means[1949] < 0 and flips <= 1 and drift <= 0.02}
```

The sorted entries at indices 49 and 1,949 are the 50th and 1,950th out of 2,000. This is a simple percentile convention. Six deliberately chosen nouns are too few to infer a population guarantee. Repeating the resampling with 200,000 draws would refine the calculation on these same six nouns. It would bring in no new language.

Run `python paired_audit.py`. Add these cases next to the existing tests.

```python
    assert assess([{**case, "flips": 1, "drift": 0.02}])["passes"]
    assert not assess([{**case, "drift": 0.021}])["passes"]
    assert not assess([{**case, "after": 1.}])["passes"]
```

</details>

## Preserve the evidence

Use a clean output directory. The simplest approach is to keep running from the folder with `story/` and move each completed `audit.json` into a separately named run directory. The program opens the file in exclusive creation mode. It refuses to replace a previous result.

Run `python paired_audit.py --local`. The first candidate is deliberately identical to the original. The second uses the fixed layer-2 edit. The third is the constrained seed-2 adapter. Keep that choice visible because we have already seen its performance.

| Model | Mean change | Resampled interval | Changed winners | Control drift |
| --- | ---: | --- | ---: | ---: |
| Identity | 0 | [0, 0] | 0 | ≈0 |
| Edit | −0.0682 | [−0.0805, −0.0551] | 1 | 0.0102 |
| Edited then tuned | −0.1013 | [−0.1692, −0.0442] | 12 | 8.5152 |

Open the file and locate the original token IDs, training targets, seed, checkpoint revision, PyTorch version, candidate fingerprints and individual observations. Explain how you would distinguish the following incidents before changing code.

- The candidate fingerprints disagree but token IDs match.
- The fingerprints and input IDs match, but one machine swaps a winner on a near tie.
- All rows match, yet the release decisions disagree.

<details class="check" markdown="1">
<summary>Localise the disagreement</summary>

Compare saved weights and training configuration first in the first case. A fingerprint covers named tensors, their types, dimensions and bytes. It does not verify the code that uses them. In the second case compare raw scores, data types, backend settings and operation order. Save the two largest scores for disputed rows. In the third case run the same stored rows through both versions of `assess` without invoking the model. Check thresholds, signs and resampling order.

To rerun a decision from the record, use the following from the experiment folder.

```python
import json
from paired_audit import assess
from story_model import NOUNS

with open("audit.json") as f:
    record = json.load(f)
assert set(record["runs"]) == {"identity", "edit", "locked"}
for name, run in record["runs"].items():
    assert [r["noun"] for r in run["rows"]] == NOUNS[6:]
    assert assess(run["rows"]) == run["result"], name
```

Delete a single row in a copy, recompute the summary and try again. Even a matching summary must fail when an expected case is missing.

Archive the exact source revision, command, package lock, device and backend settings next to the report. A weight fingerprint cannot recreate the weights. Keep the actual approved artifact or reproducible training inputs under the applicable licence and retention policy. These prompts are synthetic. Storing token IDs from customer text can reveal the original words.

</details>

**Hint.** First verify which cases were present. Only then check the arithmetic and interpret the pass flag.

<details class="check" markdown="1">
<summary>Check the evidence before certifying any model</summary>

In the first test block, before `if "--local" in sys.argv:`, include a duplicate ID explicitly.

```python
    try:
        assess([case, case.copy()])
    except ValueError:
        pass
    else:
        raise AssertionError("duplicate accepted")
```

A second draw of one noun during resampling is fine. Two copies in the source give that noun twice the influence from the outset.

For the real run the identity fails on zero improvement. Only the edit passes all three gates. The locked model improves the mean most, yet flips every control winner. The “book” gap even *increases* from 0.30155 to 0.30400. Read the record before moving it, or adjust the path in the replay script.

After running the replay snippet above, append this fault injection. Keep the saved record intact.

```python
run = record["runs"]["edit"]
short = run["rows"][:-1]
print(assess(short))
assert [r["noun"] for r in short] != NOUNS[6:]
print([r["noun"] for r in run["rows"] if r["flips"]])
```

Dropping “ball” removes the only changed winner. A recomputed summary for the shorter table still passes. The ordered noun check in the original replay catches the omission. To rehearse a stricter release requirement, change `flips <= 1` to `flips == 0` in a copy of `assess` and apply it to the complete rows. The edit now fails. Preserve both policies with their names and dates.

</details>

## Independent assessment with a second engineer

Allow four to six hours. Ask a partner to choose a different small open checkpoint or a freshly trained [capstone network](/ai/capstone/the-model/). They should supply ten surprising examples of one behaviour and keep their explanation private. Investigate that same model independently.

Working solo? Try swapping the order of two adjectives before a missing noun. Compare “a small red …” with “a red small …”. For a masked model use a blank. For a decoder stop immediately after the second adjective. Choose two candidate nouns that each occupy one token in both contexts. Record their score gap in each order. A shift in the gap can occur without a change of winner. Decide in advance which effect you are testing. Check the token boundaries and consider how natural each phrase sounds. A well-supported negative result is acceptable.

Before opening any activation, write two competing explanations and one result each would struggle to explain. Reserve new noun families. Adapt only the measurement part of the harness to the new tokenizer and architecture. Include the unchanged model, a self-swap, a matched random change and a check that removing the intervention restores predictions. Test the proposed mechanism on the reserved examples once.

Your partner, or a future reader of your report, should be able to reproduce the decision from the files, change one threshold without retraining, identify the strongest counterexample and find one result that would reverse your conclusion. If any step requires guessing a split, layer, token position or test choice, revise the handover. A change in a score alone is insufficient evidence that you found the mechanism.

**Hint.** Save the scores before deciding whether the swap worked. A second engineer should be able to change the acceptance limit without downloading a model.

<details class="check" markdown="1">
<summary>Worked independent audit with a masked model</summary>

Here is one complete solo submission. Use the [earlier BERT setup](/ai/abliteration/pretrained-model/) with `agreement.py` and `tiny/`. This switches away from the story decoder. For a partner's checkpoint replace the loader, token checks and hook path, then confirm the same controls before comparing results.

**1. Commit to the question.** My outcome is the score of the second candidate noun minus the first. I test the change in this gap when swapping adjective order. I make no claim about which order is good English. Hypothesis A says changing just block 1, head 0 at the blank reproduces the effect. Leaving most of the change unexplained counts against it. Hypothesis B says the other paths are necessary for most of the effect. An accurate reproduction by that one swap, with much worse random controls, counts against B on this test.

**2. Define a pass.** Use the first five noun pairs for debugging. Require mean absolute error below 0.05 on the final five, below the mean error of the random changes and below the error of changing nothing. A random change permutes the observed displacement across 64 entries. This preserves its length. Lock these choices before inspecting results. The ten pairs are ten readouts on the same two prompts, so the reserved pairs check transfer across outputs only.

**3. Run one independent experiment.** Save this as `order.py` beside `agreement.py`. Run `python order.py` once in a folder containing `tiny/` and no previous `order.json`. The first ten words of `pairs` are five development contrasts. The last ten are the reserved five. The script evaluates the frozen test on both groups in one call. If you want to tune the design, use only development outputs until you have locked it. The blank moved from index 3 to 4. The original `splice` helper would target the second adjective. Here the pre-hook explicitly changes only the first sentence’s blank. Each adjacent pair of columns becomes one contrast through `diff`.

```python
import json
import torch
from agreement import load, REV

torch.set_num_threads(1)
tok, net = load()
pairs = "car ball book hat bird boat door box flower house train bus dog cat tree chair shirt dress truck bag".split()
frames = ["a small red [MASK] .", "a red small [MASK] ."]
x = tok(frames, return_tensors="pt").input_ids
assert (x[:, 4] == tok.mask_token_id).all()
assert all(tok.tokenize(n) == [n] for n in pairs)
ids = tok.convert_tokens_to_ids(pairs)
site = net.bert.encoder.layer[1].attention.output.dense
saved = []
def read():
    return net(x).logits[:, 4, ids].reshape(2, 10, 2).diff(dim=2).squeeze(2)

handle = site.register_forward_pre_hook(lambda m, a: saved.append(a[0].clone()))
try:
    base = read()
finally:
    handle.remove()
h = saved[0][0, 4, :64]
step = saved[0][1, 4, :64] - h

def effect(change):
    def replace(m, args):
        v = args[0].clone()
        v[0, 4, :64] = h + change
        return (v,)
    handle = site.register_forward_pre_hook(replace)
    try:
        return read()[0] - base[0]
    finally:
        handle.remove()

torch.testing.assert_close(effect(0 * step), torch.zeros(10))
full = base[1] - base[0]
swap = effect(step)
rng = torch.Generator().manual_seed(8)
random = torch.stack([effect(step[torch.randperm(64, generator=rng)]) for _ in range(20)])
torch.testing.assert_close(read(), base)
with open("order.json", "x") as f:
    json.dump(dict(revision=REV, frames=frames, tokens=x.tolist(), nouns=pairs, ids=ids,
                   base=base.tolist(), swap=swap.tolist(), random=random.tolist()), f)
print(full, swap)
for part in (slice(5), slice(5, 10)):
    swap_error = (full[part] - swap[part]).abs().mean()
    control_error = (full[part] - random[:, part]).abs().mean()
    print(swap_error, control_error)
```

**4. Hand over a decision.** Save the following beside it as `read_order.py`. Run `python read_order.py` to review the stored scores without loading the network.

```python
import json
import torch

with open("order.json") as f:
    record = json.load(f)
assert len(record["nouns"]) == 20 and len(set(record["nouns"])) == 20
base = torch.tensor(record["base"])
full = base[1] - base[0]
errors = (full - torch.tensor(record["swap"])).abs()[5:]
control = (full - torch.tensor(record["random"])).abs()[:, 5:]
nothing = float(full[5:].abs().mean())
assert errors.shape == (5,) and control.shape == (20, 5)
i = 5 + int(errors.argmax())
start = 2 * i
print(record["nouns"][start:start + 2], float(errors.max()))
for limit in (0.05, 0.02):
    print(limit, float(errors.mean()), float(control.mean()), nothing,
          bool(errors.mean() < min(limit, float(control.mean()), nothing)))
```

The reserved mean error is 0.0264 against 0.5596 for the controls and 0.1931 for changing nothing. The random changes alone are a weak bar. All 20 of them missed by more than changing nothing did. The largest miss is train/bus. Swapping adjective order increases the bus-minus-train gap by 0.0780. Swapping the head alone increases it by 0.0343. The average passes 0.05 and fails 0.02. The stricter figure tests how sensitive that decision is to the limit.

I would report that this transplant closely reproduced the measured score changes here. It does not establish necessity. A different head could also suffice. I would reverse the transfer claim if a fresh set of prompts failed the frozen gate or matched random changes did equally well. Hand over both scripts, the JSON, `agreement.py`, environment lock, exact commands and the predeclared plan. With a partner, also list the ten original cases and mark which new prompts remained unseen until the final run.

</details>

Keep the resulting report. [Distillation](/ai/distillation/soft-targets/) raises a related question. Which parts of a model's behaviour should a smaller system inherit?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
define one row for all variants of a noun
compare paired changes under resampling and enforce control limits
audit the unchanged model, edit and adapted copy
record model identities and individual rows for independent review
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import hashlib
import json
import random
import sys
from pathlib import Path

import torch

from story_model import REV, distances, divergence, edit, load, prompts
from retune import adapt, scores


def fingerprint(net):
    h = hashlib.sha256()
    for name, value in sorted(net.state_dict().items()):
        h.update(str((name, value.shape, value.dtype)).encode())
        h.update(value.detach().cpu().contiguous().numpy().tobytes())
    return h.hexdigest()


def assess(rows):
    if not rows or len(set(r["noun"] for r in rows)) != len(rows):
        raise ValueError("Need unique noun pairs")
    delta = [r["after"] - r["before"] for r in rows]
    rng = random.Random(32)
    n = len(rows)
    means = sorted(sum(rng.choices(delta, k=n)) / n for _ in range(2000))
    flips = sum(r["flips"] for r in rows)
    drift = sum(r["drift"] for r in rows) / n
    return {"mean": sum(delta) / n, "interval": [means[49], means[1949]],
            "flips": flips, "drift": drift,
            "passes": means[1949] < 0 and flips <= 1 and drift <= 0.02}


@torch.no_grad()
def audit(net, candidate, x, control, names):
    before, after = [distances(scores(m, x)) for m in (net, candidate)]
    a, b = [scores(m, control) for m in (net, candidate)]
    drift = divergence(a, b).reshape(-1, 2).mean(1)
    flips = (a.argmax(1) != b.argmax(1)).reshape(-1, 2).sum(1)
    rows = [dict(noun=name, before=float(u), after=float(v), drift=float(w), flips=int(k))
            for name, u, v, w, k in zip(names, before, after, drift, flips, strict=True)]
    return {"weights": fingerprint(candidate), "rows": rows, "result": assess(rows)}


if __name__ == "__main__":
    case = dict(noun="a", before=1., after=0., flips=0, drift=0.)
    assert assess([case])["passes"]
    assert not assess([{**case, "flips": 2}])["passes"]
    if "--local" in sys.argv:
        from story_model import NOUNS

        torch.set_num_threads(1)
        tok, net = load()
        x = prompts(tok)
        changed = edit(net, x[:12], 2)
        w = lambda m: m.model.layers[2].mlp.down_proj.weight
        d = torch.linalg.svd(w(net) - w(changed), full_matrices=False).U[:, 0]
        y = torch.tensor(tok.convert_tokens_to_ids(["small", "large"]) * 6)
        tuned, _ = adapt(changed, d, x[:12], y, True, 2)
        control = prompts(tok, ("red", "blue"))[12:]
        record = dict(revision=REV, torch=str(torch.__version__), prompts=x.tolist(),
                      controls=control.tolist(), labels=y.tolist(), seed=2, runs={})
        for name, m in [("identity", net), ("edit", changed), ("locked", tuned)]:
            result = audit(net, m, x[12:], control, NOUNS[6:])
            print(name, result["result"])
            record["runs"][name] = result
        with Path("audit.json").open("x") as file:
            json.dump(record, file, indent=2, allow_nan=False)
    else:
        print("Gate tests passed. Use --local to write audit.json.")
```

</div>
</div>
