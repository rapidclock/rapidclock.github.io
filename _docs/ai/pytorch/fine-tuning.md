---
title: "Fine-Tuning"
description: "Teach a finished network your own task with a few hundred examples: a new last layer, everything gently, or a thin correction with LoRA. With real runs on satellite pictures and a language model, all on a CPU."
level: Intermediate
time: 40 min
kind: guide
requires:
  python: [torch, sklearn]
prereqs:
  - /ai/pytorch/pretrained/
next:
  - /ai/pytorch/faster/
---

## Why it matters

You have 200 pictures and ten classes. A network trained from nothing on so few gets about half of them right. The same network, started from weights that have seen a million other photos, gets 86%. It takes half a minute on a CPU.

Fine-tuning is how most real projects are done. It is also easy to do it badly: one learning rate that is too large, and the network forgets in a few steps what somebody paid a fortune to teach it.

## The mental model

### Step 1: You start with something you can lose

With random weights there is nothing to break. A pretrained network is different. Large steps wipe out what it knows before it has learnt your task. So everything on this page is an answer to one question: **how do I change just enough?**

### Step 2: Three ways, from careful to bold

| Way | What moves | When |
| --- | --- | --- |
| **New last layer** | only the layer that you added | few examples, and your task is similar to the old one. Try this first |
| **Everything, gently** | all weights, the old ones with steps 10 to 100 times smaller | more examples, or your pictures look different |
| **LoRA** | a thin correction next to each large matrix | the model is so large that you can't store slopes for all of it |

### Step 3: The random part goes first

A new last layer starts out random. For the first few steps it sends nonsense slopes back into the good layers below. So train the new layer alone until it makes sense, and only then let the rest move.

## Two hundred satellite pictures

EuroSAT has pictures from space in ten classes: forest, river, motorway, houses and so on. We take only 20 of each.

```python
"""Two hundred satellite pictures, ten kinds of land. Three ways to train the same network."""
import copy
import sys
import time

import torch
import torch.nn.functional as F
from torch import nn
from torchvision.datasets import EuroSAT
from torchvision.models import ResNet18_Weights, resnet18

device = torch.accelerator.current_accelerator() if torch.accelerator.is_available() else torch.device("cpu")
prepare = ResNet18_Weights.DEFAULT.transforms(crop_size=128, resize_size=128)


def pictures(rows: list[int]) -> tuple[torch.Tensor, torch.Tensor]:
    return torch.stack([prepare(data[i][0]) for i in rows]), torch.tensor([data[i][1] for i in rows])


def train(model: nn.Module, groups: list[dict], x: torch.Tensor, y: torch.Tensor, epochs: int, keep_averages: bool = False) -> None:
    optimiser = torch.optim.AdamW(groups, weight_decay=0.01)
    for _ in range(epochs):
        model.train()
        if keep_averages:                               # batch normalisation stays as it was in the big training
            for layer in model.modules():
                if isinstance(layer, nn.BatchNorm2d):
                    layer.eval()
        for rows in torch.randperm(len(x)).split(32):
            batch = x[rows].to(device)
            if batch.dim() == 4 and torch.rand(()) < 0.5:
                batch = batch.flip(-1)                  # seen from above, left and right mean nothing
            loss = F.cross_entropy(model(batch), y[rows].to(device))
            optimiser.zero_grad()
            loss.backward()
            optimiser.step()


@torch.inference_mode()
def score(model: nn.Module, x: torch.Tensor, y: torch.Tensor) -> float:
    model.eval()
    return torch.cat([model(part.to(device)).argmax(dim=1).cpu() for part in x.split(100)]).eq(y).float().mean().item()


def report(name: str, right: float, started: float) -> None:
    print(f"{name:30} {right:4.0%} right   {time.perf_counter() - started:5.0f} s", flush=True)


data = EuroSAT("data", download=True)                   # 94 MB, 27,000 pictures of 64 x 64
torch.manual_seed(0)
order = torch.randperm(len(data)).tolist()
labels = torch.tensor(data.targets)
EACH = int(sys.argv[1]) if sys.argv[1:] else 20
few = [i for kind in range(10) for i in [j for j in order[:5000] if labels[j] == kind][:EACH]]
x, y = pictures(few)
test_x, test_y = pictures(order[5000:6000])
print("training pictures:", tuple(x.shape), " on", device)

# 1. From nothing.
started = time.perf_counter()
model = resnet18(num_classes=10).to(device)
train(model, [{"params": model.parameters(), "lr": 1e-3}], x, y, epochs=20)
report("from nothing", score(model, test_x, test_y), started)

# 2. Keep the network, train a new last layer. Its input never changes, so work it out once.
started = time.perf_counter()
pretrained = resnet18(weights=ResNet18_Weights.DEFAULT).to(device).eval()
pretrained.fc = nn.Identity()
with torch.no_grad():
    seen = pretrained(x.to(device))
    seen_test = torch.cat([pretrained(part.to(device)) for part in test_x.split(100)])
head = nn.Linear(512, 10).to(device)
train(head, [{"params": head.parameters(), "lr": 1e-2}], seen.cpu(), y, epochs=50)
report("a new last layer", score(head, seen_test.cpu(), test_y), started)

# 3. Then let everything move, the old layers a hundred times more slowly than the head.
started = time.perf_counter()
model = copy.deepcopy(pretrained)
model.fc = copy.deepcopy(head)
body = [p for name, p in model.named_parameters() if not name.startswith("fc.")]
train(model, [{"params": body, "lr": 1e-4}, {"params": model.fc.parameters(), "lr": 1e-3}], x, y, epochs=10, keep_averages=True)
report("then everything, gently", score(model, test_x, test_y), started)
```

```text
training pictures: (200, 3, 128, 128)  on cpu
from nothing                    50% right      45 s
a new last layer                85% right       4 s
then everything, gently         86% right      23 s
```

The jump comes from the pretrained weights. A new last layer gets nearly all of it, in a few seconds, because of a trick: if the body doesn't change, its output for a picture doesn't change either. So send each picture through it **once**, keep the 512 numbers, and train on those.

Letting everything move adds one point here, and luck alone can do that. With 100 pictures of each kind (`python satellites.py 100`), the same three runs give 61%, 89% and **93%**. That is the pattern: the more examples you have, the more of the network you can let go.

You can do all of this without a GPU, but this is where one starts to pay. The same program on three devices:

| | server CPU, 4 cores | M1 Max, CPU | M1 Max, GPU |
| --- | --- | --- | --- |
| 200 pictures, from nothing | 45 s | 37 s | 7 s |
| 200 pictures, new last layer | 4 s | 3 s | 2 s |
| 200 pictures, everything | 23 s | 19 s | 2 s |
| 1,000 pictures, from nothing | 204 s | not tried | 21 s |
| 1,000 pictures, everything | 104 s | not tried | 10 s |

The percentages differ a little from device to device, because each of them draws other random numbers. "From nothing" varies the most: 46 to 51% with 200 pictures. The order of the three never changed.

Two details in the third part are there for a reason. We tried it without them on the same 200 pictures, and it was **worse** than the new last layer alone: 74 to 82%, depending on the learning rate.

- **`keep_averages`**. Batch normalisation keeps averages from the million photos. In `train` mode it would use those of your 32 pictures, and replace the good ones bit by bit.
- **Flipped pictures.** A forest seen in a mirror is a forest. With 200 examples each bit of variety counts.

And the two learning rates sit in one optimiser. You hand it a list of groups, each with a rate of its own.

## When the world changes

Fine-tuning isn't only for new tasks. Say your digit reader works well, and then somebody buys a cheaper camera with noisy pictures. You have five new labels for each digit.

```python
"""The model works. Then a cheaper camera arrives, and there are only five new labels for each digit."""
import copy

import torch
import torch.nn.functional as F
from sklearn.datasets import load_digits
from torch import nn


def new_network() -> nn.Sequential:
    body = nn.Sequential(nn.Conv2d(1, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
                         nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(), nn.Flatten(), nn.Linear(1024, 64), nn.ReLU())
    return nn.Sequential(body, nn.Linear(64, 10))


def train(model: nn.Module, rate: float, x: torch.Tensor, y: torch.Tensor, steps: int) -> None:
    optimiser = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=rate)
    for _ in range(steps):
        rows = torch.randint(len(x), (min(64, len(x)),))
        loss = F.cross_entropy(model(x[rows]), y[rows])
        optimiser.zero_grad()
        loss.backward()
        optimiser.step()


def right(model: nn.Module, x: torch.Tensor, y: torch.Tensor) -> float:
    with torch.inference_mode():
        return (model(x).argmax(dim=1) == y).float().mean().item()


if __name__ == "__main__":
    torch.manual_seed(0)
    digits = load_digits()
    x, y = torch.tensor(digits.images, dtype=torch.float32)[:, None] / 16, torch.tensor(digits.target)
    old = new_network()
    train(old, 2e-3, x[:1000], y[:1000], steps=400)
    x, y = x[1000:], y[1000:]
    print(f"old camera: {right(old, x, y):.0%}")
    x = x + 0.4 * torch.randn_like(x)                           # the cheaper camera
    print(f"new camera: {right(old, x, y):.0%}")

    ways = {"a new network": 2e-3, "last layer only": 1e-2, "all, gently": 3e-4, "all, too fast": 3e-2}
    score = dict.fromkeys(ways, 0.0)
    for seed in range(5):                                       # one lucky draw of labels proves nothing
        torch.manual_seed(seed)
        mixed = torch.randperm(len(y))
        few = torch.cat([mixed[y[mixed] == digit][:5] for digit in range(10)])
        rest = mixed[~torch.isin(mixed, few)]
        for way, rate in ways.items():
            model = new_network() if way == "a new network" else copy.deepcopy(old)
            if way == "last layer only":
                model[0].requires_grad_(False)
            train(model, rate, x[few], y[few], steps=100)
            score[way] += right(model, x[rest], y[rest]) / 5
    for way, share in score.items():
        print(f"  {way:15} {share:4.0%}")
```

```text
old camera: 95%
new camera: 66%
  a new network    58%
  last layer only  63%
  all, gently      71%
  all, too fast    38%
```

The old network lost almost thirty points overnight. Starting again with 50 examples is worse than leaving it alone. A new last layer doesn't help either, because the problem isn't at the end. The first layers have to learn to see through the noise. Everything, gently, wins. And the last line is the same method with a rate that is a hundred times larger.

So look at **where** your data differs. New question about the same kind of picture: change the end. New kind of picture: everything has to move.

## LoRA: a thin correction

A language model has matrices with millions of numbers each. Full fine-tuning needs the weights, a slope for each, and two notes from AdamW for each: four times the memory. LoRA leaves the matrix `W` alone and learns two thin ones next to it, `A` and `B`. It calculates with `W + B @ A`.

You can build it in a few lines, because PyTorch lets you hang a calculation in front of any weight:

```python
"""LoRA in one class: leave the big matrix alone, and learn a thin correction beside it."""
import torch
from torch import nn
from torch.nn.utils import parametrize


class LowRank(nn.Module):
    """Turns a frozen weight W into W + B @ A, where A and B are thin."""
    def __init__(self, weight: torch.Tensor, rank: int) -> None:
        super().__init__()
        self.A = nn.Parameter(torch.randn(rank, weight.shape[1]) / rank)
        self.B = nn.Parameter(torch.zeros(weight.shape[0], rank))       # zero: nothing changes at first

    def forward(self, weight: torch.Tensor) -> torch.Tensor:
        return weight + self.B @ self.A


def add_lora(model: nn.Module, rank: int) -> None:
    model.requires_grad_(False)
    for layer in [m for m in model.modules() if isinstance(m, nn.Linear)]:
        parametrize.register_parametrization(layer, "weight", LowRank(layer.weight, rank))


if __name__ == "__main__":
    torch.manual_seed(0)
    model = nn.Sequential(nn.Linear(512, 1024), nn.ReLU(), nn.Linear(1024, 512))
    x = torch.randn(256, 512)
    before = model(x).detach()
    wanted = before + x @ (torch.randn(512, 2) @ torch.randn(2, 512)) / 30     # the new task: a small, simple change

    add_lora(model, rank=4)
    print("unchanged at the start:", torch.allclose(model(x), before, atol=1e-5))
    learned = [p for p in model.parameters() if p.requires_grad]
    print(f"learned: {sum(p.numel() for p in learned):,} of {sum(p.numel() for p in model.parameters()):,} numbers")

    optimiser = torch.optim.AdamW(learned, lr=1e-2)
    for step in range(301):
        loss = nn.functional.mse_loss(model(x), wanted)
        optimiser.zero_grad()
        loss.backward()
        optimiser.step()
        if step % 100 == 0:
            print(f"step {step:3}: loss {loss.item():.4f}")

    after = model(x).detach()
    for layer in (model[0], model[2]):
        parametrize.remove_parametrizations(layer, "weight")            # writes W + B @ A into the weight
    print("merged, same answers:", torch.allclose(model(x), after, atol=1e-5), "  names:", list(model.state_dict()))
```

```text
unchanged at the start: True
learned: 12,288 of 1,062,400 numbers
step   0: loss 1.1176
step 100: loss 0.0068
step 200: loss 0.0027
step 300: loss 0.0013
merged, same answers: True   names: ['0.bias', '0.weight', '2.bias', '2.weight']
```

It learnt with 1.2% of the numbers. That works because fine-tuning is usually a **small, simple** change, and a thin matrix can hold it. `B` starts at zero, so at first nothing is different. At the end you can add the correction to `W`, and the model is as fast as before. Or keep it separate: a file of a few megabytes for each customer, and one large model for all of them. [Fine-tuning and LoRA](/ai/llms/fine-tuning-and-lora/) has the theory.

## A language model that fills in a form

For real models, use the `peft` library. Here is the task: a sentence such as "kill the fan in the kitchen" should become exact JSON that a program can use. The small model from the last page talks instead of doing it.

```python
"""Teach a small language model to answer in one fixed format, with LoRA from the peft library."""
import json
import random
import sys
import time

import torch
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM, AutoTokenizer

NAME = "HuggingFaceTB/SmolLM2-135M-Instruct"            # 270 MB, Apache 2.0
device = torch.accelerator.current_accelerator() if torch.accelerator.is_available() else torch.device("cpu")

THINGS, ROOMS = ["lights", "heating", "blinds", "fan"], ["kitchen", "bedroom", "hall", "office", "bathroom", "garage"]
SAY = {"on": ["switch on the {t} in the {r}", "{r} {t} on please", "could you turn the {t} on in the {r}?"],
       "off": ["switch off the {t} in the {r}", "{r} {t} off please", "I don't need the {t} in the {r} any more"]}
NEW = {"on": "please get the {t} going in the {r}", "off": "kill the {t} in the {r}"}      # never seen in training


def example(phrases: dict, draw: random.Random) -> tuple[str, str]:
    to, thing, room = draw.choice(["on", "off"]), draw.choice(THINGS), draw.choice(ROOMS)
    says = phrases[to] if isinstance(phrases[to], str) else draw.choice(phrases[to])
    return says.format(t=thing, r=room), json.dumps({"thing": thing, "room": room, "set": to})


def prompt(request: str) -> str:
    return tokenizer.apply_chat_template([{"role": "user", "content": request}], tokenize=False, add_generation_prompt=True)


def batch(pairs: list[tuple[str, str]]) -> dict[str, torch.Tensor]:
    """Input ids, and labels that count only the answer."""
    rows = []
    for request, answer in pairs:
        start = tokenizer(prompt(request))["input_ids"]
        end = tokenizer(answer + "<|im_end|>")["input_ids"]
        rows.append((start + end, [-100] * len(start) + end))
    longest = max(len(ids) for ids, _ in rows)
    return {"input_ids": torch.tensor([ids + [tokenizer.pad_token_id] * (longest - len(ids)) for ids, _ in rows], device=device),
            "attention_mask": torch.tensor([[1] * len(ids) + [0] * (longest - len(ids)) for ids, _ in rows], device=device),
            "labels": torch.tensor([labels + [-100] * (longest - len(labels)) for _, labels in rows], device=device)}


@torch.inference_mode()
def ask(request: str) -> str:
    model.eval()
    ids = tokenizer(prompt(request), return_tensors="pt").to(device)
    out = model.generate(**ids, max_new_tokens=40, do_sample=False)
    return tokenizer.decode(out[0, ids["input_ids"].shape[1]:], skip_special_tokens=True).strip()


tokenizer = AutoTokenizer.from_pretrained(NAME)
model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).to(device)
draw = random.Random(0)
tests = [example(NEW, draw) for _ in range(40)]
print("before:", ask(tests[0][0])[:150].replace("\n", " "))

torch.manual_seed(0)                                    # LoRA starts with random numbers
model = get_peft_model(model, LoraConfig(r=8, lora_alpha=16, target_modules=["q_proj", "v_proj"], task_type="CAUSAL_LM"))
model.print_trainable_parameters()
optimiser = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=2e-3)
started = time.perf_counter()
model.train()
for step in range(1, 41):
    loss = model(**batch([example(SAY, draw) for _ in range(8)])).loss      # the model works out the loss itself
    optimiser.zero_grad()
    loss.backward()
    optimiser.step()
    if step in (1, 10, 20, 40):
        print(f"step {step:2}  loss {loss.item():.3f}  {time.perf_counter() - started:.0f} s on {device}", flush=True)

print("asked: ", tests[0][0])
print("after: ", ask(tests[0][0]))
print("right on new phrases:", sum(ask(request) == answer for request, answer in tests), "of", len(tests))
model.save_pretrained("smart-home")                     # the adapter only
```

```text
before: "Kill the fan in the kitchen. I'm not sure what you're talking about. Can you please explain what you mean?
trainable params: 460,800 || all params: 134,975,808 || trainable%: 0.3414
step  1  loss 2.921  1 s on cpu
step 10  loss 0.075  9 s on cpu
step 20  loss 0.006  19 s on cpu
step 40  loss 0.001  39 s on cpu
asked:  kill the fan in the kitchen
after:  {"thing": "fan", "room": "kitchen", "set": "off"}
right on new phrases: 40 of 40
```

Forty steps with eight sentences each, and it answers all 40 test sentences correctly, although it had never seen their wording. It has learnt a **form**, not new knowledge, and that is what fine-tuning is good at.

How sure is that? LoRA starts with random numbers, so luck has a say. We ran this six times on a Mac without fixing the seed. Five runs got 39 or 40 right. One got 23, and wrote `"set": "kill"`. Its loss was 0.001, just like that of the others. So the loss on sentences that it knows can't warn you. **Only new wording can.** The usual cure is more ways of saying the same thing in the training sentences.

(On the GPU of the M1 Max, the forty steps took 5 seconds. On its CPU they took 17.)

The line that matters most is in `batch`: the labels for the question are `-100`. Only the answer counts. Otherwise the model would learn to write requests as well.

Before you fine-tune a language model at all, try a good prompt with three examples, and a larger model. For facts that change, use [retrieval](/ai/llms/retrieval-augmented-generation/). Fine-tuning pays if you need the same form thousands of times, from a small and cheap model.

## Mistakes that bite

- **The learning rate of a fresh network.** 1e-3 for everything is the classic. For old layers start with 1e-5 to 1e-4.
- **The optimiser made before the new layer.** Then it doesn't hold the new weights. First change the model, then make the optimiser.
- **`requires_grad_(False)`, but batch normalisation keeps going.** Freezing stops the slopes. The averages are updated in `train` mode anyway. Call `eval()` on those layers, **after** each `model.train()`.
- **"Inference tensors cannot be saved for backward."** You made the features in `inference_mode` and want to train on them. Use `no_grad` for that, as the program above does.
- **One lucky draw.** With 20 pictures per class, another 20 give a result that differs by a few percent. The digit program averages over five draws for that reason.
- **Nobody checks what got lost.** A fine-tuned chat model may do the new task perfectly and have become worse at everything else, including its manners. Test the old skills too.

## Your turn

You have 300 photos of a machine part, half of them with a crack. The photos are grey and very close up. A colleague suggests freezing a pretrained network and training a new last layer. What do you expect, and how do you proceed?

<details class="check">
<summary>An answer</summary>
<p>Start with exactly that. It takes minutes, and it gives you a number to beat. But close-up metal doesn't look like the photos the network knows, so the features may miss fine cracks, much like the noisy camera above. Then let everything move, gently, with flips and small rotations, and batch normalisation kept in <code>eval</code>. Keep 60 photos aside, and make sure that photos of the same part never land on both sides. And don't shrink the photos too much: at 224 pixels a hairline crack may simply be gone.</p>
</details>

## Check yourself

<details class="check">
<summary>Why can you calculate the features only once for a new last layer, but not when everything moves?</summary>
<p>If the body is frozen, a picture always gives the same 512 numbers. As soon as its weights change, the numbers change with every step. Flipped pictures break the trick too, because each version needs its own row.</p>
</details>

<details class="check">
<summary>A matrix has 4,096 by 4,096 numbers. How many does LoRA with rank 8 learn for it?</summary>
<p>8 × 4,096 for A and 4,096 × 8 for B: 65,536 instead of 16.8 million, about 0.4%.</p>
</details>

<details class="check">
<summary>Why does B start at zero and A doesn't?</summary>
<p>With B = 0 the correction is zero, so the model starts exactly as it was. If both were zero, neither would ever get a slope: the slope of A is multiplied by B, and the slope of B by A.</p>
</details>

<details class="check">
<summary>After fine-tuning, your model answers in perfect JSON, but the values are often wrong. What do you conclude?</summary>
<p>It learnt the form quickly, because that is easy. Whether the values are right depends on how well it understands the request. More varied examples may help, or a larger model. Measure both separately: how often the JSON can be read, and how often the content is right.</p>
</details>
