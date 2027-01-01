---
title: "Project: Open a Pretrained Transformer"
description: "Test verb agreement in a small BERT checkpoint. Separate a change in preference from a correct answer and build a benchmark that can catch both."
kind: list
level: Advanced
time: 40 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/abliteration/testing-an-intervention/
next:
  - /ai/abliteration/attention-heads/
---

A colleague says a language model recognises singular and plural nouns in every example they tried. Someone else shows you “the cat are here”. Can both reports describe the very same experiment?

In the [ticket workshop](/ai/abliteration/testing-an-intervention/) we wrote the data generator. Here we have no access to the training batches. Before editing a network trained by somebody else, establish what it can do and how you will know if you damage it. Keep the resulting program. It will supply the model and test cases for several investigations.

## Meet the instrument

Take “the dog is here”. Cover the verb. A **masked language model** sees the words on both sides and assigns a score to every possible replacement. Google's two-layer BERT also sees a start marker and an end marker. The input has seven positions.

```text
index    0       1    2     3       4     5   6
token    [CLS]   the  dog   [MASK]  here  .   [SEP]
```

The position at which we read the answer is 3. A next-token decoder would have to guess the verb after seeing “the dog”. Here “here” is evidence too. This difference will matter when we test a change to a word *after* the mask.

Take two entries from the 30,522 scores at position 3. Subtract the score for “are” from the score for “is”. A positive gap chooses “is”. A negative one chooses “are”. A tie counts as a failure. Read [how tokens become IDs](/ai/transformers/tokenization/) if indexing the vocabulary is new.

## Write the test before loading the model

We give the model two separate inputs per noun, first singular and then plural. Predict the results of these tests for the two pairs below.

1. **Movement.** Is the gap larger on the singular input than on the plural input?
2. **Pair correct.** Does the model choose “is” on the first input and “are” on the second?
3. **Free choice.** What would it actually put in the blank if we let every token compete?

| Input | Score for is | Score for are |
| --- | ---: | ---: |
| the dog … | 3 | 1 |
| the dogs … | 2 | 1 |
| the cat … | 3 | 2 |
| the cats … | 1 | 3 |

<details class="check" markdown="1">
<summary>Work through the four gaps</summary>

They are 2, 1, 1 and −2. Both pairs move, but only the second crosses zero. We cannot answer the third question. For all we know “stood” scored 10 on every row.

Implement this in [agreement.py](/assets/labs/llm/agreement.py). A slice with step two takes every other row. The ampersand requires both decisions in the same pair to be right.

```python
def report(scores: torch.Tensor) -> tuple[int, int, int]:
    gap = scores[:, 0] - scores[:, 1]
    a, b = gap[::2], gap[1::2]
    return int((a > b).sum()), int(((a > 0) & (b < 0)).sum()), len(a)
```

</details>

Save the complete file below. In a fresh folder with Python 3.11 or newer run the following. On Windows use `py` for the first command and `.venv\Scripts\python.exe` in place of `.venv/bin/python` afterwards. The later commands use `python` to mean that environment's interpreter.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install torch
.venv/bin/python agreement.py
```

The default run exercises the scorer on the four invented rows. It works offline once PyTorch is installed. Now swap the two middle rows in the example. The check still passes because both rows have gap 1. This is why the real test must also check the inputs.

## Load one fixed checkpoint

Use the [two-layer, 128-wide Google checkpoint](https://huggingface.co/google/bert_uncased_L-2_H-128_A-2). The program pins a revision so a change to the public repository cannot silently change the experiment. It downloads the configuration, vocabulary and roughly 18 MB of weights into `tiny/`. Keep the files together and record the package versions. You need no GPU or service account.

```bash
.venv/bin/python -m pip install transformers==4.57.3
.venv/bin/python agreement.py --fetch
.venv/bin/python agreement.py --local
.venv/bin/python -m pip freeze > versions.txt
```

Use `--fetch` once, then `--local`. A missing vocabulary usually means you changed directories. A warning about unused pooler or sentence relationship weights is consistent with loading a masked prediction model. A warning that the word prediction layer has been randomly initialised is reason to stop and check the checkpoint.

Open `load`. The tokenizer and model read the same directory. Evaluation mode disables dropout. Freezing the parameters keeps the weights fixed. You can still use a hook to change a calculation on a single run. We choose the ordinary attention implementation so we can inspect individual operations later.

## Make the comparison fair

Read `PAIRS`. There are regular endings like dog/dogs and irregular forms like child/children. With a new word the tokenizer might split one form into several pieces and move the blank. A hook at position 3 would then read the wrong thing. Predict what each check guards against before opening the code.

<details class="check" markdown="1">
<summary>Build and inspect the batch</summary>

```python
def batch(vocab, frame: str) -> torch.Tensor:
    words = PAIRS.split()
    assert all(len(vocab.tokenize(w)) == 1 and w in vocab.vocab for w in words)
    x = vocab([frame.format(w) for w in words], return_tensors="pt").input_ids
    assert (x[:, 2] == torch.tensor(vocab.convert_tokens_to_ids(words))).all()
    assert (x[:, 3] == vocab.mask_token_id).all()
    assert torch.equal(x[::2, 3:], x[1::2, 3:])
    return x
```

The first check rules out unknown words and splits. The next two check the exact locations of the noun and mask. The final check compares the suffixes across each pair. Without the first check, a word that splits would give rows of unequal lengths. The tokenizer then refuses to build the tensor, with a message that does not name the word.

Try inserting “little” after “the” in the frame. The noun check catches the change. Move both indices, the suffix slice and the position used in `model(ids).logits[:, 3]` one place to the right for this template. With variable-length inputs find the mask in each row and check that there is exactly one.

</details>

## Read the evidence

On a CPU with PyTorch 2.16 and Transformers 4.57.3 the model had 4,416,698 parameters. Each row below summarises 24 noun pairs. The final column lists unrestricted predictions for dog, dogs, cat and cats.

| Words after the blank | Moved | Pair correct | First four free choices |
| --- | ---: | ---: | --- |
| here | 24 | 23 | is, are, are, are |
| in the room | 24 | 23 | stood, were, opened, appeared |
| on the road | 24 | 18 | is, are, is, runs |

For “here” the cat gaps were −0.29 and −1.22. The singular made “is” relatively more attractive. It still lost both times. For “in the room” the first four unrestricted predictions all fell outside the two-word test. An answer like “stood” can be grammatical. The two-word score measures a particular choice, not general fluency.

**Break it on purpose.** Exchange the two vocabulary IDs when building `pair`. All 24 movements reverse on the first frame. The unrestricted predictions are unchanged. If both results changed, you modified more than the reporting code.

## Design tomorrow's experiment

Give a teammate the first 12 pairs for development. Reserve the other 12 for checking the procedure on different nouns. We have already seen overall results on all three frames, so none of these frames can now serve as a blind final test.

<details class="check" markdown="1">
<summary>Challenge and suggested protocol</summary>

Suppose a teammate claims the model simply checks for a final letter s. Predict what that explanation says for child/children and for singular nouns such as glass. Use the identical suffix, inspect the tokens and count results separately. A correct irregular pair rules out a rule that looks only for a final s on that pair. It leaves room for a mixture of lexical memory and other cues.

Write down a new frame, new noun families and the metric before opening another checkpoint. Keep each singular and plural in the same split. Give the model plausible sentences too. “The river is on the road” illustrates why mechanical combinations can introduce a second problem.

</details>

**Hint.** Write the suffix rule’s three predictions before reading any scores. Then compare the signs of the gaps.

<details class="check" markdown="1">
<summary>Test an ending rule against three actual sentences</summary>

A rule that always picks “are” after a final s predicts “is” for both child and children, and “are” for glass. Try the following in a separate file beside `agreement.py`. Use the same directory as `tiny/`.

```python
from agreement import load

tok, model = load()
for word in ("child", "children", "glass"):
    ids = tok(f"the {word} [MASK] here .", return_tensors="pt").input_ids
    print(tok.convert_ids_to_tokens(ids[0].tolist()))
    assert ids.shape[1] == 7 and ids[0, 3] == tok.mask_token_id
    a, b = model(ids).logits[0, 3, [tok.vocab["is"], tok.vocab["are"]]]
    print(word, round(float(a - b), 2))
```

I get +2.42, −1.27 and +1.29. The checkpoint contradicts the rule twice. To check the reporting bug, reverse the two vocabulary entries only when reading scores. Each gap changes sign. On “here” the full report becomes `(0, 0, 24)`, while the original vocabulary winners remain unchanged.

For a future trial, reserve foot/feet and tooth/teeth for “the {} [MASK] visible .” after checking token boundaries. Count both choices correct per family. Report regular pairs such as shoe/shoes separately. A win on these examples still permits memorisation.

For the “little” variation the positions become noun 3 and mask 4. A reusable reader can instead build `mask = ids == tok.mask_token_id`, require `(mask.sum(1) == 1).all()` and select `model(ids).logits[mask]`. This yields one vocabulary row per input in batch order. Sentences of different lengths need one more step. Tokenise them together with `enc = tok(rows, return_tensors="pt", padding=True)`, take `ids = enc.input_ids` and call `model(ids, attention_mask=enc.attention_mask)`. Without the attention mask the model reads the padding too. Next to a 26-token sentence that moved the “here” gaps by up to 0.52.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
check the scorer on a four-row fixture
load a fixed tokenizer and frozen masked model
for each sentence frame, put both noun forms in adjacent rows
compare the two verb scores at the blank
also read the unrestricted winning word
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""A two-word decision inside a pretrained masked language model."""
import sys
from pathlib import Path
from urllib.request import urlretrieve

import torch

REV = "30b0a37ccaaa32f332884b96992754e246e48c5f"
URL = "https://huggingface.co/google/bert_uncased_L-2_H-128_A-2/resolve/"
PAIRS = "dog dogs cat cats bird birds book books car cars tree trees " \
        "child children man men woman women boy boys girl girls horse horses " \
        "flower flowers house houses door doors student students teacher teachers " \
        "worker workers doctor doctors king kings river rivers ship ships " \
        "friend friends player players"


def load():
    from transformers import BertForMaskedLM, BertTokenizer

    folder = Path("tiny")
    if "--fetch" in sys.argv:
        folder.mkdir(exist_ok=True)
        for name in ("config.json", "vocab.txt", "model.safetensors"):
            urlretrieve(URL + REV + "/" + name, folder / name)
    vocab = BertTokenizer.from_pretrained(folder, local_files_only=True)
    net = BertForMaskedLM.from_pretrained(folder, local_files_only=True,
                                         use_safetensors=True, attn_implementation="eager")
    return vocab, net.eval().requires_grad_(False)


def batch(vocab, frame: str) -> torch.Tensor:
    words = PAIRS.split()
    assert all(len(vocab.tokenize(w)) == 1 and w in vocab.vocab for w in words)
    x = vocab([frame.format(w) for w in words], return_tensors="pt").input_ids
    assert (x[:, 2] == torch.tensor(vocab.convert_tokens_to_ids(words))).all()
    assert (x[:, 3] == vocab.mask_token_id).all()
    assert torch.equal(x[::2, 3:], x[1::2, 3:])
    return x


def report(scores: torch.Tensor) -> tuple[int, int, int]:
    gap = scores[:, 0] - scores[:, 1]
    a, b = gap[::2], gap[1::2]
    return int((a > b).sum()), int(((a > 0) & (b < 0)).sum()), len(a)


if __name__ == "__main__":
    torch.set_num_threads(1)
    assert report(torch.tensor([[3, 1], [2, 1], [3, 2], [1, 3]])) == (2, 1, 2)
    if len(sys.argv) == 1:
        print("Scorer passed. Use --fetch to download or --local to reuse tiny/.")
    else:
        tok, model = load()
        print(model.num_parameters())
        for tail in ["here", "in the room", "on the road"]:
            ids = batch(tok, "the {} [MASK] " + tail + " .")
            z = model(ids).logits[:, 3]
            pair = z[:, [tok.vocab["is"], tok.vocab["are"]]]
            print(tail, report(pair), (pair[:4, 0] - pair[:4, 1]).tolist())
            print(tok.convert_ids_to_tokens(z[:4].argmax(1).tolist()))
```

</div>
</div>
