---
title: "Workshop: Right Destination, Wrong Route"
description: "Train from demonstrations or sampled rewards, verify intermediate states and test what survives on unseen combinations of instructions."
kind: list
level: Advanced
time: 55 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/distillation/different-feedback/
next:
  - /ai/distillation/auditing-a-corpus/
---

A warehouse assistant converts an instruction into two movements. The acceptance test compares the final shelf with the order. Training reaches 100% and an operator still sees the cart visit the wrong shelf on the way. The next shipment introduces a combination of familiar instructions. Almost every route fails.

Build a miniature policy that can actually run into this problem. It has only sixteen scores so you can inspect all its possible decisions. Use [trajectories.py](/assets/labs/llm/trajectories.py) and PyTorch from the [feedback workshop](/ai/distillation/different-feedback/). Keep this as a software simulation.

## Design a test that exposes cancellation

There are four instruction IDs. The correct movements are −2, −1, +1 and +2 in that order. The teacher returns the matching action ID for each instruction. The student learns a row of four scores per instruction. The same row is used wherever that instruction occurs.

Training covers only round trips. Take instruction IDs [0, 3]. The cart starts at zero. Fill in the visited positions for the three candidate outputs below. Give one point for reaching the correct final shelf. In a second column give one point only for visiting **both** required shelves in order.

| Output IDs | Visited positions | End reward | Whole path reward |
| --- | --- | ---: | ---: |
| [1, 2] | ? | ? | ? |
| [0, 3] | ? | ? | ? |
| [0, 0] | ? | ? | ? |

<details class="check" markdown="1">
<summary>Write the counterexample as a unit test</summary>

The paths are [−1, 0], [−2, 0] and [−2, −4]. End rewards are [1, 1, 0]. Whole path rewards are [0, 1, 0]. Inspect the fixture at the end of the file. It must fail if you accidentally return the end check twice.

```python
def verify(tasks, replies):
    assert replies.shape[-1] == 2 and ((0 <= replies) & (replies < 4)).all()
    wanted = MOVES[tasks].cumsum(-1)[:, None, :]
    actual = MOVES[replies].cumsum(-1)
    ok = actual == wanted
    return ok[..., -1].float(), ok.all(-1).float()
```

The first input axis indexes tasks. The second indexes candidate solutions to the same task. The last indexes actions. The extra axis on `wanted` broadcasts one correct trajectory across all the candidates. The process check supplies one binary reward per **complete path**. It uses intermediate evidence but gives no token-by-token credit for getting the first half right.

</details>

## Learn from competing attempts

In one trial take sixteen samples **from the current student** per task. For each task subtract its own mean reward and divide by its own population standard deviation. These relative scores are called **advantages** here. We want the sampled decisions with positive advantage to become more likely and those with negative advantage less likely.

Try rewards [1, 0, 0, 0]. The mean is 0.25. The standard deviation is about 0.433. The winning path gets about +1.732, each other path about −0.577. What happens for four identical rewards?

<details class="check" markdown="1">
<summary>Guard the all-equal group</summary>

```python
def advantages(scores):
    centred = scores - scores.mean(1, keepdim=True)
    return centred / scores.std(1, keepdim=True, correction=0).clamp_min(1e-6)
```

The numerator becomes zero and the denominator is clamped away from zero. Every advantage is zero. A batch of perfect paths and a batch of complete failures both lose the ranking signal. Count how many groups have any nonzero advantage. Avoid comparing the success of one easy question with the failure of a different hard question when forming this baseline.

</details>

## Implement the training loop

Keep the initialisation and number of optimiser steps the same across three runs. Reset the random seed at the start of each run. In the first run imitate the teacher's verified action labels by minimising the negative log probability of each correct action. This is direct supervision from a deterministic teacher.

In the other runs sample from the model again after each update. The model chooses actions independently given their instruction IDs. For this architecture the probability of a two-step path is the product of the action probabilities. Its log probability is the sum of their logs. Multiply by the fixed advantage of the sampled path and **negate** before minimising. Only the log probability carries a gradient.

```python
        logp = table[TRAIN].log_softmax(-1)
        if mode == "teacher":
            loss = F.nll_loss(logp.flatten(0, 1), TRAIN.flatten())
        else:
            policy = torch.distributions.Categorical(logits=logp)
            samples = policy.sample((16,))
            paths = samples.transpose(0, 1)
            end, steps = verify(TRAIN, paths)
            reward = end if mode == "end" else steps
            adv = advantages(reward)
            active += int((adv != 0).any(1).sum())
            log_prob = policy.log_prob(samples).sum(-1).T
            loss = -(adv * log_prob).mean()
```

The categorical distribution starts with shape (4 tasks, 2 steps) and four possible actions. Sampling sixteen times places the sample dimension **first**. Transpose it before calling the verifier. After summing action scores, transpose their log probabilities too. Both tables going into the final multiplication must be (4, 16).

This is one on-policy, group-relative policy-gradient update per batch. It isolates the sampling and reward mechanism used in more elaborate methods such as GRPO. Reusing samples for multiple updates would require accounting for the older policy. This experiment omits probability-ratio clipping and a reference-policy penalty. It also has no learned reward model. Only the first run copies a teacher.

## Evaluate a genuinely new combination

Run `python trajectories.py`. The printed mapping lists the favourite action for each instruction. The next pairs count correct endpoints and correct complete paths on training and new tasks. The last number counts groups with a ranking signal out of 60 × 4. It is unused for teacher supervision.

| Signal | Seed | Favourite actions | Training end / path, out of 4 | New end / path, out of 12 |
| --- | ---: | --- | --- | --- |
| Teacher | 1–3 | 0, 1, 2, 3 | 4 / 4 | 12 / 12 |
| End | 1 | 0, 0, 3, 3 | 4 / 2 | 2 / 2 |
| End | 2 | 1, 1, 2, 2 | 4 / 2 | 2 / 2 |
| End | 3 | 1, 2, 1, 2 | 4 / 0 | 0 / 0 |
| Whole path | 1–3 | 0, 1, 2, 3 | 4 / 4 | 12 / 12 |

Check seed 1 by hand on [1, 3]. The desired movements sum to +1. The favourite actions are [0, 3] and sum to zero. The same policy passes every round trip. The end test cannot distinguish the intended mapping from several wrong mappings. More repetitions of the same tasks can reinforce an arbitrary solution.

## Budget the feedback

The reward loops checked 3,840 two-action attempts apiece. The supervised run reused four teacher solutions over sixty updates. Equal optimiser steps do not equalise supervision cost. Record unique tasks, teacher calls, generated actions, verifier calls and wall time separately. A cheap exact checker can make a different choice attractive from a human checking every intermediate step.

**Break it on purpose.** Replace the per-task normalisation with one mean and deviation over the entire batch. Test the resulting function with two groups, one all correct, the other all wrong. It now gives nonzero scores despite neither group containing a preference. The original all-ones assertion misses that defect.

**Independent extension.** Before rerunning, choose the smallest set of non-returning routes you think will disambiguate the mapping. Move those routes out of `NEW` into training, reserve the remainder and enumerate all 256 possible deterministic mappings. Count the ones that pass the revised end tests. Separate what the examples logically determine from what the optimiser manages to learn. Write down which routes you moved and which you reserved. The [next workshop](/ai/distillation/auditing-a-corpus/) checks such a split for leaks.

**Hint.** A repeated instruction such as [0, 0] makes the same movement twice. Once you know that movement, the original [0, 3] test also tells you the movement for instruction 3.

<details class="check" markdown="1">
<summary>Check your enumeration only after choosing the extra routes</summary>

There are 16 mappings consistent with the four round trips. Each opposite pair can pick any of four moves for its first instruction and must negate it for the other. A single additional non-returning route leaves either two or four possibilities. Adding both [0, 0] and [0, 1] leaves one. The first fixes the movement for 0, the second then determines 1. The original tests fix their opposites.

Run this as `routes_check.py` beside `trajectories.py`. First test the two constant groups. Then use four nested choices, written as `product`, to list every table of favourite actions. For each mapping index it by the task IDs and insert the single-candidate axis the verifier expects.

```python
from itertools import product
import torch
import trajectories as lab

scores = torch.tensor([[1., 1.], [0., 0.]])
assert not lab.advantages(scores).any()
print((scores - scores.mean()) / scores.std(correction=0))

def survivors(tasks):
    valid = []
    for mapping in product(range(4), repeat=4):
        replies = torch.tensor(mapping)[tasks][:, None, :]
        end, _ = lab.verify(tasks, replies)
        if end.all():
            valid.append(mapping)
    return valid

print(len(survivors(lab.TRAIN)))
print({len(survivors(torch.cat([lab.TRAIN, row[None]]))) for row in lab.NEW})
extra = [[0, 0], [0, 1]]
lab.TRAIN = torch.cat([lab.TRAIN, torch.tensor(extra)])
lab.NEW = torch.tensor([pair for pair in lab.NEW.tolist() if pair not in extra])
print(survivors(lab.TRAIN))
for seed in (1, 2, 3):
    lab.train("end", seed)
```

Global normalisation gives +1 to both successes and −1 to both failures. The enumeration prints 16, the set containing 2 and 4, then `[(0, 1, 2, 3)]`. The final runs now have six training tasks, ten held out and 360 training groups. A failure to reach six correct endpoints means the search failed to find the unique fitting table. There is no longer a second perfect endpoint solution to blame. In one CPU run only seed 2 found it and passed all ten held-out routes. Seeds 1 and 3 each passed five training endpoints and one held-out route.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
check the final state and full sequence of each proposed solution
compare a verified teacher with two kinds of sampled feedback
normalise within each group and update the probability of sampled paths
score familiar instructions in combinations excluded from training
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import torch
from torch.nn import functional as F

MOVES = torch.tensor([-2, -1, 1, 2])
TRAIN = torch.tensor([[0, 3], [3, 0], [1, 2], [2, 1]])
NEW = torch.tensor([[i, j] for i in range(4) for j in range(4) if i + j != 3])


def verify(tasks, replies):
    assert replies.shape[-1] == 2 and ((0 <= replies) & (replies < 4)).all()
    wanted = MOVES[tasks].cumsum(-1)[:, None, :]
    actual = MOVES[replies].cumsum(-1)
    ok = actual == wanted
    return ok[..., -1].float(), ok.all(-1).float()


def advantages(scores):
    centred = scores - scores.mean(1, keepdim=True)
    return centred / scores.std(1, keepdim=True, correction=0).clamp_min(1e-6)


def train(mode, seed):
    torch.manual_seed(seed)
    table = torch.randn(4, 4).mul_(0.1).requires_grad_()
    opt = torch.optim.Adam([table], lr=0.12)
    active = 0
    for _ in range(60):
        logp = table[TRAIN].log_softmax(-1)
        if mode == "teacher":
            loss = F.nll_loss(logp.flatten(0, 1), TRAIN.flatten())
        else:
            policy = torch.distributions.Categorical(logits=logp)
            samples = policy.sample((16,))
            paths = samples.transpose(0, 1)
            end, steps = verify(TRAIN, paths)
            reward = end if mode == "end" else steps
            adv = advantages(reward)
            active += int((adv != 0).any(1).sum())
            log_prob = policy.log_prob(samples).sum(-1).T
            loss = -(adv * log_prob).mean()
        opt.zero_grad()
        loss.backward()
        opt.step()
    chosen = table.detach().argmax(-1)

    def count(tasks):
        end, steps = verify(tasks, chosen[tasks][:, None])
        return int(end.sum()), int(steps.sum())

    print(mode, seed, chosen.tolist(), count(TRAIN), count(NEW), active)


if __name__ == "__main__":
    torch.set_num_threads(1)
    candidate = torch.tensor([[[1, 2], [0, 3], [0, 0]]])
    end, steps = verify(TRAIN[:1], candidate)
    assert end.tolist() == [[1, 1, 0]] and steps.tolist() == [[0, 1, 0]]
    assert not advantages(torch.ones(2, 16)).any()
    for seed in (1, 2, 3):
        for mode in ("teacher", "end", "steps"):
            train(mode, seed)
```

</div>
</div>
