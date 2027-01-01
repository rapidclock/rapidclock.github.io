---
title: "Project: Distil a Story Generator"
description: "Train a smaller causal transformer from 4,096-way predictions. Shift targets exactly once, compare generated and stored prefixes and evaluate whole continuations."
kind: list
level: Advanced
time: 55 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/distillation/reproducing-distillation/
  - /ai/abliteration/decoder-intervention/
  - /ai/transformers/build-a-gpt/
next:
  - /ai/distillation/refreshing-prefixes/
---

You have compressed a two-word decision. Now the student must decide among **all 4,096 tokens**, write its choice and use that choice as context for the next decision. A team offers two archives. One contains short generated continuations. The other also contains the teacher's scores at every step. Is the second archive worth its size?

Train a small version of the track's [capstone decoder](/ai/capstone/the-model/) with both archives. You will have just twelve training prompts. That is deliberately enough to debug the procedure and far too little to train a general storyteller. The teacher is the original pretrained model from the [decoder experiment](/ai/abliteration/decoder-intervention/), without any edits.

## Establish a known starting point

Save [model.py](/assets/labs/llm/model.py), [story_model.py](/assets/labs/llm/story_model.py) and [story_student.py](/assets/labs/llm/story_student.py) together. Use the same environment as the decoder experiment.

```bash
python story_student.py
python story_model.py --fetch --select
python story_student.py --local
```

The first command uses a randomly initialised teacher and a 64-token vocabulary. This is a local wiring test with PyTorch. Skip the download command if `story/` is already present. The last command runs the full study. Keep the teacher fixed in evaluation mode. The student shares the teacher's token IDs but starts with new random weights.

| Property | Pretrained teacher | Student |
| --- | ---: | ---: |
| Hidden width | 128 | 32 |
| Blocks | 4 | 2 |
| Query heads | 4 | 4 |
| KV heads | 2 | 2 |
| Learned parameters | 1,245,824 | 154,272 |

The student uses a shared input and output table. That table alone takes 4,096 × 32 = 131,072 parameters. If the product needs a further fourfold reduction, consider the vocabulary cost before removing more layers. Changing tokenizers would reopen the [alignment problem](/ai/distillation/different-tokenizers/).

## Write one training row by hand

Begin with four tokens and generate six more greedily. This exercise treats every resulting ID as an ordinary position and always stops after six choices. A service should use its agreed end marker and mask positions after it. Check the tokenizer and configuration explicitly. The downloaded tokenizer in this exercise reports end ID 1 while the model configuration lists 2. A fixed horizon avoids silently relying on either convention.

```text
row index     0    1    2    3    4    5    6    7    8    9
stored row   the  big  dog  was   A    B    C    D    E    F
model input  the  big  dog  was   A    B    C    D    E
score read                   ↑    ↑    ↑    ↑    ↑    ↑
target                       A    B    C    D    E    F
```

To predict A both models must see through “was”. The score at index 3 predicts the target at index 4. We supply the full row except F and keep scores from index 3 onwards. The causal mask ensures that the earlier scores cannot read future targets.

<details class="check" markdown="1">
<summary>Implement a shared interface and collect the archive</summary>

```python
def scores(net, x: torch.Tensor) -> torch.Tensor:
    if isinstance(net, TinyLLM):
        return net(x)
    return net(x, use_cache=False).logits


@torch.no_grad()
def complete(net, x: torch.Tensor, length: int = 6) -> torch.Tensor:
    for _ in range(length):
        token = scores(net, x)[:, -1].argmax(1, keepdim=True)
        x = torch.cat([x, token], dim=1)
    return x


def targets(teacher, rows: torch.Tensor) -> torch.Tensor:
    with torch.no_grad():
        return scores(teacher, rows[:, :-1])[:, 3:].contiguous()
```

`complete` extends an input without retaining gradients. `targets` replays a completed row in one causal pass. The teacher and student have different return types. Keep that difference inside `scores` so all subsequent slices are identical.

</details>

**Acceptance test.** For the teacher's own greedy completions, the largest score in each replay row should point to the stored next token. The assertion in `fit` compares all 72 decisions. This test would be inappropriate for sampled completions, where the stored token need not win.

## Price the two archives

Ignoring prompts and headers, twelve times six 64-bit target IDs take 576 bytes. The complete float32 score table takes 12 × 6 × 4,096 × 4 = 1,179,648 bytes. That is 2,048 times the payload. A million such positions would need about 16.4 GB just for scores. Compare against the cost of asking a frozen teacher to score the stored sequence during training.

## Change one source of supervision

Use a fresh model per run. Both students get the same teacher-generated prefixes, the same optimiser, the same 60 updates and matching initial weights per seed. The hard student predicts the winning ID. The soft student minimises forward KL at temperature one using all classes. Neither sees independent labels. The shared program keeps `guide` in both runs for its vocabulary size and the archive check. An ID-only training job would run the check once at archive creation, pass the vocabulary size from the tokenizer and omit the teacher table from training entirely.

<details class="check" markdown="1">
<summary>Check the cuts and the loss</summary>

```python
def fit(rows: torch.Tensor, guide: torch.Tensor, seed: int, soft: bool) -> TinyLLM:
    torch.manual_seed(seed)
    net = TinyLLM(Size(vocab=guide.shape[-1], dim=32, heads=4, kv_heads=2, depth=2))
    opt = torch.optim.AdamW(net.parameters(), lr=0.01)
    assert torch.equal(guide.argmax(2), rows[:, 4:])
    for _ in range(60):
        z = net(rows[:, :-1])[:, 3:]
        loss = F.cross_entropy(z.flatten(0, 1), rows[:, 4:].flatten())
        if soft:
            loss = divergence(guide, z).mean()
        opt.zero_grad()
        loss.backward()
        opt.step()
```

Finish the function with `return net.eval().requires_grad_(False)`. Freeze only after the last optimiser step.

</details>

**Break it on purpose.** Change `rows[:, 4:]` in the assertion to `rows[:, 3:-1]`. The shapes still agree. Run it with `--local` and the assertion stops the run, because the new code compares predictions to the tokens the network just read. The rehearsal finishes as if nothing had changed. Its untrained teacher repeats the last prompt token six times, so both slices hold the same IDs. If the same slip reached the loss, a student would learn to copy its input rather than predict the future.

## Test on prefixes the teacher never chose

For each of twelve prompts with different nouns, complete the sequence twice. First use the teacher, then the student. Feed both sequences through both models. The two columns of KL answer different questions.

- **Teacher prefixes.** On identical reference contexts, how well does this student match the teacher?
- **Student prefixes.** On the contexts this particular student visits, how much does the teacher disagree with its next-token probabilities?

The second column changes the examples as well as the model. A repetitive student may visit easy contexts. Use the first column for a common comparison and report complete trajectories separately.

| Training | Seed | KL on teacher prefixes | KL on student prefixes | First token matches / 12 | All six match / 12 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Hard | 1 | 7.882 | 6.437 | 0 | 0 |
| Hard | 2 | 7.936 | 6.681 | 0 | 0 |
| Hard | 3 | 6.897 | 6.669 | 1 | 0 |
| Soft | 1 | 3.344 | 1.500 | 2 | 0 |
| Soft | 2 | 3.007 | 1.570 | 2 | 0 |
| Soft | 3 | 3.278 | 0.826 | 3 | 0 |

The reference run favoured the larger archive on the common-prefix measure. None of the six models copied an entire held-out continuation. A different sentence can still be sensible. Matching all six tokens is an imitation test. It cannot score story quality.

## Inspect the first divergence

Add a print inside the local loop after `evaluate`. Decode `complete(student, x[12:])[0]` with `tok.decode` and repeat for the teacher. Identify the first position where they differ. Compare both next-token distributions at the last shared prefix. From then on the histories differ, so direct comparisons at the same time index can be misleading.

Try the same diagnostic on training prompts. How much of the first-token failure is transfer to a new noun? Keep the original train and evaluation prompts separate. The [next experiment](/ai/distillation/refreshing-prefixes/) changes the source of practice while keeping the starting checkpoint fixed.

<details class="check" markdown="1">
<summary>Find the last shared decision without comparing decoded characters</summary>

**Hint.** One printed word may occupy several token positions. Find the first differing **ID**, slice up to that position and read the last score row for both models. Check for a complete match before indexing.

Save `first_difference.py` beside `story_student.py` and run `python first_difference.py` with the cached `story/` folder.

```python
from story_student import complete, fit, load, prompts, scores, targets

tok, teacher = load()
x = prompts(tok)
rows = complete(teacher, x[:12])
student = fit(rows, targets(teacher, rows), 1, True)
for name, batch in [("train", x[:12]), ("held out", x[12:])]:
    a, b = complete(teacher, batch), complete(student, batch)
    print(name, int((a[:, 4] == b[:, 4]).sum()), "of 12")
    print(tok.decode(a[0].tolist()), tok.decode(b[0].tolist()))
    differences = (a[0] != b[0]).nonzero().flatten()
    if len(differences):
        j = int(differences[0])
        choices = [int(a[0, j]), int(b[0, j])]
        print("generated position", j - 3, "IDs", choices)
        for net in (teacher, student):
            p = scores(net, a[:1, :j])[0, -1].softmax(0)
            print(p[choices].tolist())
```

Read each pair of probabilities in teacher-choice then student-choice order. The teacher should favour the first ID, the student the second, allowing for ties. For a difference at stored index 4, the common prefix has four tokens and the generated position is one. Once either model has consumed the differing token, comparing its next score with the other's would also change the input.

In a CPU check the seed-one soft student matched only four of twelve **training** first tokens and two of twelve held-out ones. The first training prompt about a cat produced six repetitions of “very”. Failure on new nouns cannot explain those training errors. On the first held-out prompt about a king, the models shared the first three generated tokens. At generated position four the teacher picked ID 919 and the student chose 40. The teacher assigned those choices about 0.238 and 0.160. The student assigned about 0.032 and 0.188. This is a genuine disagreement on identical context.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
complete four-token prompts with a frozen teacher
verify that replayed scores predict the stored next tokens
train matched students on greedy IDs or the entire teacher distribution
generate six tokens independently on unseen noun families
compare the two sets of contexts and count full matches
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import sys

import torch
from torch.nn import functional as F

from model import Size, TinyLLM
from story_model import divergence, load, prompts


def scores(net, x: torch.Tensor) -> torch.Tensor:
    if isinstance(net, TinyLLM):
        return net(x)
    return net(x, use_cache=False).logits


@torch.no_grad()
def complete(net, x: torch.Tensor, length: int = 6) -> torch.Tensor:
    for _ in range(length):
        token = scores(net, x)[:, -1].argmax(1, keepdim=True)
        x = torch.cat([x, token], dim=1)
    return x


def targets(teacher, rows: torch.Tensor) -> torch.Tensor:
    with torch.no_grad():
        return scores(teacher, rows[:, :-1])[:, 3:].contiguous()


def fit(rows: torch.Tensor, guide: torch.Tensor, seed: int, soft: bool) -> TinyLLM:
    torch.manual_seed(seed)
    net = TinyLLM(Size(vocab=guide.shape[-1], dim=32, heads=4, kv_heads=2, depth=2))
    opt = torch.optim.AdamW(net.parameters(), lr=0.01)
    assert torch.equal(guide.argmax(2), rows[:, 4:])
    for _ in range(60):
        z = net(rows[:, :-1])[:, 3:]
        loss = F.cross_entropy(z.flatten(0, 1), rows[:, 4:].flatten())
        if soft:
            loss = divergence(guide, z).mean()
        opt.zero_grad()
        loss.backward()
        opt.step()
    return net.eval().requires_grad_(False)


@torch.no_grad()
def evaluate(teacher, student, test: torch.Tensor) -> None:
    expected = complete(teacher, test)
    actual = complete(student, test)
    kl = []
    for rows in [expected, actual]:
        kl.append(round(float(divergence(targets(teacher, rows), targets(student, rows)).mean()), 3))
    agreement = (actual[:, 4:] == expected[:, 4:])
    print("parameters", sum(p.numel() for p in student.parameters()),
          "KL", kl, "first", int(agreement[:, 0].sum()), "whole", int(agreement.all(1).sum()))


if __name__ == "__main__":
    torch.set_num_threads(1)
    if "--local" in sys.argv:
        tok, teacher = load()
        x = prompts(tok)
    else:
        torch.manual_seed(0)
        teacher = TinyLLM(Size(vocab=64, dim=48, heads=4, kv_heads=2, depth=2)).eval()
        x = torch.randint(0, 64, (24, 4))
        print("Pipeline test with random weights")
    rows = complete(teacher, x[:12])
    guide = targets(teacher, rows)
    for soft in (False, True):
        print("soft", soft)
        for seed in (1, 2, 3):
            student = fit(rows, guide, seed, soft)
            evaluate(teacher, student, x[12:])
```

</div>
</div>
