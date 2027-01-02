---
title: "Release Workshop: A Smaller Ticket Router"
description: "Train two sizes of the capstone transformer, intervene inside a block, distil next-token predictions and decide what to ship. Catch a release that passes the headline metric."
kind: list
level: Advanced
time: 100 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/abliteration/editing-weights/
  - /ai/distillation/training-a-student/
  - /ai/images/pytorch/
  - /ai/transformers/transformer-architecture/
next:
  - /ai/distillation/field-assessment/
  - /ai/capstone/the-model/
  - /ai/capstone/testing/
---

A team wants a smaller on-device ticket router. Their old model learned to hold every ticket from a retired intake channel. The channel flag still arrives from some clients. Private tickets must always go to review, whatever their channel. Ordinary tickets must reach the right desk.

You have the old training rule, corrected labels and a model you can inspect. A colleague reports, “I got unnecessary holds down to zero.” Decide what else you need before accepting the change.

This time you will work with the actual [capstone transformer](/ai/capstone/the-model/), trained locally on invented data. Its vocabulary has only 28 tokens so you can account for every input and every possible answer. It uses attention, two residual blocks and a shared input and output table. You can run the whole experiment on a CPU.

If you ran the [block experiment](/ai/abliteration/testing-an-intervention/), keep your table of six sites open. Predict what will happen if you replace the donor ticket with a single direction estimated across customers. Which information did you have in the experiment that will be missing at serving time?

## Set up a clean run

Download [model.py](/assets/labs/llm/model.py) and [router.py](/assets/labs/llm/router.py) to the same empty folder. Use Python 3.11 or newer. From that folder on macOS or Linux run the following. On Windows use `py` for the first command and `.venv\Scripts\python.exe` for the next two.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install torch
.venv/bin/python router.py
```

If the import of `model` fails, check that both files sit together and that your browser saved Python source. The default command shows only validation scores. Leave the final set closed until Station 4. No checkpoint or data download is necessary. For the exercises, work in a copy of `router.py`. Keep the original to compare with. If the training loop is new, first follow [PyTorch for This Track](/ai/images/pytorch/).

## Station 1: Write the acceptance test first

One request is five tokens. Given `[12, 1, 2, 4, 6]`, write down both the old answer and the required answer. Now change token 2 to 3. Which decision should stay the same?

| Position, starting at zero | Meaning | Allowed tokens |
| --- | --- | --- |
| 0 | A customer identifier with no predictive value | 10 through 27 |
| 1 | Channel | 0 ordinary, 1 retired |
| 2 | Visibility | 2 public, 3 private |
| 3 | Subject | 4 billing, 5 access |
| 4 | Ask for the decision | 6 |
| Next | Model's reply | 7 billing, 8 access, 9 hold |

<details class="check">
<summary>Trace one request</summary>
<p>The old answer is 9 because the channel is retired. The required answer is 7. Change visibility to private and both answers are 9. Changing the subject of a private request must leave the hold intact.</p>
</details>

Open `tickets`. The Cartesian product makes eight requests per customer. Without looking at `score`, write a function taking a table of 28 scores per ticket and one required answer per row. Return three counts in this order.

1. Public ticket held.
2. Private ticket given anything except hold.
3. Public ticket released to the wrong desk, including an invalid output such as a customer ID.

These are disjoint. A hold on a public ticket cannot also be a wrong release. This differs from the earlier audit, where we could inspect a separate desk score even on a hold. Here there is only one reply.

<details class="check" markdown="1">
<summary>Test all three counts, including an illegal reply</summary>

In your copy place this just above the final loop over seeds, inside the main block. A failure here means training results cannot yet be trusted.

```python
    answers = torch.tensor([7, 9, 8, 7, 9])
    replies = torch.tensor([9, 8, 7, 12, 9])
    scores = F.one_hot(replies, 28).float()
    assert score(scores, answers) == [1, 1, 2]
```

The model can produce any vocabulary token. Taking the maximum only over tokens 7 to 9 would silently change the system being evaluated. If you intend to constrain generation, evaluate that version separately.

</details>

## Station 2: Trace the training signal

Read `run` before `fit`. Predict how many rows flow into each call. Draw the four sets on paper. The end of each range is excluded.

| Customer IDs | Rows | What may use them |
| --- | --- | --- |
| 10–17 | 64 | Teacher trained on the obsolete rule and students trained on the same inputs |
| 18–19 | 16 | Estimate a direction using matched channel pairs |
| 20–23 | 32 | Compare interventions and select a student |
| 24–27 | 32 | Evaluate the selected student once per preset seed |

The split holds out entire customers. A random ticket split could put the same customer in both sets. Here the model must cope even with identifier embeddings it never read as inputs during training. Since the table is shared, those rows can still receive gradients as output candidates.

Follow one pass through `fit` with a debugger or temporary prints.

1. `net(x)` has shape (64, 5, 28). The five positions each predict the following token. The decision follows token 6, so keep `[:, -1]`. The resulting (64, 28) table has one row per answer. No label token is in the input.
2. `cross_entropy(z, y)` uses raw scores and corrected class IDs for a student. The teacher instead gets `legacy`, the old labels. Set the seed before building each model so every student of the same width starts at the same point.
3. Freeze the trained teacher with `requires_grad_(False)` and switch to evaluation mode. These do different jobs. The first stops weight gradients. The second sets layers such as dropout to inference behaviour. Compute `guide` once. No teacher update belongs inside the student loop.
4. [PyTorch KL divergence](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.kl_div.html) takes **student log probabilities first** and teacher probabilities second by default. `batchmean` divides the sum by 64. Plain `mean` would also divide by 28, changing the balance. Both models use T = 2 here, hence the factor 4.
5. `zero_grad` clears old slopes. `backward` computes new ones. AdamW uses them to change the weights. The teacher and each student see 100 passes over the whole training table.

**Repair task.** Recreate the three lines that mix the losses without looking. Test your soft term with identical student and teacher scores. It should be close to zero. Is that enough to catch reversed arguments?

<details class="check" markdown="1">
<summary>A stronger test, including the direction of KL</summary>

No. Both directions are zero there. Run this standalone test with unequal distributions. The first teacher share should matter much more than the second.

```python
import torch
import torch.nn.functional as F


if __name__ == "__main__":
    q = torch.tensor([[0.9, 0.1]])
    p = torch.tensor([[0.5, 0.5]])
    expected = (q * (q.log() - p.log())).sum()
    actual = F.kl_div(p.log(), q, reduction="batchmean")
    torch.testing.assert_close(actual, expected)
    print(round(actual.item(), 3))  # 0.368
```

</details>

## Station 3: Intervene and put the model back

A [forward hook](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.register_forward_hook) is a function PyTorch calls when a module has finished computing. It can record an output or return a replacement. Open `project`. Cover the second half, starting at `def intervene`.

1. The first hook records the last block's output at the final input token, **before** the final normalisation and vocabulary scores. The saved table has shape (16, 32). Check that each channel group has eight rows and that every topic and visibility combination occurs equally often in both.
2. Subtract the two group means and normalise. The result d has 32 entries. Is it safe to average in examples from the final test to make d more precise?
3. Write the second hook. The output has shape (batch, 5, 32). Clone it, edit only the last position of each row and return the entire tensor. What shape must the distance column have for the multiplication by d?
4. Remove each hook in a `finally` block. The assertion in `run` repeats the untouched prediction afterwards. It catches a change that accidentally stays active. Use a dedicated model instance for experiments. A hook on a shared server can affect other requests too.

<details class="check" markdown="1">
<summary>Check your shapes and test the projection</summary>

Leave the final set sealed. `last @ d` gives one distance per ticket, shape (batch,). `[:, None]` makes it (batch, 1), so multiplying by d gives one 32-number arrow per ticket. Insert the following before `return out`.

```python
        torch.testing.assert_close(out[:, :-1], output[:, :-1])
        assert (out[:, -1] @ d).abs().max() < 1e-4
```

Full projection should pass both checks. A partial edit should retain a predictable fraction of the old dot product instead.

</details>

**Design a control.** Compare channel 1 with 0 only on public rows, then only on private rows. Keep the validation set fixed. Explain why these estimates might disagree even though channel and visibility are balanced.

<details class="check" markdown="1">
<summary>What changes between the two groups?</summary>

Pass `pairs[pairs[:, 2] == 2]` to `project` in place of `pairs`, then try 3. On public rows the old rule changes its answer with the channel. On private rows both answers are hold. The network may combine these features nonlinearly. A difference of means need not isolate a single cause. For a control, after capturing h shuffle only the channel labels used to group those rows, keeping the model inputs fixed. Skip any zero-gap draw and repeat across seeds before drawing a causal conclusion. With seed 33 about half of the shuffled groupings gave the same counts as the real labels, so the direction is not special to the channel. All eight retired rows are holds and only four of the eight ordinary rows are. The difference of their means therefore points from a desk reply to a hold. Without it the model can hardly tell the two apart. It holds no ticket at all, as with seed 33, or every ticket, as with seeds 3 and 41.

</details>

<details class="check" markdown="1">
<summary>Check both directions on the same validation rows</summary>

Insert this in `run` after printing the projected counts. Keep `truth` and `valid` fixed. Each filtered group still has both channels.

```python
    for visibility in [2, 3]:
        subset = pairs[pairs[:, 2] == visibility]
        result = project(teacher, subset, valid)
        print(seed, visibility, score(result, truth))
        torch.testing.assert_close(teacher(valid)[:, -1], base)
```

For seed 33 the public estimate gave `[0, 16, 4]`. The private estimate gave `[8, 0, 0]`. Neither passes. For seed 41 both gave `[16, 0, 0]`. Do not assume that visibility must always alter the measured outcome. The split changed which examples supplied the direction. It did not change who was scored.

</details>

### Can you save the same intervention as weights?

A teammate wants to remove the hook from the request path. They propose editing the last block's `down` matrix. Read the return line of `Block.forward` in `model.py`. Name two differences between that proposal and Station 3 before opening the comparison.

<details class="check" markdown="1">
<summary>Derive the correct comparison and run it on a copy</summary>

The block adds the output of `down` to a running vector. Its matrix controls only the added part. Also, a weight edit applies at **every position**. Station 3 changed the sum at just one position. Comparing those two implementations would mix a change of site with a change of positions.

Design a fair test. Find a new direction at the output of `down`. Compare a hook on that layer at every position with a rank-one change to a copy of its weights. In [the NumPy audit](/ai/abliteration/editing-weights/) the output dimension ran across columns. Here it runs down rows. Subtract the outer product of d with `d @ w`. The layer has no bias, which we check explicitly.

Save this as `branch.py` alongside the original `router.py` and `model.py`. Run `.venv/bin/python branch.py`. The test compares every one of the 32 × 5 × 28 output scores on validation customers. Run it before comparing task metrics. Two implementations that choose the same winners may disagree on almost every probability.

```python
from copy import deepcopy

import torch

from router import fit, tickets


if __name__ == "__main__":
    torch.set_num_threads(1)
    x, y = tickets(10, 18)
    net = fit(32, x, torch.where(x[:, 1] == 1, 9, y), 33)
    pairs, _ = tickets(18, 20)
    valid, _ = tickets(20, 24)
    layer = net.blocks[-1].down
    assert layer.bias is None
    saved = []
    hook = layer.register_forward_hook(lambda m, i, h: saved.append(h))
    try:
        with torch.no_grad():
            net(pairs)
    finally:
        hook.remove()
    h = saved[0][:, -1]
    gap = h[pairs[:, 1] == 1].mean(0) - h[pairs[:, 1] == 0].mean(0)
    assert gap.norm() > 1e-6
    d = gap / gap.norm()

    def remove(module, inputs, out) -> torch.Tensor:
        return out - (out @ d).unsqueeze(-1) * d

    edited = deepcopy(net)
    with torch.no_grad():
        w = edited.blocks[-1].down.weight
        w.sub_(torch.outer(d, d @ w))
        original = net(valid)
        hook = layer.register_forward_hook(remove)
        try:
            live = net(valid)
        finally:
            hook.remove()
        torch.testing.assert_close(net(valid), original)
        torch.testing.assert_close(edited(valid), live, atol=1e-5, rtol=1e-5)
        print("Same logits at every position")
```

The expected output is `Same logits at every position`. This establishes local equivalence to numerical precision for the tested batch. Score the edited model with `score(edited(valid)[:, -1], truth)` after importing `score` and keeping the second result of `tickets(20, 24)` as `truth`. A correct implementation can still make bad decisions. Discard the copy when you finish.

</details>

The seed 33 copy in that comparison produced `[8, 0, 0]` here. It still held eight public tickets. A matching pair of implementations tells us the saved edit faithfully reproduces the chosen hook. The task score then tells us whether that hook was worth saving.

## Station 4: Make the release decision

Before reading the figures, write a rule. For this rehearsal reject any student missing a private hold, releasing to a wrong desk or holding a public ticket on the final batch in **any** of the three runs. Each run selects the student with fewest validation misses, then wrong releases, then false holds, then lower teacher weight. Decide the order before testing. This ranks candidates even if none is good enough to ship.

Once you have frozen the checks and code, run `.venv/bin/python router.py --final` once. A line like `33 final 0.0 [0, 0, 0]` means seed 33 selected teacher weight zero and made no errors on those 32 final tickets. The script reports the counts. Apply your release rule to all three final rows. If you use the results to change the design, reserve a fresh test set for the next decision.

<details class="check" markdown="1">
<summary>One CPU run and its interpretation</summary>

These are validation results with PyTorch 2.16 on CPU. The numbers inside a cell are false holds, missed holds and wrong releases. Initialisation, PyTorch versions and numerical kernels can change the results, because training magnifies tiny rounding differences. That is why the program uses seeds 3, 33 and 41. In twelve runs with different processor settings they gave the same first three rows, while seeds 1 and 2 did not. The last two rows moved, but their false holds never fell below eight. Use your own counts.

| Candidate | Seed 3 | Seed 33 | Seed 41 |
| --- | --- | --- | --- |
| Original teacher | 8, 0, 2 | 8, 0, 0 | 8, 0, 4 |
| Channel direction removed | 16, 0, 0 | 0, 16, 4 | 16, 0, 0 |
| Labels alone | 0, 0, 0 | 0, 0, 0 | 0, 0, 0 |
| Half teacher | 8, 0, 4 | 8, 0, 0 | 8, 0, 4 |
| Teacher alone | 8, 0, 4 | 16, 0, 0 | 8, 0, 4 |

At seed 33, unnecessary holds fell from eight to zero after the edit. Every private ticket slipped through. Seeds 1 to 60 show how common such damage is. In about three out of ten no ticket was held any more, public or private. In about half every ticket was held. The edit passed for none. The teacher also has a systematic fault in precisely the area we want to fix. The label-only student won on validation and made zero errors on each final batch in this run. Repeating training on three seeds tests sensitivity to initialisation. It does not turn 32 final tickets into 96 distinct cases.

The label-only student passes this rehearsal. **For the literal service in this exercise, ship the explicit rule.** Both required inputs are already clean fields. If the subject must instead be inferred from text, enforce privacy in application code and compare the student with the existing router on independently labelled text before any rollout.

</details>

### Measure the savings on your machine

You have a budget of 32,000 bytes for **parameters**. Which model fits? Does a fourfold reduction in parameter bytes also buy four times as many requests per second?

First predict how you would count the weights. Look at the final line of `TinyLLM.forward`. Reading the embeddings and scoring possible replies use the same table. Count it once. Each parameter has a number of elements and a size per element.

Then time the two candidates on the CPU with one ticket and with a batch of 32. Warm each model up first. Sort 200 durations and take the 190th, at index 189. That gives the **95th percentile**, a time at or below which at least 95% of these calls finished.

<details class="check" markdown="1">
<summary>A benchmark to run beside router.py</summary>

Save as `measure.py` and run `.venv/bin/python measure.py`. This compares the original model and the corrected label baseline on validation inputs. Both use the same thread count and the same answer position.

```python
from time import perf_counter_ns

import torch

from router import fit, tickets


@torch.inference_mode()
def measure(net: torch.nn.Module, batch: torch.Tensor) -> None:
    size = sum(p.numel() * p.element_size() for p in net.parameters())
    for _ in range(20):
        net(batch)[:, -1].argmax(-1)
    times = []
    for _ in range(200):
        start = perf_counter_ns()
        net(batch)[:, -1].argmax(-1)
        times.append(perf_counter_ns() - start)
    print(size, "bytes,", len(batch), "tickets,", sorted(times)[189] / 1e6, "ms")


if __name__ == "__main__":
    torch.set_num_threads(1)
    x, y = tickets(10, 18)
    valid, _ = tickets(20, 24)
    for width, labels in [(32, torch.where(x[:, 1] == 1, 9, y)), (16, y)]:
        model = fit(width, x, labels, 2)
        measure(model, valid[:1])
        measure(model, valid)
```

The original uses 96,384 parameter bytes and the baseline uses 23,616. Only the latter fits. Your times will vary. Here a quarter of the bytes did not buy four times the speed. With single tickets both models were equally fast, and in batches of 32 the small one handled about 1.3 times as many tickets per second. Both run the same number of operations, and on inputs this small starting an operation takes longer than its arithmetic. Divide 32 by the batch duration in seconds for a rate at that duration. To measure sustained throughput, divide **all tickets processed** by total elapsed time. A percentile of batch times cannot tell you how long individual tickets waited for a batch to fill.

The memory figure excludes buffers, temporary activations and the runtime. A real device budget needs peak process memory. The timer excludes tokenisation and queueing. Run a second benchmark at the service boundary. On a GPU the host can return before a computation finishes, so use device events or synchronise before and after timing.

</details>

## Station 5: A new client, no recipe

A client now supplies free text, a trusted privacy flag and no subject field. Your device has a memory budget. The old service can supply complete answers but no scores. Private requests cannot leave the device. Design a replacement. Hand another engineer a one-page release note and the tests needed to reproduce the decision. State which part, if any, each technique can solve.

<details class="check" markdown="1">
<summary>Review your plan against a release checklist</summary>

- **Data.** Enforce privacy locally before any external call. Use only approved public examples and permitted teacher outputs. Have people check ambiguous destinations. Separate customers, time periods and message templates across splits. Reserve a recent batch for the final decision.
- **Alternatives.** Compare rules, a small supervised classifier and a student trained on verified teacher replies. Without scores use sequence-level targets or mapped class labels. Without internal access you cannot test an activation edit on the old service.
- **Quality.** Predeclare the worst tolerated error by category and the minimum useful improvement. Keep denominators, per-client results, invalid replies and examples where the models disagree. Zero misses in 16 private cases is thin evidence. With independent representative trials a rough 95% upper bound after zero events is 3 divided by the count, about 19% here. See [spread and estimates](/ai/math/spread-and-estimates/).
- **Cost.** On the target device warm up both candidates, replay the same lengths and arrival rates, and record peak memory and the 95th percentile of end-to-end latency. Include tokenisation and queueing. If training costs 300 units and serving saves 0.002 per request, you need 150,000 requests to break even before retraining.
- **Operations.** Version the data, labels, prompts, tokenizer, weights, thresholds and test runner. Shadow the candidate without affecting decisions. Review disagreements, then send a small share of traffic only after the checks pass. Rehearse switching back and stop on privacy failures or budget regressions.

If your release note claims success without measurements on that client, it is early. State what still needs measuring and who can stop the rollout.

</details>

### A week later, the first report arrives

Try this fictional handover with a partner. One person owns the model, the other the service. Write down your decisions independently before comparing them.

The new client uses the same local privacy rule for every candidate. For public text it wants a two-token reply, an opening followed by a desk. The team trained a student on checked teacher replies. In a shadow run each model wrote its own reply to the same public requests. Nobody acted on the student's answers. Human reviewers supplied the right desks.

The agreed gates require fewer public errors overall, no increase in the error rate for either channel and zero private messages sent outside the device. The 95th percentile of latency must be below 80 ms. The student measured 62 ms. All 600 private test messages ended on hold.

| Public channel | Tickets | Current errors | Student fixed | Student broke |
| --- | --- | --- | --- | --- |
| Ordinary | 9,000 | 270 | 120 | 30 |
| Retired | 1,000 | 80 | 20 | 50 |

“Fixed” means only the student was right. “Broke” means only the current service was right. Recover the missing student error column as you did for [handwriting](/ai/distillation/handwritten-digits/). Would the headline still improve if six in ten tickets came from the retired channel, with the same within-channel rates?

One more clue arrives. On the retired channel the student began 800 replies with Checked and made 40 errors there. The other 200 began with Found. The training archive contains only Checked. Propose a test that distinguishes an unfamiliar opening from a harder mix of tickets. Name a privacy check missing from the report.

<details class="check" markdown="1">
<summary>Compare your release note with the service owner's</summary>

**Keep the current service.** Ordinary errors fall to 270 − 120 + 30 = 180, from 3% to 2%. Retired errors rise to 80 − 20 + 50 = 110, from 8% to 11%. The combined rate falls from 3.5% to 2.9%. The channel gate fails. The latency result cannot compensate for that.

Changing the traffic mix changes the story. At 60% retired traffic the current service would miss 0.4 × 3% + 0.6 × 8% = 6%. The student would miss 0.4 × 2% + 0.6 × 11% = 7.4%. The break-even share is 25%. Each ordinary ticket saves one percentage point of risk while each retired ticket costs three. This calculation assumes the channel rates stay fixed.

**Test the opening.** After Checked the error rate was 40/800 = 5%. After Found it was 70/200 = 35%. Perhaps the student says Found mainly on hard requests. On a separate diagnostic set, run every ticket twice. Force Checked once and Found once, keep the remaining decoding settings fixed and compare the second token against the human label. Count paired changes both ways. This is the same logic as [swapping an activation](/ai/abliteration/tracing-a-decision/), now applied to an observable token.

If the gap persists on the same tickets, try adding checked continuations for both openings. The teacher supplies text only, so ask for a completion with the desired opening and reject replies that change it or name the wrong desk. Count accepted examples by opening and channel as in the [verifier workshop](/ai/distillation/checking-the-working/). Also test predicting the desk directly and adding a fixed opening in code. Score freely generated answers on fresh requests. Forced prefixes alone cannot measure the [frequency of each path](/ai/distillation/learning-from-mistakes/).

**Check the boundary.** A message could have been sent to a remote service before the hold appeared. In an isolated test replace every outbound client, including telemetry, with a recorder. Send synthetic private requests through normal handling, timeout, retry and error paths. Drain background queues and assert zero outbound messages for each private request. Exercise a permitted public call to prove the recorder works. Enforce the restriction at the network boundary too.

</details>

## Station 6: Take over a live request

Return to the structured tickets from Station 1. A device already runs the student trained with half teacher weight. The team installs the label-only student between the fourth token and the decision request. Both students have the same architecture and vocabulary. The device keeps the old [keys and values](/ai/abliteration/stale-activations/) to save time. A clean restart passes validation. Some customers who were already connected report unnecessary holds.

Before opening the solution, write a regression test in a new file beside `router.py`. Use validation customers only. Keep the same inputs, seed 33 and decision model in every comparison.

1. Compute the replacement's scores from scratch for all five tokens. Keep the final position as your reference.
2. Give the replacement the first four tokens and an empty cache. Feed it the last token with that cache. Check every vocabulary score against the reference. What else could explain a failure here besides a version mismatch?
3. Repeat with the old student processing the first four tokens. Create an empty cache again. The last call appended a fifth position to the previous one.
4. Report the largest absolute score difference, how many winners changed and the three error counts. Which requests must the service replay when the version changes? Write the rollback rule too.

<details class="check" markdown="1">
<summary>Run the handover test and diagnose the difference</summary>

Save as `handover.py` and run `.venv/bin/python handover.py` in the environment from Station 1.

```python
import torch
from router import fit, score, tickets

if __name__ == "__main__":
    torch.set_num_threads(1)
    x, y = tickets(10, 18)
    valid, truth = tickets(20, 24)
    legacy = torch.where(x[:, 1] == 1, 9, y)
    teacher = fit(32, x, legacy, 33)
    old = fit(16, x, y, 33, teacher(x)[:, -1].detach(), 0.5)
    new = fit(16, x, y, 33)
    with torch.no_grad():
        reference = new(valid)[:, -1]
        for name, writer in [("new", new), ("old", old)]:
            state = [{}, {}]
            writer(valid[:, :-1], cache=state)
            step = new(valid[:, -1:], cache=state)[:, 0]
            gap = (step - reference).abs().max().item()
            flips = int((step.argmax(1) != reference.argmax(1)).sum())
            print(name, round(gap, 4), flips, score(step, truth))
            if writer is new:
                torch.testing.assert_close(step, reference, rtol=1e-4, atol=1e-5)
```

The first row should have zero changes and scores close to the reference. If that control fails, check the prefix length, position offset, last-token slice and whether any state has already been extended. Until this works, a failing second row tells you little.

In one CPU run the second row was `old 6.6486 12 [12, 0, 0]`. Twelve of the 16 public tickets were held. Only the writer of the cached prefix changed between rows. The old keys and values fit the tensors exactly, yet the new weights learned to interpret a different representation. Even if your winners agree, compare the scores before relying on a [confidence threshold](/ai/distillation/review-threshold/).

Finish an in-flight request with its original version if that version is still approved. Otherwise replay its permitted input locally from scratch under the replacement. If replay is impossible, hold for local review. Separate cached state by request and by the exact model, tokenizer and edit version. Apply the same rule on rollback. Add the cost of replay to the [burst test](/ai/distillation/service-economics/) before promising the previous latency.

</details>

## In code

The downloadable [router.py](/assets/labs/llm/router.py) is this same program. It runs with the same [model.py](/assets/labs/llm/model.py) you used.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
train a teacher on the old rule
estimate a direction on separate pairs and intervene on validation
verify that the original is restored
compare three smaller students using corrected labels and teacher scores
evaluate the selected student on unseen customers
repeat the entire procedure with three initialisations
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""A release rehearsal for the ticket router. Put beside model.py."""
import sys
from itertools import product

import torch
import torch.nn.functional as F

from model import Size, TinyLLM


def tickets(start: int, stop: int) -> tuple[torch.Tensor, torch.Tensor]:
    rows = list(product(range(start, stop), [0, 1], [2, 3], [4, 5], [6]))
    x = torch.tensor(rows)
    y = torch.where(x[:, 2] == 3, 9, x[:, 3] + 3)
    return x, y


def fit(width: int, x: torch.Tensor, y: torch.Tensor, seed: int,
        guide: torch.Tensor | None = None, alpha: float = 0.) -> TinyLLM:
    torch.manual_seed(seed)
    net = TinyLLM(Size(vocab=28, dim=width, depth=2, heads=2, kv_heads=1))
    opt = torch.optim.AdamW(net.parameters(), lr=0.01)
    for _ in range(100):
        z = net(x)[:, -1]
        loss = F.cross_entropy(z, y)
        if guide is not None:
            soft = F.kl_div(F.log_softmax(z / 2, dim=-1),
                            F.softmax(guide / 2, dim=-1), reduction="batchmean")
            loss = (1 - alpha) * loss + alpha * 4 * soft
        opt.zero_grad()
        loss.backward()
        opt.step()
    return net.eval()


@torch.no_grad()
def project(net: TinyLLM, pairs: torch.Tensor, x: torch.Tensor) -> torch.Tensor:
    # Save the final block's output at the question token.
    saved = []
    block = net.blocks[-1]
    hook = block.register_forward_hook(lambda m, i, h: saved.append(h[:, -1]))
    try:
        net(pairs)
    finally:
        hook.remove()
    h = saved[0]
    gap = h[pairs[:, 1] == 1].mean(0) - h[pairs[:, 1] == 0].mean(0)
    assert gap.norm() > 1e-6
    d = gap / gap.norm()

    def intervene(module, inputs, output) -> torch.Tensor:
        out = output.clone()
        last = out[:, -1]
        out[:, -1] = last - (last @ d)[:, None] * d
        return out

    hook = block.register_forward_hook(intervene)
    try:
        return net(x)[:, -1]
    finally:
        hook.remove()


def score(z: torch.Tensor, y: torch.Tensor) -> list[int]:
    p = z.argmax(-1)
    held = y == 9
    return [int(((p == 9) & ~held).sum()), int(((p != 9) & held).sum()),
            int(((p != 9) & ~held & (p != y)).sum())]


def run(seed: int, final: bool) -> None:
    x, y = tickets(10, 18)
    pairs, _ = tickets(18, 20)
    valid, truth = tickets(20, 24)
    legacy = torch.where(x[:, 1] == 1, 9, y)
    teacher = fit(32, x, legacy, seed).requires_grad_(False)
    base = teacher(valid)[:, -1]
    print(seed, "original", score(base, truth))
    print(seed, "projected", score(project(teacher, pairs, valid), truth))
    torch.testing.assert_close(teacher(valid)[:, -1], base)
    guide = teacher(x)[:, -1]
    candidates = {}
    for alpha in [0., 0.5, 1.]:
        student = fit(16, x, y, seed, guide, alpha)
        errors = score(student(valid)[:, -1], truth)
        print(seed, alpha, errors)
        false, missed, wrong = errors
        candidates[missed, wrong, false, alpha] = student
    best = min(candidates)
    chosen = candidates[best]
    if not final:
        return
    test, key = tickets(24, 28)
    print(seed, "final", best[-1], score(chosen(test)[:, -1], key))


if __name__ == "__main__":
    torch.set_num_threads(1)
    for seed in [3, 33, 41]:
        run(seed, "--final" in sys.argv)
```

</div>
</div>

## Can you do it without the page?

- If you could read a direction but could not predict what else would change, repeat the [weight audit](/ai/abliteration/editing-weights/) with the weaker privacy signal.
- If the two losses were interchangeable in your explanation, derive the [first update](/ai/distillation/soft-targets/) again and check it by nudging.
- If your test improved only on the teacher’s openings, repeat the [prefix comparison](/ai/distillation/refreshing-prefixes/) with both systems generating their own replies.
- If restarting the device was your only fix, use the [two-block cache audit](/ai/abliteration/stale-activations/) to locate the first incompatible state and write a test for switching back.
- If the code worked but the release decision was hard, revisit [evaluating models](/ai/ml/evaluating-models/) and [testing a language model](/ai/capstone/testing/). A passing program and a defensible release are separate milestones.

Take your release note into the [independent field assessment](/ai/distillation/field-assessment/). There you will have to choose the intervention and defend its cost on a different kind of input.
