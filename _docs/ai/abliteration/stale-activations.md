---
title: "Workshop: When Yesterday's Activations Survive an Edit"
description: "Trace a weight edit through grouped-query attention, replay cached decoding and find a version mismatch that every winning-token test misses."
kind: list
level: Advanced
time: 40 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/abliteration/testing-an-intervention/
next:
  - /ai/abliteration/routing-an-edit/
---

You have edited a copy of the two-block ticket router. Every offline replay agrees with your expected answers. During rollout some requests reuse a prefix that the old model processed. The new token IDs still look right. A colleague checks the scores and finds a mismatch. Could the old weights still affect a request after you switch models?

Download [cache_edit.py](/assets/labs/llm/cache_edit.py), [router.py](/assets/labs/llm/router.py) and [model.py](/assets/labs/llm/model.py). Use the [same CPU environment](/ai/abliteration/testing-an-intervention/) as the earlier block workshop. This exercise changes only a disposable copy in memory.

## Read the inference path

The ticket has five tokens. Imagine the service receives the first four now and the decision request later. Processing the first four is often called **prefill**. Each attention layer saves the keys and values of the prefix, collectively its **KV cache**. When the request arrives the model computes a fresh query and looks up those saved entries. The old keys and values are activations produced by a particular version of the model.

Open `Attention.forward` in [the capstone model](/ai/capstone/the-model/). The 32-number hidden row feeds two query heads of width 16. They share one set of keys and values. This is the single-KV-head case of grouped-query attention, also called multi-query attention. The implementation repeats the shared entries for the attention operation **after** saving them.

For 32 requests, four prefix positions and 16 entries per value, what dimensions will you find in the cache? How much memory do keys and values occupy across both blocks with 32-bit floats?

<details class="check" markdown="1">
<summary>Count what is stored before repetition</summary>

Each tensor has shape (32, 1, 4, 16). That is 2,048 numbers. There are keys and values in each of two blocks, giving 8,192 numbers or 32,768 bytes. With two independent KV heads it would take twice that. Changing a shared cached value can influence both query heads. This differs from swapping one head's output just before mixing.

</details>

## Predict the first invalid entry

Read `Block.forward` in `model.py` from top to bottom. Both attention and the feed-forward network add a result to the running representation. We will change `blocks[0].down`, the final projection in the first feed-forward network.

```text
embedding
    ↓
block 0 attention   → saved keys and values 0
    ↓
block 0 feed-forward, including down   ← edit here
    ↓
block 1 attention   → saved keys and values 1
    ↓
block 1 feed-forward
    ↓
decision scores
```

Which cache should be identical after recomputation? Which one may change? Now move the edit mentally to the second block's last feed-forward projection. Would either set of keys and values need to change for this architecture?

<details class="check" markdown="1">
<summary>Trace the dependencies</summary>

The first cache is upstream of the edit. The second reads the modified stream, after another normalisation, so both keys and values can change. Editing only the last feed-forward projection leaves both sets upstream. This conclusion assumes the same fixed input tokens. If earlier sampled tokens change, later inputs may change as well.

</details>

## Establish equivalence before the edit

Prepare a separate dictionary for each layer. Prefill the prefix once. Pass the last token on its own and compare its 28 scores with the final position of a full forward pass. The code uses `[:, 0]` for the incremental call and `[:, -1]` for the full one. Each refers to the same logical position.

Why make a deep copy when testing the original model? Inspect the assignment to `cache["k"]` in `model.py`. The call appends the token it reads. Reusing that modified cache would present the decision request twice. A shallow copy of the list still shares the nested dictionaries.

Run a small inspection before making the edit. Inside `study`, immediately after `last = test[:, -1:]`, print `test.shape, last.shape, len(cache), cache[0]["k"].shape`. Expect (32, 5), (32, 1), 2 and (32, 1, 4, 16). Keeping the colon in `-1:` preserves a one-token sequence. Without it you would pass 32 scalars to a function expecting a table.

The decorator `@torch.no_grad()` keeps this replay from accumulating a training history. The helper `fit_model` temporarily turns gradient tracking back on with `@torch.enable_grad()` because it has to train the starting router. The trailing underscore in `sub_` means the edit changes the tensor in place. Check that `layer` belongs to `changed`, the independent copy, before stepping over that line.

## Edit one contribution

Recreate the old training rule with seed 3. Use customer IDs 18 and 19 to estimate the direction at the **output of down** at the channel token. The validation IDs 20 through 23 stay out of selection. The PyTorch weight is stored with output channels first. Subtract the component along the unit direction from every column.

<details class="check" markdown="1">
<summary>Inspect the implementation before running it</summary>

```python
    changed = copy.deepcopy(net)
    layer = changed.blocks[0].down
    outputs = []
    handle = layer.register_forward_hook(lambda module, args, h: outputs.append(h.clone()))
    try:
        pairs, _ = tickets(18, 20)
        changed(pairs)
    finally:
        handle.remove()
    h = outputs[0][:, 1]
    gap = h[pairs[:, 1] == 1].mean(0) - h[pairs[:, 1] == 0].mean(0)
    assert gap.norm() > 1e-6
    d = gap / gap.norm()
    layer.weight.sub_(d[:, None] * (d @ layer.weight)[None, :])
```

Here `d @ layer.weight` has one number for each input channel. Multiplying it by the column `d[:, None]` reconstructs the part to subtract. The layer has no bias. The weight edit now applies at every token, including the prefix. Changing the whole block output would also change the residual path and answer a different question.

</details>

## Compare full, fresh and stale

Run `python cache_edit.py`. The first assertion checks unedited equivalence. The next checks the first block's cached keys. The last checks edited equivalence using a freshly computed prefix. Compare your results with this CPU run. The third decimal can differ on another processor.

| Replay against full edited model | Largest score difference | Changed winners | False holds, misses, wrong releases |
| --- | ---: | ---: | --- |
| Fresh prefix | 0.00000 when rounded | 0 | 8, 0, 4 |
| Old prefix | 0.64307 | 0 | 8, 0, 4 |

The largest absolute change inside the second block's value cache was about 1.5. The top choices would pass a test even with the wrong prefix state. A future sampling or confidence threshold can depend on the whole score vector. A fresh cache fixes the implementation mismatch. It leaves eight false holds and four wrong releases, a separate quality problem.

**Break it on purpose.** Replace `copy.deepcopy(cache)` with `cache` in the first equivalence test. Immediately after that test print `cache[0]["k"].shape[2]`. It is now five. Predict why the next cache comparison stops at a shape mismatch of four versus five before you can run a stale replay. Restore the deep copy before interpreting any difference as a weight effect.

## Design the serving change

A service keeps popular prefixes warm across model updates. Decide what a cache entry must record and what happens to an in-flight conversation when a new version is activated.

<details class="check" markdown="1">
<summary>One conservative implementation</summary>

Key the cache by the exact model and adapter revision, intervention settings, token IDs, positions, attention mask and relevant runtime representation. Keep client boundaries intact. Pin a request to one version. Start a new cache namespace for the new version and drain the old one. To migrate a conversation, rebuild its prefix under the new model from permitted tokens. On rollback restore the matching namespace or rebuild again.

A selective invalidation optimisation needs a dependency proof and a full-versus-incremental test for every supported edit. A production release should test more than a single final token, including long prefixes, batching changes and cache eviction. Compare both logits and downstream decisions.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
train the old model and prefill four tokens
verify the original incremental decision
edit the first block's output projection on a copy
compare full replay against fresh and stale caches
inspect both score changes and actual decisions
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import copy

import torch

from router import fit, score, tickets


@torch.no_grad()
def study() -> None:
    x, y = tickets(10, 18)
    net = fit_model(x, y)
    test, labels = tickets(20, 24)
    cache = [{}, {}]
    net(test[:, :-1], cache=cache)
    assert cache[0]["v"].shape == (32, 1, 4, 16)
    last = test[:, -1:]
    torch.testing.assert_close(net(last, cache=copy.deepcopy(cache))[:, 0], net(test)[:, -1],
                               rtol=1e-4, atol=1e-5)
    changed = copy.deepcopy(net)
    layer = changed.blocks[0].down
    outputs = []
    handle = layer.register_forward_hook(lambda module, args, h: outputs.append(h.clone()))
    try:
        pairs, _ = tickets(18, 20)
        changed(pairs)
    finally:
        handle.remove()
    h = outputs[0][:, 1]
    gap = h[pairs[:, 1] == 1].mean(0) - h[pairs[:, 1] == 0].mean(0)
    assert gap.norm() > 1e-6
    d = gap / gap.norm()
    layer.weight.sub_(d[:, None] * (d @ layer.weight)[None, :])
    full = changed(test)[:, -1]
    fresh = [{}, {}]
    changed(test[:, :-1], cache=fresh)
    torch.testing.assert_close(fresh[0]["k"], cache[0]["k"])
    print("second cache shift", float((fresh[1]["v"] - cache[1]["v"]).abs().max()))
    for name, state in [("fresh", fresh), ("stale", cache)]:
        step = changed(last, cache=state)[:, 0]
        delta = (step - full).abs().max()
        flips = int((step.argmax(1) != full.argmax(1)).sum())
        print(name, round(float(delta), 5), flips, score(step, labels))
        if name == "fresh":
            torch.testing.assert_close(step, full, rtol=1e-4, atol=1e-5)


@torch.enable_grad()
def fit_model(x, y):
    return fit(32, x, torch.where(x[:, 1] == 1, 9, y), 3).requires_grad_(False)


if __name__ == "__main__":
    torch.set_num_threads(1)
    study()
```

</div>
</div>
