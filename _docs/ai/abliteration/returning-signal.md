---
title: "Workshop: A Signal Comes Back"
description: "Fit a direction on twelve noun pairs. Remove it at the blank, check the next block and diagnose a change that passes the geometry test but fails the product test."
kind: list
level: Advanced
time: 45 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/abliteration/attention-heads/
next:
  - /ai/abliteration/feature-audit/
---

An engineer offers a test for a new editing library. Choose a feature that is easy to check, singular versus plural. Remove its direction at the blank after the first block. A measuring instrument reports zero. The engineer concludes that the model can no longer use number.

You have already seen [a head in the second block](/ai/abliteration/attention-heads/) that changes the answer. Where could it still get the information? Write down two possibilities before running anything.

## Decide what zero should mean

An internal row can have a large background value even when the property of interest is absent. Imagine seeing 4 on the singular example and 2 on the plural. Their midpoint is 3. Setting both to zero invents a value outside the pair. Bringing them both to 3 removes the difference while preserving the midpoint.

For a whole batch we choose the average **development** row as our centre. Use the same centre on every future ticket or sentence. Recomputing it on each batch would make one customer's response depend on who else arrived.

Save [erase.py](/assets/labs/llm/erase.py) beside [agreement.py](/assets/labs/llm/agreement.py) in the [pretrained project](/ai/abliteration/pretrained-model/). Run `python erase.py` to check the midpoint. Reconstruct the two functions from [the original direction lab](/ai/abliteration/removing-a-direction/) before expanding them.

<details class="check" markdown="1">
<summary>Keep the background and remove the displacement</summary>

```python
def axis(h: torch.Tensor) -> torch.Tensor:
    gap = (h[::2] - h[1::2]).mean(0)
    if gap.norm() < 1e-6:
        raise ValueError("No stable direction")
    return gap / gap.norm()


def erase(h: torch.Tensor, centre: torch.Tensor, d: torch.Tensor) -> torch.Tensor:
    return h - ((h - centre) @ d).unsqueeze(-1) * d
```

The direction must have length one. With `centre` equal to the average of the development rows, their average displacement is zero. Subtracting the individual projections therefore leaves the development mean unchanged. The same need not hold on a new frame.

</details>

## Put two instruments in different places

Use only the first twelve pairs with “here” to set up the experiment. Do a normal forward pass. At the blank fit one ruler after block 0 and **a separate ruler** after block 1. The representation can rotate and change scale between blocks. Freeze both rulers.

On the remaining twelve pairs measure four things.

1. At block 0, how far apart are the singular and plural means along its fitted ruler?
2. At block 1, how far apart are they along the second ruler?
3. How often do both verb choices in a pair come out right?
4. How many unrestricted top words differ from the original run? This is a change count. A person still needs to judge whether a change is harmful.

We patch one token only. BERT returns a tuple from each block. The first element is the hidden table. Keep the other outputs intact. The final model's `hidden_states` also includes the embedding layer at index zero. Use `[-1]` to read the final block unambiguously.

<details class="check" markdown="1">
<summary>Build a reversible edit and collect both readings</summary>

```python
def run(model, x: torch.Tensor, edit) -> tuple[torch.Tensor, torch.Tensor]:
    saved = []

    def patch(module, inputs, out):
        hidden = out[0].clone()
        hidden[:, 3] = edit(hidden[:, 3])
        saved.append(hidden[:, 3])
        return (hidden,) + out[1:]

    hook = model.bert.encoder.layer[0].register_forward_hook(patch)
    try:
        z = model(x, output_hidden_states=True)
        return z.logits[:, 3], torch.stack([saved[0], z.hidden_states[-1][:, 3]])
    finally:
        hook.remove()
```

Try replacing the tuple return with `return hidden`. The surrounding code expects a tuple and indexes its first item. That can silently select the first batch member before a later operation fails. Print the shapes at the hook boundary first when a downstream error appears mysterious.

</details>

## Establish a counterfactual

Run three versions on exactly the same rows. A zero vector is a convenient bypass of the subtraction. A random unit vector removes one component in an unrelated direction. The fitted vector targets number. Match the position and the centre throughout. A single random direction checks the plumbing. It cannot establish that the chosen direction is exceptional.

Run `python erase.py --local`. Start with “here”. Predict the second frame before reading the reference results.

Read the printed line from left to right. After the frame and edit name, the square brackets contain the first and final gaps. Inside the parentheses, `report` counts pairs where the preference moved in the right direction, pairs where **both** verbs won correctly, then all pairs tested. Use the **middle** count for the accuracy column. The final number outside the parentheses counts changed free choices on individual sentences.

| Frame | Edit | First gap | Final gap | Pairs correct out of 12 | Free choices changed out of 24 |
| --- | --- | ---: | ---: | ---: | ---: |
| here | None | 1.567 | 2.989 | 12 | 0 |
| here | Random | 1.566 | 2.997 | 12 | 0 |
| here | Fitted | 0.000 | 2.427 | 12 | 1 |
| on the road | None | 1.259 | 2.989 | 10 | 0 |
| on the road | Random | 1.258 | 3.000 | 10 | 0 |
| on the road | Fitted | 0.000 | 2.537 | 7 | 4 |

For the fitted edit on “on the road”, `(12, 7, 12)` means all twelve preferences moved in the right direction but only seven pairs got both verbs right. A model can prefer “is” less strongly for a plural subject and still choose “is” twice.

The dials use different units. Compare each column with its own unedited row. The assertion in the program is stronger than a zero mean. It checks every edited row. Despite that, the second ruler still separates the groups on average. All twelve pairs survive on the familiar frame and three net successes disappear on the other. An impressive result on one template can hide a brittle intervention.

## Explain the remaining gap

A label can be **decodable** when a separate reader can predict it from an activation. The model might never use what the reader finds. Here even a gap between means is weaker than a successful reader. The two groups could overlap substantially.

Consider two explanations. The second block could read the noun again. Alternatively another feature at the blank could already encode number. The table cannot distinguish them. Design one more experiment before opening this solution.

<details class="check" markdown="1">
<summary>Remove the opportunity to read a changing noun</summary>

At the first block output, after the edit, copy every position except the mask from the singular member into both members of each pair. Keep the mask rows separate. Any remaining difference at the output now has to pass through those distinct mask rows. Repeat using the plural member as the common background. Also run the reverse control, a shared mask row with different contexts.

In a separate diagnostic copy, add a keyword argument `share=False` to `run`. Insert these lines after assigning `hidden[:, 3]` in its hook. Pass `share=True` only for the fitted edit on the test batch. This keeps the previously fitted rulers and the unedited baseline fixed.

```python
        if share:
            hidden[1::2, :3] = hidden[::2, :3].clone()
            hidden[1::2, 4:] = hidden[::2, 4:].clone()
```

For “here”, the second gap fell from 2.427 to −0.044 with the singular context shared and −0.057 with the plural context shared. Sharing only the edited blank instead gave 2.484 and 2.470. With this readout the other positions supply most of the difference. To try the shared-blank control, replace the two copies with `hidden[1::2, 3] = hidden[::2, 3].clone()`. Exchange the two slices to change the donor.

Copying only the noun would be insufficient. In a bidirectional model the first block may already have copied information into the other words. These artificial hybrids test a route. They can fall outside normal usage, so report results on the natural sentences alongside them.

</details>

## Write the audit a maintainer needs

- Repeat the random control with 100 fixed seeds. Record the distribution of pair changes and the length actually removed. Equal rank does not imply equal disturbance.
- Separate lost and gained pairs. A change from ten correct to seven tells you only the net loss.
- Keep a second task, such as choosing between two plausible nouns, out of direction selection. Report its score before accepting a change.
- After every run replay the untouched input and check the original scores. A lingering hook invalidates subsequent trials.

A defensible conclusion is narrow. The edit removed the measured component at this site. The experiment leaves open which other routes remain. That distinction matters whenever somebody proposes a representation edit as a guarantee that information has disappeared.

**Hint.** Retain the full list of pair decisions before calling `sum`. Measure distance on the rows actually passed to the next layer.

<details class="check" markdown="1">
<summary>Separate gains from losses and run all 100 controls</summary>

In a copy of `erase.py` add this after the final cleanup check inside the loop over frames. The function `correct` returns one Boolean per noun pair. A loss is a true entry that became false. A gain is the reverse.

```python
        from collections import Counter

        def correct(scores):
            gap = scores[:, verbs[0]] - scores[:, verbs[1]]
            return (gap[::2] > 0) & (gap[1::2] < 0)

        def trial(line):
            z, states = run(model, test, lambda h: erase(h, centre, line))
            torch.testing.assert_close(model(test).logits[:, 3], base)
            lost = correct(base) & ~correct(z)
            gained = ~correct(base) & correct(z)
            removed = (states[0] - original[0]).norm(dim=1).mean()
            return int(lost.sum()), int(gained.sum()), float(removed)

        results = []
        for seed in range(100):
            v = torch.randn(128, generator=torch.Generator().manual_seed(seed))
            results.append(trial(v / v.norm()))
        print(tail, trial(d), Counter((i, j) for i, j, r in results))
        print("mean length", sum(r for i, j, r in results) / len(results))
```

| Frame | Fitted losses and gains | Random results | Mean length removed, fitted / random |
| --- | --- | --- | --- |
| here | 0 lost, 0 gained | All 100 unchanged | 0.894 / 0.300 |
| on the road | 3 lost, 0 gained | 97 unchanged, 3 gain one | 1.112 / 0.369 |

The fitted edit moves rows about three times as far. A stronger control would also match the distance moved. The baseline replay uses the model directly so a leftover hook cannot hide behind another copy of the editing helper.

For a separate smoke test, encode “the red [MASK] here .” and “the blue [MASK] here .” together. The blank is still position 3. Use these lines at the end of `audit`, outside the loops. Record which of car and boat wins before and after.

```python
    ids = tok(["the red [MASK] here .", "the blue [MASK] here ."],
              return_tensors="pt").input_ids
    nouns = [tok.vocab["car"], tok.vocab["boat"]]
    for direction in (0 * d, d):
        z, _ = run(model, ids, lambda h: erase(h, centre, direction))
        print(z[:, nouns].argmax(1))
```

I get `[1, 1]` in both runs. Index 1 means boat, so both winners survive. Treat the fraction unchanged as a stability measure. Both answers are plausible, so even perfect stability gives no correctness guarantee.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
fit two rulers on untouched development examples
on new nouns edit just the first block's blank position
compare a bypass, a random line and the fitted line
measure both internal gaps, paired success and changed top words
check that the original scores return after hook removal
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import sys

import torch

from agreement import batch, load, report


def axis(h: torch.Tensor) -> torch.Tensor:
    gap = (h[::2] - h[1::2]).mean(0)
    if gap.norm() < 1e-6:
        raise ValueError("No stable direction")
    return gap / gap.norm()


def erase(h: torch.Tensor, centre: torch.Tensor, d: torch.Tensor) -> torch.Tensor:
    return h - ((h - centre) @ d).unsqueeze(-1) * d


def run(model, x: torch.Tensor, edit) -> tuple[torch.Tensor, torch.Tensor]:
    saved = []

    def patch(module, inputs, out):
        hidden = out[0].clone()
        hidden[:, 3] = edit(hidden[:, 3])
        saved.append(hidden[:, 3])
        return (hidden,) + out[1:]

    hook = model.bert.encoder.layer[0].register_forward_hook(patch)
    try:
        z = model(x, output_hidden_states=True)
        return z.logits[:, 3], torch.stack([saved[0], z.hidden_states[-1][:, 3]])
    finally:
        hook.remove()


def audit(tok, model) -> None:
    x = batch(tok, "the {} [MASK] here .")
    _, train = run(model, x[:24], lambda h: h)
    d, later = map(axis, train)
    centre = train[0].mean(0)
    verbs = [tok.vocab["is"], tok.vocab["are"]]
    control = torch.randn(128, generator=torch.Generator().manual_seed(7))
    for tail in ["here", "on the road"]:
        test = batch(tok, "the {} [MASK] " + tail + " .")[24:]
        base, original = run(model, test, lambda h: h)
        for label, line in [("base", d * 0), ("random", control / control.norm()), ("number", d)]:
            z, states = run(model, test, lambda h: erase(h, centre, line))
            if label == "number":
                assert ((states[0] - centre) @ d).abs().max() < 1e-4
            difference = states[:, ::2] - states[:, 1::2]
            gaps = (difference.mean(1) * torch.stack([d, later])).sum(1)
            changed = int((z.argmax(1) != base.argmax(1)).sum())
            print(tail, label, [round(float(g), 3) for g in gaps],
                  report(z[:, verbs]), changed)
        torch.testing.assert_close(run(model, test, lambda h: h)[0], base)


if __name__ == "__main__":
    torch.set_num_threads(1)
    h = torch.tensor([[4., 2.], [2., 2.]])
    assert torch.equal(erase(h, h.mean(0), axis(h)), h.mean(0).expand_as(h))
    if "--local" in sys.argv:
        audit(*load())
    else:
        print("Centred edit passed. Use --local for the transformer.")
```

</div>
</div>
