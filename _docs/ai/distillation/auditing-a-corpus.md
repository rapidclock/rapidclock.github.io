---
title: "Workshop: What Survived the Data Filter?"
description: "Build a text-only teacher archive. Catch two kinds of leakage, track rejected examples and recover a missing skill without contaminating the test set."
kind: list
level: Advanced
time: 35 min
lab: llm
prereqs:
  - /ai/distillation/checking-the-working/
next:
  - /ai/distillation/different-tokenizers/
---

The [worked-answer experiment](/ai/distillation/checking-the-working/) showed that a filter can erase a skill. Now a second team sends you an archive of completed teacher replies. The service returns text only. Your first job is to decide whether to train on it at all.

Imagine a writing assistant for learners. It fills a blank with “is” or “are”. You have a small, independently reviewed list of noun forms. You can generate thousands of sentences from templates for almost nothing. A teammate proposes generating everything, splitting the rows at random and keeping the teacher's correct replies. Find two ways this can flatter your results.

## Start with one record

Write this on paper before creating [corpus.py](/assets/labs/llm/corpus.py). Use Python 3.11 or later. This workshop needs no packages.

```text
family   split    text                     truth   reply   source
child    train    the children ___ here    are     is      fixture-v1
```

The family identifies related prompts. The truth comes from the reviewed list. The reply is what the teacher actually said. Preserve both. If you overwrite a mistake with a corrected label, a later investigator cannot tell whether the gain came from the teacher or the editor.

The source names our deterministic pretend teacher. For an external teacher, first check permission to use its outputs for training. Record the model revision, prompt template, generation settings, licence and review status. Treat a second sample from the same prompt as a new attempt with the same family. Do not send private data to build this archive.

## Choose the unit that must be new

If `the child ___ here` is in training and `the children ___ here` appears in the test, you can measure performance on a new form of a familiar noun. You cannot claim success on a new noun family. To ask that question, allocate entire families before generating variants.

Two teams could use different family identifiers for the same sentence. Build a second check from the text. Convert case and collapse runs of whitespace. Try normalising `THE  DOG ___ HERE` by hand. Keep punctuation because the blank is meaningful. On a programming task even these whitespace changes could destroy meaning.

<details class="check" markdown="1">
<summary>Build a row and a comparison key</summary>

```python
from collections import Counter
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Row:
    family: str
    split: str
    text: str
    truth: str
    reply: str
    source: str = "fixture-v1"


def key(text: str) -> str:
    return " ".join(text.casefold().split())
```

Use one dictionary to remember the first split that owned each key. Prefix each key with its type so a family called dog cannot accidentally collide with a text called dog. Python's `setdefault` inserts only if missing and returns the stored owner.

</details>

## Fail closed on leakage

A row that crosses a split invalidates the comparison. Stop the build and show which key crossed. Do this **before** looking at reply quality. If duplicate test prompts disappear only when the teacher gets them wrong, even the process of cleaning the archive depends on the answers.

For training rows, reject malformed replies first, then incorrect labels, then duplicate accepted examples. Keep one reason per discarded row. A malformed response must not occupy a slot that prevents a later verified reply from being used. Validation and test questions stay intact, including the ones the teacher missed.

<details class="check" markdown="1">
<summary>Implement the two passes</summary>

```python
def audit(rows: list[Row]) -> tuple[list[Row], Counter]:
    owners = {}
    for r in rows:
        for k in [("family", r.family), ("text", key(r.text))]:
            if owners.setdefault(k, r.split) != r.split:
                raise ValueError(f"Split leak: {k}")
    kept, seen, reasons = [], set(), Counter()
    for r in rows:
        if r.split != "train":
            continue
        if r.reply not in {"is", "are"}:
            reasons["format"] += 1
        elif r.reply != r.truth:
            reasons["wrong"] += 1
        elif key(r.text) in seen:
            reasons["duplicate"] += 1
        else:
            seen.add(key(r.text))
            kept.append(r)
    return kept, reasons
```

Our fixture has one trusted truth per sentence and an explicit split. For a real import reject unknown split names and conflicting reference labels before filtering. A set of accepted strings cannot resolve a disagreement between reviewers. Quarantine those cases with their provenance.

</details>

## Make a teacher you can distrust

The fixture teacher calls every noun ending in s plural. It emits bare words. The importer also receives one repeated question with different capitalisation and one longer explanation. Which failure counter should the explanation increment if a valid answer already exists?

```python
def make() -> list[Row]:
    pairs = ["dog dogs", "book books", "child children", "man men", "foot feet"]
    rows = []
    for i, pair in enumerate(pairs):
        a, b = pair.split()
        for word, truth in [(a, "is"), (b, "are")]:
            reply = "are" if word.endswith("s") else "is"
            split = "train" if i < 4 else "test"
            rows.append(Row(a, split, "the " + word + " ___ here", truth, reply))
    return rows + [replace(rows[0], text=" THE  DOG ___ HERE "),
                   replace(rows[2], reply="is because it is one book")]
```

If building from fragments, append the `if __name__` block from “In code” below. Run `python corpus.py`. The ten training attempts give six accepted rows, two incorrect answers, one duplicate and one format error. Two held-out rows never enter those counts. Compare the four families before celebrating six correct labels.

| Family | Singular kept | Plural kept |
| --- | --- | --- |
| dog | yes | yes |
| book | yes | yes |
| child | yes | no |
| man | yes | no |

{% include drill.html id="archive-gaps" %}

Every accepted plural ends in s. The teacher's shortcut has become a property of the dataset. Even a perfect optimiser has no example of an irregular plural here.

## Repair the archive and attack the repair

1. Delete the family check while keeping the text check. Which planted failure gets through? Restore it, then remove only the text check.
2. Preserve the raw archive. Create a reviewed copy of each incorrect training row using the trusted label and an explicit new source. Count the accepted classes and the contribution of each source.
3. Suppose the next task uses open-ended text and no trusted list. Explain why simply asking the same deterministic teacher ten times may leave the same hole.

**Hint.** Inspect the two `replace` calls in the last loop. Track which of the two keys stays the same in each case. For the repair, append reviewed copies only for well-formed incorrect training replies, then count the retained rows.

<details class="check" markdown="1">
<summary>Check the tests and the repaired mix</summary>

The first planted leak uses a new sentence from dog. The second gives the original sentence a new family. Each test defeats one check in isolation.

Inside the main block after creating `rows`, try this separate comparison.

```python
    reviewed = [replace(r, reply=r.truth, source="human-v1") for r in rows
                if r.split == "train" and r.reply in {"is", "are"} and r.reply != r.truth]
    repaired, _ = audit(rows + reviewed)
    print(Counter(r.truth for r in repaired), Counter(r.source for r in repaired))
```

The new training view has four examples per class, six from the fixture and two reviewed. Keep the original six-row run as a baseline. If the trusted list can supply every correct answer, train a label-only baseline too. In this particular example the list could serve the product directly.

For open answers collect human judgements on a stratified sample including rejects. Record both the acceptance rate and the fraction of accepted answers that reviewers endorse in each group. Change the source of evidence when the missing group has no correct proposals. Retrying the same deterministic generator cannot add diversity.

</details>

## Catch a disagreement inside one split

The comparison key for `THE  DOG ___ HERE` is `the dog ___ here`. Suppose two reviewers agree on this key, disagree about its truth and both submit a matching reply. Can the duplicate check decide which label is safe to use?

**Hint.** Follow `seen` through the loop. Now reverse the two records. Look for a way to make the decision independent of the file order.

<details class="check" markdown="1">
<summary>Exercise the importer with conflicting labels</summary>

Save `conflict.py` beside the restored `corpus.py` and run `python conflict.py`.

```python
from dataclasses import replace
from corpus import audit, key, make

def validate(rows):
    truths = {}
    for row in rows:
        if row.split not in {"train", "validation", "test"}:
            raise ValueError("unknown split")
        name = key(row.text)
        if truths.setdefault(name, row.truth) != row.truth:
            raise ValueError("conflicting truth")
    return audit(rows)

first = make()[0]
second = replace(first, truth="are", reply="are", source="reviewer-b")
for rows in ([first, second], [second, first]):
    print(audit(rows)[0][0].truth)
    try:
        validate(rows)
    except ValueError as error:
        print(error)
    else:
        raise AssertionError("unresolved conflict accepted")
assert validate(make()) == audit(make())
```

The original importer keeps “is” in one order and “are” in the other. Both orders now stop with `conflicting truth`. Ask the reviewers to reconcile the source records before rebuilding. The last assertion checks that adding the guard leaves the original fixture alone. For a task with multiple valid answers the policy for resolving labels must reflect that, too.

</details>

## Move to a real teacher

A service that returns “is” cannot tell you how close “are” came. To use a different tokenizer, keep the original prompt and the accepted text together. Encode them with the student's tokenizer and verify the answer span by decoding it. If a boundary merges with the preceding space, tokenising the two pieces separately can give a different sequence. Test the entire formatted example.

A [later project](/ai/distillation/pretrained-teacher/) lets you compare that text-only signal with a teacher that also exposes scores. Freeze the evaluation families before you look at either.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
build an archive with reviewed answers and a flawed text teacher
check ownership of both family and normalised prompt across splits
validate training replies and record why each rejection occurred
inspect coverage by family and plant two different leaks
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import Counter
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Row:
    family: str
    split: str
    text: str
    truth: str
    reply: str
    source: str = "fixture-v1"


def key(text: str) -> str:
    return " ".join(text.casefold().split())


def audit(rows: list[Row]) -> tuple[list[Row], Counter]:
    owners = {}
    for r in rows:
        for k in [("family", r.family), ("text", key(r.text))]:
            if owners.setdefault(k, r.split) != r.split:
                raise ValueError(f"Split leak: {k}")
    kept, seen, reasons = [], set(), Counter()
    for r in rows:
        if r.split != "train":
            continue
        if r.reply not in {"is", "are"}:
            reasons["format"] += 1
        elif r.reply != r.truth:
            reasons["wrong"] += 1
        elif key(r.text) in seen:
            reasons["duplicate"] += 1
        else:
            seen.add(key(r.text))
            kept.append(r)
    return kept, reasons


def make() -> list[Row]:
    pairs = ["dog dogs", "book books", "child children", "man men", "foot feet"]
    rows = []
    for i, pair in enumerate(pairs):
        a, b = pair.split()
        for word, truth in [(a, "is"), (b, "are")]:
            reply = "are" if word.endswith("s") else "is"
            split = "train" if i < 4 else "test"
            rows.append(Row(a, split, "the " + word + " ___ here", truth, reply))
    return rows + [replace(rows[0], text=" THE  DOG ___ HERE "),
                   replace(rows[2], reply="is because it is one book")]


if __name__ == "__main__":
    rows = make()
    good, rejected = audit(rows)
    print(len(good), rejected)
    assert rejected == {"format": 1, "wrong": 2, "duplicate": 1}
    assert len(good) == 6
    for family in ["dog", "book", "child", "man"]:
        print(family, [r.truth for r in good if r.family == family])
    for changed in [replace(rows[0], split="test", text="a dog ___ there"),
                    replace(rows[0], split="test", family="other")]:
        try:
            audit(rows + [changed])
        except ValueError as error:
            print(error)
        else:
            raise AssertionError("Leak went undetected")
```

</div>
</div>
