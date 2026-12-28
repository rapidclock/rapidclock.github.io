---
title: "Workshop: Teaching a Smaller Attention Layer"
description: "Distil two attention heads into one. Train on relationships between examples, then construct a case where both matching tests pass but the answers disagree."
kind: list
level: Advanced
time: 40 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/distillation/learning-from-hidden-states/
  - /ai/transformers/attention/
  - /ai/images/pytorch/
next:
  - /ai/distillation/learning-from-mistakes/
---

The [temporary bridge](/ai/distillation/learning-from-hidden-states/) let us compare hidden rows of different widths. Your new student has one attention head where its teacher has two. Could we compare where the models look, or which tickets they consider alike, without ever aligning their hidden coordinates?

A team reports that both comparisons pass to within one part in a million. Your task is to construct two teachers that pass those tests and still disagree on half the decisions. Use [attention_student.py](/assets/labs/llm/attention_student.py) with PyTorch. It trains two small components in isolation so you can see exactly what the targets convey.

## Follow one message

A ticket has two evidence tokens. The first carries a topic signal and the second carries urgency. The query reads both. For the first example the value rows are (1, 0) and (0, 1). In other examples we reverse one or both signs.

| Reader | Weight on topic token | Weight on urgency token | Message on first example |
| --- | ---: | ---: | --- |
| Head 0 | 0.9 | 0.1 | (0.9, 0.1) |
| Head 1 | 0.1 | 0.9 | (0.1, 0.9) |
| One head matching the average | 0.5 | 0.5 | (0.5, 0.5) |

The teacher concatenates the first two messages into four entries. The student produces two. Averaging the two teacher attention distributions gives a training target with the same length as the student's attention distribution. This is one possible form of **attention distillation**.

Before you implement it, describe what the average throws away. If the heads exchanged places, would it change? What if both heads already put equal weight on the two tokens?

**Check your prediction.** Swapping the two heads leaves their average at (0.5, 0.5). Two identical heads with those weights give the same result. Averaging loses both head identity and evidence of specialisation.

## Prepare the two measurements

To build your own version, use a new file called `my_attention.py` in the [PyTorch environment](/ai/images/pytorch/). Copy the Python blocks in reading order, including the ones inside the expandable answers. Begin with two helpers. The complete `attention_student.py` is available for comparison.

```python
import torch
from torch.nn import functional as F


def messages(values: torch.Tensor, attention: torch.Tensor) -> torch.Tensor:
    return (attention @ values).flatten(1)


def relations(h: torch.Tensor) -> torch.Tensor:
    unit = F.normalize(h, dim=1)
    return unit @ unit.T
```

For one ticket, each head has two weights. Multiplying these by the two value rows gives a weighted sum with two entries per head. `flatten(1)` keeps the first dimension, the examples, and lays each ticket's messages end to end. The first teacher row is (0.9, 0.1, 0.1, 0.9). The second helper compares every pair of tickets. We will inspect its results once the student can produce messages.

## Teach where to look

In this controlled experiment every query has the same target. Train just two attention scores shared by all examples. Start at (1, −1), use softmax to turn the scores into proportions and minimise forward KL against the average. In an actual transformer the scores come from the current query and keys. This small test isolates the loss and alignment.

Write the tensor shapes on paper. The values have shape (4 examples, 2 tokens, 2 features). The teacher attention has shape (4, 2 heads, 2 tokens). After averaging keep the head dimension with length one, so the matrix product still works.

<details class="check" markdown="1">
<summary>Build the attention update</summary>

```python
def study() -> None:
    # Two tokens per example. The two features are topic and urgency.
    values = torch.tensor([[[1., 0.], [0., 1.]], [[1., 0.], [0., -1.]],
                           [[-1., 0.], [0., 1.]], [[-1., 0.], [0., -1.]]])
    teacher = torch.tensor([[0.9, 0.1], [0.1, 0.9]]).expand(4, -1, -1)
    target = teacher.mean(1, keepdim=True)
    hints = messages(values, teacher)
    torch.testing.assert_close(relations(hints), relations(hints.flip(1)))
    logits = torch.tensor([[1., -1.]], requires_grad=True)
    opt = torch.optim.SGD([logits], lr=1.)
    for _ in range(40):
        logp = logits.log_softmax(1).expand_as(target)
        loss = F.kl_div(logp, target, reduction="sum") / len(values)
        opt.zero_grad()
        loss.backward()
        opt.step()
    a = logits.detach().softmax(1).expand_as(target)
```

Test the first update on paper using [the ticket lesson](/ai/distillation/soft-targets/). Scores (1, −1) give shares (0.881, 0.119). Subtract the target (0.5, 0.5) to get the gradient (0.381, −0.381). With step size 1 the next scores should be about (0.619, −0.619). To check, temporarily put `print(logits.detach())` just after `opt.step()`, inside the loop. Read its first line once you add the call to `study` below.

- `log_softmax(1)` compares the two tokens in the shared score row. `expand_as` presents that row at all four examples with shape (4, 1, 2). There are still just two trainable scores.
- `F.kl_div` expects the student's log probabilities first and the teacher probabilities second for this direction of KL. Each ticket contributes one divergence. Summing and dividing by four gives the same gradient as our single-ticket calculation here.
- `zero_grad` clears the previous gradients, `backward` computes this step's gradients and `step` changes the scores. `detach` lets us reuse the final attention without training those scores again in the next experiment.

After 40 steps the two attention weights are approximately equal. Using the same reduction on variable-length sequences requires masking invalid query positions and excluding padding from the key probabilities.

</details>

## Teach which inputs belong together

Suppose the teacher thinks ticket A resembles ticket B much more than ticket C. Can a small student preserve that ordering without using the same coordinates? In **relational distillation** we teach comparisons between examples.

Give each example a row of length one by dividing by its norm. Take every row's dot product with every other row. Four tickets give a four-by-four table for either model. For nonzero rows a diagonal entry is one. Opposite rows give minus one. This table records cosine similarities. A permutation of all feature columns leaves every entry unchanged.

For the first two student rows (0.5, 0.5) and (0.5, −0.5), the products cancel. Their similarity is zero. What should happen if a broken student shrinks every urgency signal by a factor of five?

<details class="check" markdown="1">
<summary>Check the mistaken neighbourhood</summary>

The rows become (0.5, 0.1) and (0.5, −0.1). Their similarity is 0.24 / 0.26, about 0.923. A pair of signals the teacher treats as perpendicular now looks almost identical.

The comparison assumes that both tables list the same tickets in the same order. A shuffled student batch paired with an unshuffled teacher table would reward the wrong relationships even if both shapes matched.

</details>

## Recover the missing scale

Continue inside `study` immediately after the line beginning `a = logits.detach()`. Keep the four spaces before `h`. This is where the learned attention becomes one two-entry message per ticket. Freeze the attention result and give this second student one trainable gain for urgency. Initialise it to 0.2. Use the mean squared difference between the two four-by-four relationship tables. Predict whether the loss can distinguish a gain of 1 from a gain of −1.

```python
    h = messages(values, a)
    print("attention", a[0], "message", h[0])
    print("relation error", float((relations(h) - relations(hints)).abs().max()))
    assert torch.allclose(a, target, atol=1e-5)
    assert torch.allclose(relations(h), relations(hints), atol=1e-5)
    # A different student has just one trainable gain for its second feature.
    gain = torch.tensor(0.2, requires_grad=True)
    opt = torch.optim.Adam([gain], lr=0.05)
    for _ in range(200):
        student = h * torch.stack([torch.ones_like(gain), gain])
        loss = F.mse_loss(relations(student), relations(hints))
        opt.zero_grad()
        loss.backward()
        opt.step()
    print("learned gain", round(float(gain.detach()), 3))
    assert abs(float(gain.detach()) - 1) < 0.01
```

Pause here. Save the file and call the function from your terminal so you can check both fits before finishing the program.

```bash
python -c "from my_attention import study; study()"
```

Expect attention near (0.5, 0.5), a maximum relationship difference near zero before damaging the gain and a learned gain near 1 after fitting. Start the gain at −0.2 and change the last assertion to `assert abs(abs(float(gain.detach())) - 1) < 0.01`. The alternative solution is near −1. Flipping an entire feature axis preserves dot products but reverses the meaning of that coordinate. Restore the positive starting value and original assertion before continuing.

## Defeat both tests

Build the other teacher by giving both heads equal weights. The averaged attention is exactly the same. For these four signed examples, each teacher also devotes the same total squared strength to the topic as to urgency. Their tables of normalised relationships coincide. Verify this directly before comparing their outputs.

<details class="check" markdown="1">
<summary>Compare the two teachers inside the same function</summary>

Append this block immediately after the gain assertion. Keep the comparison inside `study`. The last two lines start at the left margin and call the function. Predict which two entries of the printed answers will change.

```python
    other = torch.tensor([[0.5, 0.5], [0.5, 0.5]]).expand_as(teacher)
    torch.testing.assert_close(other.mean(1, keepdim=True), target)
    for heads in [teacher, other]:
        out = messages(values, heads)
        torch.testing.assert_close(relations(out), relations(hints))
        decision = out[:, 0] > out[:, 2]
        print("first head has more topic evidence", decision.tolist())


torch.set_num_threads(1)
study()
```

</details>

Run `python my_attention.py` and compare with `python attention_student.py`. The download puts the final two lines inside a main guard so that importing its functions from another program does not start training.

The downstream instruction reads “does the first head supply more topic evidence than the second?” It compares entries 0 and 2. On the original teacher the results are true, true, false, false. On the replacement they are all false. The student cannot identify which teacher it saw from these two training signals.

{% include drill.html id="relations-output" %}

## Design a fair trial on real sequences

1. Keep a label-only baseline. Add attention supervision alone, relationship supervision alone, then both. Hold the student, seed, eligible examples and update count fixed.
2. Align tokens using the underlying text. A teacher token spanning two student pieces does not have an obvious one-to-one attention target. If alignment is unreliable, compare sequence-level representations on matched examples instead.
3. Check padding, causal masks and head grouping. If some keys are invisible to the student, a target assigning them probability is impossible to match.
4. Report task decisions on new examples, including negatives that differ only in urgency. Remove every training-only comparison from serving. Time the resulting student.

A full comparison table has a cost. With 4,096 examples there are over 16 million entries before gradients. Try blocks of rows or a fixed sample of partners and verify the approximation on a batch where the complete result fits.

**Hint.** Start by comparing two rows with every partner. Then keep only two partners and name the comparisons you lost.

<details class="check" markdown="1">
<summary>Check a memory-saving comparison against the complete table</summary>

After the definition of `h` in `study`, insert this temporary check. Remove it afterwards so you can compare your original file with the download.

```python
    unit = F.normalize(h, dim=1)
    full = relations(h)
    for start in range(0, len(h), 2):
        block = unit[start:start+2] @ unit.T
        torch.testing.assert_close(block, full[start:start+2])
    partners = [0, 3]
    sampled = unit @ unit[partners].T
    torch.testing.assert_close(sampled, full[:, partners])
    print(sampled[0])
```

Blocking computes all pairs exactly. In a real evaluation accumulate the error sum and entry count per block and discard the block. Here we keep the complete table only for testing. Sampling columns 0 and 3 compares each ticket with only two others, including itself for those two rows. The first row gives approximately (1, −1). It omits the perpendicular comparison that exposed the shrunken urgency signal. A perfect match on those two entries could miss that fault.

A trial report should show the four training arms on the same held-out requests. If both auxiliary losses fall but an urgent/nonurgent pair still receives the same wrong response, retain the task baseline. The two teachers above supply a regression case for any proposal to replace the task test with a similarity score.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
average the teacher heads on a shared pair of tokens
fit one attention distribution
compare normalised relationships across four examples
recover a distorted feature scale with a relational loss
construct two indistinguishable targets with different task decisions
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import torch
from torch.nn import functional as F


def messages(values: torch.Tensor, attention: torch.Tensor) -> torch.Tensor:
    return (attention @ values).flatten(1)


def relations(h: torch.Tensor) -> torch.Tensor:
    unit = F.normalize(h, dim=1)
    return unit @ unit.T


def study() -> None:
    # Two tokens per example. The two features are topic and urgency.
    values = torch.tensor([[[1., 0.], [0., 1.]], [[1., 0.], [0., -1.]],
                           [[-1., 0.], [0., 1.]], [[-1., 0.], [0., -1.]]])
    teacher = torch.tensor([[0.9, 0.1], [0.1, 0.9]]).expand(4, -1, -1)
    target = teacher.mean(1, keepdim=True)
    hints = messages(values, teacher)
    torch.testing.assert_close(relations(hints), relations(hints.flip(1)))
    logits = torch.tensor([[1., -1.]], requires_grad=True)
    opt = torch.optim.SGD([logits], lr=1.)
    for _ in range(40):
        logp = logits.log_softmax(1).expand_as(target)
        loss = F.kl_div(logp, target, reduction="sum") / len(values)
        opt.zero_grad()
        loss.backward()
        opt.step()
    a = logits.detach().softmax(1).expand_as(target)
    h = messages(values, a)
    print("attention", a[0], "message", h[0])
    print("relation error", float((relations(h) - relations(hints)).abs().max()))
    assert torch.allclose(a, target, atol=1e-5)
    assert torch.allclose(relations(h), relations(hints), atol=1e-5)
    # A different student has just one trainable gain for its second feature.
    gain = torch.tensor(0.2, requires_grad=True)
    opt = torch.optim.Adam([gain], lr=0.05)
    for _ in range(200):
        student = h * torch.stack([torch.ones_like(gain), gain])
        loss = F.mse_loss(relations(student), relations(hints))
        opt.zero_grad()
        loss.backward()
        opt.step()
    print("learned gain", round(float(gain.detach()), 3))
    assert abs(float(gain.detach()) - 1) < 0.01
    other = torch.tensor([[0.5, 0.5], [0.5, 0.5]]).expand_as(teacher)
    torch.testing.assert_close(other.mean(1, keepdim=True), target)
    for heads in [teacher, other]:
        out = messages(values, heads)
        torch.testing.assert_close(relations(out), relations(hints))
        decision = out[:, 0] > out[:, 2]
        print("first head has more topic evidence", decision.tolist())


if __name__ == "__main__":
    torch.set_num_threads(1)
    study()
```

</div>
</div>
