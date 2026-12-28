---
title: "Workshop: A Teacher and Student With Different Tokenizers"
description: "Recover a distribution over complete replies from incompatible token paths. Teach a student when to stop and catch a tempting but incorrect vocabulary mapping."
kind: list
level: Advanced
time: 35 min
lab: llm
prereqs:
  - /ai/distillation/auditing-a-corpus/
next:
  - /ai/distillation/pretrained-teacher/
---

The billing assistant may return “billing”, “billing now” or “access”. An older teacher can generate the first answer as either one token or two. The student has a single word for billing. A teammate matches the vocabulary entries with identical spelling and discards all other scores. How much of the teacher's answer did they lose?

Use [different_tokens.py](/assets/labs/llm/different_tokens.py) with Python 3.11 or newer. We will solve a tiny case exactly. The assumptions are deliberately stronger than the ones you usually get from a hosted teacher. At the end you will decide which steps can survive a change of API.

## Start with the completed replies

Every row below is a possible generated sequence. Its probability already includes the final end token. The teacher uses subword pieces, including one that starts with a space. Our student uses words separated by a single space and its own stop token.

| Teacher output path | Probability |
| --- | ---: |
| `bill` → `ing` → end | 0.30 |
| `billing` → end | 0.10 |
| `billing` → `" now"` → end | 0.20 |
| `acc` → `ess` → end | 0.40 |

A tokenizer may choose a single canonical segmentation when encoding text. A generator can still emit several token sequences that decode to the same text. Do not assume that encoding the decoded teacher reply reproduces the sampled path.

First calculate three numbers without coding. What probability does the teacher put on the first token `billing`? On finishing with exactly “billing”? On the student's first word being billing?

<details class="check" markdown="1">
<summary>Three similar questions, three different events</summary>

The literal teacher token begins the second and third paths, probability 0.30. Exactly “billing” comes from the first two paths, probability 0.40. The student must start with billing for all of the first three paths, probability 0.60. Aligning the literal token misses half of the probability of that first student word.

</details>

## Give each answer one identity

Write a function that accepts the four paths. List only paths with positive probability. Check for end markers, decode each path and add its mass to the completed text. An ordinary dictionary assignment would overwrite one path. Try that mistake and inspect the total. With these rows in order it drops to 0.70.

```python
from collections import Counter, defaultdict
from math import isclose, prod


def strings(paths: list[tuple[tuple[str, ...], float]]) -> Counter:
    mass = Counter()
    for pieces, probability in paths:
        assert pieces[-1] == "<end>" and probability > 0
        mass["".join(pieces[:-1])] += probability
    assert isclose(sum(mass.values()), 1.)
    return mass
```

The fixture uses simple concatenation. A real byte-level tokenizer can split a character across tokens. Decode a complete sequence with the original tokenizer and its documented handling of special tokens. Check exact whitespace, Unicode and any normalisation at the application boundary. Collapsing two different code snippets or account identifiers could create false agreement.

## Build a student with a table of prefixes

Make one row for every student prefix. Begin with the empty tuple. For each answer add its weight to every transition along the path, including the stop transition. This gives a prefix tree, often called a **trie**. The student stores a separate categorical distribution at each visited prefix.

| Prefix | Unnormalised next-token weights |
| --- | --- |
| Empty | billing 0.6, access 0.4 |
| billing | stop 0.4, now 0.2 |
| billing now | stop 0.2 |
| access | stop 0.4 |

Now divide each entry by its own row total. What should the student do *given* that billing has already appeared? It must stop two times out of three. Setting the stop probability to 0.4 would incorrectly charge the chance of reaching billing a second time.

<details class="check" markdown="1">
<summary>Fit the student and replay it</summary>

```python
def transfer(mass: Counter) -> dict:
    counts = defaultdict(Counter)
    for text, weight in mass.items():
        tokens = tuple(text.split(" ")) + ("<stop>",)
        assert " ".join(tokens[:-1]) == text
        for i, token in enumerate(tokens):
            counts[tokens[:i]][token] += weight
    return {prefix: {token: weight / row.total() for token, weight in row.items()}
            for prefix, row in counts.items()}


def replay(table: dict, text: str) -> float:
    tokens = tuple(text.split(" ")) + ("<stop>",)
    return prod(table[tokens[:i]][token] for i, token in enumerate(tokens))
```

This is a fitted model with one free row per prefix. A neural network trained on weighted completed sequences would share parameters across rows and might not match all of them. A loss that divides each answer by its individual length would give long answers less weight per transition and change this target.

</details>

## Verify what a user sees

Append the main block from “In code” and run `python different_tokens.py`. Expect first-word probabilities 0.6 and 0.4. The billing row prints 0.667 and 0.333 when rounded. The final assertion multiplies unrounded probabilities along every complete student path.

**Break it on purpose.** In `transfer` only, change `enumerate(tokens)` to `enumerate(tokens[:-1])`. Keep the stop token in the token list for the decoding check. At the billing prefix the only remaining continuation is now. The student can no longer finish with the short reply. The first replay fails with `KeyError: '<stop>'` because the billing row never counted a stop. Matching only first words would have passed.

## Handle an incomplete teacher

A service gives you just the two most likely paths from the original table. They cover 0.70 of the mass. Can you recover the student's exact probability of starting with billing?

**Hint.** Cover the hidden paths with your hand. Allocate all their mass to billing, then to access. The visible observations must agree in both worlds.

<details class="check" markdown="1">
<summary>Bound what you cannot see</summary>

The visible paths are access at 0.40 and the split billing at 0.30. If the remaining 0.30 all begins with billing, the result is 0.60. If none does, it is 0.30. Renormalising just the visible paths gives about 0.429, an estimate under a different distribution. Per-token top scores would be weaker evidence still because they describe individual steps, not complete path probabilities.

</details>

## Choose a method for an unfamiliar API

- **Complete texts only.** Collect permitted samples, check them with a task judge and use [the archive workflow](/ai/distillation/auditing-a-corpus/). Record sampling settings. Greedy repetitions cannot reveal a distribution over alternatives.
- **Scores for a closed set of answers.** Decide whether the task is conditional on that set. Account for termination, multiple paths and unreported mass. Check each answer under both tokenizers.
- **Open generation with shared token IDs.** Verify the entire mapping and the actual prefix before comparing distributions. A shared vocabulary size alone is weak evidence.
- **Open generation with different vocabularies.** Enumerating all paths is generally infeasible. Begin with sequence-level transfer. Evaluate any approximate alignment on small problems where exact probabilities can be checked, including prefix collisions and alternate segmentations.

**Transfer exercise.** Add “access now” with probability 0.1 taken from “access”. The empty-prefix row stays unchanged. The conditional stop probability after access becomes 0.75. Verify both statements before replacing this table with a larger student.

<details class="check" markdown="1">
<summary>Grow one branch and test the rest of the tree</summary>

**Hint.** Split the final path's weight before calling `strings`. Keep the space at the start of `" now"`. An error there creates a new first word, “accessnow”.

Append this to a copy of `different_tokens.py` after the main block, starting at the left margin. Run the copy as a script so that `paths` and the original `table` exist.

```python
new_paths = paths[:-1] + [
    (("acc", "ess", "<end>"), 0.30),
    (("acc", "ess", " now", "<end>"), 0.10),
]
new_mass = strings(new_paths)
updated = transfer(new_mass)
assert updated[()] == table[()]
assert isclose(updated[("access",)]["<stop>"], 0.75)
assert isclose(updated[("access",)]["now"], 0.25)
for answer, probability in new_mass.items():
    recovered = replay(updated, answer)
    assert isclose(recovered, probability)
    print(answer, round(recovered, 2))
```

The empty tuple indexes the first choice. The trailing comma in `("access",)` makes a one-element tuple. Of the 0.40 reaching that row, 0.30 stops and 0.10 continues. Multiplying 0.40 by 0.25 and the final stop probability of one recovers 0.10. The four recovered weights in insertion order are 0.40, 0.20, 0.30 and 0.10. If you forget to reduce the old path first, `strings` catches the total of 1.10.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
decode every teacher path and combine probabilities for identical strings
encode the complete replies with student tokens and a stop marker
accumulate weighted next-token counts for every prefix
normalise each row and recover the probability of each complete answer
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import Counter, defaultdict
from math import isclose, prod


def strings(paths: list[tuple[tuple[str, ...], float]]) -> Counter:
    mass = Counter()
    for pieces, probability in paths:
        assert pieces[-1] == "<end>" and probability > 0
        mass["".join(pieces[:-1])] += probability
    assert isclose(sum(mass.values()), 1.)
    return mass


def transfer(mass: Counter) -> dict:
    counts = defaultdict(Counter)
    for text, weight in mass.items():
        tokens = tuple(text.split(" ")) + ("<stop>",)
        assert " ".join(tokens[:-1]) == text
        for i, token in enumerate(tokens):
            counts[tokens[:i]][token] += weight
    return {prefix: {token: weight / row.total() for token, weight in row.items()}
            for prefix, row in counts.items()}


def replay(table: dict, text: str) -> float:
    tokens = tuple(text.split(" ")) + ("<stop>",)
    return prod(table[tokens[:i]][token] for i, token in enumerate(tokens))


if __name__ == "__main__":
    paths = [(("bill", "ing", "<end>"), 0.3),
             (("billing", "<end>"), 0.1),
             (("billing", " now", "<end>"), 0.2),
             (("acc", "ess", "<end>"), 0.4)]
    mass = strings(paths)
    table = transfer(mass)
    for prefix, row in table.items():
        print(prefix, {k: round(v, 3) for k, v in row.items()})
    for text, probability in mass.items():
        assert isclose(replay(table, text), probability)
    print("matched", len(mass), "complete strings")
```

</div>
</div>
