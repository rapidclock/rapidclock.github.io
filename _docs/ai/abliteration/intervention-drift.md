---
title: "Workshop: Does the Edit Travel?"
description: "Design a four-way comparison to separate the effects of a weight edit, prompt changes and rounding. Diagnose a result that reverses when the baseline changes."
kind: list
level: Advanced
time: 40 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/abliteration/decoder-intervention/
next:
  - /ai/abliteration/fine-tuning-an-edit/
---

The [decoder study](/ai/abliteration/decoder-intervention/) selected block 2 for a smaller difference between continuations after little and big. The device team rounds some of the weights. A tester changes “the little” to “a little”. The paired gap now exceeds the original. Did the edit reverse?

A comparison of an edited, rounded model with an untouched floating-point model changes two variables. Build the two missing controls. You can do this without acquiring any new weights.

## Qualify the new test

Use [shift.py](/assets/labs/llm/shift.py) with [story_model.py](/assets/labs/llm/story_model.py) and the same `story/` folder. The rehearsal `python shift.py` checks a rounding rule on two rows. For the decoder run use `python shift.py --local`.

Keep the chosen layer and the original development direction fixed. Use six new nouns, bear, train, fish, flower, boat and door. Place the paired adjectives in four contexts. Longer prefixes move the adjective and change what it can attend to. Apply the saved weight edit unchanged. Do not move the direction estimator to the new position and refit.

The strings are mechanical stress inputs. A prefix such as “look at the little bear was” is awkward English. Report that separately from plausible changes such as switching the article. A stress failure may deserve investigation without implying a high frequency in natural traffic.

## Read the simulated device

Each row of each feed-forward output projection gets a separate scale. Divide the greatest absolute entry in that row by seven. Round every weight to the nearest integer multiple of that scale, with integers limited to −7 through 7. Keep the result as a floating-point tensor for the experiment.

```python
@torch.no_grad()
def round_weights(model):
    rounded = copy.deepcopy(model)
    for layer in rounded.model.layers:
        w = layer.mlp.down_proj.weight
        unit = w.abs().amax(1, keepdim=True).clamp_min(1e-8) / 7
        w.copy_((w / unit).round().clamp(-7, 7) * unit)
    return rounded
```

A row whose largest magnitude is 1 has steps of 1/7. Its halfway rounding error is at most 1/14 up to numerical precision. A tiny floor prevents division by zero on all-zero rows. These rounded values simulate a low-precision representation. No packed kernels run here, so there is no claim about memory or throughput. The [packing project](/ai/distillation/packing-a-student/) actually writes a compact file.

## Form four candidates

1. Untouched checkpoint in floating point.
2. Floating point with the selected projection edited.
3. Untouched checkpoint rounded by the device rule.
4. The same selected edit followed by the same device rounding.

Every rounded version must have its own storage. Otherwise rounding version 3 in place silently changes the reference. The table below gives mean symmetric KL between adjective pairs. Lower means less sensitive to that distinction. It does not directly mean better prose.

| Prefix | Original | Edited | Rounded original | Rounded edit |
| --- | ---: | ---: | ---: | ---: |
| the | 0.4347 | 0.3593 | 0.5134 | 0.3418 |
| a | 0.2331 | 0.2185 | 0.3833 | 0.3162 |
| i saw the | 0.2001 | 0.1618 | 0.2128 | 0.1437 |
| look at the | 0.2044 | 0.1740 | 0.2503 | 0.1657 |

Compute two differences for “a”. First compare the customer candidate with the original development model. Then compare the two versions the device could actually run.

<details class="check" markdown="1">
<summary>Which comparison answers which question?</summary>

Relative to the original float model the rounded edited gap increased by 0.0831. Relative to the rounded original the edit **reduced** the gap by 0.0671. Both observations matter. The first describes the net change a customer migrating from the float system would see. The second isolates the edit under the new rounding procedure.

In floating point the reduction was only 0.0146. The difference between those two reductions is 0.0525. Rounding changes how strongly this edit affects the measured behaviour. Assuming that the two effects simply add would miss that interaction.

</details>

## Check a different kind of damage

The program also prints the mean forward KL between the edited model and its rounded counterpart on identical prompts. On “the” the paired gaps look close at 0.3593 and 0.3418. Yet the rounding KL is about 0.212. Two models can separate the adjective groups by similar amounts while moving their predictions substantially. Inspect top words and individual worst cases before describing them as equivalent.

**Break it on purpose.** Replace the deep copy in `round_weights` with the model itself. Both references now point to the same objects. The paired columns become identical in twos and rounding KL collapses to approximately zero. Add an assertion comparing the original weight with a clone saved before creating the four candidates.

## Propose the next controlled test

What if the device applies the edit *after* rounding? An edited row may leave the allowed grid. To compare valid device candidates, round the base, apply the **same frozen direction** and round again. Keep a second run that also re-estimates the direction under rounded activations. Those answer different questions. Document every operation in order.

Then reserve a new set of natural prompts, measure an unrelated adjective contrast and score actual continuations. This workshop tested only six noun families and next-token distributions. A production claim needs evidence at the level users experience.

**Hint.** Keep two records, one of the model used to estimate the direction and one of the model receiving it.

<details class="check" markdown="1">
<summary>Reproduce the two orders and inspect the worst row</summary>

Keep `round_weights` unchanged. In the original loop, after collecting `results`, compare each row before taking a mean.

```python
            shifts = divergence(results[1], results[3])
            i = int(shifts.argmax())
            print(tok.decode(x[i]), float(shifts[i]))
            print([tok.decode([int(results[j][i].argmax())]) for j in (1, 3)])
```

On “a” the largest change is about 0.2888 for “a little door was”. Both winners are “open”. A winner check would miss it.

In a copy add this before the prefix loop. Recover the original direction from the change in weights. The next lesson explains why this works. Use a fresh copy so the rounded baseline remains intact.

```python
        def weight(m):
            return m.model.layers[2].mlp.down_proj.weight

        d = torch.linalg.svd(weight(base) - weight(candidate), full_matrices=False).U[:, 0]
        rounded = models[2]
        frozen = copy.deepcopy(rounded)
        w = weight(frozen)
        w.sub_(d[:, None] * (d @ w)[None, :])
        models.extend([round_weights(frozen),
                       round_weights(edit(rounded, prompts(tok)[:12], 2))])
```

The existing table printer includes both extra entries. On “a” I get 0.3162 for edit then round, 0.3629 for round then apply the original direction and round again, and 0.3605 for refitting before that final rounding. Compare the last two to isolate refitting. To catch the deliberate bug, where two names share one model, save `before = base.model.layers[0].mlp.down_proj.weight.clone()` before making `models`. Require `torch.equal(before, base.model.layers[0].mlp.down_proj.weight)` afterwards.

For a fresh check, reserve “once there was a little …” and its big counterpart with new nouns. Confirm the token IDs. Repeat with green/yellow as controls, record changed winners and review continuations blind to model identity. Reject a lower gap if it comes from repeated or incoherent completions.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
take an unchanged reference and one previously selected edit
make independent rounded copies of both
vary nouns and prefixes without relearning the direction
separate paired sensitivity from movement on identical prompts
compare candidates within a common deployment format
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import copy
import sys

import torch

from story_model import distances, divergence, edit, load, prompts


@torch.no_grad()
def round_weights(model):
    rounded = copy.deepcopy(model)
    for layer in rounded.model.layers:
        w = layer.mlp.down_proj.weight
        unit = w.abs().amax(1, keepdim=True).clamp_min(1e-8) / 7
        w.copy_((w / unit).round().clamp(-7, 7) * unit)
    return rounded


def measure(net, x):
    return net(x, use_cache=False).logits[:, -1]


if __name__ == "__main__":
    torch.set_num_threads(1)
    if "--local" in sys.argv:
        tok, base = load()
        candidate = edit(base, prompts(tok)[:12], 2)
        models = [base, candidate, round_weights(base), round_weights(candidate)]
        for prefix in ("the", "a", "i saw the", "look at the"):
            rows = [tok.encode(f"{prefix} {a} {n} was", add_special_tokens=False)
                    for n in ("bear", "train", "fish", "flower", "boat", "door")
                    for a in ("little", "big")]
            assert len(set(map(len, rows))) == 1
            assert all(tok.unk_token_id not in r for r in rows)
            x = torch.tensor(rows)
            results = [measure(net, x) for net in models]
            print(prefix, [round(float(distances(z).mean()), 4) for z in results])
            print("rounding KL", round(float(divergence(results[1], results[3]).mean()), 4))
    else:
        row = torch.tensor([[0., 0.5, 1.], [0., 0., 0.]])
        unit = row.abs().amax(1, keepdim=True).clamp_min(1e-8) / 7
        recovered = (row / unit).round().clamp(-7, 7) * unit
        assert (recovered - row).abs().max() <= 0.5 / 7 + 1e-6
        print("Rounding check passed. Use --local to audit the decoder.")
```

</div>
</div>
