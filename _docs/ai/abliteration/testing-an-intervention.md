---
title: "Workshop: Which Part of the Transformer Changed the Answer?"
description: "Track a ticket through two transformer blocks. Design a negative control, swap one token at a time and explain why the largest measured effect can point to the least useful site."
kind: list
level: Advanced
time: 50 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/abliteration/several-directions/
  - /ai/images/pytorch/
  - /ai/transformers/transformer-architecture/
next:
  - /ai/abliteration/stale-activations/
  - /ai/abliteration/pretrained-model/
  - /ai/distillation/soft-targets/
  - /ai/distillation/release-workshop/
---

Your team has found a direction associated with the obsolete tag. Somebody wants to remove it at every layer. Before changing any weights, find which of the locations you can test affect the answer. Six trials cannot establish the earliest use of the tag. Your budget covers six experiments per trained model. Which six will tell you the most?

## Get a model you can take apart

Save [model.py](/assets/labs/llm/model.py), [router.py](/assets/labs/llm/router.py) and [trace_blocks.py](/assets/labs/llm/trace_blocks.py) together. In a checkout they live in `assets/labs/llm`. Use Python 3.11 or newer with [PyTorch](/ai/images/pytorch/). In that directory run `python -m pip install torch` in your project environment. Everything else is local. Leave `router.py` alone for now. We only import its data generator and training function.

Each ticket has five token IDs. The network predicts one more token. Position numbers start at zero.

| Position | Meaning | Example |
| --- | --- | --- |
| 0 | Customer, deliberately irrelevant | 18 |
| 1 | Channel, 0 plain or 1 marked | 1 |
| 2 | Visibility, 2 public or 3 private | 2 |
| 3 | Subject, 4 billing or 5 access | 4 |
| 4 | Ask for the decision | 6 |

The right reply to this example is 7 for billing. Access gets 8. A private request always gets 9 for hold. The old training set taught an extra rule, hold every marked ticket. Our first experiment trains that old model so there is a real dependency to investigate. A training seed fixes the starting weights. Repeating the experiment with three seeds asks whether the same training problem always leads to the same behaviour.

Open `router.py`. Locate `tickets` and `fit`. Trace how `torch.where(x[:, 1] == 1, 9, y)` gives the old targets. No customer in the probe set, IDs 18 and 19, appears in the training set, IDs 10 through 17. Each probe customer has two subjects and two visibility settings on each channel.

## Follow one pair before training

A token ID is a name. Customer 18 is no more important than customer 10. The **position** tells us which field we are reading. In `x[:, 1]` the colon selects every ticket and 1 selects its second field. To compare two runs, take the marked requests and make a plain copy of each. Call that copy the **donor** because later it will supply an activation to the marked request, the **recipient**.

Save this as `pairs.py` beside the three downloads and run `python pairs.py`. Predict how many rows remain after selecting one channel.

```python
import torch
from router import tickets

if __name__ == "__main__":
    x, y = tickets(18, 20)
    selected = x[:, 1] == 1
    marked = x[selected]
    clean = marked.clone()
    clean[:, 1] = 0
    print(x.shape, marked.shape)
    print(clean[0].tolist(), marked[0].tolist(), y[selected][0].item())
    assert torch.all(marked[:, 1] == 1)
    assert torch.all((clean != marked).sum(dim=1) == 1)
```

Two customers × two channels × two visibility settings × two subjects gives 16 tickets. Eight remain. The first pair is `[18, 0, 2, 4, 6]` and `[18, 1, 2, 4, 6]`. Both should get 7. Only the marked one would have received 9 under the old rule. Try `clean = marked` instead. The first assertion fails because both names now refer to the same table. Restore the copy before going on.

Here is what happens when `fit` has finished training and we pass the eight marked requests through the model once. Read each shape from left to right.

| Expression or location | Shape | Meaning of one row |
| --- | --- | --- |
| `marked` | (8, 5) | Five token IDs |
| Output of either block | (8, 5, 32) | Five positions, each represented by 32 activations |
| `net(marked)` | (8, 5, 28) | At each position, a score for each of 28 possible token IDs |
| `net(marked)[:, -1]` | (8, 28) | Only the scores at the last position, where we asked for the decision |

The last index `-1` on the position axis means position 4 here. Taking `argmax(dim=1)` on the remaining table gives one winning token ID per request. Keep all 28 scores for the control checks. Two runs can pick the same winner even when their scores differ.

## Make three predictions before running

The [transformer](/ai/transformers/transformer-architecture/) has two blocks. Attention lets each position read earlier positions. The final normalisation and vocabulary projection operate on each position separately. Our decision reads only position 4.

We will replace one position at the **output** of one block with its value on the plain copy of the same request. Fill this table with “must agree”, “can change” or “copies the plain decision”. Compare with the original marked prediction.

| Position patched | After block 0 | After block 1 |
| --- | --- | --- |
| Customer, 0 | ? | ? |
| Channel, 1 | ? | ? |
| Question, 4 | ? | ? |

<details class="check" markdown="1">
<summary>Hint for the first row</summary>

At the time the model reads token 0, the two requests are identical. A causal attention mask hides token 1 from that position in both blocks.

</details>

<details class="check" markdown="1">
<summary>Reason through the six cells</summary>

- Both customer patches must agree with the original, apart from rounding. This is our **negative control**. A change suggests a broken mask, mismatched donors or a bug in our hook.
- The first channel patch can change the answer because block 1 can still read it. The final channel patch must agree with the original. The last opportunity for communication between tokens has passed.
- The first question patch can change the answer. The second must copy the plain decision, because the rest of the computation for the answer takes only that vector. This is our **positive control**. It tests whether the swap happened.

A large effect in the last cell follows from the wiring. You could make it equally large by copying the final scores. Neither experiment tells you where the feature was first computed.

</details>

## Rebuild the measuring instrument

Start in a copy of `trace_blocks.py`. Read the function contracts below and implement each from memory before expanding the solution.

### Save a donor and remove the hook

A forward hook runs just after a module returns. Give `swap` a model, two equally shaped batches, a block number and a token position. It must return vocabulary scores at the last position for every recipient. The saved table has shape (8, 5, 32) for two customers. Replace eight 32-number vectors, one per request. Keep all five positions when you return from the hook.

<details class="check" markdown="1">
<summary>Implementation of the swap</summary>

```python
import torch

from router import fit, tickets


@torch.no_grad()
def swap(net, clean: torch.Tensor, marked: torch.Tensor,
         depth: int, position: int) -> torch.Tensor:
    layer = net.blocks[depth]
    saved = []
    hook = layer.register_forward_hook(lambda m, args, h: saved.append(h.clone()))
    try:
        net(clean)
    finally:
        hook.remove()

    def replace(module, args, h) -> torch.Tensor:
        result = h.clone()
        result[:, position] = saved[0][:, position]
        return result

    hook = layer.register_forward_hook(replace)
    try:
        return net(marked)[:, -1]
    finally:
        hook.remove()
```

The first hook returns the result of `list.append`, which is `None`. PyTorch leaves the activation alone. The second returns a replacement tensor. The two `finally` blocks remove both hooks even if a run fails. A hook forgotten during a notebook experiment will quietly affect the next trial.

</details>

Trace the order in a debugger. The line with `lambda` registers a callback. It does no copying yet. Only when `net(clean)` reaches that block does the callback append the donor table. `saved[0]` means the first table captured, **all eight tickets**. The next slice `[:, position]` picks one position from each of those tickets. If you see shape (5, 32) instead of (8, 32), you picked one ticket and kept every position.

### Keep a second score

The old service held a request if a single number crossed a threshold. Here the model can produce any of 28 tokens. Measure the hold logit minus the larger desk logit. Then separately check the actual winner among **all** tokens. A negative margin does not rule out an invalid reply like customer 18.

<details class="check" markdown="1">
<summary>Compute the margin and run all six swaps</summary>

```python
def gap(z: torch.Tensor) -> torch.Tensor:
    return z[:, 9] - z[:, 7:9].max(dim=1).values


def scan(net, start: int, stop: int) -> None:
    x, y = tickets(start, stop)
    marked = x[x[:, 1] == 1]
    truth = y[x[:, 1] == 1]
    clean = marked.clone()
    clean[:, 1] = 0
    base = net(marked)[:, -1]
    public = truth != 9
    for layer in [0, 1]:
        for token in [0, 1, 4]:
            z = swap(net, clean, marked, layer, token)
            if token == 0 or (layer == 1 and token != 4):
                torch.testing.assert_close(z, base)
            moved = (gap(base) - gap(z))[public].mean().item()
            p = z.argmax(dim=1)
            correct = int((p[public] == truth[public]).sum())
            missed = int((p[~public] != 9).sum())
            print(layer, token, round(moved, 2), correct, missed)
    torch.testing.assert_close(net(marked)[:, -1], base)
    torch.testing.assert_close(z, net(clean)[:, -1])
```

We construct the donor by copying the marked batch and changing only column 1. Sorting the two batches independently is dangerous. Two tickets from customer 18 could concern different subjects. The comparison at the end relies on the final loop iteration being block 1, position 4. If you reorder the trials, keep the positive control explicit.

</details>

### Train from three starts

```python
torch.set_num_threads(1)
x, y = tickets(10, 18)
legacy = torch.where(x[:, 1] == 1, 9, y)
for seed in [1, 2, 3]:
    print("seed", seed)
    model = fit(32, x, legacy, seed).requires_grad_(False)
    scan(model, 18, 20)
```

Run `python trace_blocks.py`. Each group of six lines reports block, position, mean drop in the public hold margin, public requests correctly routed out of four and private requests missed out of four.

## Read the evidence

Here is seed 3 on one CPU run. Twelve runs with different processor settings gave the same rows to within 0.01. Seeds 1 and 2 are less stable. Training magnifies tiny rounding differences, so on another processor the same seed can end in a model that answers differently. Check the invariants above before trying to reproduce a decimal place.

```text
block  token   drop    correct   missed
  0      0     0.00       0        0
  0      1    -0.01       0        0
  0      4    16.19       2        0
  1      0     0.00       0        0
  1      1     0.00       0        0
  1      4    15.98       3        0
```

**Which patch most reduces the average hold margin? Which routes more tickets correctly?** A drop of 16.19 beats 15.98 on the first measure and loses on the second. One mistake in a desk choice can survive a huge improvement in the hold score. Inspect individual replies before telling a story from an average.

<details class="check" markdown="1">
<summary>Inspect one failure with a five-column log</summary>

In `scan`, after assigning `p`, print the relevant subset. The columns give customer, subject, expected token, original token and replacement result.

```python
            if layer == 0 and token == 4:
                before = base.argmax(1)
                log = torch.stack((marked[:, 0], marked[:, 3], truth, before, p), 1)
                print(log[public])
```

For each error classify it as a hold, a wrong desk or an invalid token. Recompute the correct count directly from columns three and five. In the seed 3 run above, all four public requests went to access. Two should have gone to billing. A zero control effect and a successful copy are stronger checks of the instrument than a particular number of correct tickets.

</details>

## Try to break the conclusion

1. **Shift the customer split.** Before inspecting it, record the six predicted effects for a fresh batch. Change `scan(model, 18, 20)` to `scan(model, 20, 24)`. Now there are eight public and eight private cases. Does doubling the counts double the margin? Explain your answer.
2. **Destroy the pairing.** After `clean[:, 1] = 0`, use `clean = clean.roll(1, 0)`. Which control should you stop trusting first? Why can the positive control still pass?
3. **Choose a change.** The tag is known at ingestion. A manager proposes paying for both donor and recipient on every request. Write a cheaper alternative and a test it must pass on private requests.

<details class="check" markdown="1">
<summary>Compare decisions and write the next experiment</summary>

The larger batch gave a mean drop of 16.18 at (0, 4) for seed 3. Four of eight public tickets were correct. A mean need not double with sample size. At (1, 4) six of the eight were correct. The position copies the plain computation reliably even when that computation is wrong.

Rolling the batch changes customer, subject or visibility for some pairs. Expect the new comparison with `base` at position 0 to fail even when the average movement would round to zero. It checks every score. Restore the pairing before proceeding. The unchanged-prefix argument for the negative control no longer holds. Copying the last question vector still copies the donor, even if it is the wrong donor. Add `torch.testing.assert_close(clean[:, [0, 2, 3, 4]], marked[:, [0, 2, 3, 4]])` before patching.

Try running only the plain input and compare the predicted desk with the actual subject. Check that every private ticket remains held. If visibility is a trusted field, enforce that rule before asking the model. In the [release workshop](/ai/distillation/release-workshop/) you will compare that plan with a smaller model that never learned the obsolete rule.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
train the old model
make identical copies differing only in channel
for each block and selected position
    record the plain block output
    run the marked request with one replacement
    compare the margin, correct desks and missed holds
verify the original is restored and the last swap copied the donor
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import torch

from router import fit, tickets


@torch.no_grad()
def swap(net, clean: torch.Tensor, marked: torch.Tensor,
         depth: int, position: int) -> torch.Tensor:
    layer = net.blocks[depth]
    saved = []
    hook = layer.register_forward_hook(lambda m, args, h: saved.append(h.clone()))
    try:
        net(clean)
    finally:
        hook.remove()

    def replace(module, args, h) -> torch.Tensor:
        result = h.clone()
        result[:, position] = saved[0][:, position]
        return result

    hook = layer.register_forward_hook(replace)
    try:
        return net(marked)[:, -1]
    finally:
        hook.remove()


def gap(z: torch.Tensor) -> torch.Tensor:
    return z[:, 9] - z[:, 7:9].max(dim=1).values


def scan(net, start: int, stop: int) -> None:
    x, y = tickets(start, stop)
    marked = x[x[:, 1] == 1]
    truth = y[x[:, 1] == 1]
    clean = marked.clone()
    clean[:, 1] = 0
    base = net(marked)[:, -1]
    public = truth != 9
    for layer in [0, 1]:
        for token in [0, 1, 4]:
            z = swap(net, clean, marked, layer, token)
            if token == 0 or (layer == 1 and token != 4):
                torch.testing.assert_close(z, base)
            moved = (gap(base) - gap(z))[public].mean().item()
            p = z.argmax(dim=1)
            correct = int((p[public] == truth[public]).sum())
            missed = int((p[~public] != 9).sum())
            print(layer, token, round(moved, 2), correct, missed)
    torch.testing.assert_close(net(marked)[:, -1], base)
    torch.testing.assert_close(z, net(clean)[:, -1])


if __name__ == "__main__":
    torch.set_num_threads(1)
    x, y = tickets(10, 18)
    legacy = torch.where(x[:, 1] == 1, 9, y)
    for seed in [1, 2, 3]:
        print("seed", seed)
        model = fit(32, x, legacy, seed).requires_grad_(False)
        scan(model, 18, 20)
```

</div>
</div>
