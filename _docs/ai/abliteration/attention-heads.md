---
title: "Workshop: Which Head Carries the Change?"
description: "Swap a single head before its contribution gets mixed with another. Compare a fast gradient estimate with an exact intervention and measure interactions."
kind: list
level: Advanced
time: 50 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/abliteration/pretrained-model/
next:
  - /ai/abliteration/path-patching/
---

The two-layer model changes its verb scores when dog becomes dogs. A teammate wants to highlight the attention head that looks most often at the noun. Suppose that head reads a feature that is identical for dog and dogs. Even if it sends all its attention there, what information about number reaches the blank?

We will follow a particular piece of the computation, the message a head **writes** at the blank. We will test the message twice, first with a cheap prediction and then by actually swapping it. Reuse [agreement.py](/assets/labs/llm/agreement.py) and the environment from the [checkpoint project](/ai/abliteration/pretrained-model/). Save [heads.py](/assets/labs/llm/heads.py) beside it. Work in that folder. Run `python heads.py` for the isolation test, then `python heads.py --local --development` with the downloaded weights. This hides the second group until you choose a head.

## Find the point before mixing

Review [attention](/ai/transformers/attention/). A head assigns a weight to each source position and adds up the value vectors using those weights. Two heads can look in the same direction and read different values. The two messages are placed side by side, then a dense layer mixes them.

```text
one row at [MASK]
[ head 0, entries 0 to 63 | head 1, entries 64 to 127 ]
                           ↓
              attention.output.dense
                           ↓
                128 mixed entries
```

A normal forward hook on that dense layer sees the mixture. A **pre-hook** sees the inputs just before multiplication. Moving the hook one operation later leaves the shape unchanged and destroys the meaning of our slices. Check the actual module path with `print(model.bert.encoder.layer[0].attention)` after loading.

The model uses two heads in each of two blocks. Head 0 in one block has its own weights. Its number carries no promise that head 0 in the next block does the same job.

If all attention goes to the same unchanged value in both sentences, the message is identical. That path sends no new evidence about number. A heatmap showing where the head looked cannot settle what it transmitted.

## Isolate the change

Use adjacent rows as donors. Give dog the message for dogs and give dogs the message for dog. All other messages in each recipient stay put. Write a function that returns a new batch and changes just one set of 64 entries per row at the mask. How many entries should be one if the old batch contains zeros, the donor contains ones and the batch size is two?

<details class="check" markdown="1">
<summary>Try the slice on data you can count</summary>

```python
def splice(old: torch.Tensor, donor: torch.Tensor, heads: list[int]) -> torch.Tensor:
    mixed = old.clone()
    for head in heads:
        part = slice(head * 64, (head + 1) * 64)
        mixed[:, 3, part] = donor[:, 3, part]
    return mixed
```

Two rows times 64 entries gives 128. The offline check also tests the location and checks that the original stayed at zero. Deliberately swap `3` for `2`. The sum alone would pass even though the wrong token changed.

</details>

Inside `probe`, examine the line that groups the batch into pairs, flips the two members of each pair and restores the old shape. A global reversal would give dog the message from players. Predict which effect that would mix into your estimate.

**Check your prediction.** A global reversal changes both number and noun identity. An effect of replacing an animal with a person could then look like an agreement effect. With four rows, check that your donor indices are `[1, 0, 3, 2]`.

## Estimate before replaying

Think of sliding a dial from the original message to the donor. At the start we can ask how quickly the verb gap would change if each entry moved a tiny amount. PyTorch calls these slopes a gradient. A slope of 3 and a proposed increase of 0.2 predict a contribution of 0.6. Add the contributions for the changed entries. This first-order estimate is called **attribution patching**.

A single backward pass gives slopes for every entry at the chosen site. We sum the gaps before calling `autograd.grad`. Here one input cannot influence another batch member, so each row receives the slope of its own gap. A model that mixed examples would need a different argument.

{% include drill.html id="head-slope" %}

Read the first part of `probe`. Frozen parameters can coexist with a differentiable activation. `track` starts tracking at the message. Wrapping the whole experiment in `torch.no_grad()` would prevent this. Try that as a deliberate failure. The error about a missing gradient belongs to the estimate, even though ordinary forward swaps would still work.

<details class="check" markdown="1">
<summary>Reconstruct the hook lifecycle</summary>

```python
def probe(model, tok, x: torch.Tensor, depth: int) -> torch.Tensor:
    site = model.bert.encoder.layer[depth].attention.output.dense
    verbs = [tok.vocab[w] for w in ("is", "are")]
    seen = []

    def run(edit) -> torch.Tensor:
        def before(module, inputs):
            h = edit(inputs[0])
            seen.append(h)
            return (h,)

        handle = site.register_forward_pre_hook(before)
        try:
            z = model(x).logits[:, 3, verbs]
            return z[:, 0] - z[:, 1]
        finally:
            handle.remove()

    def track(h):
        return h.detach().requires_grad_()

    gap = run(track)
    h = seen[0]
    slope, = torch.autograd.grad(gap.sum(), h)
    original = h.detach()
    donor = original.view(-1, 2, *h.shape[1:]).flip(1).reshape_as(original)
    base = gap.detach()
    torch.testing.assert_close(run(lambda v: splice(v, original, [0, 1])), base)
```

A pre-hook receives a tuple of positional arguments. The comma in `(h,)` makes the replacement a one-element tuple. We remove the handle even if the forward pass fails. Before spending time interpreting a large effect, swapping in the original message must reproduce the original scores.

</details>

## Measure the actual intervention

Subtract the original gap from the patched one. For a dog recipient we predict the gap will go down, for dogs we predict it will go up. Multiply the first change by −1 and the second by +1. Otherwise two successful swaps could cancel in the average. A positive number now means movement towards the donor's grammatical form.

Run both heads together as well. If swapping one moves the score by 2, the other by 1 and both by 2.4, the interaction is 2.4 − 2 − 1 = −0.6. Some of the separate effects did not add up. A first-order estimate adds by construction and cannot discover this interaction.

<details class="check" markdown="1">
<summary>Calculate the paired changes</summary>

```python
    results = []
    for heads in ([0], [1], [0, 1]):
        change = splice(original, donor, heads) - original
        approx = (slope * change).sum((1, 2))
        exact = run(lambda v: splice(v, donor, heads)) - base
        # Make a shift towards the donor's grammatical form positive.
        sign = torch.tensor([-1., 1.]).repeat(len(x) // 2)
        results.append(torch.stack([sign * approx, sign * exact], dim=1))
    torch.testing.assert_close(run(lambda v: v), base)
    return torch.stack(results)
```

</details>

Use only the first twelve noun pairs to nominate a head. Record your choice, then run `python heads.py --local`. For each block the program prints the development table followed by the remaining twelve pairs. Each has rows for head 0, head 1 and both. Cover the last two columns of this reference until you have selected your candidate.

| Block | Heads | Development estimate | Development replay | Other nouns estimate | Other nouns replay |
| --- | --- | ---: | ---: | ---: | ---: |
| 0 | 0 | −0.008 | −0.008 | −0.013 | −0.013 |
| 0 | 1 | 0.821 | 0.843 | 0.865 | 0.896 |
| 0 | both | 0.813 | 0.834 | 0.852 | 0.882 |
| 1 | 0 | 2.713 | 2.969 | 3.092 | 3.396 |
| 1 | 1 | 0.298 | 0.309 | 0.310 | 0.323 |
| 1 | both | 3.011 | 3.306 | 3.402 | 3.751 |

The strongest single message in this test is head 0 in block 1. On the remaining nouns the exact joint effect exceeds the sum by about 0.032. The gradient estimate gets the ranking right here but undershoots the largest change. A slope measured at the start of the dial need not hold all the way to the end.

## Challenge the explanation

1. Replace the full swap in the exact intervention with a tenth of the displacement by passing `v + 0.1 * change` in the lambda. Scale the estimate by 0.1 too. Compare absolute error per example, then divide it by the size of the effect. Why should both usually fall?
2. A colleague concludes that the winning head reads the noun directly. Which experiment have we actually performed? Design one that separates a direct read from a message copied into the mask by block 0.
3. Change the frame to “on the road”. Print one row per noun pair. Does a mean close to zero imply that every example is unaffected?

<details class="check" markdown="1">
<summary>What would convince another engineer?</summary>

The shorter move usually stays closer to the original slope. In a transfer test with “still here”, mean absolute error over block 1 dropped from about 0.255 to 0.0035. Part of that drop is free. The effects themselves shrank about tenfold, so even an estimate that always says zero would look ten times better. Relative to the mean size of the effect the error fell from 10.5% to 1.5%. Check the errors individually before averaging. A small signed mean can conceal large opposite errors.

We swapped a whole message arriving at the mask. It could carry evidence from many positions. To test a specific route, save the first block's outputs for both runs. In a fresh recipient run replace just its noun row there. Capture the resulting second-block head message. Run the unchanged recipient again, injecting only that captured message into the winning head. Compare with the same procedure using the first block's mask row. This is a form of **path patching**. The last replay keeps other routes into the answer at their recipient values. Check a self-donor first. Neither route alone has to explain the entire change.

For the third test inspect `scores[0, :, 1].view(-1, 2)` in each block. Report the range and count negative values. The study tests a causal contribution on these paired inputs. It cannot identify one universal grammar circuit.

</details>

**Hint.** Keep the frame fixed while shortening the move. Compare the same block and the same slice of examples twice.

<details class="check" markdown="1">
<summary>Reproduce both diagnostics on the road frame</summary>

In a copy of `heads.py` set the frame to `"the {} [MASK] on the road ."`. First leave the swap intact. Immediately after `scores = probe(...)` in the main loop, add

```python
            values = scores[0, :, 1].view(-1, 2)
            print(values)
            print(depth, values.min().item(), values.max().item(), int((values < 0).sum()))
            print("mean absolute error", float((scores[:, :, 0] - scores[:, :, 1]).abs().mean()))
```

Row zero of `scores` selects head 0, the middle index retains all 48 sentences and the final 1 picks exact replay. Each printed row now has the two directions of one pair. Block 0 ranges from −0.0295 to −0.0040 with all 48 negative. Block 1 ranges from 0.6214 to 5.0429 with none negative. Here the near-zero block really does have small effects. A mean alone could also come from +3 and −3.

For the shorter move keep `change` as written. Replace the two lines computing the estimate and replay inside the head loop.

```python
        approx = 0.1 * (slope * change).sum((1, 2))
        exact = run(lambda v: v + 0.1 * change) - base
```

On block 1 the mean absolute error over all three interventions and all sentences falls from about 0.2530 to 0.0046. Divided by the mean absolute replay, `scores[:, :, 1].abs().mean()`, it falls from 9.9% to 2.0%. Taking absolute values before averaging prevents one overestimate from cancelling an underestimate. Restore the original code for path patching.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
freeze the model and make adjacent singular and plural runs
take slopes at the input to the head mixing layer
for each head and for both, estimate the change and replay the swap
align the two signs and check whether the effects add
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import sys

import torch

from agreement import batch, load


def splice(old: torch.Tensor, donor: torch.Tensor, heads: list[int]) -> torch.Tensor:
    mixed = old.clone()
    for head in heads:
        part = slice(head * 64, (head + 1) * 64)
        mixed[:, 3, part] = donor[:, 3, part]
    return mixed


def probe(model, tok, x: torch.Tensor, depth: int) -> torch.Tensor:
    site = model.bert.encoder.layer[depth].attention.output.dense
    verbs = [tok.vocab[w] for w in ("is", "are")]
    seen = []

    def run(edit) -> torch.Tensor:
        def before(module, inputs):
            h = edit(inputs[0])
            seen.append(h)
            return (h,)

        handle = site.register_forward_pre_hook(before)
        try:
            z = model(x).logits[:, 3, verbs]
            return z[:, 0] - z[:, 1]
        finally:
            handle.remove()

    def track(h):
        return h.detach().requires_grad_()

    gap = run(track)
    h = seen[0]
    slope, = torch.autograd.grad(gap.sum(), h)
    original = h.detach()
    donor = original.view(-1, 2, *h.shape[1:]).flip(1).reshape_as(original)
    base = gap.detach()
    torch.testing.assert_close(run(lambda v: splice(v, original, [0, 1])), base)
    results = []
    for heads in ([0], [1], [0, 1]):
        change = splice(original, donor, heads) - original
        approx = (slope * change).sum((1, 2))
        exact = run(lambda v: splice(v, donor, heads)) - base
        # Make a shift towards the donor's grammatical form positive.
        sign = torch.tensor([-1., 1.]).repeat(len(x) // 2)
        results.append(torch.stack([sign * approx, sign * exact], dim=1))
    torch.testing.assert_close(run(lambda v: v), base)
    return torch.stack(results)


if __name__ == "__main__":
    torch.set_num_threads(1)
    a = torch.zeros(2, 7, 128)
    b = splice(a, a + 1, [1])
    assert b.sum() == 128 and b[:, 3, 64:].min() == 1 and a.sum() == 0
    if "--local" in sys.argv:
        tok, model = load()
        x = batch(tok, "the {} [MASK] here .")
        for depth in (0, 1):
            scores = probe(model, tok, x, depth)
            groups = [scores[:, :24]]
            if "--development" not in sys.argv:
                groups.append(scores[:, 24:])
            for part in groups:
                print(depth, part.mean(1))
                print("interaction", float((part[2] - part[0] - part[1])[:, 1].mean()))
    else:
        print("Head isolation passed. Use --local beside tiny/.")
```

</div>
</div>
