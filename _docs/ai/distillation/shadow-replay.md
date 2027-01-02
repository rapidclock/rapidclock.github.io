---
title: "Workshop: Replay a Release Without PyTorch"
description: "Load a compact student in a clean interpreter, test corrupted files, replay requests against a rule and make a rollback decision from paired disagreements."
kind: list
level: Advanced
time: 35 min
lab: llm
prereqs:
  - /ai/distillation/packing-a-student/
next:
  - /ai/distillation/canary-release/
---

The device can read the [90-byte file](/ai/distillation/packing-a-student/). Your colleague wants to replace the old “ends in s” rule today. You have two requirements. Never guess on malformed input. Never introduce a new error on the established regular-word regression suite. Decide whether this release can proceed.

Copy [serve_suffix.py](/assets/labs/llm/serve_suffix.py) and `endings.bin` into an otherwise empty folder. For the rehearsal you can use just the script, which constructs a zero-weight file in memory. Run these commands with Python 3.11 or later.

```bash
python -I -S serve_suffix.py
python -I -S serve_suffix.py endings.bin
```

The flags start an isolated Python interpreter without loading site packages. The second command is a real inference run on the exported parameters. No training code, tensor framework, network or teacher is needed. The operating system and Python still consume memory. Only the binary parameter file fits in 90 bytes.

## Follow a single request

Take “ships”. The last three letters in reverse are s, p and i. In a zero-based English alphabet, s has index 18, p has index 15 and i has index 8. The three slots begin at 0, 26 and 52. The file reader must use entries 18, 41 and 60. Check your implementation before reading the code.

<details class="check" markdown="1">
<summary>Decode the file and build a scorer</summary>

```python
import math
import struct
import sys
from pathlib import Path

FORMAT = "<4sff78b"


def unpack(data: bytes):
    magic, scale, bias, *codes = struct.unpack(FORMAT, data)
    if magic != b"END1" or not (0 < scale < math.inf and math.isfinite(bias)):
        raise ValueError("Invalid model header")

    def gap(word: str) -> float:
        if not (isinstance(word, str) and word.isascii() and word.isalpha() and word.islower()):
            raise ValueError("Expected one lowercase English word")
        total = sum(codes[i * 26 + ord(ch) - 97] for i, ch in enumerate(word[-3:][::-1]))
        return bias + scale * total

    return gap
```

The returned function retains the decoded values between calls. Unpacking happens once per model load. A short word contributes fewer terms, as it did in training. An empty word, punctuation, spaces, uppercase input or a character outside the supported alphabet must take the review path. A valid short lowercase string can still be an unknown word. The guard enforces syntax only.

</details>

## Test failures before the happy path

The first command exercises a zero model. A tied score goes to “is”. Predict how it will handle “dogs” and “a dog”. Then remove the last byte from an in-memory copy and try to read it. What happens if the header changes to END2?

<details class="check" markdown="1">
<summary>Separate model failure from request failure</summary>

A malformed file fails before serving. `struct.unpack` expects the declared size. A wrong version raises `ValueError` even at the correct size. The main block tests both. Reject the candidate and keep the last working model loaded. A malformed request affects only that request. The `serve` function returns “review” for “a dog”. It returns “is” for “dogs” under the zero model.

These checks cannot establish the origin or integrity of a model. A changed byte inside the weights can still form a valid file. Use an approved artefact store, verify the expected release identifier and run known-answer cases before activation.

</details>

## Run in shadow

In a **shadow deployment** the existing service still answers the user. The candidate receives a copy of an eligible request and its result goes only to evaluation. Here the inputs are entirely invented. For actual traffic decide which requests may be copied, where they may go and how long to retain them. If the shadow path fails it must not delay or change the live result.

For each word record the reviewed label, the rule's answer and the candidate's answer. Count a fix only when the rule was wrong and the candidate is right. Count a regression only for the reverse. A review request is a separate outcome in a production report. The two replay groups contain only supported words, so both routes give a decision.

```python
def serve(gap, word: str) -> str:
    try:
        return "are" if gap(word) > 0 else "is"
    except ValueError:
        return "review"


def replay(gap) -> None:
    cases = {"regular": ["dog", "dogs", "bird", "birds", "ship", "ships"],
             "difficult": ["lens", "hens", "child", "children", "foot", "feet"]}
    for name, words in cases.items():
        fixed = broken = old_hits = new_hits = 0
        for i, word in enumerate(words):
            truth = ("is", "are")[i % 2]
            old = "are" if word.endswith("s") else "is"
            new = serve(gap, word)
            fixed += int(old != truth and new == truth)
            broken += int(old == truth and new != truth)
            old_hits += int(old == truth)
            new_hits += int(new == truth)
            print(word, truth, old, new)
        assert new_hits - old_hits == fixed - broken
        print(name, "fixed", fixed, "broke", broken)
        print("correct", old_hits, new_hits)
    assert all(serve(gap, word) == "review" for word in ("", "cat!", "a dog", "CAT", "café", None, 54, b"dog"))
    assert gap("lens") == gap("hens")
```

In this fixture the adjacent words alternate singular and plural, but some are intentionally unrelated. Lens and hens are a collision challenge, not a grammatical pair. These are regression cases, several seen during training. They cannot estimate accuracy on new customers.

## Investigate a tie

**Find the reporting bug.** This deliberately faulty handover claims to summarise the winner-trained file from the pretrained project. Check it against the raw decisions before deciding whether to proceed.

| Group | Cases | Rule correct | Student correct | Fixed | Broke |
| --- | ---: | ---: | ---: | ---: | ---: |
| Regular | 6 | 6 | 5 | 0 | 1 |
| Difficult | 6 | 2 | 3 | 2 | 1 |

The rule gets “lens” wrong and “hens” right. It labels “child” and “foot” singular correctly and misses “children” and “feet”. Recount the difficult group yourself. Is the table consistent with that sentence?

**Hint.** Tick each correct word in the transcript. The change from rule to student can be right even if both absolute counts are wrong.

<details class="check" markdown="1">
<summary>Correct the handover report</summary>

There are **three** correct rule answers in the difficult group, hens, child and foot. The student fixes children and feet and breaks foot. It gets **four** right. The last two columns were correct even though both absolute totals were off by one. Add a check on raw counts, not only on their difference.

Both candidates get nine of twelve overall. The student breaks ships in the regular group. Reject the rollout under the agreed gate. If using the rehearsal file, compile your own counts from its actual output.

</details>

## Follow a second file through the same gate

Keep the first file intact. If you ran the [pretrained archive project](/ai/distillation/transfer-pipeline/), copy `study-v1/checked.bin` into your isolated folder and run `python -I -S serve_suffix.py checked.bin`. Compare the two transcripts one word at a time. Does a better overall score change the decision?

<details class="check" markdown="1">
<summary>Trace the changed decision to a word</summary>

The checked student gets “foot” right. It keeps both fixes on “children” and “feet”. Its difficult-group count rises from four to five, and it now beats the rule by one case overall. It still breaks “ships”. The gate protects every regular word, so this version also stays in shadow.

These files came from different training runs. To isolate filtering, compare `raw.bin` and `checked.bin` from the same archive and inspect the rejected examples. Keep the filenames with the transcripts. Equal file lengths tell you nothing about which student answered.

</details>

## Practise rollback

1. Keep the working rule active. Load the candidate separately. Test version, known words and the review path before swapping a reference to it.
2. Put a counter on decisions made by each version. Run the synthetic replay with the candidate in shadow. Verify the live decision is still the rule's decision for every request.
3. Force a failed load with the truncated copy. Issue the same requests again and check that all live decisions and the active version remain unchanged.
4. Write a release record with the model revision, training mode, exact regression set, failed case and the reason for holding deployment. State what fresh evidence a future candidate must supply.

For a real canary, only a restricted fraction of users receive candidate answers. A shadow test has no such effect. Budget both for latency and memory, define a stop condition in advance, and keep the old version ready throughout the transition.

<details class="check" markdown="1">
<summary>Show the old path still served every request</summary>

**Hint.** Keep the caller's answers and the shadow transcript in separate lists. Load the damaged candidate into a temporary variable so failure cannot replace a working reference.

Save `hold.py` beside `serve_suffix.py` and `endings.bin`. Run `python -S hold.py`. We leave off `-I` here because the driver imports a neighbouring script.

```python
import struct
from collections import Counter
from pathlib import Path
from serve_suffix import serve, unpack

active = "rule"
counts = Counter()
def requests(candidate):
    live, shadow = [], []
    for word in ["dog", "dogs", "ship", "ships", "CAT"]:
        answer = "are" if word.endswith("s") else "is"
        live.append(answer if word.isascii() and word.isalpha() and word.islower() else "review")
        counts[active] += 1
        if candidate is not None:
            shadow.append(serve(candidate, word))
            counts["shadow"] += 1
    print(live, shadow)
    return live

data = Path("endings.bin").read_bytes()
candidate = unpack(data)
assert serve(candidate, "CAT") == "review"
first = requests(candidate)
assert first == ["is", "are", "is", "are", "review"]
try:
    replacement = unpack(data[:-1])
except struct.error:
    replacement = None
else:
    raise AssertionError("truncated file loaded")
assert requests(replacement) == first and active == "rule"
assert counts == {"rule": 10, "shadow": 5}
```

The counters include “CAT”, which goes to review in both passes. The second pass has no usable shadow model, yet all five caller responses survive. A sample record for the winner-trained file would say “Hold seed 1 END1 from pretrained winners. Keep suffix rule v1. One regression on ships in the six regular cases. Recheck all twelve replay cases, invalid inputs and failed load recovery before reconsideration.” Attach the digest, the full printed transcript and training revision to distinguish builds with the same header.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
load the versioned bytes without importing the training framework
reject a truncated file and an unknown version
run valid words through both the current rule and the candidate
send unsupported inputs to review
summarise fixes and regressions for each group
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import math
import struct
import sys
from pathlib import Path

FORMAT = "<4sff78b"


def unpack(data: bytes):
    magic, scale, bias, *codes = struct.unpack(FORMAT, data)
    if magic != b"END1" or not (0 < scale < math.inf and math.isfinite(bias)):
        raise ValueError("Invalid model header")

    def gap(word: str) -> float:
        if not (isinstance(word, str) and word.isascii() and word.isalpha() and word.islower()):
            raise ValueError("Expected one lowercase English word")
        total = sum(codes[i * 26 + ord(ch) - 97] for i, ch in enumerate(word[-3:][::-1]))
        return bias + scale * total

    return gap


def serve(gap, word: str) -> str:
    try:
        return "are" if gap(word) > 0 else "is"
    except ValueError:
        return "review"


def replay(gap) -> None:
    cases = {"regular": ["dog", "dogs", "bird", "birds", "ship", "ships"],
             "difficult": ["lens", "hens", "child", "children", "foot", "feet"]}
    for name, words in cases.items():
        fixed = broken = old_hits = new_hits = 0
        for i, word in enumerate(words):
            truth = ("is", "are")[i % 2]
            old = "are" if word.endswith("s") else "is"
            new = serve(gap, word)
            fixed += int(old != truth and new == truth)
            broken += int(old == truth and new != truth)
            old_hits += int(old == truth)
            new_hits += int(new == truth)
            print(word, truth, old, new)
        assert new_hits - old_hits == fixed - broken
        print(name, "fixed", fixed, "broke", broken)
        print("correct", old_hits, new_hits)
    assert all(serve(gap, word) == "review" for word in ("", "cat!", "a dog", "CAT", "café", None, 54, b"dog"))
    assert gap("lens") == gap("hens")


if __name__ == "__main__":
    data = struct.pack(FORMAT, b"END1", 1., 0., *([0] * 78))
    if len(sys.argv) == 2:
        data = Path(sys.argv[1]).read_bytes()
    else:
        print("Testing a zero model. Pass the path to endings.bin for a real replay.")
    for invalid in (data[:-1], b"END2" + data[4:]):
        try:
            unpack(invalid)
        except (ValueError, struct.error):
            pass
        else:
            raise AssertionError("Bad file accepted")
    replay(unpack(data))
```

</div>
</div>
