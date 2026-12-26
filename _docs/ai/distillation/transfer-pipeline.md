---
title: "Project: Rebuild a Teacher Archive and Its Students"
description: "Generate and audit training replies, train four students, pack the results and replay the decision without calling the teacher."
kind: list
level: Advanced
time: 65 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/distillation/packing-a-student/
next:
  - /ai/distillation/shadow-replay/
---

A team hands you four files named `best.bin` from different experiments. Each is 90 bytes. One engineer says a data filter fixed two failures. Another says the team could have reached the same result without a teacher. Which claim would you sign?

Build a run that someone else can inspect after the teacher service has disappeared. The reference pipeline generates sentences, requests **completed answers only** from a two-choice teacher, audits coverage, trains four students and writes the packed models and observations into a new directory. No score table crosses the boundary from teacher to student.

## Collect the components

Use the environment from [the pretrained teacher](/ai/distillation/pretrained-teacher/) with [agreement.py](/assets/labs/llm/agreement.py), [corpus.py](/assets/labs/llm/corpus.py), [pupil.py](/assets/labs/llm/pupil.py), [pack_student.py](/assets/labs/llm/pack_student.py), [serve_suffix.py](/assets/labs/llm/serve_suffix.py) and [transfer_run.py](/assets/labs/llm/transfer_run.py) together. All six are in `assets/labs/llm` in a checkout. Write runs in your own experiment directory. The full study reuses the `tiny/` folder from [BERT](/ai/abliteration/pretrained-model/).

Run these commands before loading any checkpoint.

```bash
python transfer_run.py --save rule-v1
python transfer_run.py --replay rule-v1
```

The first pass uses a teacher that chooses “are” for words ending in s. It writes a new directory. The second reads exactly those files and verifies the decisions without retraining. Repeating the save command with the same name must fail. Pick a fresh name for a fresh run. A partially written directory is an interrupted run until replay succeeds.

## Make the unit of learning explicit

Use 24 noun families in the established order. Each family has two forms. Generate three sentence frames per form and put the first twelve families in training. Never buy teacher completions for the remaining families. A retry duplicates the first training row. Before running, calculate the number of requests, training rows, evaluation rows and unique possible word inputs.

**Hint.** Start with one family. Two forms in three frames give six questions but just two word inputs. The copied reply adds a record without a new request.

<details class="check" markdown="1">
<summary>Check the ledger before inspecting accuracy</summary>

There are 72 training prompts with one completion each, then one copied record. We simulate the duplicated response locally. There are 72 held-out prompt records with no replies. The file has 145 lines. A single batched call can supply many completions. Count calls and chargeable items separately.

The [suffix student](/ai/distillation/student-capacity/) ignores everything except the last three letters of the word. There are 48 distinct words overall. The 24 training words yield only 22 different feature vectors. “Man” and “woman” share an ending, as do “men” and “women”. “Here” and “on the road” can change the teacher's answer but cannot change this student's input. A row-weighted loss may give extra influence to forms on which the teacher makes fewer errors.

</details>

## Keep the failures

Open `rows.jsonl`. Each line is an independent JSON record. Find both forms of “child” and compare `truth` with `reply`. The truth comes from the approved noun list. The teacher never supplies its own answer key. Keep rejected rows in this archive so a later reviewer can change the filtering policy.

```python
def generate(local):
    words = PAIRS.split()
    source = REV if local else "suffix-rule-v1"
    if local:
        tok, net = load()
    rows = []
    for tail in ("here", "in the room", "on the road"):
        frame = "the {} [MASK] " + tail + " ."
        if local:
            x = batch(tok, frame)[:24]
            z = net(x).logits[:, 3, [tok.vocab["is"], tok.vocab["are"]]]
            replies = [("is", "are")[i] for i in z.argmax(1)]
        else:
            replies = ["are" if w.endswith("s") else "is" for w in words[:24]]
        for i, word in enumerate(words):
            split = "train" if i < 24 else "check"
            rows.append(Row(words[i - i % 2], split, frame.format(word),
                            ("is", "are")[i % 2], replies[i] if i < 24 else "", source))
    return rows + [rows[0]]
```

The rehearsal keeps 63 rows. Nine wrong labels and one duplicate are rejected. Three plural forms disappear entirely. The guard against losing an entire output class still passes. Add a stricter guard requiring both forms of every training family. Does the rehearsal qualify?

For the full experiment run `python transfer_run.py --local --save study-v1`. The local teacher compares the two allowed verb scores and exposes just the winner. It keeps 67 training rows after five wrong answers and a duplicate. Every form still occurs.

<details class="check" markdown="1">
<summary>Check the missing forms before spending another training run</summary>

**Hint.** `counts` is indexed by individual words. Comparing its keys against all 24 training words catches holes hidden by the two-class guard. In a scratch copy, add this after `counts = Counter(...)` inside `pipeline`.

```python
missing = sorted(set(words[:24]) - set(counts))
if missing:
    raise ValueError(f"Missing training forms: {missing}")
```

Run the copy without `--save`. The rehearsal must stop on children, men and women. For example, all three frames receive “is” for children. The three discarded frames leave one missing form. The pretrained run with `--local` passes this stricter gate. Restore the original file to complete the four comparisons.

To isolate the two filters, insert `("deduplicated", raw[:-1])` and `("correct", [r for r in raw if r.reply == r.truth])` as additional entries in the list following `for name, records in`. Here the last raw row is the deliberately appended copy. Check `raw[-1] == raw[0]` before dropping it. Run without `--save` because the replay format expects exactly four models.

</details>

## Fit four explanations for the result

Fit the same architecture and seed with four different sets of rows. The raw run deliberately includes the duplicate. The checked run uses every surviving sentence. The one-per-word run retains one verified answer per observed word, irrespective of the number of surviving contexts. The reference run has access to the approved labels for all 24 training words.

Deploy each student's rounded parameters in memory with the same [binary reader](/ai/distillation/packing-a-student/). Score each held-out word **once**. The independent variable here is the training archive. The held-out noun forms, feature extractor, optimiser step count and reader stay fixed.

| Archive | Rehearsal rows | Rehearsal errors | Pretrained rows | Pretrained errors |
| --- | ---: | ---: | ---: | ---: |
| Raw replies | 73 | 2 | 73 | 3 |
| Checked replies | 63 | 2 | 67 | 1 |
| One per observed word | 21 | 2 | 24 | 1 |
| Approved labels | 24 | 1 | 24 | 1 |

<details class="check" markdown="1">
<summary>Read the disagreement before attributing the gain</summary>

The raw pretrained run misses “student”, “students” and “ships”. The three remaining runs miss only “ships”. Filtering plus deduplication improved the observed result. To separate them rerun with just deduplication and then just correctness filtering. With the pretrained teacher, deduplication alone leaves 72 rows and three errors. Correctness filtering alone leaves 68 rows and one error. A single seed and a familiar benchmark leave the size of the effect uncertain.

The verifier already knows every training answer. Once every form survives, the one-per-word targets contain exactly the approved information. The teacher adds no measured value over those labels here. If the real validator can check only spelling or structure, it cannot implement our correctness filter. Price the missing human review before proposing that pipeline.

</details>

## Test the handover

A **run manifest** is a record linking the choices, inputs and outputs of one experiment. Inspect `manifest.json` and locate the producer revision, seed, software version, retained counts and per-model digests. Run `python transfer_run.py --replay study-v1`. It recalculates the audit and uses the binary files to reconstruct the error lists. It still needs the Python modules and their import dependencies.

**Break it on purpose.** Work in a copy of the output directory. Replace `raw.bin` with `checked.bin`. Replay should stop on the model digest. Restore the file and change one character in the archive. The archive digest must stop the run before the new data are interpreted. These checks detect inconsistent copies. A person able to rewrite the entire manifest could replace the expected measurements too. Keep the trusted record separately in your experiment store.

## Hand off a different client

Now the service can supply only 36 new completions. The client cares twice as much about mistakes on irregular forms. Decide how to assign calls across families and templates. Give the reviewer a frozen allocation, a cost per retained form and a result compared with spending the budget on human labels. Group the split by noun family before generating any variants.

Do not select on the same 24 familiar evaluation words again. Collect independently approved forms and document their provenance. Keep the code revision, package lock and data permissions next to the manifest. Pass the selected artifact to [the shadow replay](/ai/distillation/shadow-replay/). There is no obligation to release a student that ties the simpler baseline.

<details class="check" markdown="1">
<summary>Price one possible handover before collecting the new data</summary>

**Hint.** Count distinct forms retained separately from accepted sentences. Write the evaluation rule down before looking at any replies.

Suppose the training allocation includes three irregular families and nine regular ones. Request all three frames for both forms of each irregular family (18 completions). Give both forms of each regular family one frame each (18 more), rotating the three frames in a fixed order. This covers 24 distinct forms. An alternative would cover more families with fewer retries. The extra contexts here give difficult families another chance to produce an acceptable label.

Here is an illustrative budget, with no claim about a live service. Charge one credit per completion, assume automatic review is free and suppose 21 forms survive. Each costs 36 / 21, about 1.71 credits. At 1.5 credits per human label the same budget buys all 24 for 1.50 each. If the checker already supplies authoritative labels for free, include those as a third baseline.

On a fresh test with six irregular and eighteen regular forms, suppose the student misses two irregulars and one regular while the human-label model misses one irregular and three regulars. Both pay five weighted errors out of 30 possible points. Prefer the cheaper source per retained form in this example. Replace the illustrative costs and error counts with measurements before making a purchasing decision. Keep a separate record of the individual failures even on a weighted tie.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
generate prompts after assigning families to splits
collect teacher replies only on training rows and keep rejection evidence
train, pack and compare four students on the same held-out words
recompute the audit and replay the decisions from stored artifacts
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import hashlib
import json
import sys
from collections import Counter
from dataclasses import asdict
from pathlib import Path

import torch

from agreement import PAIRS, REV, batch, load
from corpus import Row, audit
from pack_student import pack
from pupil import features, fit
from serve_suffix import serve, unpack


def generate(local):
    words = PAIRS.split()
    source = REV if local else "suffix-rule-v1"
    if local:
        tok, net = load()
    rows = []
    for tail in ("here", "in the room", "on the road"):
        frame = "the {} [MASK] " + tail + " ."
        if local:
            x = batch(tok, frame)[:24]
            z = net(x).logits[:, 3, [tok.vocab["is"], tok.vocab["are"]]]
            replies = [("is", "are")[i] for i in z.argmax(1)]
        else:
            replies = ["are" if w.endswith("s") else "is" for w in words[:24]]
        for i, word in enumerate(words):
            split = "train" if i < 24 else "check"
            rows.append(Row(words[i - i % 2], split, frame.format(word),
                            ("is", "are")[i % 2], replies[i] if i < 24 else "", source))
    return rows + [rows[0]]


def replay(folder):
    content = (folder / "rows.jsonl").read_bytes()
    manifest = json.loads((folder / "manifest.json").read_text())
    assert manifest["schema"] == 1
    assert hashlib.sha256(content).hexdigest() == manifest["archive"]
    rows = [Row(**json.loads(line)) for line in content.splitlines()]
    assert all(r.source == manifest["source"] for r in rows)
    kept, reasons = audit(rows)
    assert dict(reasons) == manifest["rejected"]
    assert Counter(r.text.split()[1] for r in kept) == manifest["counts"]
    assert set(manifest["models"]) == {"raw", "checked", "one", "labels"}
    for name, record in manifest["models"].items():
        data = (folder / (name + ".bin")).read_bytes()
        assert hashlib.sha256(data).hexdigest() == record["digest"]
        gap = unpack(data)
        words = PAIRS.split()[24:]
        answers = [serve(gap, w) for w in words]
        assert answers == record["decisions"]
        assert [w for i, w in enumerate(words) if answers[i] != ("is", "are")[i % 2]] == record["errors"]
    print("Archive and four packed models verified")


def pipeline(rows, output):
    kept, reasons = audit(rows)
    raw = [r for r in rows if r.split == "train"]
    assert len(raw) == len(kept) + sum(reasons.values())
    print("raw", len(raw), "kept", len(kept), dict(reasons))
    words = PAIRS.split()
    if any(r.reply not in {"is", "are"} for r in raw):
        raise ValueError("The raw baseline requires binary answers")
    trusted = {r.text.split()[1]: r for r in raw}
    if set(trusted) != set(words[:24]):
        raise ValueError("Unexpected training vocabulary")
    counts = Counter(r.text.split()[1] for r in kept)
    print("missing", [w for w in words[:24] if not counts[w]])
    balanced = list({r.text.split()[1]: r for r in kept}.values())
    present = {r.truth for r in balanced}
    if present != {"is", "are"}:
        raise ValueError("An entire class is missing")
    reports = {}
    for name, records in [("raw", raw), ("checked", kept), ("one", balanced),
                          ("labels", [trusted[w] for w in words[:24]])]:
        x = features([r.text.split()[1] for r in records])
        y = torch.tensor([int((r.truth if name == "labels" else r.reply) == "are")
                          for r in records])
        net = fit(x, y, None, "labels", 1)
        binary = pack(net, 0)
        gap = unpack(binary)
        decisions = [serve(gap, w) for w in words[24:]]
        errors = [w for i, w in enumerate(words[24:]) if decisions[i] != ("is", "are")[i % 2]]
        print(name, len(y), len(errors), errors)
        reports[name] = dict(errors=errors, decisions=decisions,
                             digest=hashlib.sha256(binary).hexdigest())
        if output:
            (output / (name + ".bin")).write_bytes(binary)
    if output:
        content = "".join(json.dumps(asdict(r), sort_keys=True) + "\n" for r in rows).encode()
        (output / "rows.jsonl").write_bytes(content)
        manifest = dict(schema=1, source=rows[0].source, seed=1, torch=str(torch.__version__),
                        archive=hashlib.sha256(content).hexdigest(), rejected=dict(reasons),
                        counts=dict(counts), models=reports)
        (output / "manifest.json").write_text(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    torch.set_num_threads(1)
    if not __debug__:
        raise RuntimeError("Enable assertions for verification")
    if "--replay" in sys.argv:
        replay(Path(sys.argv[sys.argv.index("--replay") + 1]))
        sys.exit(0)
    out = Path(sys.argv[sys.argv.index("--save") + 1]) if "--save" in sys.argv else None
    if out:
        out.mkdir(exist_ok=False)
    pipeline(generate("--local" in sys.argv), out)
    if out:
        replay(out)
```

</div>
</div>
