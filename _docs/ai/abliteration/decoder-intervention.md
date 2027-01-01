---
title: "Project: An Edit That Amplifies the Signal"
description: "Edit a pretrained causal decoder layer by layer. Select on one cohort, test another and catch an intervention that increases the very difference it targets."
kind: list
level: Advanced
time: 45 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/abliteration/reproducing-superposition/
  - /ai/abliteration/stale-activations/
next:
  - /ai/abliteration/intervention-drift/
---

The writing team is testing a small next-word model. They want to know how much its continuations depend on an adjective. Compare “the little bird was” with “the big bird was”. A developer estimates a direction from the two adjective states and removes it from one feed-forward layer. The next-word distributions move **farther apart**.

Can a correctly implemented projection make a difference larger? You will compare four interventions on a pretrained decoder. Keep the original model untouched. Later the [distillation section](/ai/distillation/generative-student/) uses the same checkpoint as a teacher.

## Set up a second architecture

Save [story_model.py](/assets/labs/llm/story_model.py). Use the [BERT project environment](/ai/abliteration/pretrained-model/) or Python 3.11 with PyTorch and Transformers 4.57.3. Work in your project folder.

```bash
python story_model.py
python story_model.py --fetch --select
python story_model.py --local --select
```

The first command checks identical distributions without a download. The second downloads about 5 MB of configuration, tokenizer files and weights into `story/` from a fixed revision of [SimpleStories 1.25M](https://huggingface.co/SimpleStories/SimpleStories-1.25M). The third reuses them. Keep `--select` until you have recorded a layer choice. These are small CPU research exercises with invented prompts. You should not expect a capable general assistant.

This teacher has four decoder blocks, four query heads, two sets of keys and values and a 4,096-token vocabulary. It has 1,245,824 learned parameters. The earlier BERT could read both sides of a blank. Here each position can read only itself and earlier positions. At position 1 the adjective has already been read, but the noun has not.

## Inspect the prompts before the outputs

The program makes 12 pairs. A valid prompt is four tokens with the noun at index 2 and “was” at index 3. The score at position 3 predicts the first continuation. Decode a row using `tok.convert_ids_to_tokens(x[0].tolist())`. Check for unknown tokens and extra beginning markers. We use explicit input IDs and a fixed horizon throughout.

Split by noun. The first six families are development examples. The final six are for an audit. The controls change the adjectives to red and blue. If the model becomes insensitive to *every* adjective, the change is broader than the proposed purpose.

Here is a subtle sample-size problem. How many distinct contexts has this causal model actually seen by the time it reaches the adjective across those first six pairs?

<details class="check" markdown="1">
<summary>Count contexts at the exact site</summary>

Only two. All six first members begin “the little” and all six second members begin “the big”. Repetition across nouns does not provide six independent examples of how adjective activations vary. The noun split is still useful for checking **downstream** behaviour. To study transfer of the direction itself vary the words before the adjective and relocate its position carefully.

</details>

## Set three measurements

The next word has many plausible choices. Comparing just the winning word throws away changes in runner-up scores. Measure the extra surprise of expecting one distribution while the other supplies the words. For each word take the log of the first probability divided by the second and average using the first probabilities as weights. This is KL divergence. It is zero for identical distributions. The [soft-target lesson](/ai/distillation/soft-targets/) will use it for training. Here use it to measure the gap between the next-word distributions for the two adjective versions. Compute it in both directions and average the results so swapping the pair order leaves the score unchanged. This is a symmetric average of two KL values. Jensen–Shannon instead compares each distribution with their mixture.

For the control prompts compare the original distribution with its edited counterpart on the **same** prompt. Also count changed winning words. A larger value now means greater collateral movement.

<details class="check" markdown="1">
<summary>Check argument order and reductions</summary>

```python
def divergence(a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
    return F.kl_div(b.log_softmax(-1), a.softmax(-1), reduction="none").sum(-1)


def distances(z: torch.Tensor) -> torch.Tensor:
    a, b = z[::2], z[1::2]
    return (divergence(a, b) + divergence(b, a)) / 2
```

`divergence(a, b)` treats a as the reference. The sum is over vocabulary entries only. Averaging happens over pairs outside these functions. Run the zero-score fixture before loading any weights. Negative values tiny enough to be rounding noise can occur near equality.

</details>

## Trace the weight change

Locate `mlp.down_proj` in one layer. Its input has 341 numbers. Its output has 128. Save its contribution at the adjective token, find the paired difference and normalise it. Change the **output** of the projection by editing the weight matrix. The [first weight audit](/ai/abliteration/editing-weights/) used rows. Here the module stores a 128 by 341 matrix.

```python
def edit(net, x: torch.Tensor, depth: int):
    candidate = copy.deepcopy(net)
    layer = candidate.model.layers[depth].mlp.down_proj
    saved = []
    hook = layer.register_forward_hook(lambda m, args, out: saved.append(out[:, 1].clone()))
    try:
        candidate(x, use_cache=False)
    finally:
        hook.remove()
    h = saved[0]
    gap = (h[::2] - h[1::2]).mean(0)
    assert gap.norm() > 1e-6
    d = gap / gap.norm()
    layer.weight.sub_(d[:, None] * (d @ layer.weight)[None, :])
    return candidate
```

Each run starts from an independent deep copy. Each edit acts at every position, including “was”. The residual stream also carries an untouched skip connection around this projection. There is no reason the projected contribution alone should explain the model's final sensitivity. Disabling an opposing contribution could even strengthen it.

## Choose on one cohort and audit another

The row labelled −1 is the unedited model. Nominate the one layer giving the smallest development gap. Before seeing the controls, agree on a review threshold. For this exercise flag more than one changed control winner out of twelve or average control KL above 0.02. Run `python story_model.py --local` only after recording your choice.

<details class="check" markdown="1">
<summary>Inspect all four independent edits</summary>

| Block | Development gap | Other nouns | Control KL | Control winners changed |
| --- | ---: | ---: | ---: | ---: |
| Original | 0.4207 | 0.4114 | 0 | 0 |
| 0 | 0.3690 | 0.3820 | 0.0582 | 5 |
| 1 | 0.5117 | 0.5380 | 0.0061 | 1 |
| 2 | 0.3260 | 0.3432 | 0.0102 | 1 |
| 3 | 0.4161 | 0.3991 | 0.0093 | 2 |

Block 2 was selected on development. It reduces the other-noun gap by about 17% and stays within these two control thresholds. Neither threshold shows whether the model still tells red from blue. Add `distances(control).mean()` to the printed list. The red/blue gap is 0.1864 in the original and 0.1809 with block 2, only 3% lower. With block 0 it falls by 14%, twice as much as the little/big gap on the same nouns. Block 1 amplifies the difference on both cohorts. We have evidence about the effect of these edits. We have not established that block 1 normally inhibits adjective use. The all-position change also touches every other token.

</details>

## Challenge your chosen explanation

Compare a temporary edit at the adjective only with one applied at every position of the same projection. The all-position activation edit should reproduce the saved weight edit up to numerical precision. Use `torch.testing.assert_close(hook_logits, edited_logits, atol=1e-4, rtol=1e-5)` on identical inputs. Reordering float32 operations produced differences up to about 0.00002 in this lab. A larger mismatch suggests a bug in the comparison. If only the all-position intervention amplifies the difference, test the final prompt token next. In the reference audit for block 1 the adjective-only swap of the contribution for its projection-edited version gave a gap of 0.5537, while the final-token-only version gave 0.3894. Use a new prompt family before making another selection.

**Hint.** The recording hook returns nothing. A hook that changes the computation must return the replacement tensor.

<details class="check" markdown="1">
<summary>Compare temporary and permanent changes on the same scores</summary>

Make a scratch copy of `story_model.py`. In `edit` return `candidate, d`. Replace everything from the main block onwards with this local experiment. Capturing the original direction avoids fitting another one on evaluation nouns.

```python
torch.set_num_threads(1)
tok, net = load()
x = prompts(tok)
print(tok.convert_ids_to_tokens(x[0].tolist()))
changed, d = edit(net, x[:12], 1)
layer = net.model.layers[1].mlp.down_proj
reference = net(x, use_cache=False).logits
edited_logits = changed(x, use_cache=False).logits

for positions in (slice(None), slice(1, 2), slice(3, 4)):
    def project(module, inputs, output):
        rows = output.clone()
        part = rows[:, positions]
        rows[:, positions] = part - (part @ d).unsqueeze(-1) * d
        return rows

    handle = layer.register_forward_hook(project)
    try:
        hook_logits = net(x, use_cache=False).logits
    finally:
        handle.remove()
    if positions == slice(None):
        torch.testing.assert_close(hook_logits, edited_logits, atol=1e-4, rtol=1e-5)
    print(float(distances(hook_logits[12:, -1]).mean()))
torch.testing.assert_close(net(x, use_cache=False).logits, reference)
```

The first row reads `the little cat was`. Slices end just before the second index. All positions give 0.5380, position 1 gives 0.5537 and position 3 gives 0.3894. Against 0.4114 untouched, the adjective alone suffices for amplification in this example. The final token alone goes the other way. Adding those effects would overlook later computations that receive both changes.

</details>

Finally, explain what would make a smaller gap undesirable. A different continuation after “little” and “big” can be exactly the correct behaviour. A system that outputs the same distribution everywhere would achieve a perfect zero. Test actual writing quality and other attributes before treating any lower value as an improvement. Discard these in-memory copies. Keep the original teacher for the later [story distillation project](/ai/distillation/generative-student/).

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
download or load a pinned four-layer causal decoder
verify paired token locations and select directions on development prefixes
make a fresh model copy for each independent layer edit
measure paired next-token divergence and movement on controls
keep the original teacher available for later experiments
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import copy
import sys
from pathlib import Path
from urllib.request import urlretrieve

import torch
from torch.nn import functional as F

REV = "d7932a858aea8f58a911c79d611d964483c21f47"
URL = "https://huggingface.co/SimpleStories/SimpleStories-1.25M/resolve/"
NOUNS = "cat dog fox bird girl boy king man tree book house ball".split()


def load():
    from transformers import AutoModelForCausalLM, AutoTokenizer

    folder = Path("story")
    if "--fetch" in sys.argv:
        folder.mkdir(exist_ok=True)
        for file in ("config.json", "model.safetensors", "tokenizer.json",
                     "tokenizer_config.json", "special_tokens_map.json"):
            urlretrieve(URL + REV + "/" + file, folder / file)
    tok = AutoTokenizer.from_pretrained(folder, local_files_only=True)
    model = AutoModelForCausalLM.from_pretrained(folder, local_files_only=True,
                                                use_safetensors=True, attn_implementation="eager")
    assert len(tok) == model.config.vocab_size == 4096
    return tok, model.eval().requires_grad_(False)


def prompts(tok, words=("little", "big")) -> torch.Tensor:
    rows = [tok.encode(f"the {a} {n} was", add_special_tokens=False)
            for n in NOUNS for a in words]
    assert all(len(row) == 4 and tok.unk_token_id not in row for row in rows)
    x = torch.tensor(rows)
    assert torch.equal(x[::2, 2:], x[1::2, 2:])
    return x


def divergence(a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
    return F.kl_div(b.log_softmax(-1), a.softmax(-1), reduction="none").sum(-1)


def distances(z: torch.Tensor) -> torch.Tensor:
    a, b = z[::2], z[1::2]
    return (divergence(a, b) + divergence(b, a)) / 2


def edit(net, x: torch.Tensor, depth: int):
    candidate = copy.deepcopy(net)
    layer = candidate.model.layers[depth].mlp.down_proj
    saved = []
    hook = layer.register_forward_hook(lambda m, args, out: saved.append(out[:, 1].clone()))
    try:
        candidate(x, use_cache=False)
    finally:
        hook.remove()
    h = saved[0]
    gap = (h[::2] - h[1::2]).mean(0)
    assert gap.norm() > 1e-6
    d = gap / gap.norm()
    layer.weight.sub_(d[:, None] * (d @ layer.weight)[None, :])
    return candidate


if __name__ == "__main__":
    torch.set_num_threads(1)
    assert distances(torch.zeros(4, 5)).abs().max() < 1e-6
    if len(sys.argv) == 1:
        print("Equal distributions passed. Use --fetch once, then --local.")
    else:
        tok, net = load()
        x = prompts(tok)
        other = prompts(tok, ("red", "blue"))[12:]
        for depth in (-1, 0, 1, 2, 3):
            model = net if depth == -1 else edit(net, x[:12], depth)
            z = model(x[:12] if "--select" in sys.argv else x, use_cache=False).logits[:, -1]
            if "--select" in sys.argv:
                print(depth, round(float(distances(z[:12]).mean()), 4))
                continue
            control = model(other, use_cache=False).logits[:, -1]
            if depth == -1:
                reference = control
            print(depth, [round(float(t), 4) for t in
                          (distances(z[:12]).mean(), distances(z[12:]).mean(),
                           divergence(reference, control).mean())],
                  int((control.argmax(1) != reference.argmax(1)).sum()))
```

</div>
</div>
