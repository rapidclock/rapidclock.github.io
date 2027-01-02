---
title: "Sampling the Student During Training"
description: "Implement on-policy distillation with sampled prefixes. Compare three losses at the same training budget and investigate a run that gets worse with more examples."
level: Advanced
time: 40 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/distillation/learning-from-mistakes/
  - /ai/images/pytorch/
next:
  - /ai/distillation/token-budget/
---

## The problem

Your ticket router can say “Checked billing” or “Found billing”. As in [the previous lesson](/ai/distillation/learning-from-mistakes/), both are correct. All saved answers start with Checked. You now let the student write part of each training answer. It finally gets practice after Found. Yet a teammate reports that **more practice made the overall score worse**.

You have two training runs. One visited Found 272 times and learnt to name billing there about 85% of the time. Another visited it 343 times and barely reached 5%. Is the sampler broken?

## Building the idea

### Step 1: Count the actual paths

The last program computed how often each prefix would occur on average. A live trainer sees a finite batch of sampled sequences, called **rollouts**. Start with 32 tickets. Give each a fair coin. Heads means let the student write the opening. Tails means use the archived Checked.

Initially the student chooses Found half the time. About 16 tickets will use a student opening and about eight of those will use Found. The actual count could be six or eleven. Later the student's own probabilities change. Using yesterday's opening distribution throughout would train on a progressively older policy.

### Step 2: Ask the right teacher question

| Row | Prefix | Teacher's first option | Second option |
| --- | --- | --- | --- |
| 0 | Empty | Checked 0.80 | Found 0.20 |
| 1 | Checked | Billing 0.95 | Access 0.05 |
| 2 | Found | Billing 0.90 | Access 0.10 |

For the sampled openings Checked, Found, Found gather rows 1, 2, 2. Compute one next-token loss for each occurrence. Taking just the unique rows and averaging them would give each opening half the weight. Caching a repeated teacher prediction is fine if you still count every visit.

### Step 3: Choose how to charge for disagreement

The starting billing probability after Found is just 0.018. The teacher asks for 0.9. Revisit [soft targets](/ai/distillation/soft-targets/). Forward KL gives the missing billing outcome substantial weight because the teacher often chooses it. Reverse KL averages using the student, which rarely chooses it. This changes the update even though both losses are minimised at agreement.

A third choice, **Jensen–Shannon divergence**, builds a compromise distribution. Average the two predictions entry by entry. For billing that gives (0.018 + 0.9) / 2 = 0.459. Measure each prediction's forward KL to the compromise, then average the two charges. Swapping the models gives the same value. Symmetry alone says nothing about training speed.

### Step 4: Separate practice from progress

For a batch with eight Found openings, the slope on the Found row gets a factor of 8/32. Under forward KL the billing slope before weighting is about −0.882. The batch update with learning rate one adds about 0.221 to that score. The access score moves the other way. For a different loss the very same eight visits can yield a much smaller update.

We can now test two hypotheses. First force every example to use the same opening and measure how much each loss helps per update. Then turn sampling back on and count how often this particular update is requested.

## What people get wrong

- **“More samples mean a bigger update.”** The batch uses the mean. Duplicating every row leaves the gradient unchanged.
- **“Any teacher answer for this prompt will do.”** The second-token target must match the actual opening.
- **“A symmetric loss must be faster.”** Its gradient can be tiny near a confident wrong answer.
- **“The optimiser should differentiate through the random draw.”** This experiment fits targets at fixed sampled prefixes. Changing how often those prefixes occur through a reward is a different training objective.

## Try it yourself

{% include viz.html type="recovery-loss" %}

1. Keep **Starting chance** at **0.018** and set **Updates** to 0. All three bars must agree.
2. Move to 1, then 5. At five updates the billing probabilities are about 0.796, 0.095 and 0.026. Predict which will still be farthest away at 40.
3. Set **Starting chance** to **0.99**. The teacher assigns 0.90. Why should training deliberately lower the chance of a correct answer here?

The visual trains on Found alone at rate one. It shows fidelity to a teacher that sometimes chooses access. The product metric for this particular ticket would favour billing every time. Keep the two objectives separate.

**Hint.** In this visual every example uses Found. A difference here cannot be explained by different visit counts.

<details class="check" markdown="1">
<summary>Check the isolated updates before blaming the sampler</summary>

At zero steps all three display 0.018. After one step the shares are about 0.0966, 0.0223 and 0.0192 in display order. At 40 they are about 0.9000, 0.8999 and 0.8246. Jensen–Shannon is still farthest from 0.90 even though all methods practised the same prefix every time.

Starting at 0.99 creates a different conflict. The teacher assigns one case in ten to access. A perfect copy must move probability away from billing. A team rewarded only for correct billing on this ticket should ask why it wants to imitate that uncertainty.

To reproduce the 40-step check use the one-update solution under “Take it further”. Put the loss and backward calls in a loop over `range(40)` and end each iteration with `row = (row - row.grad).detach().requires_grad_()`. Print `row.detach().softmax(1)[0, 0]` after the loop. Replacing the tensor starts the next step with a fresh gradient.

</details>

## Build it by hand

Create [rollouts.py](/assets/labs/llm/rollouts.py) with [PyTorch](/ai/images/pytorch/). Start with the loss, then build a sampler and finally let it change its own training data.

### Build 1: Charge each row separately

For every class subtract log probabilities, multiply by the probability from the first distribution and sum across classes. Return one value per row. The teacher table has strictly positive probabilities. A literal zero would require extra care when taking logs.

```python
import torch
from torch.nn import functional as F


def divergence(z: torch.Tensor, q: torch.Tensor, kind: str) -> torch.Tensor:
    logp = F.log_softmax(z, dim=1)
    p = logp.exp()

    def kl(a, loga, logb):
        return (a * (loga - logb)).sum(1)

    if kind == "forward":
        return kl(q, q.log(), logp)
    if kind == "reverse":
        return kl(p, logp, q.log())
    assert kind == "js"
    logm = ((p + q) / 2).log()
    return (kl(q, q.log(), logm) + kl(p, logp, logm)) / 2
```

Keep the student weights inside the gradient calculation in reverse KL. Detaching `p` in that branch leaves no gradient at all. The slopes of the log probabilities, weighted by the same `p`, add up to zero. Training would run without an error and change nothing. The sample draw itself is where we stop tracking gradients.

### Build 2: Draw a batch

Create three independent pairs of scores. The first two start tied. The last starts at −2 and 2. Draw 32 opening IDs from the current first row. Use a separate draw to decide which to keep. A zero opening ID stands for Checked. Count the Found IDs that survive the switch.

```python
def train(kind: str, share: float, seed: int) -> tuple[int, float, float]:
    teacher = torch.tensor([[0.8, 0.2], [0.95, 0.05], [0.9, 0.1]])
    z = torch.tensor([[0., 0.], [0., 0.], [-2., 2.]], requires_grad=True)
    rng = torch.Generator().manual_seed(seed)
    opt = torch.optim.SGD([z], lr=1.)
    found = 0
    for _ in range(40):
        with torch.no_grad():
            sampled = torch.multinomial(z[0].softmax(0), 32, replacement=True, generator=rng)
            live = torch.rand(32, generator=rng) < share
            opening = torch.where(live, sampled, 0)
            found += int(opening.sum())
```

Drawing with replacement lets many tickets share a prefix. For this toy table it would be impossible to take 32 distinct items from two choices.

### Build 3: Gather and learn

Continue inside `train` from Build 2. Align `rows` with `with torch.no_grad():` so the update runs inside the loop with gradients enabled. Align the final `p` and `return` with `for` so the function reports only after all 40 updates. Returning inside the loop would give at most 32 visits in the entire experiment.

Write the update yourself. Every request needs the first row. For the second position use the prefix IDs plus one. Average the two positions separately and add their losses. At the end report visits, billing probability after Found and the overall probability of billing through either route.

<details class="check" markdown="1">
<summary>Compare the gather and reduction</summary>

```python
        rows = 1 + opening
        first = divergence(z[:1], teacher[:1], kind).mean()
        second = divergence(z[rows], teacher[rows], kind).mean()
        opt.zero_grad()
        (first + second).backward()
        opt.step()
    p = z.detach().softmax(1)
    return found, float(p[2, 0]), float(p[0] @ p[1:, 0])
```

The loss for the first position is identical across all 32 copies of this prompt. Computing it once gives exactly the same average. The final dot product enumerates the two paths, eliminating evaluation sampling noise.

</details>

### Check it

Append the main block from “In code” and run `python rollouts.py`. It checks agreement first. Then it runs five random seeds per setting. The visit and recovery columns show seed 1. The last column spans all five seeds in a CPU run.

| Loss | Student share | Visits to Found | Billing after Found | Overall success |
| --- | ---: | ---: | ---: | --- |
| Forward | 0 | 0 | 0.018 | 0.763 |
| Forward | 0.5 | 146 | 0.725 | 0.897–0.904 |
| Forward | 1 | 272 | 0.852 | 0.928–0.929 |
| Reverse | 0 | 0 | 0.018 | 0.763 |
| Reverse | 0.5 | 145 | 0.097 | 0.774–0.779 |
| Reverse | 1 | 268 | 0.768 | 0.906–0.914 |
| Jensen–Shannon | 0 | 0 | 0.018 | 0.739 |
| Jensen–Shannon | 0.5 | 179 | 0.028 | 0.736 |
| Jensen–Shannon | 1 | 343 | 0.047 | 0.734 |

Under the last loss the student still performs poorly after Found. Moving some practice away from Checked costs more than the small improvement on Found earns. The experiment holds the optimiser schedule fixed. The three objectives can need different learning rates and numbers of steps.

**Break it on purpose.** Replace `rows = 1 + opening` by `rows = torch.ones_like(opening)`. The Found visit counter still rises, but its prediction stays at 0.018. Logging generated text alone would miss this indexing error. Log both the sampled prefix and the target row.

**Check the sampler independently.** Immediately after computing `rows` require `torch.equal(rows - 1, opening)`. The deliberately broken version fails as soon as Found occurs. Also require `int((rows == 2).sum()) == int(opening.sum())`. The count check alone would miss swapping one Checked and one Found. Restore the correct gather before extending training.

### Take it further

1. Repeat the full student run for 200 updates with seed 1. Does the slow method catch up?
2. Match the visual by training only the Found row for one update at rate one.

<details class="check">
<summary>Hints</summary>
<p>For the first task change the loop bound and leave the number of tickets alone. For the second create a fresh score pair for each objective and take a single step before measuring.</p>
</details>

<details class="check">
<summary>One: compare budgets</summary>
<p>Change only <code>range(40)</code> inside <code>train</code> to <code>range(200)</code>. Print <code>train(kind, 1., 1)</code> for each loss to see one seed instead of the five-seed range. With 200 updates, seed 1 and student share one, the three scores were 0.940, 0.940 and 0.927. The last method saw 1,370 Found openings. It learnt substantially more given five times the training budget. Record that cost with the result.</p>
</details>

<details class="check" markdown="1">
<summary>Two: check the visual against automatic differentiation</summary>

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    for kind in ("forward", "reverse", "js"):
        row = torch.tensor([[-2., 2.]], requires_grad=True)
        loss = divergence(row, torch.tensor([[0.9, 0.1]]), kind)
        loss.sum().backward()
        print(round(float((row.detach() - row.grad).softmax(1)[0, 0]), 4))
```

Each score gets its own update. Changing only the billing score would move the probability less.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
for each objective, sampling mixture and random seed
draw fresh openings without tracking gradients
look up the teacher after each actual prefix
fit both positions and measure complete replies
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import torch
from torch.nn import functional as F


def divergence(z: torch.Tensor, q: torch.Tensor, kind: str) -> torch.Tensor:
    logp = F.log_softmax(z, dim=1)
    p = logp.exp()

    def kl(a, loga, logb):
        return (a * (loga - logb)).sum(1)

    if kind == "forward":
        return kl(q, q.log(), logp)
    if kind == "reverse":
        return kl(p, logp, q.log())
    assert kind == "js"
    logm = ((p + q) / 2).log()
    return (kl(q, q.log(), logm) + kl(p, logp, logm)) / 2


def train(kind: str, share: float, seed: int) -> tuple[int, float, float]:
    teacher = torch.tensor([[0.8, 0.2], [0.95, 0.05], [0.9, 0.1]])
    z = torch.tensor([[0., 0.], [0., 0.], [-2., 2.]], requires_grad=True)
    rng = torch.Generator().manual_seed(seed)
    opt = torch.optim.SGD([z], lr=1.)
    found = 0
    for _ in range(40):
        with torch.no_grad():
            sampled = torch.multinomial(z[0].softmax(0), 32, replacement=True, generator=rng)
            live = torch.rand(32, generator=rng) < share
            opening = torch.where(live, sampled, 0)
            found += int(opening.sum())
        rows = 1 + opening
        first = divergence(z[:1], teacher[:1], kind).mean()
        second = divergence(z[rows], teacher[rows], kind).mean()
        opt.zero_grad()
        (first + second).backward()
        opt.step()
    p = z.detach().softmax(1)
    return found, float(p[2, 0]), float(p[0] @ p[1:, 0])


if __name__ == "__main__":
    torch.set_num_threads(1)
    for kind in ("forward", "reverse", "js"):
        q = torch.tensor([[0.8, 0.2]])
        assert divergence(q.log(), q, kind).abs().max() < 1e-6
        for share in [0., 0.5, 1.]:
            visits, recover, success = zip(*(train(kind, share, i) for i in range(1, 6)))
            print(kind, share, visits[0], round(recover[0], 3),
                  round(min(success), 3), round(max(success), 3))
```

</div>
</div>

## Where it shows up

In a sequence model each minibatch can contain thousands of different prefixes. Keep the prompt, generated tokens, end marker, sampling settings and generating checkpoint together. A teacher can score all positions in a generated sequence with a causal pass. Apply the same answer mask when comparing methods. Count teacher tokens, generation time and updates separately.

## Limits

This model has independent rows, a shared vocabulary and exact teacher probabilities. A transformer shares parameters and can improve a rare row without ever visiting it directly. In the [next workshop](/ai/distillation/token-budget/) you will split a batch of unequal replies without changing what each token contributes. Later, when a service returns only text, you will have to [judge completed examples](/ai/distillation/checking-the-working/) instead.

## Check yourself

<details class="check">
<summary>What happens if the teacher rules out an option entirely?</summary>
<p>Reverse KL is infinite if the student gives positive probability to that option. A missing entry in a truncated API response does not establish zero probability. Find out what the teacher actually returned.</p>
</details>

<details class="check">
<summary>Why can two runs that differ only in their loss visit different openings?</summary>
<p>They use the same random generator seed, but the first update changes their distributions differently. Later samples come from different students.</p>
</details>
