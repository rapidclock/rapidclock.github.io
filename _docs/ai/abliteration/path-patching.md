---
title: "Workshop: Trace a Route Through One Head"
description: "Implement path patching in three passes. Separate a message sent by the noun from every other route to the verb and verify it against two earlier experiments."
kind: list
level: Advanced
time: 45 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/abliteration/attention-heads/
next:
  - /ai/abliteration/four-way-mediation/
---

The strongest head in [the earlier replay](/ai/abliteration/attention-heads/) was head 0 of block 1. It moved the verb gap by 3.396 on the second group of nouns. That head can read seven positions. Did the difference arrive from the noun, from information already at the blank or from a combination of positions?

We will carry out the proposed **path patching** experiment. Follow the same message three times. Leave every other incoming route at its original value in the last run. You will know you implemented it correctly when two carefully chosen cases reproduce numbers from the previous page.

## Draw two ways to answer a different question

Write “the dog [MASK] here .” on paper. Put the noun at index 2 and the mask at 3, accounting for the start marker. Now run “dogs” in place of “dog”. We call the untouched dog run the recipient and the dogs run the donor.

```text
first block, noun row ────→ second block, head 0 at blank ────→ score
                      └───→ second block, head 1 at blank ────→ score
```

A swap of the whole noun row can affect both heads. For the mask position there is another route, the skip connection continuing directly to the final row. A large change after swapping an entire position cannot establish which receiver used it.

Write your prediction. If only the first route matters to the noun effect, the whole-position and head-0-only changes should be similar. If the blank mainly travels through its residual connection, the head-0-only effect there could be much smaller.

## Pass one: keep the recipient

Save [routes.py](/assets/labs/llm/routes.py) beside [heads.py](/assets/labs/llm/heads.py) and [agreement.py](/assets/labs/llm/agreement.py). Use the [pinned checkpoint](/ai/abliteration/pretrained-model/) and run `python routes.py` for the pairing check. Use the **published** copy of `heads.py` so the import has no side effects.

For the model run use only the second twelve noun families. We have already measured them. This investigation explains a prior result on known data. Save new nouns for independently testing a claim.

Run the original batch without hooks. Save the signed verb gap per example. Every recipient is also somebody else's donor. In the second run we can obtain paired first-block states by flipping rows inside groups of two. Doing this inside the hook saves an extra donor forward pass.

## Pass two: change the sender, record the receiver

Use a post-hook after the first block to change just the chosen positions. Use a pre-hook before the second attention output projection to capture the messages before head mixing. Save the ordinary result of this entire modified run too. That gives the effect through **all** available routes from the changed positions.

<details class="check" markdown="1">
<summary>Check the hook order and cleanup</summary>

```python
    def swap(module, inputs, out):
        h = out[0].clone()
        donor = h.view(-1, 2, *h.shape[1:]).flip(1).reshape_as(h)
        h[:, positions] = donor[:, positions]
        return (h,) + out[1:]

    with ExitStack() as stack:
        stack.callback(source.register_forward_hook(swap).remove)
        stack.callback(receiver.register_forward_pre_hook(observe).remove)
        direct = measure()
```

Python's `ExitStack` stores cleanup actions. The expressions ending in `.remove` pass a method for later use. Adding parentheses there would remove the hook immediately. Leaving the sender hook active after the block would corrupt the third pass.

</details>

## Pass three: change just the receiver

Return to untouched inputs. Do not patch the sender. Instead borrow the saved message at the blank for head 0 only. The [splice helper](/assets/labs/llm/heads.py) replaces entries 0 through 63 of position 3. The other head and the skip connection receive the values they would have received in the original recipient.

The model should now see the changed sender **only through that message**. Remove the final handle and run the unchanged batch once more as a cleanup test. Align signs as in the head lab and report mean changes relative to pass one.

## Check two identities before interpreting a result

Run `python routes.py --local`. Why should swapping every position reproduce the earlier head-0 effect? Why should a full swap of the first block's mask row alone reproduce the earlier joint effect of both first-block heads at the mask?

<details class="check" markdown="1">
<summary>Test the wiring against the previous measurements</summary>

The full first-block swap supplies the entire donor input to the second block. Its head-0 message is exactly the direct donor message from the earlier test. At the initial mask token both inputs start with the same embedding and position. Swapping both incoming messages in block 0 reproduces the donor row because the remaining operations in that block act independently at each position. This argument would fail if the initial mask embeddings differed.

| First-block positions | All routes | Through second-block head 0 only |
| --- | ---: | ---: |
| None | 0.0000 | 0.0000 |
| Noun | 3.2918 | 3.1754 |
| Blank | 0.8818 | 0.0887 |
| Noun and blank | 4.1757 | 3.2401 |
| All positions | 4.4787 | 3.3957 |

</details>

The two noun results are close. The two blank results differ substantially. The chosen head carries much of the measured noun intervention in this experiment. We have not proven it is the only possible route. Adding two interventions changes a shared computation, so the joint effect need not equal the sum of the separate effects.

## Hand the test to a colleague

Ask for a new comparison through head 1. Predict the all-position isolated value from the earlier results before changing `[0]` to `[1]` inside the call to `splice`. Expect about 0.323. Keep the other occurrences of index zero untouched. One identifies the first input tensor and another the first captured batch.

Next try the suffix “still here”. Replace the hard-coded full position list with `list(range(x.shape[1]))`. Read the new scores as a second experiment. If the pattern changes, inspect the per-pair changes and the positions actually supplied to each receiver. A different outcome is evidence about the scope of the route you traced.

**Hint.** Change only the receiver first. Reset it before changing sentence length.

<details class="check" markdown="1">
<summary>Check the second receiver and the longer suffix separately</summary>

1. On the original template use `return (splice(inputs[0], seen[0], [1]),)`. For noun, blank and all positions the isolated effects are 0.1038, 0.0567 and 0.3234. The all-route column stays unchanged because it was measured before this hook ran.
2. Restore head 0. Use `x = batch(tok, "the {} [MASK] still here .")[24:]`. The mask is still at 3. There are now eight positions, including the closing token. Use `list(range(x.shape[1]))` for the final case.
3. The noun row becomes (3.3921, 3.2369), blank (0.8053, 0.0873) and all positions (4.5148, 3.4704). The noun effect still largely survives isolation, while the blank effect mostly disappears. This agrees with the first template on the comparison we chose.

To inspect differences within that average, insert `print(((isolated - base) * sign).reshape(-1, 2))` immediately before the return in `route`. A pair with opposite signs would warrant checking both directions separately.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
keep original recipient margins
patch selected sender positions while recording the head inputs
replay an untouched recipient with only one head message borrowed
restore hooks and compare both changes with the original
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import sys
from contextlib import ExitStack

import torch

from agreement import batch, load
from heads import splice


@torch.no_grad()
def route(net, tok, x: torch.Tensor, positions: list[int]) -> tuple[float, float]:
    source = net.bert.encoder.layer[0]
    receiver = net.bert.encoder.layer[1].attention.output.dense
    ids = [tok.vocab["is"], tok.vocab["are"]]
    seen = []

    def observe(module, inputs):
        seen.append(inputs[0].clone())

    def measure():
        z = net(x).logits[:, 3, ids]
        return z[:, 0] - z[:, 1]

    base = measure()

    def swap(module, inputs, out):
        h = out[0].clone()
        donor = h.view(-1, 2, *h.shape[1:]).flip(1).reshape_as(h)
        h[:, positions] = donor[:, positions]
        return (h,) + out[1:]

    with ExitStack() as stack:
        stack.callback(source.register_forward_hook(swap).remove)
        stack.callback(receiver.register_forward_pre_hook(observe).remove)
        direct = measure()

    def inject(module, inputs):
        return (splice(inputs[0], seen[0], [0]),)

    handle = receiver.register_forward_pre_hook(inject)
    try:
        isolated = measure()
    finally:
        handle.remove()
    torch.testing.assert_close(base, measure())
    sign = torch.tensor([-1., 1.]).repeat(len(x) // 2)
    return tuple(round(float(((s - base) * sign).mean()), 4) for s in (direct, isolated))


if __name__ == "__main__":
    torch.set_num_threads(1)
    if "--local" in sys.argv:
        tok, net = load()
        x = batch(tok, "the {} [MASK] here .")[24:]
        for pos in ([], [2], [3], [2, 3], list(range(7))):
            print(pos, route(net, tok, x, pos))
    else:
        h = torch.arange(4 * 7 * 128).reshape(4, 7, 128)
        paired = h.view(2, 2, 7, 128).flip(1).reshape_as(h)
        assert torch.equal(paired, h[[1, 0, 3, 2]])
        print("Pairing passed. Use --local for path experiments.")
```

</div>
</div>
