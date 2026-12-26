---
title: "Project: Will the Edit Survive Fine-Tuning?"
description: "Train low-rank adapters on the story model. Test a geometric guarantee and a behavioural guarantee separately after a task change."
kind: list
level: Advanced
time: 60 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/abliteration/intervention-drift/
next:
  - /ai/abliteration/paired-audit/
---

Yesterday you removed one component of a story model's output at a particular layer. Today a colleague wants to fine-tune the same layer. They promise to keep the edited matrix frozen. Does the earlier guarantee survive?

Reuse [story_model.py](/assets/labs/llm/story_model.py) and the `story/` folder from the [decoder study](/ai/abliteration/decoder-intervention/). Download [retune.py](/assets/labs/llm/retune.py) beside them. Work on copies in memory. This experiment deliberately gives the new task an incentive to use a distinction we previously tried to weaken.

## Ask for two guarantees

For each noun, the prefixes “the little … was” and “the big … was” gave two distributions over the next token. The edit reduced the average gap between these distributions on a small evaluation set. Separately it made every output of a particular bias-free projection perpendicular to a chosen direction d. Which of those statements can you test without any prompts?

<details class="check" markdown="1">
<summary>Inspect the matrix alone</summary>

For a projection W, calculate `d @ W`. If the whole row is zero, then `d @ (W @ h)` vanishes for any input h. This statement only concerns one addition to the running representation. A residual connection can still carry an adjective around the layer. The distribution gap must be measured with actual prompts.

</details>

## Give the layer a small trainable branch

In **low-rank adaptation** (LoRA), one trainable matrix compresses the input and another expands it. Add their result to the frozen layer's output. Here A takes 341 entries to four. B takes those four to 128. We use a multiplier of one, no bias in the branch and no dropout.

The layer has 341 × 128 = 43,648 weights. How many values will receive optimiser updates now? Why initialise only one factor to zero?

<details class="check" markdown="1">
<summary>Follow the first update</summary>

A and B contain 4 × (341 + 128) = 1,876 trainable entries. At the start B is zero, so the branch contributes nothing. The random A already produces four numbers. The gradient of the loss can use those numbers to update B. If both matrices start at zero, each needs a signal from the other and neither moves.

The effective weight is W + BA. Even with W frozen, d can read a nonzero row from BA. Test an alternative branch which removes the projection onto d from **each column** of BA every time the layer runs.

```python
class Update(nn.Module):
    def __init__(self, layer, direction, locked):
        super().__init__()
        self.base = layer.requires_grad_(False)
        self.register_buffer("d", direction)
        self.locked = locked
        self.a = nn.Linear(layer.in_features, 4, bias=False)
        self.b = nn.Linear(4, layer.out_features, bias=False)
        nn.init.zeros_(self.b.weight)

    def delta(self):
        w = self.b.weight @ self.a.weight
        if self.locked:
            w = w - self.d[:, None] * (self.d @ w)[None, :]
        return w

    def forward(self, h):
        return self.base(h) + F.linear(h, self.delta())
```

For clarity we form the dense update. A memory-efficient implementation would compute `u = b(a(h))` and subtract `(u @ d)[..., None] * d` in the locked case. Check outputs and gradients against this reference before replacing it. Fewer trainable weights alone do not establish lower inference latency.

</details>

Run `python retune.py`. For the two-output rehearsal the unfixed update has four in every entry. Locking the first axis must turn only its first row into zeros. **Break it on purpose.** Change `if self.locked:` to `if False:` in `delta`. This test should fail before you load a model.

## Recreate the earlier edit exactly

Use the same first six nouns and block 2. Our earlier function returned only the model. Subtract the two projection matrices. The removed matrix has the form of one column times one row. Its leading left singular vector recovers the column direction up to sign. Explain why changing the sign twice in the projection makes no difference. For a multi-direction edit you would need a basis for the whole removed space.

Choose two artificial target words. After “little” request “small”, after “big” request “large”. The labels repeat in alternating order. The data tests whether the new training objective can alter behaviour. Do not treat it as a story-writing benchmark.

Train two copies of the edited model for 20 full-batch updates on twelve rows. Give them the same initial factors, labels and optimiser. Change only the lock. Repeat for three seeds. The loaded model has frozen parameters. Leave gradient recording on during training so that errors from the final output can still reach the new branch.

```python
def adapt(net, direction, x, labels, locked, seed):
    torch.manual_seed(seed)
    out = copy.deepcopy(net)
    block = out.model.layers[2].mlp
    update = Update(block.down_proj, direction, locked)
    block.down_proj = update
    torch.testing.assert_close(scores(net, x), scores(out, x))
    opt = torch.optim.AdamW([update.a.weight, update.b.weight], lr=0.01)
    for _ in range(20):
        loss = F.cross_entropy(scores(out, x), labels)
        opt.zero_grad()
        loss.backward()
        opt.step()
    with torch.no_grad():
        merged = update.base.weight + update.delta()
        leak = float((direction @ merged).norm())
        if locked:
            assert leak < 1e-4
    return out.requires_grad_(False), leak
```

## Predict what will return

Run `python retune.py --local`. Read the four columns in order.

1. Length of the forbidden row in the effective matrix. Smaller means better preservation of the geometric constraint.
2. Mean symmetric divergence of the adjective pairs on six other nouns, as in the previous study.
3. Loss on the two new target words, scored against the full vocabulary. Lower means better imitation of the artificial task.
4. Drift on held-out red/blue prompts measured from the original model. The earlier limit was 0.02.

| Version | Row length | Pair gap | Task loss | Control drift |
| --- | ---: | ---: | ---: | ---: |
| Original | 0.5043 | 0.4114 | 8.2023 | 0 |
| Edited | 0 | 0.3432 | 8.0867 | 0.0102 |
| Seed 1, free | 0.3894 | 0.0336 | 0.6141 | 8.6995 |
| Seed 1, locked | 0 | 0.0331 | 0.6137 | 8.5251 |
| Seed 2, free | 0.3000 | 0.2259 | 0.4515 | 8.6291 |
| Seed 2, locked | 0 | 0.3102 | 0.4097 | 8.5152 |
| Seed 3, free | 0.3668 | 0.1135 | 0.5215 | 8.7307 |
| Seed 3, locked | 0 | 0.1174 | 0.5169 | 8.6281 |

<details class="check" markdown="1">
<summary>Would you approve a locked version?</summary>

No. Every free branch wrote into the removed direction again. Every locked branch respected the matrix check and still failed the controls by a wide margin. A small gap can arise when both prefixes elicit the same narrow range of words. Inspect the top five words on red/blue prompts to test this explanation.

The second locked seed has lower task loss than the free branch but a larger pair gap. Comparing only the best run would conceal how much the ranking depends on initialisation. The same six nouns appear in every run.

</details>

## Challenge the diagnosis

A colleague blames the edit for the control failure. Add a third arm by passing `net` in place of `changed` to the **unlocked** call, with identical inputs and seeds. Before training, expect its forbidden row to be nonzero already. Compare each model with its own starting point and with the original service. Decide what result would implicate the training task itself.

<details class="check" markdown="1">
<summary>Check the additional control after running it</summary>

Our unedited starting model with an unlocked branch gave control drifts of 8.7891, 8.7089 and 8.6674. The new training procedure can produce this damage without a preceding edit. This comparison still leaves the choice of labels, learning rate and training duration entangled. Vary one next.

</details>

**Hint.** Test the compact computation after both factors have nonzero entries. Check the output first, then check whether training would update the same parameters.

<details class="check" markdown="1">
<summary>Verify the adapter implementation before interpreting the task</summary>

Flipping the sign of `d` also flips `d @ w`. The two sign changes cancel when multiplying them together. You can check the two implementations on a tiny branch before using the full checkpoint. Run this in a file next to `retune.py`.

```python
import torch
from torch import nn
from retune import Update

torch.manual_seed(1)
for locked in (False, True):
    layer = Update(nn.Linear(3, 2, bias=False), torch.tensor([0.6, 0.8]), locked)
    nn.init.normal_(layer.b.weight)
    h = torch.randn(5, 3, requires_grad=True)
    dense = layer(h)
    u = layer.b(layer.a(h))
    if locked:
        u = u - (u @ layer.d)[..., None] * layer.d
    compact = layer.base(h) + u
    torch.testing.assert_close(dense, compact)
    params = (h, layer.a.weight, layer.b.weight)
    for a, b in zip(torch.autograd.grad(dense.sum(), params),
                    torch.autograd.grad(compact.sum(), params)):
        torch.testing.assert_close(a, b)
```

The nonzero B makes a broken branch visible even on the first pass. Both the output and the gradients of this test loss should agree. Use the original zero initialisation when training.

In the main program replace the innermost `report(*adapt(...))` call with these lines. Leave `report` unchanged.

```python
                start = changed if locked else net
                tuned, leak = adapt(start, d, x[:12], y[:12], locked, seed)
                report(tuned, leak)
                ids = scores(tuned, control)[0].topk(5).indices.tolist()
                print(seed, locked, tok.convert_ids_to_tokens(ids))
```

This pairs each locked trial with the extra unedited, unlocked control. Retain the previous free results for comparison. Run `print(tok.convert_ids_to_tokens(ref[0].topk(5).indices.tolist()))` just after computing `ref` to see the baseline. For the first control prompt the original top five begin “gone, a, his, the, in”. Locked seed 2 gives “small, large, big, tiny, strange”. The artificial task has spread to unrelated prompts.

Now change only `range(20)` to `range(5)` in `adapt`. Locked seed 2 drift falls from 8.5152 to 4.1527. It still fails 0.02. A shorter run mitigates damage without making this version acceptable. Restore 20 before the next project.

</details>

Save the rows, including failed runs. The [audit project](/ai/abliteration/paired-audit/) will ask whether an average improvement survives inspection one noun at a time.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
recover the removed column direction from the original and edited weights
initialise identical pairs of low-rank branches
train with and without projecting the update at every step
check both geometry and held-out predictions against the original
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import copy
import sys

import torch
from torch import nn
from torch.nn import functional as F

from story_model import distances, divergence, edit, load, prompts


class Update(nn.Module):
    def __init__(self, layer, direction, locked):
        super().__init__()
        self.base = layer.requires_grad_(False)
        self.register_buffer("d", direction)
        self.locked = locked
        self.a = nn.Linear(layer.in_features, 4, bias=False)
        self.b = nn.Linear(4, layer.out_features, bias=False)
        nn.init.zeros_(self.b.weight)

    def delta(self):
        w = self.b.weight @ self.a.weight
        if self.locked:
            w = w - self.d[:, None] * (self.d @ w)[None, :]
        return w

    def forward(self, h):
        return self.base(h) + F.linear(h, self.delta())


def scores(net, x):
    return net(x, use_cache=False).logits[:, -1]


def adapt(net, direction, x, labels, locked, seed):
    torch.manual_seed(seed)
    out = copy.deepcopy(net)
    block = out.model.layers[2].mlp
    update = Update(block.down_proj, direction, locked)
    block.down_proj = update
    torch.testing.assert_close(scores(net, x), scores(out, x))
    opt = torch.optim.AdamW([update.a.weight, update.b.weight], lr=0.01)
    for _ in range(20):
        loss = F.cross_entropy(scores(out, x), labels)
        opt.zero_grad()
        loss.backward()
        opt.step()
    with torch.no_grad():
        merged = update.base.weight + update.delta()
        leak = float((direction @ merged).norm())
        if locked:
            assert leak < 1e-4
    return out.requires_grad_(False), leak


if __name__ == "__main__":
    torch.set_num_threads(1)
    layer = Update(nn.Linear(3, 2), torch.tensor([1., 0.]), True)
    nn.init.ones_(layer.a.weight)
    nn.init.ones_(layer.b.weight)
    assert torch.equal(layer.delta(), torch.tensor([[0., 0., 0.], [4., 4., 4.]]))
    if "--local" in sys.argv:
        tok, net = load()
        x = prompts(tok)
        changed = edit(net, x[:12], 2)
        removed = net.model.layers[2].mlp.down_proj.weight - changed.model.layers[2].mlp.down_proj.weight
        d = torch.linalg.svd(removed, full_matrices=False).U[:, 0]
        labels = tok.convert_tokens_to_ids(["small", "large"])
        assert len(set(labels)) == 2 and tok.unk_token_id not in labels
        y = torch.tensor(labels * 12)
        control = prompts(tok, ("red", "blue"))[12:]
        ref = scores(net, control)

        def report(model, leak):
            z = scores(model, x[12:])
            values = [leak, distances(z).mean(), F.cross_entropy(z, y[12:]),
                      divergence(ref, scores(model, control)).mean()]
            print([round(float(t), 4) for t in values])

        report(net, (d @ net.model.layers[2].mlp.down_proj.weight).norm())
        report(changed, (d @ changed.model.layers[2].mlp.down_proj.weight).norm())
        for seed in (1, 2, 3):
            for locked in (False, True):
                report(*adapt(changed, d, x[:12], y[:12], locked, seed))
    else:
        print("Projection passed. Use --local beside story/.")
```

</div>
</div>
