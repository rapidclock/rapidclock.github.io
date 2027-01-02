---
title: "Images at Scale"
description: "Your small generator works. Now make it large, sharp, liked and fast. Plan what a run costs, grow the pictures in stages, tune on what people choose without ruining the model, and serve it in about a second."
level: Advanced
time: 26 min
requires:
  python: [torch]
prereqs:
  - /ai/images/build-an-image-generator/
  - /ai/llms/base-model-to-assistant/
next:
  - /ai/multimodal/images-and-text/
papers:
  - esser-2024
  - wallace-2023
---

## The problem

Your generator draws 32-pixel garments. Your company wants 1024-pixel product scenes, from a sentence, in a second, and they should look *good*.

Everything you built stays the same: autoencoder, text encoder, flow transformer, guidance. But between the small model and the product lie four walls. **It costs too much, it falls apart at high resolution, people don't like the look, and it is too slow.**

This page takes them one at a time.

## Building the idea

### Step 1: Know the bill before you start

A transformer does about two operations per weight for each token it reads, and training costs about three times as much as reading, since the backward pass is twice the forward one ([GPT-1, 2 and 3](/ai/llms/gpt-1-2-3/) covers scaling). So:

```text
operations = 6 × weights × tokens per picture × pictures seen
```

The only new part is *tokens per picture*. An autoencoder that shrinks 8 times and patches of 2 give one token for 16 × 16 pixels:

```text
a model of 6 billion weights, 1 billion training pictures
side    tokens    GPU hours    seconds to draw (50 steps, guided)
 256       256        7,396         0.9
 512     1,024       29,583         3.5
1024     4,096      118,330        14.2
2048    16,384      473,321        56.8
1024, 8 steps, no guidance: 1.14 seconds
```

**Twice the side is four times the bill.** That one line shapes how everybody trains. (Attention grows faster still, sixteenfold, and is a small part of the bill until pictures get very large.)

For comparison, the 6-billion-weight Z-Image model reports 314,000 GPU hours in all, about $630,000 at $2 an hour. Its first stage alone, at 256 pixels, took 147,500. Our table gives 7,400 hours for a billion pictures, so they paid for many billions of looks, plus everything our estimate leaves out: encoding text, reading data, runs that failed.

### Step 2: Learn at 256, finish at 1024

What does a model learn from a picture at 1024 that it can't learn at 256? Fur, print, skin. What can it learn at 256? What a cat is, what "on top of" means, which words go with which things. Nearly everything the caption mentions.

So spend the bulk of the pictures at 256, where they are 16 times cheaper, then go up:

| Stage | Pictures | Learns |
| --- | --- | --- |
| 1. 256 pixels, one shape | most | words, things, layout |
| 2. 512 to 1024, all [shapes](/ai/images/image-training-data/) | fewer, sharper | detail, text, composition |
| 3. Hand-picked | thousands to a few million | one good look, instructions |
| 4. Tuning on preferences | choices, not pictures | what people like |
| 5. Distillation | made by the model itself | drawing in few steps |

Going up is easy for a transformer. More patches make a longer sequence, and no layer cares how long it is. Only the places must be stretched to cover the bigger grid. In our project that is the table `place`, with one row for each of the 8 × 8 patches. A picture of 64 pixels stops that program, until you enlarge the table to 16 × 16 as if it were a picture.

### Step 3: Big pictures hide less

And yet models trained at 256 make a typical mistake at 1024: two heads, a horizon that breaks in the middle. The layout goes wrong.

Take a picture that is dark on the left and light on the right, and add noise until nine tenths of the mixture is noise. At 32 pixels the two halves are gone. At 128 pixels the *same* noise level still shows them faintly, because your eye averages over sixteen times as many pixels, and noise averages away ([Spread and Estimates](/ai/math/spread-and-estimates/)):

```text
how clearly the layout shows, at noise level t
   t    32 pixels   128 pixels   128 pixels, shifted by 4
 0.50         12           44             12
 0.80          3           12              3
 0.90          1            5              1
 0.97          0            1              0
```

At noise level 0.9 the small picture gives a clarity of 1 (a guess), the large one 5 (obvious).

So with the old noise levels, a large picture hardly ever makes the network *decide* a layout from nothing. If you draw the levels evenly, the clarity is below 1 in 8 of 100 draws at 32 pixels, and in 2 of 100 at 128. In nearly all others the network can peek. When it then has to start from pure noise, it has little practice.

The repair is one line. Move all noise levels towards 1:

```text
t_new = s · t / (1 + (s − 1) · t)
```

With 4 times the side, take s = 4. Look at the last column: exactly the clarity of the small picture. This **timestep shift** is used in training and in sampling, and most current models have it. If your large pictures have broken layouts, look here first.

### Step 4: Teach it what people like

A model trained on everything draws everything: also flat light, clutter and bad framing. It is *average* because the data is. First fine-tune on a small, hand-picked, balanced set. Then ask people.

You know the method from [From Base Model to Assistant](/ai/llms/base-model-to-assistant/). Draw two pictures for one prompt, let someone choose, and push the model towards the chosen one with **DPO**. For a language model, "towards" means a higher probability. A diffusion model has no probability you can easily read off. It has something as good: *its error*. A model that guesses the noise of a picture well finds that picture likely. So:

> Become better than your old self at denoising the chosen picture, by more than at denoising the rejected one.

Try it on the ring of eight clusters. Our "people" like pictures further to the right. `hold` says how tightly the new model is tied to the old one:

```text
              liked (average)   real pictures   clusters used, of 8
before                   0.13             96%             8
hold 5.0                 0.28             96%             8
hold 2.0                 0.58             87%             7
hold 0.5                 1.58             70%             4
hold 0.1                 2.63              2%             0
```

Read downwards. With a firm hold, the average moves a little towards what people like, and all eight clusters live. With hold 0.5 the score is much better, and half the kinds of picture are gone. With 0.1 it has the best score of all, and **hardly one real picture**: the model ran off to the right, past everything that exists.

This is the danger of every form of preference tuning. The score is a stand-in for what you want, and a strong enough push finds the place where the two part. In image models it has a look: glossy skin, orange light, the same face each time. Watch variety and realism ([Judging Image Models](/ai/images/evaluating-image-models/)) *while* the score rises, and stop early.

The stronger variant replaces people with a **reward model**, trained on their choices, and lets the generator practise against it with reinforcement learning ([Reasoning Models](/ai/frontier/reasoning-models/)). It can reward checkable things, such as "three cups, as asked", or readable text. It finds holes faster too.

### Step 5: Make it fast

The table in Step 1 says 14 seconds for one large picture. Three levers, multiplied together:

1. **Fewer steps.** [Distil](/ai/images/flow-matching/) the finished model: from 50 steps to between 4 and 8.
2. **No guidance.** Guidance runs the network twice. The student learns the guided answer directly.
3. **Smaller numbers.** [16, 8 or 4 bits](/ai/frontier/efficient-inference/) per weight, so that the model fits a normal graphics card.

The first two alone bring 14 seconds to 1.1. Z-Image-Turbo does this with 8 steps, and fits in under 16 GB.

Then the usual serving craft. Collect requests of the same size into a batch. Encode the prompt once. Keep the autoencoder off the main card, or decode in tiles, because at 2048 pixels the *decoder* can be what runs out of memory.

### Step 6: The rest of the product

A model is not yet a product. Around it stand:

- a **prompt rewriter**: a language model that turns "cat hat" into the long description the generator was trained on;
- **checks before and after**: the prompt, then the picture, plus a mark saying that it is generated ([Safe Image Generation](/ai/safety/safe-image-generation/));
- **editing**: users rarely want a new picture. They want *this one*, with the lamp gone;
- **a fixed sheet** of prompts and seeds, run on each new version before anyone sees it.

## What people get wrong

- **"Train at the final resolution from the start."** You pay sixteen times as much to learn what a cat is.
- **"High resolution is about detail."** The loud failures are in the *layout*, and the cause is the noise level.
- **"The reward went up, so ship it."** Look at the last row of the table again.
- **"A distilled model is a good base for fine-tuning."** Few-step students are brittle. Fine-tune the full model, then distil. A small LoRA you train on the full model too, and then try it on the fast one before you pay for a new distillation.
- **"We need our own model."** Usually you need a LoRA on an open one, if its licence allows your use. Train from nothing only if the data, the licence or the domain forces you.

## Try it yourself

{% include viz.html type="image-budget" %}

Plan a run. The bars show the GPU hours of each stage, and the picture on the right one step of drawing.

1. Start with everything at 1024. Read the bill. (237,000 GPU hours for 2 billion pictures, nearly half a million dollars at $2 an hour.)
2. Move **Pictures at 256** up and **Pictures at 1024** down, keeping the total. How far can the bill fall? (To a sixteenth, 15,000 hours, if no picture is large. But then nothing has taught the model fur. With a tenth of the pictures at 1024 it is 37,000, and two thirds of that go to the tenth.)
3. Double the **Weights**. Now find a change that wins the time per picture back without touching the size. (Half the steps, or guidance built in: 28 seconds become 14 again. Both, with 8 steps, give 2.3. The bill for the training stays doubled.)

## Getting the data ready

- **Stage 1 wants breadth**, even at modest quality. Stage 2 drops everything that would need enlarging. Stage 3 is chosen by hand and balanced by subject. Without the balance the model forgets rare things while it learns to be pretty.
- **Preference pairs**: same prompt, different seeds, both from *your* model, shown in random order. Ask one question. Record who answered.
- **Prompts for distillation** should look like what users type after rewriting.

## Build it by hand

You will write a cost planner, measure why large pictures need more noise, and tune a small model on simulated choices until it breaks. About 110 lines, 40 seconds.

### Build 1: The bill

```python
import copy

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

def tokens(side, shrink=8, patch=2):
    """A square picture as latent patches."""
    return (side // shrink // patch) ** 2

def gpu_hours(weights, pictures, side, speed=989e12, used=0.35):
    """Six operations per weight and token: two for the way forward, four for the way back.
    speed: what one H100 can do in 16-bit, by its data sheet. used: the share a real run gets out of it."""
    return 6 * weights * pictures * tokens(side) / (speed * used) / 3600

def seconds_to_draw(weights, side, steps, guided=True, speed=989e12, used=0.35):
    return 2 * weights * tokens(side) * steps * (2 if guided else 1) / (speed * used)
```

`speed` is the figure from the data sheet, and nobody gets that much out of a card. `used` is our guess of the share you do get. Replace it by your own measurement as soon as you have one. Now print the table from Step 1:

```python
print("a model of 6 billion weights, 1 billion training pictures")
print("side    tokens    GPU hours    seconds to draw (50 steps, guided)")
for side in (256, 512, 1024, 2048):
    print(f"{side:4d}{tokens(side):10,d}{gpu_hours(6e9, 1e9, side):13,.0f}{seconds_to_draw(6e9, side, 50):12.1f}")
print(f"1024, 8 steps, no guidance: {seconds_to_draw(6e9, 1024, 8, guided=False):.2f} seconds")
```

### Build 2: See the layout through the noise

```python
def visible(size, t, rng, tries=40):
    """How well can you still see the layout (a dark half and a light half) of a noisy size x size picture?
    Look at the average of each quarter of the picture, and compare the difference with the wobble of the noise."""
    layout = np.where(np.arange(size) < size // 2, -0.5, 0.5) * np.ones((size, 1))
    gaps = []
    for _ in range(tries):
        x = (1 - t) * layout + t * rng.normal(0, 1, (size, size))
        gaps.append(x[:size // 2, size // 2:].mean() - x[:size // 2, :size // 2].mean())
    return np.mean(gaps) / np.std(gaps)

def shift(t, s):
    """Move noise levels towards 1. s = 1 leaves them alone."""
    return s * t / (1 + (s - 1) * t)
```

And the table from Step 3:

```python
rng = np.random.default_rng(0)
print("\nhow clearly the layout shows, at noise level t")
print("   t    32 pixels   128 pixels   128 pixels, shifted by 4")
for t in (0.5, 0.8, 0.9, 0.97):
    print(f"{t:5.2f}{visible(32, t, rng):11.0f}{visible(128, t, rng):13.0f}{visible(128, shift(t, 4), rng):15.0f}")
```

### Build 3: A base model

```python
class Velocity(nn.Module):
    def __init__(self, width=96):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(2 + 16, width), nn.SiLU(), nn.Linear(width, width), nn.SiLU(),
                                 nn.Linear(width, width), nn.SiLU(), nn.Linear(width, 2))

    def forward(self, x, t):
        angle = t[:, None] * 2 ** torch.arange(8) * np.pi / 2
        return self.net(torch.cat([x, angle.sin(), angle.cos()], 1))

def ring(n, gen):
    angle = torch.randint(0, 8, (n,), generator=gen) * np.pi / 4
    return 2 * torch.stack([angle.cos(), angle.sin()], 1) + 0.1 * torch.randn(n, 2, generator=gen)

def error(model, clean, noise, t):
    """The usual flow-matching error, one number per picture."""
    x = (1 - t[:, None]) * clean + t[:, None] * noise
    return ((model(x, t) - (noise - clean)) ** 2).sum(1)

def pretrain(gen, steps=3000):
    model = Velocity()
    opt = torch.optim.Adam(model.parameters(), lr=2e-3)
    for _ in range(steps):
        loss = error(model, ring(256, gen), torch.randn(256, 2, generator=gen), torch.rand(256, generator=gen)).mean()
        opt.zero_grad()
        loss.backward()
        opt.step()
    return model

@torch.no_grad()
def draw(model, n, gen, steps=30):
    x = torch.randn(n, 2, generator=gen)
    for i in range(steps):
        x = x - model(x, torch.full((n,), 1 - i / steps)) / steps
    return x
```

The ring and the flow-matching loss from [Flow Matching](/ai/images/flow-matching/), with the error kept per picture.

### Build 4: Choices and tuning

```python
def choices(model, n, gen):
    """Draw two pictures, show both, note which one people like. Our people like pictures to the right, more or less."""
    a, b = draw(model, n, gen), draw(model, n, gen)
    a_wins = (torch.rand(n, generator=gen) < torch.sigmoid(1.5 * (a[:, 0] - b[:, 0])))[:, None]
    return torch.where(a_wins, a, b), torch.where(a_wins, b, a)

def tune(base, hold, gen, steps=300):
    """Get better at the chosen pictures than the old model was, and worse at the rejected ones.
    A large `hold` is satisfied by a small change. A small one keeps pushing."""
    model, old = copy.deepcopy(base), base
    liked, disliked = choices(base, 4000, gen)
    opt = torch.optim.Adam(model.parameters(), lr=5e-4)
    for _ in range(steps):
        i = torch.randint(0, 4000, (256,), generator=gen)
        noise, t = torch.randn(256, 2, generator=gen), torch.rand(256, generator=gen)
        with torch.no_grad():
            before = error(old, liked[i], noise, t) - error(old, disliked[i], noise, t)
        now = error(model, liked[i], noise, t) - error(model, disliked[i], noise, t)
        loss = -F.logsigmoid(-hold * (now - before)).mean()
        opt.zero_grad()
        loss.backward()
        opt.step()
    return model

def report(model, gen):
    x = draw(model, 2000, gen)
    angle = torch.arange(8) * np.pi / 4
    gap, which = torch.cdist(x, 2 * torch.stack([angle.cos(), angle.sin()], 1)).min(1)
    real = gap < 0.4
    used = (torch.bincount(which[real], minlength=8) > 50).sum()
    return x[:, 0].mean(), 100 * real.float().mean(), used
```

`before` and `now` use the *same* noise for both pictures and for both models. Otherwise the difference would be mostly luck.

### Build 5: The table

```python
torch.manual_seed(0)
gen = torch.Generator().manual_seed(1)
base = pretrain(gen)
print("\n              liked (average)   real pictures   clusters used, of 8")
for name, model in [("before", base)] + [(f"hold {h}", tune(base, h, gen)) for h in (5.0, 2.0, 0.5, 0.1)]:
    score, real, used = report(model, torch.Generator().manual_seed(2))
    print(f"{name:12}{score:17.2f}{real:15.0f}%{used:14d}")
```

### Check it

```text
a model of 6 billion weights, 1 billion training pictures
side    tokens    GPU hours    seconds to draw (50 steps, guided)
 256       256        7,396         0.9
 512     1,024       29,583         3.5
1024     4,096      118,330        14.2
2048    16,384      473,321        56.8
1024, 8 steps, no guidance: 1.14 seconds

how clearly the layout shows, at noise level t
   t    32 pixels   128 pixels   128 pixels, shifted by 4
 0.50         12           44             12
 0.80          3           12              3
 0.90          1            5              1
 0.97          0            1              0

              liked (average)   real pictures   clusters used, of 8
before                   0.13             96%             8
hold 5.0                 0.28             96%             8
hold 2.0                 0.58             87%             7
hold 0.5                 1.58             70%             4
hold 0.1                 2.63              2%             0
```

- The shifted column must match the 32-pixel column.
- Before tuning: average near 0, nearly all pictures real, eight clusters.
- With three other seeds, hold 2.0 kept all eight clusters, hold 0.5 left three to five, and hold 0.1 one at most.

**Break it on purpose.** Tune on the winners only, as if they were ordinary training pictures: no loser, no old self. In `tune`, the loss becomes `loss = error(model, liked[i], noise, t).mean()`.

```text
hold 5.0                 0.82             95%             8
hold 2.0                 0.85             95%             8
hold 0.5                 0.92             95%             8
hold 0.1                 0.91             95%             8
```

Not broken at all. The score rises to about 0.9, 95% of the pictures stay real, and all eight clusters live. `hold` no longer does anything. That is plain fine-tuning on good pictures (stage 3), and here it beats a careful DPO. But it ends where the winners are: more training will not take it past their average. (That is 0.78 here. With ten times the steps the score comes back from 0.91 to 0.83.) The contrast with the rejected picture lets DPO go further, and lets it leave the real pictures behind. **Try the simple thing first.** But it works only while the winners are better than what your model draws anyway. In the Diffusion-DPO paper below, the winners came from older models. Training on them alone made SDXL worse, and DPO on the same pairs made it better.

### Take it further

1. After tuning with hold 0.5, tune again on fresh choices *from the tuned model*. What happens to the clusters in three rounds? (They die. Three or four are left after one round and at most one after three, while the score climbs from 1.6 to 2.7. Each round holds on to the model of the round before, so nobody remembers the real pictures. Three rounds of winners only end at 1.6 to 1.7, with 93% real, but they too keep only three or four clusters.)
2. Add a tenth of the ordinary loss, on a batch of ring pictures, to each tuning step. How low can `hold` go now? (As low as you like. With 0.1, which ruined the model before, 94% or more stay real, all eight clusters live, and the score is between 0.6 and 0.7. At 0.03 the ordinary training wins, and the score falls below 0.3.)
3. Let half the "people" prefer the left. What does the model learn, and what does that say about averaging tastes? (Next to nothing. Even with hold 0.1 the average hardly moves, and 93% or more stay real. Opposite votes cancel. The loss cannot tell two clear tastes from no taste at all, so look at who voted before you add the votes up.)
4. Put the numbers of an open model from its report into the planner. How far off are you, and what is missing? (Z-Image has 6.15 billion weights. By our planner the 147,500 hours of its first stage pay for 19 billion looks at 256 pixels. If the real number is smaller, the rest went into what the planner leaves out: the text encoder, attention's growth, reading data, and runs that failed.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
plan:
    cost = 6 × weights × tokens(side) × pictures / (card speed × share used)
    most pictures at 256, then all shapes up to 1024

going up in size:
    t = shift(t, side / 256)          # in training and in sampling

tuning on choices:
    freeze a copy of the model
    for each pair (chosen, rejected), same noise, same t:
        gain = improvement over the copy on chosen − on rejected
        loss = −log sigmoid(hold × gain)
    stop when variety or realism starts to fall

then distil to 4-8 steps without guidance, quantise, serve
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""From a toy to a product: what a training run costs, why big pictures need more noise, and tuning on people's choices."""
import copy

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

def tokens(side, shrink=8, patch=2):
    """A square picture as latent patches."""
    return (side // shrink // patch) ** 2

def gpu_hours(weights, pictures, side, speed=989e12, used=0.35):
    """Six operations per weight and token: two for the way forward, four for the way back.
    speed: what one H100 can do in 16-bit, by its data sheet. used: the share a real run gets out of it."""
    return 6 * weights * pictures * tokens(side) / (speed * used) / 3600

def seconds_to_draw(weights, side, steps, guided=True, speed=989e12, used=0.35):
    return 2 * weights * tokens(side) * steps * (2 if guided else 1) / (speed * used)

def visible(size, t, rng, tries=40):
    """How well can you still see the layout (a dark half and a light half) of a noisy size x size picture?
    Look at the average of each quarter of the picture, and compare the difference with the wobble of the noise."""
    layout = np.where(np.arange(size) < size // 2, -0.5, 0.5) * np.ones((size, 1))
    gaps = []
    for _ in range(tries):
        x = (1 - t) * layout + t * rng.normal(0, 1, (size, size))
        gaps.append(x[:size // 2, size // 2:].mean() - x[:size // 2, :size // 2].mean())
    return np.mean(gaps) / np.std(gaps)

def shift(t, s):
    """Move noise levels towards 1. s = 1 leaves them alone."""
    return s * t / (1 + (s - 1) * t)

class Velocity(nn.Module):
    def __init__(self, width=96):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(2 + 16, width), nn.SiLU(), nn.Linear(width, width), nn.SiLU(),
                                 nn.Linear(width, width), nn.SiLU(), nn.Linear(width, 2))

    def forward(self, x, t):
        angle = t[:, None] * 2 ** torch.arange(8) * np.pi / 2
        return self.net(torch.cat([x, angle.sin(), angle.cos()], 1))

def ring(n, gen):
    angle = torch.randint(0, 8, (n,), generator=gen) * np.pi / 4
    return 2 * torch.stack([angle.cos(), angle.sin()], 1) + 0.1 * torch.randn(n, 2, generator=gen)

def error(model, clean, noise, t):
    """The usual flow-matching error, one number per picture."""
    x = (1 - t[:, None]) * clean + t[:, None] * noise
    return ((model(x, t) - (noise - clean)) ** 2).sum(1)

def pretrain(gen, steps=3000):
    model = Velocity()
    opt = torch.optim.Adam(model.parameters(), lr=2e-3)
    for _ in range(steps):
        loss = error(model, ring(256, gen), torch.randn(256, 2, generator=gen), torch.rand(256, generator=gen)).mean()
        opt.zero_grad()
        loss.backward()
        opt.step()
    return model

@torch.no_grad()
def draw(model, n, gen, steps=30):
    x = torch.randn(n, 2, generator=gen)
    for i in range(steps):
        x = x - model(x, torch.full((n,), 1 - i / steps)) / steps
    return x

def choices(model, n, gen):
    """Draw two pictures, show both, note which one people like. Our people like pictures to the right, more or less."""
    a, b = draw(model, n, gen), draw(model, n, gen)
    a_wins = (torch.rand(n, generator=gen) < torch.sigmoid(1.5 * (a[:, 0] - b[:, 0])))[:, None]
    return torch.where(a_wins, a, b), torch.where(a_wins, b, a)

def tune(base, hold, gen, steps=300):
    """Get better at the chosen pictures than the old model was, and worse at the rejected ones.
    A large `hold` is satisfied by a small change. A small one keeps pushing."""
    model, old = copy.deepcopy(base), base
    liked, disliked = choices(base, 4000, gen)
    opt = torch.optim.Adam(model.parameters(), lr=5e-4)
    for _ in range(steps):
        i = torch.randint(0, 4000, (256,), generator=gen)
        noise, t = torch.randn(256, 2, generator=gen), torch.rand(256, generator=gen)
        with torch.no_grad():
            before = error(old, liked[i], noise, t) - error(old, disliked[i], noise, t)
        now = error(model, liked[i], noise, t) - error(model, disliked[i], noise, t)
        loss = -F.logsigmoid(-hold * (now - before)).mean()
        opt.zero_grad()
        loss.backward()
        opt.step()
    return model

def report(model, gen):
    x = draw(model, 2000, gen)
    angle = torch.arange(8) * np.pi / 4
    gap, which = torch.cdist(x, 2 * torch.stack([angle.cos(), angle.sin()], 1)).min(1)
    real = gap < 0.4
    used = (torch.bincount(which[real], minlength=8) > 50).sum()
    return x[:, 0].mean(), 100 * real.float().mean(), used

def main() -> None:
    print("a model of 6 billion weights, 1 billion training pictures")
    print("side    tokens    GPU hours    seconds to draw (50 steps, guided)")
    for side in (256, 512, 1024, 2048):
        print(f"{side:4d}{tokens(side):10,d}{gpu_hours(6e9, 1e9, side):13,.0f}{seconds_to_draw(6e9, side, 50):12.1f}")
    print(f"1024, 8 steps, no guidance: {seconds_to_draw(6e9, 1024, 8, guided=False):.2f} seconds")
    rng = np.random.default_rng(0)
    print("\nhow clearly the layout shows, at noise level t")
    print("   t    32 pixels   128 pixels   128 pixels, shifted by 4")
    for t in (0.5, 0.8, 0.9, 0.97):
        print(f"{t:5.2f}{visible(32, t, rng):11.0f}{visible(128, t, rng):13.0f}{visible(128, shift(t, 4), rng):15.0f}")
    torch.manual_seed(0)
    gen = torch.Generator().manual_seed(1)
    base = pretrain(gen)
    print("\n              liked (average)   real pictures   clusters used, of 8")
    for name, model in [("before", base)] + [(f"hold {h}", tune(base, h, gen)) for h in (5.0, 2.0, 0.5, 0.1)]:
        score, real, used = report(model, torch.Generator().manual_seed(2))
        print(f"{name:12}{score:17.2f}{real:15.0f}%{used:14d}")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### The loss turns to NaN when I go to 1024

Known and common. With longer sequences, attention scores grow until 16-bit numbers overflow. Normalise the queries and keys before multiplying them. The Stable Diffusion 3 team found that this can even be added to a trained model, which adapts quickly. Our [project](/ai/images/build-an-image-generator/) has it from the start.

### The machine died at step 180,000

It will. Save the weights, the averaged weights, the *optimiser's* state and the step number, write to a new file and rename it at the end. Then test it: kill a run on purpose and continue. While we trained the models for these pages, our machine restarted in the middle of a run, and an hour of work was gone until we had added exactly that.

### It got prettier and forgot what a heron looks like

Fine-tuning on a small set pulls the model towards the common subjects in it. Balance the batches by subject, mix in pictures from stage 2, and keep a list of rare things in your fixed sheet.

## Where it shows up

- **The image models whose makers publish a report** climb some version of this ladder. Compare Qwen-Image-2.0 (six stages) and Z-Image. Others, such as FLUX.2, hand out the weights and keep the stages to themselves.
- **Video models** climb the same way: pictures first, short clips next, then long and large.

> As of December 2026: open text-to-image models run from 0.4 billion weights (DreamLite2, for phones) over 3 (i1, Iris-3B), 6 (Z-Image) and 20 (Qwen-Image) to 32 and 33 (FLUX.2 [dev], MiniMax-H3-Image). HunyuanImage 3.0 has 80, of which 13 work on each token. "Open" means that you can download the weights, not that you may build a product on them. Z-Image, Qwen-Image and FLUX.2 [klein] 4B are under Apache 2.0, HiDream-O1-Image under MIT. The licences of FLUX.2 [dev], Qwen-Image-2.1 and DreamLite2 exclude commercial use.
{: .note}

### The papers

{% include paper.html id="esser-2024" %}

{% include paper.html id="wallace-2023" %}

## Limits

- **Our planner is a sketch.** It leaves out attention's growth, the text encoder, data loading and failed runs. Expect the real bill to be a multiple.
- **The preferences were made up**, and all our voters agreed. Real ones don't, and the average taste belongs to nobody.
- **We did not train a model at this scale.** The stages and their order come from published reports. The mechanisms in the program are measured.

## Check yourself

<details class="check">
<summary>Your budget covers a billion pictures at 512. How many could you train on at 256, and why might 70% there and the rest at 512 be the better plan?</summary>
<p>Four billion: a quarter of the tokens each. Words, things and layout are learned as well at 256, so most of the budget buys four times as many looks. The part at 512 is for detail.</p>
</details>

<details class="check">
<summary>Why does the same noise level destroy a small picture and not a large one?</summary>
<p>The noise is independent in each pixel and averages out over an area. A large picture has more pixels for each part of the layout, so more noise cancels.</p>
</details>

<details class="check">
<summary>After preference tuning, votes are up 15 points and recall fell from 60% to 20%. What do you do?</summary>
<p>Go back to an earlier checkpoint or raise the hold, and mix in ordinary training. The model has found one look that wins votes and gives it to everybody.</p>
</details>

<details class="check">
<summary>A picture takes 8 seconds: 40 steps, with guidance. Which two changes come first, and what do they give?</summary>
<p>Distil to 8 steps, a factor of 5, and build guidance into the student, a factor of 2. Together 0.8 seconds, before touching the size of the numbers.</p>
</details>
