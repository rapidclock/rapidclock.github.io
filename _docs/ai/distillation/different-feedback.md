---
title: "Workshop: Examples, Preferences or Rewards?"
description: "Run one controlled update from each kind of feedback. Distinguish copying a teacher from optimising a task and diagnose a verifier that rewards the wrong answer."
kind: list
level: Advanced
time: 35 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/distillation/checking-the-working/
  - /ai/llms/base-model-to-assistant/
next:
  - /ai/distillation/verifying-trajectories/
papers:
  - rafailov-2023
---

An assistant can choose among three complete replies to a billing question. Its current chances are 50%, 30% and 20%. A teammate has a teacher, a preference file and a program that checks answers. They propose putting all three in a folder called “distillation data”. What should the training loop actually do with each record?

Use [feedback.py](/assets/labs/llm/feedback.py) with PyTorch. Treat each complete reply as a single action so that you can inspect every possible result. In a language model an action sequence may contain hundreds of token choices. We will come back to that complication.

## Read the evidence first

| Reply | Text | Task judge | Teacher probability |
| --- | --- | --- | ---: |
| A | Send to billing | Correct | 0.20 |
| B | Billing can help | Correct | 0.70 |
| C | Reset your password | Wrong | 0.10 |

The archive contains one demonstration, A. A human compared B with C and preferred B. They never saw A. The task judge checks the destination and gives one point to either correct reply.

Write the recommendation implied by each source. Does the preference say B is better than A? Does the teacher assign all its probability to correct replies? How much probability does the student already put on acceptable answers?

<details class="check" markdown="1">
<summary>Separate the four contracts</summary>

The demonstration gives one positive example. The distribution says how strongly the teacher prefers each option, including a 10% chance of a mistake. The pair only orders B above C. The judge gives A and B exactly the same value. The current student succeeds 80% of the time if it samples.

</details>

## Start each update from the same student

Make a fresh tensor of scores for each trial. The logs of 0.5, 0.3 and 0.2 give exactly those probabilities after softmax. Use one step of size one each time. The exercise measures direction and immediate effect. A common learning rate does not make four training procedures equally well tuned.

### Learn from one demonstration

The loss is the negative log probability of A. If an authorised teacher wrote A, this is sequence-level distillation. If a person wrote A, the identical code performs supervised imitation. You need the provenance to tell the two apart.

### Learn from teacher scores

Multiply each log probability by its teacher share and negate the sum. This time B receives the largest weight. It is possible to become a closer imitation of a teacher that is itself wrong on some replies. Always keep the task judge separate.

### Learn from one comparison

Start with a frozen reference policy, here the initial probabilities. For B and C measure how much their log probabilities have changed relative to that reference. Reward an increase for B relative to the change for C. The program uses the direct preference optimisation loss with coefficient one. At the start both relative values are zero, so the comparison loss is about 0.693.

A has no direct term in the comparison. Will its probability stay fixed? Remember that the three probabilities have to sum to one.

### Learn from outcomes

We can enumerate all three actions, so the expected reward is simply the sum of each probability times its reward. Minimise the negative of that sum. With millions of possible completions, a trainer often samples some of them, scores them and estimates an update. This exercise computes the exact expectation for our three choices.

<details class="check" markdown="1">
<summary>Compare the four branches in one function</summary>

```python
def step(signal: str, reward: torch.Tensor) -> torch.Tensor:
    # Three possible replies to the same question, one token each.
    initial = torch.tensor([0.5, 0.3, 0.2])
    z = initial.log().requires_grad_()
    logp = z.log_softmax(0)
    if signal == "example":
        loss = -logp[0]
    elif signal == "scores":
        q = torch.tensor([0.2, 0.7, 0.1])
        loss = -(q * logp).sum()
    elif signal == "pair":
        relative = logp - initial.log()
        loss = -F.logsigmoid(relative[1] - relative[2])
    elif signal == "reward":
        # Exact expectation of a categorical reward, enumerating every action.
        loss = -(logp.exp() * reward).sum()
    else:
        raise ValueError(signal)
    loss.backward()
    return (z.detach() - z.grad).softmax(0)
```

Check the minus signs. Gradient descent minimises the loss. A positive expected reward added directly as a loss would teach the student to avoid good outcomes.

</details>

## Predict and measure

Run `python feedback.py`. Each row begins from the original student. The last column adds the unrounded probabilities of A and B.

| Signal | A | B | C | Correct destination |
| --- | ---: | ---: | ---: | ---: |
| Initial | 0.500 | 0.300 | 0.200 | 0.800 |
| Demonstration | 0.681 | 0.184 | 0.135 | 0.865 |
| Teacher scores | 0.371 | 0.448 | 0.181 | 0.819 |
| Preference pair | 0.448 | 0.443 | 0.109 | 0.891 |
| Task reward | 0.531 | 0.306 | 0.164 | 0.836 |

The preference update changed A's probability because normalisation couples the options. The reward update favours A more in absolute terms, even though the judge gives A and B the same score. The update starts from unequal probabilities. Neither observation lets you infer a hidden preference label for A.

## Break the judge

Suppose the judge looks for the word “password” due to a copied test. It gives the wrong reply one point and both good ones zero. Its expected reward rises from 0.20 to about 0.242 after a step. What happens to the independent task score?

**Hint.** The three replies exhaust the outcomes. In this example the faulty judge and the independent judge give opposite labels on every reply.

<details class="check" markdown="1">
<summary>Check the sign with two controls</summary>

The true success rate falls from 0.80 to about 0.758. This is why [checking the working](/ai/distillation/checking-the-working/) includes deliberately wrong answers. Now pay one point for every reply. Expected reward is constant. The final assertion checks that the student stays put. A judge that always returns success cannot teach which action is better.

</details>

## Trace one update all the way to a decision

Which reply would a service that **always picks the largest probability** send after preference training? Does the higher sampling score tell you how many more customers it routes correctly?

**Hint.** Compare the largest two numbers in the preference row before rounding. To check how they got there, start with the original three scores. The comparison moves B's score up by 0.5 and C's down by 0.5 at the initial tie in relative changes. A's score stays fixed.

<details class="check" markdown="1">
<summary>Reconstruct the pair update independently</summary>

Save this as `decision.py` beside `feedback.py`. Run `python decision.py`.

```python
import torch
from feedback import step

start = torch.tensor([0.5, 0.3, 0.2])
judge = torch.tensor([1., 1., 0.])
expected = (start.log() + torch.tensor([0., 0.5, -0.5])).softmax(0)
actual = step("pair", judge)
torch.testing.assert_close(actual, expected)
for p in (start, actual):
    print("ABC"[int(p.argmax())], float(judge[p.argmax()]), float(p @ judge))
```

Both rows choose A and score one. The sampled success probabilities are 0.800 and about 0.891. Exponentiating the changed scores and dividing by their new sum changed A's share. It still narrowly beats B. The sampling improvement alone predicts no extra correct greedy decisions on this question. On a real evaluation set, count changed destinations under the actual serving rule and inspect examples that changed from correct to wrong.

</details>

## Decide what belongs in a larger pipeline

In [RLHF](/ai/llms/base-model-to-assistant/), human comparisons can train a reward model that scores new replies. Direct preference optimisation uses comparison pairs directly. With verifiable rewards, a program can supply outcomes instead. In a group-relative method such as GRPO, several completions for the same prompt provide a comparison group. If all receive the same reward there is no within-group ranking signal from those rewards. A real implementation must also handle reference policies, sampling, length and the scale of its update. This three-action exercise implements neither a full RLHF pipeline nor GRPO.

A useful combination is to generate candidate solutions, independently verify them and teach a cheaper model from accepted examples. The generator may have learnt through reinforcement learning. The student can still be trained by imitation. Record separately who generated the examples, which answers disappeared during filtering and what loss the student actually saw. The [archive exercise](/ai/distillation/auditing-a-corpus/) puts that distinction into practice.

{% include paper.html id="rafailov-2023" %}

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
fix a three-action policy and a separate task judge
start each trial from identical scores
take one step from a demonstration, distribution, comparison or outcome
score each student by total probability of correct replies
replace the judge by a wrong one and a constant one
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import torch
from torch.nn import functional as F


def step(signal: str, reward: torch.Tensor) -> torch.Tensor:
    # Three possible replies to the same question, one token each.
    initial = torch.tensor([0.5, 0.3, 0.2])
    z = initial.log().requires_grad_()
    logp = z.log_softmax(0)
    if signal == "example":
        loss = -logp[0]
    elif signal == "scores":
        q = torch.tensor([0.2, 0.7, 0.1])
        loss = -(q * logp).sum()
    elif signal == "pair":
        relative = logp - initial.log()
        loss = -F.logsigmoid(relative[1] - relative[2])
    elif signal == "reward":
        # Exact expectation of a categorical reward, enumerating every action.
        loss = -(logp.exp() * reward).sum()
    else:
        raise ValueError(signal)
    loss.backward()
    return (z.detach() - z.grad).softmax(0)


if __name__ == "__main__":
    torch.set_num_threads(1)
    for mode in ["example", "scores", "pair", "reward"]:
        p = step(mode, torch.tensor([1., 1., 0.]))
        print(mode, [round(float(x), 3) for x in p], round(float(p[:2].sum()), 3))
    faulty = step("reward", torch.tensor([0., 0., 1.]))
    print("faulty", faulty)
    assert float(faulty[2]) > 0.2
    flat = step("reward", torch.ones(3))
    torch.testing.assert_close(flat, torch.tensor([0.5, 0.3, 0.2]))
```

</div>
</div>
