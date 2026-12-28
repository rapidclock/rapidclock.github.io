---
title: "Project: Distil a Pretrained Language Model"
description: "Teach a 158-parameter student to make a two-word decision. Compare labels, teacher winners and teacher scores, then break the student with two nouns."
kind: list
level: Advanced
time: 50 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/distillation/auditing-a-corpus/
  - /ai/distillation/soft-targets/
  - /ai/images/pytorch/
next:
  - /ai/distillation/student-capacity/
---

The writing assistant must run on a device with room for a very small classifier. It will receive the subject noun and choose between “is” and “are” in one fixed sentence. A pretrained language model can answer this question in context. Can a student learn enough of that behaviour by looking only at the end of the noun?

This is **task distillation**. We are compressing one decision. Even a perfect score would give us no evidence that the student can replace the teacher as a general language model.

## Try the rule you would ship first

Take “dog”, “dogs”, “child” and “children”. Mark every word ending in s as plural. Three answers are right. Now suppose you collect just regular plurals for evaluation. Can you beat that rule? Keep this question in mind as you inspect the split.

Save [pupil.py](/assets/labs/llm/pupil.py) and [agreement.py](/assets/labs/llm/agreement.py) together. Use the [pretrained setup](/ai/abliteration/pretrained-model/) to install the packages and fetch the small checkpoint. You can rehearse the three training loops with `python pupil.py` using only PyTorch. The full study runs with `python pupil.py --local` beside `tiny/`. In a checkout both scripts live under `assets/labs/llm`.

## Give the student a different view

The teacher reads “the dogs [MASK] here .” as word pieces. Our student gets no vocabulary or weights from the teacher. It reads the last three letters in reverse order. This keeps the ending in the same position for words of different lengths.

| Word | Last slot | Previous | Third from end |
| --- | --- | --- | --- |
| dog | g | o | d |
| dogs | s | g | o |
| children | n | e | r |

For each slot allocate 26 entries. Turn on one entry for the letter. The flattened input has 78 entries. Restrict this exercise to the supplied lowercase English words. A production input validator must reject or explicitly encode other characters. Think through what a negative array index might do.

<details class="check" markdown="1">
<summary>Build and count the features</summary>

```python
def features(words: list[str]) -> torch.Tensor:
    x = torch.zeros(len(words), 3, 26)
    for i, word in enumerate(words):
        for j, letter in enumerate(word[-3:][::-1]):
            x[i, j, ord(letter) - ord("a")] = 1
    return x.flatten(1)
```

The final layer gives two scores. There are 78 weights for each score and one bias per score. That makes 158 parameters, or 632 bytes at four bytes per value, before packaging the code and any runtime.

</details>

## Align the outputs instead of the input tokens

The teacher predicts 30,522 possibilities. The student has two. Read the teacher's scores at the mask and select the columns for “is” and “are”, in that order. Apply softmax **after** selecting. If the teacher's full distribution assigned them 0.06 and 0.02, what distribution would we teach at temperature one?

<details class="check" markdown="1">
<summary>Identify the information we lose</summary>

The two probabilities sum to 0.08. Dividing each by this total gives 0.75 and 0.25. The student cannot tell that 92% of the teacher's probability went to other words. The calculation is meaningful because we agreed on two outcomes in advance. The input token IDs do not need to match. The same trick would not align unrelated vocabularies for open generation.

</details>

Run three experiments on identical inputs. A label-only student sees the reviewed answer. A second student sees only the teacher's preferred verb, like an API restricted to those two words. The third sees both scores. Use the [temperature and scaling rule](/ai/distillation/soft-targets/) from the first lesson. The experiment deliberately omits the label term in the third run to isolate what the teacher supplies.

<details class="check" markdown="1">
<summary>Build one training loop with three sources of supervision</summary>

```python
def fit(x: torch.Tensor, y: torch.Tensor, teacher: torch.Tensor,
        mode: str, seed: int, width: int = 0) -> nn.Module:
    torch.manual_seed(seed)
    net = (nn.Sequential(nn.Linear(78, width), nn.ReLU(), nn.Linear(width, 2))
           if width else nn.Linear(78, 2))
    opt = torch.optim.AdamW(net.parameters(), lr=0.03)
    for _ in range(100):
        z = net(x)
        if mode == "soft":
            loss = 4 * F.kl_div(F.log_softmax(z / 2, 1), F.softmax(teacher / 2, 1),
                                reduction="batchmean")
        else:
            target = teacher.argmax(1) if mode == "winner" else y
            loss = F.cross_entropy(z, target)
        opt.zero_grad()
        loss.backward()
        opt.step()
    return net.eval().requires_grad_(False)
```

Start with width zero, which selects a single linear layer. A positive width will let you try a hidden layer later. Check how the seed is reset before constructing each classifier. If you initialise one model and continue training it under three losses in sequence, the last result benefits from all three.

</details>

## Keep the test out of the updates

Use “here” throughout. Create the 48 rows in the order given by `PAIRS`. Alternating singular and plural forms give labels 0 and 1. Fit on the first 24 rows and evaluate on the last 24. The teacher can score the whole table once because it is frozen. Only its first 24 outputs may enter training.

Implement `study`. Record pairs for which both answers are correct and individual predictions agreeing with the teacher. Review [the scorer](/ai/abliteration/pretrained-model/) if you need a reminder. Predict which of the three students wins, then compare with this CPU run.

| Supervision | Correct pairs out of 12 by seed | Individual agreements out of 24 |
| --- | --- | --- |
| Labels | 11, 11, 8 | 23, 23, 20 |
| Teacher winner | 10, 10, 10 | 22, 22, 22 |
| Teacher scores | 7, 5, 5 | 19, 17, 16 |

The teacher gets all twelve evaluation pairs right. On this batch agreement with the teacher equals individual accuracy. On the training batch it gets the singular cat wrong. High teacher quality on one split cannot guarantee perfect supervision on another.

## Challenge the result

**First, audit the split.** Inspect the names in both halves. All the irregular pairs are in the training half. A rule based solely on the final s gets all twelve evaluation pairs right. The held-out nouns test vocabulary transfer within a narrow pattern. This is a poor test of general grammar.

**Second, force a collision.** Compare “lens” with “hens”. What will the student see? Could increasing the hidden width help?

<details class="check" markdown="1">
<summary>Prove a limitation without training another model</summary>

Both inputs end in ens. Check `torch.equal(*features(["lens", "hens"]))`. The required labels differ. Any deterministic classifier seeing just these features must fail on at least one. Now explain why the last line of `study` is labelled “hard”. It tests the final soft student only, on new endings and irregular plurals. One run produced `[1, 1, 1, 1, 1, 1, 0, 0]`. The correct sequence alternates 0 and 1.

</details>

**Third, separate hypotheses.** Compare the three losses again with a hidden layer and the same examples. Then change only the features. If you want to test irregular plurals, reserve whole irregular families in a fresh split. The eight hard words have already influenced the design. Use new ones for a final decision.

<details class="check" markdown="1">
<summary>Run a controlled comparison and read the counters</summary>

**Hint.** In `study`, `batch` checks that each mask sits at position 3. Selecting two vocabulary columns there produces a 48 by 2 table. `report(z)` gives the number of pairs in the right relative order, the number with **both** verbs correct, then the total. Use index 1 for the second count. Two scores favouring “is” can still be in the right relative order.

Save this as `views.py` beside `pupil.py` and run `python views.py` with `tiny/` available. Replace just the third suffix slot by the first letter in the final comparison. This preserves the input width, hidden width and number of updates.

```python
import torch
from pupil import PAIRS, batch, features, fit, load, report

tok, model = load()
ids = batch(tok, "the {} [MASK] here .")
z = model(ids).logits[:, 3, [tok.vocab["is"], tok.vocab["are"]]]
words = PAIRS.split()
y = torch.arange(24) % 2

def alternative(items):
    return features([word[0] + word[-2:] for word in items])

for view, width in [(features, 0), (features, 16), (alternative, 16)]:
    x = view(words)
    for mode in ("labels", "winner", "soft"):
        counts = []
        for seed in (1, 2, 3):
            net = fit(x[:24], y, z[:24], mode, seed, width)
            counts.append(report(net(x[24:]))[1])
        print(view.__name__, width, mode, counts)
    print("collision", torch.equal(*view(["lens", "hens"])))
```

The first three lines should reproduce the left results column above. On one CPU run the following counts came from the wider students.

| Inputs with width 16 | Labels | Teacher winner | Teacher scores |
| --- | --- | --- | --- |
| Three suffix slots | 11, 7, 9 | 11, 10, 11 | 10, 10, 10 |
| First letter and two suffix slots | 8, 9, 8 | 6, 6, 8 | 11, 11, 11 |

A change that helps the soft student hurts the winner-trained one here. These are exploratory comparisons on a now-familiar set of nouns. Compare the two runs with width 16 to isolate the input change. The collision prints `True`, `True`, `False` across the three setups. The new inputs allow separate predictions for lens and hens. They cannot guarantee the correct labels without evidence. For a fresh split, put each complete pair into one partition before encoding anything. Verify that the new words still meet `batch`'s single-token requirement.

For the input guard try a backtick as the final character. Its code is one less than that of “a”. Index −1 silently turns on the slot for “z”. Require a nonempty lowercase ASCII alphabetic word, as the later file reader does.

</details>

## What should go on the device?

For a fixed list of nouns compare against a reviewed lookup table including exceptions. For a closed set of regular forms try the suffix rule. For a sentence with “the box of pencils” you must identify the subject before choosing a verb. A classifier that receives only “pencils” cannot solve that upstream problem.

The negative result here is useful. We saved parameters, but we have no evidence that deploying this student buys anything over the simpler rule. Next we will test whether the student could even fit the teacher's scores on the examples it saw.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
extract suffix features independently of the teacher tokenizer
select matching verb outcomes at the teacher's mask
fit three freshly initialised classifiers per seed on the same nouns
score held-out pairs, agreement and difficult endings
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import sys

import torch
from torch import nn
from torch.nn import functional as F

from agreement import PAIRS, batch, load, report


def features(words: list[str]) -> torch.Tensor:
    x = torch.zeros(len(words), 3, 26)
    for i, word in enumerate(words):
        for j, letter in enumerate(word[-3:][::-1]):
            x[i, j, ord(letter) - ord("a")] = 1
    return x.flatten(1)


def fit(x: torch.Tensor, y: torch.Tensor, teacher: torch.Tensor,
        mode: str, seed: int, width: int = 0) -> nn.Module:
    torch.manual_seed(seed)
    net = (nn.Sequential(nn.Linear(78, width), nn.ReLU(), nn.Linear(width, 2))
           if width else nn.Linear(78, 2))
    opt = torch.optim.AdamW(net.parameters(), lr=0.03)
    for _ in range(100):
        z = net(x)
        if mode == "soft":
            loss = 4 * F.kl_div(F.log_softmax(z / 2, 1), F.softmax(teacher / 2, 1),
                                reduction="batchmean")
        else:
            target = teacher.argmax(1) if mode == "winner" else y
            loss = F.cross_entropy(z, target)
        opt.zero_grad()
        loss.backward()
        opt.step()
    return net.eval().requires_grad_(False)


def study(tok, model) -> None:
    words = PAIRS.split()
    x = features(words)
    y = torch.arange(len(x)) % 2
    ids = batch(tok, "the {} [MASK] here .")
    teacher = model(ids).logits[:, 3, [tok.vocab["is"], tok.vocab["are"]]]
    print("teacher", report(teacher[24:]))
    for seed in (1, 2, 3):
        for mode in ("labels", "winner", "soft"):
            net = fit(x[:24], y[:24], teacher[:24], mode, seed)
            z = net(x[24:])
            agree = int((z.argmax(1) == teacher[24:].argmax(1)).sum())
            print(seed, mode, report(z), "agree", agree)
    hard = "glass glasses class classes foot feet tooth teeth".split()
    print("hard", net(features(hard)).argmax(1).tolist())


if __name__ == "__main__":
    torch.set_num_threads(1)
    if "--local" in sys.argv:
        study(*load())
    else:
        x = features(["dog", "dogs", "cat", "cats"])
        y = torch.tensor([0, 1, 0, 1])
        z = 4 * F.one_hot(y, 2).float()
        for mode in ("labels", "winner", "soft"):
            assert report(fit(x, y, z, mode, 1)(x)) == (2, 2, 2)
        print("Three training loops passed. Use --local to query BERT.")
```

</div>
</div>
