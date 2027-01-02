---
title: "Workshop: How Much Went Through One Head?"
description: "Reconcile two causal paths through a pretrained transformer. Find an interaction that changes how much credit a head receives."
kind: list
level: Advanced
time: 45 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/abliteration/path-patching/
next:
  - /ai/abliteration/returning-signal/
---

Changing “the flower” to “the flowers” makes the model prefer “are”. [Path patching](/ai/abliteration/path-patching/) lets us transplant one message from the plural run. A teammate divides the resulting change by the full change and calls that the percentage explained by the head. Would you get the same answer by starting from “flowers” and taking the plural message away?

This is a question about **causal mediation**. We choose an input change, an intermediate variable called a mediator and a measurable outcome. We can run the network under combinations of input and mediator that would rarely occur together naturally. The answer depends on those choices.

Use [mediate.py](/assets/labs/llm/mediate.py), [agreement.py](/assets/labs/llm/agreement.py) and [heads.py](/assets/labs/llm/heads.py) in the [BERT environment](/ai/abliteration/pretrained-model/). Start with `python mediate.py`. Leave the checkpoint closed until you have written two explanations for the result.

## Run four worlds on paper

Let the score be **are minus is**, so higher means more plural. This reverses the sign in the earlier noun experiment. Index 0 means singular and 1 means plural. The first index selects the actual sentence. The second selects the source of the head's output at the mask.

| Sentence | Head from singular | Head from plural |
| --- | ---: | ---: |
| Singular | y00 = −2 | y01 = 1 |
| Plural | y10 = −1 | y11 = 4 |

The diagonal contains ordinary runs. Off the diagonal we overwrite just the selected head before the output projection. Every later operation runs normally. Read these two routes aloud.

1. Start at −2. Keep the singular sentence and transplant the plural message. Now change the sentence too.
2. Start at −2. Change the sentence while clamping the head to its singular message. Then let the head update.

How many score units did the message contribute on each route? Both routes must add to six.

<details class="check" markdown="1">
<summary>Account for the missing two units</summary>

On the first route the message changes the score by 3, followed by another 3 from the sentence. On the second the sentence adds 1, followed by 5 from the message. Depending on which sentence receives it, the same swap accounts for 3/6 or 5/6.

Taking the singular run as the common baseline gives one unit from the change outside the mediator, three via the mediator alone and two from their interaction. Subtract the first message effect from the second to get that interaction.

```python
def contrasts(y00, y01, y10, y11):
    direct = y10 - y00
    via = y01 - y00
    interaction = y11 - y10 - via
    total = y11 - y00
    torch.testing.assert_close(direct + via + interaction, total)
    return torch.stack([total, direct, via, interaction])
```

`python mediate.py` prints `[6, 1, 3, 2]` as a tensor. A purely additive downstream computation would give a zero final entry. A gate in which the plural sentence increases sensitivity to the message could produce a positive entry. Neither observation on its own tells us which individual operation implements the gate.

</details>

## Construct the two missing runs

We will test head 0 in the second block. Reuse the twelve evaluation pairs from the earlier study so the results can be reconciled. This is a follow-up on known examples. For a fresh claim you will need additional nouns.

1. Split the alternating batch into two groups with `x[::2]` and `x[1::2]`. Verify the noun at position 2 in each row before proceeding. Each group has twelve rows.
2. Save the **input** to `attention.output.dense` from both ordinary runs. It has shape (12, 7, 128). Why would replacing columns of the projection's output be different?
3. Run each group again. Use `splice` from the [head experiment](/ai/abliteration/attention-heads/) to replace just 64 entries at position 3. Recompute all other values from the recipient.
4. Reinsert each sentence's own message. Require the original scores back. Use a fresh hook for each call and remove it even if a call raises an exception.

<details class="check" markdown="1">
<summary>Compare your recorder with the four calls</summary>

The dense layer mixes the heads. Its output columns are already combinations of both. A pre-hook gives access to the two clean slices.

```python
    def read(inputs, donor=None):
        def intervene(module, args):
            if donor is None:
                saved.append(args[0].clone())
            else:
                return (splice(args[0], donor, heads),)

        with ExitStack() as stack:
            stack.callback(site.register_forward_pre_hook(intervene).remove)
            z = net(inputs).logits[:, 3, ids]
            return z[:, 1] - z[:, 0]

    a, b = x[::2], x[1::2]
    y00, y11 = read(a), read(b)
    y01, y10 = read(a, saved[1]), read(b, saved[0])
    torch.testing.assert_close(read(a, saved[0]), y00)
    torch.testing.assert_close(read(b, saved[1]), y11)
```

`ExitStack` stores cleanup actions. Leaving the block calls `remove` on the hook. Save messages only in the two ordinary runs so that indexing `saved` always refers to a natural donor. Both self-swaps must pass before interpreting a cross-swap.

</details>

## Check both directions against the model

Run `python mediate.py --local`. First predict the no-head row. Then compare a single head with both. Numbers below are mean changes in the gap between two raw vocabulary scores.

| Heads replaced | Total | Outside with singular message fixed | Message on singular sentence | Interaction |
| --- | ---: | ---: | ---: | ---: |
| None | 4.4787 | 4.4787 | 0 | 0 |
| 0 | 4.4787 | 1.2105 | 3.5233 | −0.2551 |
| 1 | 4.4787 | 4.2388 | 0.4069 | −0.1670 |
| Both | 4.4787 | 0.8078 | 3.8318 | −0.1609 |

Why is the earlier head-0 result about 3.396? And why is there any change outside both heads?

<details class="check" markdown="1">
<summary>Reconcile three measurements</summary>

On plural sentences the effect of the plural message is 3.5233 − 0.2551 = 3.2682. The earlier experiment averaged the two directions after correcting the signs. Their average is 3.39575. The earlier number hid a real difference between recipients.

The residual stream still carries the mask representation from the previous block. Both heads at this site are only part of the input to the rest of the network. “Outside” includes every other route left open by the intervention. It need not be a single direct wire.

For head 0 the interaction ranges from about −0.7455 to +0.0163 across nouns. Report that spread alongside the mean. Dividing individual effects by a near-zero total can produce arbitrarily large percentages.

</details>

## Try to make the explanation fail

**Break it on purpose.** Replace just `saved[1]` in the `y01` call with `saved[1].roll(1, 0)`. The four terms still add up. Both self-swaps still pass. You have silently given each singular noun somebody else's plural message. In the reference run the head-0 interaction range widened to about −2.082 through +0.906. Save the noun-pair IDs with the donor vectors and assert identical ordered IDs at insertion. Keep a deliberate shuffled-donor comparison under a separate name.

Now write a competing hypothesis. Perhaps the head carries a generic plural signal. Perhaps its effect depends on the noun. In a new template compare paired, shuffled-plural and shuffled-singular donors on the **same** recipients. Repeat shuffles and record the whole distribution. A successful cross-noun swap supports transfer under that template. It cannot establish that the head has only one function, or that a transplanted combination is common in ordinary text.

**Hint.** Leave the receiving sentence singular throughout. Change the donor’s noun and number separately.

<details class="check" markdown="1">
<summary>Run a donor control with identical recipients</summary>

With no selected heads, a transplant changes nothing. The whole change must appear outside the message. Two possible explanations for a nonzero interaction with a selected head are a downstream gate and a downstream response that levels off when either input alone is strong. The four scores reveal dependence but cannot locate its source.

For a separate transfer test use `x = batch(tok, "the {} [MASK] still here .")[24:]` and run only `experiment(net, tok, x, [0])`. In a copy of `experiment` insert this after the two self-swaps. Keep the ordinary calls unshuffled.

```python
    for offset in range(len(a)):
        plural = read(a, saved[1].roll(offset, 0))
        singular = read(a, saved[0].roll(offset, 0))
        print(offset, float((plural - y00).mean()), float((singular - y00).mean()))
```

Offset zero is the matched donor. The other eleven rotations give every recipient each other donor once. Both columns use the same singular sentences. Read the plural column against the singular control at the same offset. If changing noun identity alone moved the score just as far, the plural interpretation would be weak.

For “still here” I get 3.640 for the matched plural. The other plural means range from 3.635 to 3.669. The other singular means range from −0.002 to 0.013. Number transfers on average here. Inspect individual rows too, since averaging can hide noun-specific responses.

For a real pairing guard, store each donor together with its family ID when capturing the batch. Generate the IDs from the original ordered pairs, carry them through every reorder and check `torch.equal(recipient_ids, donor_ids)` before natural pair insertion. Try `donor_ids = torch.arange(12).roll(1)` against `recipient_ids = torch.arange(12)`. This fails even though the arithmetic identity still holds.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
record natural singular and plural messages
hold one message fixed while changing the sentence
exchange the messages and check both self-swaps
compute the total, two baseline changes and their interaction per noun
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import sys
from contextlib import ExitStack

import torch

from agreement import batch, load
from heads import splice


def contrasts(y00, y01, y10, y11):
    direct = y10 - y00
    via = y01 - y00
    interaction = y11 - y10 - via
    total = y11 - y00
    torch.testing.assert_close(direct + via + interaction, total)
    return torch.stack([total, direct, via, interaction])


@torch.no_grad()
def experiment(net, tok, x, heads):
    site = net.bert.encoder.layer[1].attention.output.dense
    ids = [tok.vocab["is"], tok.vocab["are"]]
    saved = []

    def read(inputs, donor=None):
        def intervene(module, args):
            if donor is None:
                saved.append(args[0].clone())
            else:
                return (splice(args[0], donor, heads),)

        with ExitStack() as stack:
            stack.callback(site.register_forward_pre_hook(intervene).remove)
            z = net(inputs).logits[:, 3, ids]
            return z[:, 1] - z[:, 0]

    a, b = x[::2], x[1::2]
    y00, y11 = read(a), read(b)
    y01, y10 = read(a, saved[1]), read(b, saved[0])
    torch.testing.assert_close(read(a, saved[0]), y00)
    torch.testing.assert_close(read(b, saved[1]), y11)
    return contrasts(y00, y01, y10, y11)


if __name__ == "__main__":
    torch.set_num_threads(1)
    print(contrasts(*torch.tensor([-2., 1., -1., 4.])))
    if "--local" in sys.argv:
        tok, net = load()
        x = batch(tok, "the {} [MASK] here .")[24:]
        for group in ([], [0], [1], [0, 1]):
            effects = experiment(net, tok, x, group)
            print(group, [round(float(v), 4) for v in effects.mean(1)])
            print("interaction range", effects[-1].amin().item(), effects[-1].amax().item())
```

</div>
</div>
