---
title: "Flow Matching and Fast Sampling"
description: "Draw a straight line from noise to a picture and learn its direction. That is the whole training rule behind most current image models. Then find out why the learned paths bend anyway, and straighten them until one step does most of the work of fifty."
level: Advanced
time: 24 min
requires:
  python: [torch]
prereqs:
  - /ai/images/diffusion-models/
next:
  - /ai/images/text-to-image/
papers:
  - lipman-2022
  - liu-2022b
  - esser-2024
  - song-2023
  - yin-2024
---

## The problem

A diffusion model makes good pictures and takes 50 passes through a large network to do it. If one pass takes 0.1 seconds, a picture takes 5 seconds. For a tool that redraws as you type, you need 0.2.

Diffusion also comes with baggage: a schedule of 1,000 small noise amounts, products of square roots, and three kinds of prediction. Each has a history and none is obviously necessary.

Two questions. **What is the simplest rule that turns noise into pictures? And what stops us from doing it in one step?**

## Building the idea

### Step 1: Draw a straight line

Take a real picture and a sheet of random noise. Join them with a straight line. At time 0 you are at the picture, at time 1 at the noise. In between, at time *t*, you are at:

```text
point = (1 − t) · picture + t · noise
```

What direction does the line go? *Noise minus picture*, the same all the way along.

Now train a network: given a point and a time, **say the direction**. The loss is the squared difference. That is **flow matching**, and it is the complete method. There is no schedule to design, and the end is pure noise by construction, so the grey-night bug of [the last page](/ai/images/diffusion-models/) cannot happen.

To make a picture, start at noise and walk against the direction in small steps until time 0.

It is a close relative of diffusion with velocity prediction, with the curved mixture swapped for a straight one. Everything you learned there still holds.

### Step 2: But the paths come out bent

If the lines are straight, one step should be enough: read the direction once and go the whole way.

```text
samples near a cluster       1 step   2 steps   4 steps   8 steps   50 steps    path / straight line
random pairs                     0%       14%       75%       90%       97%                1.45
```

One step: 0% land in a cluster. Two steps, 14%. It takes about 50 to reach 97%. And the last column says that the paths are 1.45 times as long as a straight line. We trained on straight lines and got curves.

Here is why. Every picture was joined to *random* noise, so the training lines cross everywhere. Stand at a point where a line to the upper-left cluster crosses one to the lower right. The network is asked for one direction, and gives the average. Walk along it, and the crowd of possible lines around you thins out, so the average turns, and your path turns with it.

**Crossing lines make the average, and the average makes the bend.** At time 1 all lines leave from one noise cloud towards all eight clusters, so the first direction points at the middle of the ring. One step takes you there: into the hole again.

### Step 3: Uncross the lines

The trained model has one good property. Its *own* paths never meet, because for each point and time there is one direction. (On a drawing two of them may still cross. They pass that spot at different times.) So each noise leads to exactly one picture.

Use that. Send 20,000 noises through the model with 50 careful steps, and write down where each ends up. Now train a second model on *these* pairs, each noise joined to the picture it really leads to. These lines hardly cross, so there is little to average:

```text
samples near a cluster       1 step   2 steps   4 steps   8 steps   50 steps    path / straight line
random pairs                     0%       14%       75%       90%       97%                1.45
straightened once               81%       84%       87%       89%       91%                1.00
```

The path length is now 1.00, a straight line. **One step gives 81%, up from 0%.** This is called **reflow**.

It has a price. With 50 steps the second model gets 91% and the first 97%. A copy repeats the mistakes of its teacher, here 3 in 100, and adds its own. Most of those lie near the borders, where two noises side by side lead to different clusters and the network averages once more. Even the student of a perfect teacher gets only 94%.

### Step 4: The family of shortcuts

Most fast image models are some version of this: a slow **teacher** shows a fast **student** where the paths end. That is **distillation**, as in [Efficient Inference](/ai/frontier/efficient-inference/). The versions differ in what they ask of the student.

- **Match the end point.** Reflow, as above. Simple, and a little blurry on real pictures.
- **Agree with yourself.** From any two points on the same path, jump to the end, and the two answers must be equal. This is a **consistency model**. It can even be trained without a teacher.
- **Match the crowd, not the pair.** Do not ask the student to reproduce the teacher's picture for this noise. Only ask that its pictures *as a whole* cannot be told from the teacher's. Because it no longer has to average over small differences, it stays sharp. **Distribution matching** and adversarial distillation work like this. Most "turbo" and "lightning" models do it, usually in 1 to 8 steps.

The last kind has a side effect you should know. **Variety shrinks.** Ask a turbo model for eight pictures of "a person reading" and you get nearly the same person eight times. It is mode collapse, in a mild form, from the same cause as in GANs.

### Step 5: Where on the line to practise

Training picks a random time for each example. Spread them evenly and much of the effort is wasted. Near time 0 only fine grain is left to remove. Near time 1 the answer is always "towards the average". The decisions, *which* cluster and *which* composition, are made in the middle.

So draw times from a curve that favours the middle. The usual one takes a bell-curve number and squashes it through a sigmoid (the *logit-normal* distribution). In a comparison of many settings by the Stable Diffusion 3 team, this one ranked first.

### Step 6: Bigger pictures need more noise

A subtle one, and it costs teams weeks. Take a picture and mix in 50% noise. In a small picture the subject is wiped out. In a picture with 16 times the pixels, *the same* noise barely hides it: average each 4 × 4 block and the noise falls to a quarter while the subject stays.

So "time 0.5" means something different at each size. A large picture is still easy to read where a small one is already lost. The repair is to **shift** all times towards the noisy end as pictures grow, in training and in sampling. Forget it, and a model that was excellent at 512 pixels makes doubled bodies at 1,024: its layout decisions were never properly practised.

### Step 7: One step from the start?

Distillation needs a slow model first. A newer line of work trains one-step generators directly. One approach learns the *average* direction over a whole stretch of path instead of the direction at a point. Another moves the network's whole cloud of outputs towards the data during training. In 2026 such models reached a quality on the standard ImageNet test that needed dozens of steps two years earlier. For text-to-image at full scale, distilling a strong slow model remains the common route.

## What people get wrong

- **"Flow matching learns straight paths."** It trains on straight lines and gets curved paths, unless the pairs do not cross.
- **"It is a new kind of model, unrelated to diffusion."** With a bell curve at one end the two are the same family with different coordinates.
- **"Fewer steps means a smaller model."** The network is the same size. It is run fewer times.
- **"A turbo model is the same model, only faster."** It has less variety, and it usually has guidance baked in, so turning the guidance dial makes it worse.
- **"A smarter solver will get me to one step."** Better solvers help from 50 down to about 15. Below that the path itself has to change.

## Try it yourself

{% include viz.html type="flow-paths" %}

The dots start as noise and follow the best possible direction to the ring, worked out by formula. The thin lines are the paths they take.

1. Run **Random pairs** with 30 steps and look at the paths near the start. They all set off for the middle, and then bend.
2. Now set **Steps** to 2. Each dot follows its first direction far too long. (13% end inside a cluster. With 6 steps it is 96%.)
3. Switch to **Straightened** and use 1 step. Compare the share that lands in a cluster. (100%, against 0% for random pairs. The directions here are exact. A trained network manages 81%, as in Step 3.)

## Getting the data ready

- **Nothing new for training the first model.** The same pictures, scaled as before.
- **For distillation the teacher makes the data.** Reflow needs pairs of noise and finished picture, and for real pictures it needs millions. InstaFlow, which did this with Stable Diffusion, drew 3.2 million: 16 days of one data-centre GPU. Distribution matching makes them as it goes.
- **Captions for distillation should look like what users type**, not like the training captions. The student is only good where the teacher was asked to show it.

## Build it by hand

You will train a velocity network on random pairs, measure how much its paths bend, make the reflow pairs and train a second one. About 75 lines, twenty seconds.

### Build 1: The ring again

```python
import numpy as np
import torch
import torch.nn as nn

def data(n, gen):
    """The ring of eight clusters from the diffusion page, with its middle moved to 0."""
    angle = torch.randint(0, 8, (n,), generator=gen) * np.pi / 4
    return torch.stack([angle.cos(), angle.sin()], 1) * 2 + 0.1 * torch.randn(n, 2, generator=gen)

def near_a_cluster(x):
    angle = torch.arange(8) * np.pi / 4
    centres = 2 * torch.stack([angle.cos(), angle.sin()], 1)
    return 100 * (torch.cdist(x, centres).min(dim=1).values < 0.35).float().mean().item()
```

### Build 2: The network

```python
class Velocity(nn.Module):
    """Given a point and a time, say which way to move and how fast."""
    def __init__(self, width=128):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(2 + 16, width), nn.SiLU(), nn.Linear(width, width), nn.SiLU(),
                                 nn.Linear(width, width), nn.SiLU(), nn.Linear(width, 2))

    def forward(self, x, t):
        angle = t[:, None] * 2 ** torch.arange(8) * np.pi / 2
        return self.net(torch.cat([x, angle.sin(), angle.cos()], 1))
```

It is the denoiser of the last page. Only the meaning of its output has changed: a direction.

### Build 3: Training on lines

```python
def train(pairs, gen, model=None, steps=6000, middling=True):
    """pairs() returns pictures and the noise each one is joined to by a straight line."""
    model = model or Velocity()
    opt = torch.optim.Adam(model.parameters(), lr=2e-3)
    for _ in range(steps):
        clean, noise = pairs()
        t = torch.randn(len(clean), generator=gen).sigmoid() if middling else torch.rand(len(clean), generator=gen)
        x = (1 - t[:, None]) * clean + t[:, None] * noise            # a point on the line between them
        loss = ((model(x, t) - (noise - clean)) ** 2).mean()         # the line's direction is the target
        opt.zero_grad()
        loss.backward()
        opt.step()
    return model
```

`pairs` is a function that hands over pictures and noise already joined. That lets the same loop train both models. `torch.randn(...).sigmoid()` draws times that favour the middle.

### Build 4: Walking, and measuring the bend

```python
@torch.no_grad()
def walk(model, noise, steps):
    """From t = 1 (noise) to t = 0 (picture) in equal steps. Also returns how much further than a straight line it went."""
    x, length = noise, torch.zeros(len(noise))
    for i in range(steps):
        step = -model(x, torch.full((len(x),), 1 - i / steps)) / steps
        x, length = x + step, length + step.norm(dim=1)
    return x, (length / (x - noise).norm(dim=1)).median().item()
```

At each step, read the direction and move. That is **Euler's method**, the simplest way to follow a direction field. `length` adds up how far the point travelled, and dividing by the straight distance tells how bent the path was.

### Build 5: Random pairs, then matching pairs

```python
torch.manual_seed(0)
gen = torch.Generator().manual_seed(1)
def strangers():                                                # each picture is joined to any old noise
    return data(256, gen), torch.randn(256, 2, generator=gen)
first = train(strangers, gen)
```

```python
start = torch.randn(20000, 2, generator=gen)
end, _ = walk(first, start, 50)                                 # where does the first model take each noise?

def partners():                                                 # join each noise to the picture it leads to
    i = torch.randint(0, len(start), (256,), generator=gen)
    return end[i], start[i]
second = train(partners, gen)
```

The only difference between the two models is which noise goes with which picture.

### Build 6: Compare

```python
print("samples near a cluster       1 step   2 steps   4 steps   8 steps   50 steps    path / straight line")
noise = torch.randn(2000, 2, generator=gen)
for name, model in (("random pairs", first), ("straightened once", second)):
    shares = [near_a_cluster(walk(model, noise, s)[0]) for s in (1, 2, 4, 8, 50)]
    print(f"{name:25}" + "".join(f"{v:9.0f}%" for v in shares) + f"{walk(model, noise, 50)[1]:20.2f}")
```

### Check it

```text
samples near a cluster       1 step   2 steps   4 steps   8 steps   50 steps    path / straight line
random pairs                     0%       14%       75%       90%       97%                1.45
straightened once               81%       84%       87%       89%       91%                1.00
```

**Break it on purpose.** Make the pairs for the second model with a careless teacher, using 2 steps instead of 50: change `walk(first, start, 50)` to `walk(first, start, 2)`.

```text
straightened once               11%       14%       14%       14%       14%                1.00
```

The paths are perfectly straight (1.00) and they lead to the wrong place. The student gets 14%, exactly what its teacher got with two steps. **Straightening copies the teacher's answers. It cannot improve them.**

### Take it further

1. Reflow twice. Does one step get better still, and what happens to the 50-step score? (No. One step stays at about 80%, and 50 steps fall from 91% to 88%. The paths were straight already, and every copy adds errors of its own.)
2. Replace Euler's method by the midpoint method: take half a step, read the direction there, and use it for the full step. Compare at equal numbers of network calls. (With 4 calls it is worse: 62% against 75%. From 6 calls on it is better: 93% against 85% at 6, and 20 calls give the 97% for which Euler needs 50.)
3. Turn the first model into a consistency model: train a student so that its jump from time *t* equals its own jump from a point slightly nearer the picture on the teacher's path. Write the jump as `x - t * student(x, t)`, which at time 0 returns the picture itself, and take the target from a slow average of the student. (One jump gives 86%, and 99% of them land in the cluster that the teacher's 50 steps reach. Aim at the point nearer the *noise* instead, and nothing holds the answers in place. They run away.)
4. Set `middling=False` for the first model. How much does it matter on this small problem? (Hardly. With 50 steps the middle was ahead in five of six tries, by about one point. With fewer steps chance decides.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
train:
    x, noise = a picture, random numbers
    t        = sigmoid(random bell-curve number)   # mostly the middle
    point    = (1 − t) · x + t · noise
    loss     = (network(point, t) − (noise − x))²

sample(steps):
    x = random numbers, t = 1
    repeat steps times:
        x = x − network(x, t) / steps
        t = t − 1 / steps

straighten:
    pairs  = (noise, sample from it with many steps)
    train a new network on these pairs
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Flow matching: learn a direction for every point, walk along it, then straighten the walk until one step is enough."""
import numpy as np
import torch
import torch.nn as nn

def data(n, gen):
    """The ring of eight clusters from the diffusion page, with its middle moved to 0."""
    angle = torch.randint(0, 8, (n,), generator=gen) * np.pi / 4
    return torch.stack([angle.cos(), angle.sin()], 1) * 2 + 0.1 * torch.randn(n, 2, generator=gen)

def near_a_cluster(x):
    angle = torch.arange(8) * np.pi / 4
    centres = 2 * torch.stack([angle.cos(), angle.sin()], 1)
    return 100 * (torch.cdist(x, centres).min(dim=1).values < 0.35).float().mean().item()

class Velocity(nn.Module):
    """Given a point and a time, say which way to move and how fast."""
    def __init__(self, width=128):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(2 + 16, width), nn.SiLU(), nn.Linear(width, width), nn.SiLU(),
                                 nn.Linear(width, width), nn.SiLU(), nn.Linear(width, 2))

    def forward(self, x, t):
        angle = t[:, None] * 2 ** torch.arange(8) * np.pi / 2
        return self.net(torch.cat([x, angle.sin(), angle.cos()], 1))

def train(pairs, gen, model=None, steps=6000, middling=True):
    """pairs() returns pictures and the noise each one is joined to by a straight line."""
    model = model or Velocity()
    opt = torch.optim.Adam(model.parameters(), lr=2e-3)
    for _ in range(steps):
        clean, noise = pairs()
        t = torch.randn(len(clean), generator=gen).sigmoid() if middling else torch.rand(len(clean), generator=gen)
        x = (1 - t[:, None]) * clean + t[:, None] * noise            # a point on the line between them
        loss = ((model(x, t) - (noise - clean)) ** 2).mean()         # the line's direction is the target
        opt.zero_grad()
        loss.backward()
        opt.step()
    return model

@torch.no_grad()
def walk(model, noise, steps):
    """From t = 1 (noise) to t = 0 (picture) in equal steps. Also returns how much further than a straight line it went."""
    x, length = noise, torch.zeros(len(noise))
    for i in range(steps):
        step = -model(x, torch.full((len(x),), 1 - i / steps)) / steps
        x, length = x + step, length + step.norm(dim=1)
    return x, (length / (x - noise).norm(dim=1)).median().item()

def main() -> None:
    torch.manual_seed(0)
    gen = torch.Generator().manual_seed(1)
    def strangers():                                                # each picture is joined to any old noise
        return data(256, gen), torch.randn(256, 2, generator=gen)
    first = train(strangers, gen)
    start = torch.randn(20000, 2, generator=gen)
    end, _ = walk(first, start, 50)                                 # where does the first model take each noise?

    def partners():                                                 # join each noise to the picture it leads to
        i = torch.randint(0, len(start), (256,), generator=gen)
        return end[i], start[i]
    second = train(partners, gen)
    print("samples near a cluster       1 step   2 steps   4 steps   8 steps   50 steps    path / straight line")
    noise = torch.randn(2000, 2, generator=gen)
    for name, model in (("random pairs", first), ("straightened once", second)):
        shares = [near_a_cluster(walk(model, noise, s)[0]) for s in (1, 2, 4, 8, 50)]
        print(f"{name:25}" + "".join(f"{v:9.0f}%" for v in shares) + f"{walk(model, noise, 50)[1]:20.2f}")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Stable Diffusion 3, FLUX, Qwen-Image, Z-Image** and most image and video models released since 2024 are trained with flow matching on latents.
- **Speech and music** generators use it for turning tokens into sound.
- **Live drawing tools** and image keyboards run distilled models in 1 to 4 steps.
- **Robot control**, where an action has to be ready in milliseconds.

<div class="callout callout-dated" markdown="1">
**As of December 2026:** released open models usually come in pairs, a base model that uses 25 to 50 steps with guidance and a distilled one that uses 4 to 8 without. Z-Image-Turbo, for example, uses 8 and draws in under a second on a data-centre GPU. Direct one-step training is strong on ImageNet, and the record fell twice within the year: an FID of 1.54 for "drifting" models in February, 1.29 for W-Flow in May, 1.05 for TDAC in October. It is only starting to appear at text-to-image scale.
</div>

### The papers

{% include paper.html id="lipman-2022" %}

{% include paper.html id="liu-2022b" %}

{% include paper.html id="esser-2024" %}

{% include paper.html id="song-2023" %}

{% include paper.html id="yin-2024" %}

## Limits

- **Fast models lose variety.** Measure it: draw eight pictures for one caption and compare them with each other.
- **The fast model is a separate copy.** Train the base model further and the fast one does not follow. After a large change you distil again. A small patch can often be carried over: the makers of Krea 2 tell you to train a [LoRA](/ai/llms/fine-tuning-and-lora/) on the base model and to use it on the fast one.
- **The first direction still matters most.** A bad first step is not corrected, since there are few or no later ones.
- **The ring is easy to straighten.** On real pictures, one reflow does not get you to one step.

## Check yourself

<details class="check">
<summary>The training lines are straight. Why are the paths of the trained model curved?</summary>
<p>Many training lines pass through the same region in different directions, and the network can only learn their average. As you move, the mix of lines around you changes, and so does the average.</p>
</details>

<details class="check">
<summary>Suppose the dataset held a single picture. How many steps would flow matching need?</summary>
<p>One. All lines lead to the same point, so from anywhere the direction is unambiguous and the paths are straight. Steps are the price of having many possible answers.</p>
</details>

<details class="check">
<summary>A model trained at 512 pixels is fine-tuned at 1,024 with no other change, and starts drawing people with two torsos. What was forgotten?</summary>
<p>The shift of the noise levels. At 1,024 pixels the same amount of noise hides less, so the model hardly ever practises deciding the layout. Shift the times towards more noise in training and in sampling.</p>
</details>

<details class="check">
<summary>Your product needs eight clearly different logo ideas for each request. Would you serve the 4-step distilled model?</summary>
<p>Be careful. Distilled models give similar pictures for the same caption. Either use the base model, or have a language model write eight different captions and draw each once with the fast one.</p>
</details>
