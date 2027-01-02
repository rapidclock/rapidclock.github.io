---
title: "Diffusion Models"
description: "Destroying a picture with noise is easy. Learn to undo it one small step at a time and you can start from pure noise and arrive at a picture nobody has seen. Train one from nothing, walk it backwards, and see why some image models could not draw a dark night."
level: Advanced
time: 26 min
requires:
  python: [torch]
prereqs:
  - /ai/images/image-autoencoders/
  - /ai/images/pytorch/
  - /ai/math/spread-and-estimates/
next:
  - /ai/images/flow-matching/
papers:
  - ho-2020
  - song-2020
  - lin-2023
---

## The problem

Ask for "a dog on a beach". There are millions of right answers: this dog, that beach, any weather.

Now train a network in the usual way: words in, picture out, penalise the difference from the photo in the training set. For one caption it sees a brown dog on the left, a white dog on the right, a dog in the water. The single output that is least wrong on average is **the average of all of them**, a beige smear.

[GANs](/ai/neural-networks/gans/) avoid the average with a second network that rejects smears. They are hard to train and tend to forget some kinds of dog. **Is there a way to produce one definite picture out of millions, with an ordinary loss that just goes down?**

## Building the idea

### Step 1: A tiny world with eight right answers

To see what happens we need pictures small enough to plot. In this page's program a "picture" is two pixels, so every picture is a point on a sheet of paper. Real pictures sit in eight clusters arranged in a ring. The middle of the ring is empty, and landing there is this world's beige smear.

A generator has to land *in* a cluster, and it has to reach *all eight*.

### Step 2: Ruining a picture is easy

Take a real point and mix in a little random noise. Mix in a little more. After 200 steps hardly anything is left of the original:

```text
step   picture left   noise
   0         100%       1%
  50          85%      53%
 100          53%      85%
 199           8%     100%
```

At step 50 you can still tell what it was. At step 100 only roughly. At step 199 the picture is 8% of the mix, and all clusters have melted into one round cloud.

The recipe is always *(some fraction) × picture + (some fraction) × noise*. Because adding bell-curve noise twice gives bell-curve noise, you can **jump straight to any step** with one formula. Training depends on this: no need to walk there.

### Step 3: Teach a network to say what was added

Undoing it is the hard part, and it is an ordinary supervised task:

1. Take a real picture and a random step.
2. Add that step's amount of noise. Remember the noise.
3. Show the network the noisy picture and the step number. Ask: *what noise was added?*
4. The loss is the squared difference. Nothing else.

There is no second network and no balancing act. The loss goes down like any other:

```text
step     0: loss 1.04
step   200: loss 0.44
step  5999: loss 0.33
```

It stops at 0.33 and not at 0. That is correct. Even the best possible guess, worked out by formula, scores 0.31. A point halfway between two clusters could have come from either, so the noise cannot be known exactly. **The loss of a diffusion model never approaches zero, and its value says little about picture quality.**

### Step 4: One jump lands in the hole

If the network knows the noise, subtract it and you have the picture, surely? Start from pure noise, ask once, subtract:

```text
one jump from noise lands 1.2 from the middle of the ring (real points: 2.0)
```

Real points are 2.0 from the middle. These land at 1.2, inside the empty ring. From pure noise all eight clusters are equally possible, so the best guess is their average. We are back at the smear, for the same reason as before. (The exact best guess lies only 0.2 from the middle. The rest is a small error of the network, which the division in this step makes 13 times as large. Step 7 comes back to it.)

### Step 5: So do not jump

The guess is poor, but it is *not useless*. It points in roughly the right direction. So go a **small** way towards it, and ask again.

Now the point is no longer pure noise. By chance it began a little closer to the upper left, and at slightly less noise the network can tell that the upper-left clusters are more likely. Its next guess leans that way. Take another small step. The guesses sharpen, each because of the last, until only one cluster is possible:

```text
stops   with fresh noise (good, clusters)   without
    1                    5%, 1 of 8           5%, 1 of 8
    5                   51%, 8 of 8          58%, 8 of 8
   10                   84%, 8 of 8          86%, 8 of 8
   20                   93%, 8 of 8          92%, 8 of 8
   50                   96%, 8 of 8          95%, 8 of 8
  200                   97%, 8 of 8          95%, 8 of 8
```

(The columns show how many samples land in a cluster, and how many of the eight clusters are reached.)

At 1 stop, 5% land. At 20 stops, 93%. All eight clusters are reached, though not equally often: with 50 stops and fresh noise, the rarest gets about 7% of the samples and the most common about 15%, where 12.5% would be fair. **Diffusion turns one impossible decision into many small easy ones.** The average is still what the network predicts at every step. The trick is never to go all the way there.

In real pictures you can watch it happen. The first steps settle the layout and overall colours, the middle ones decide the objects, and the last ones paint fur.

### Step 6: Fresh noise, or not?

The original method adds a little *new* noise after each step. That sounds mad, and it helps: it shakes off small mistakes made earlier. This sampler is called **DDPM**.

Leave the fresh noise out and you get **DDIM**. Every picture is then fully determined by its starting noise. That has two benefits. It does well with few steps (look at 5 stops: 58% against 51%). And *same noise, same picture* lets you change one word of the caption and compare.

(The "seed" box of an image tool is something else. A seed fixes all random numbers, the fresh ones too, so it makes both samplers repeatable. But with DDPM the starting noise alone decides nothing. Start twice at the same point with other fresh noise, and the two end in different clusters in 87% of cases, as often as two samples that have nothing in common.)

With many steps, fresh noise usually wins slightly, as here.

### Step 7: What to predict

The network can be asked for the noise, for the clean picture, or for a mixture called *velocity*. From any one you can work out the others. Call the fraction of picture at this step *a* and the fraction of noise *s*:

```text
noisy    = a · picture + s · noise
velocity = a · noise − s · picture

from the noise:      picture = (noisy − s · noise) / a
from the picture:    noise   = (noisy − a · picture) / s
from the velocity:   picture = a · noisy − s · velocity       noise = s · noisy + a · velocity
```

So it sounds like a detail. It is not. Two of the three divide by a number that is nearly 0 at one end:

- At very high noise, predicting the *noise* is trivial, since the input is nearly all noise. Turning it into a picture magnifies every small error. At step 199 above, the error is multiplied by about 13.
- At very low noise, predicting the *picture* is the trivial one.
- **Velocity** (noise minus picture, roughly) is well behaved at both ends, because nothing is divided. Most current models use it, and the next page shows it has a simple meaning of its own.

### Step 8: Why early models could not draw the night

At the last step of our schedule 8% of the picture is left. Suppose the schedule were gentler and left 60%. Training still works, and the loss looks fine. But look at what the two ends now assume. In training, "maximum noise" always contained a trace of a real picture, including how bright it was on average. In sampling we start from *pure* noise, whose average brightness is grey. The network trusts what it sees and draws a picture of medium brightness.

This was a real bug in widely used models. They could not draw a black night or a snowfield, only grey versions of each. And it does not take 60%. Stable Diffusion left 7%, even less than our schedule. The brightness of a picture is spread over thousands of numbers. Average them, and the noise cancels while the trace stays. Two pixels hide the trace better. Still, with exact guesses and no fresh noise, our own 8% give the nearest cluster 17% of the samples and the farthest 9%.

The repair is to make sure the last step is pure noise, and to let the network predict velocity. From a guess of the noise alone, no picture can be worked out there. In "Check it" below you will cause this bug and all but lose three of eight clusters. (The repair brings them back: stretched to end at 0%, the same schedule gives every cluster between 9% and 14%.)

## What people get wrong

- **"The network removes noise from a picture that was hidden there."** Nothing was hidden. It started from random numbers. The network's guesses *make* the picture.
- **"More steps always look better."** From 50 to 200 stops, 96% becomes 97%. Past a point you pay for nothing.
- **"The network is run once per picture."** Once per *step*. Fifty steps cost fifty passes, which is why the [next page](/ai/images/flow-matching/) is about needing fewer.
- **"Low loss means good pictures."** The loss mostly measures what nobody can know. At step 0 our network scores 1.0, no better than a blind guess, because 1% of noise is lost in the picture's own detail. At step 199 it scores 0.02, because there is hardly anything but noise to see. Judge samples.
- **"There are 50 networks, one per step."** One network, told the step number. Remove that number and our two-pixel model fails completely, as you will see.
- **"It copies the training pictures."** A perfect noise-predictor *would* return only training pictures. Real networks cannot store them, so they generalise. The exception is pictures repeated many times in the data ([Privacy and Memorisation](/ai/safety/privacy-and-memorisation/)).

## Try it yourself

{% include viz.html type="diffusion-ring" %}

Each dot is one picture on its way from noise to a cluster. This visual uses the exact best guess for the eight clusters, worked out by formula, where a real model uses a trained network. The faint lines point at each dot's current guess of its clean picture.

1. Press **Run** with 20 steps. At first all the guesses point at the middle. Watch for the moment when they start to disagree. (It comes slowly. After 5 steps the guesses lie half a unit from the middle, after 10 more than halfway to the ring. By step 14 most of them have settled on a cluster.)
2. Set **Steps** to 1. Everything lands in the hole. (0% inside a cluster.)
3. Turn **Fresh noise** off and look at the six paths that are drawn. Then turn it on, with the same seed, and compare. (The dots start at the same places. Without fresh noise they follow smooth curves. With it they zigzag, and most of them end in another cluster. Each of the two runs can be repeated exactly, because the seed fixes the fresh noise as well.)

## Getting the data ready

- **Scale pictures to −1..1** (or latents to a spread of 1). The noise has a spread of 1, and the schedule assumes that the picture is about as strong.
- **Remove near-duplicates.** Repeats are what gets memorised.
- **Anything in the pictures is fair game**: watermarks, borders, captions burnt in. A model trained on watermarked stock photos draws watermarks.

## Build it by hand

You will write a schedule, a network that predicts noise, a training loop and a sampler, on a world small enough to count the results. About 85 lines, a quarter of a minute. The same code with a bigger network makes photographs.

### Build 1: A world with eight answers

```python
import numpy as np
import torch
import torch.nn as nn

MIDDLE = torch.tensor([3.0, 0.0])

def data(n, gen):
    """Points on a ring of eight clusters: a two-pixel 'picture' that can look eight ways."""
    angle = torch.randint(0, 8, (n,), generator=gen) * np.pi / 4
    return MIDDLE + 2 * torch.stack([angle.cos(), angle.sin()], 1) + 0.1 * torch.randn(n, 2, generator=gen)

def judge(x):
    """Share of samples within reach of a cluster, and how many of the eight clusters got a fair share."""
    angle = torch.arange(8) * np.pi / 4
    centres = MIDDLE + 2 * torch.stack([angle.cos(), angle.sin()], 1)
    gap, which = torch.cdist(x, centres).min(dim=1)
    good = gap < 0.35
    counts = torch.bincount(which[good], minlength=8)
    return 100 * good.float().mean().item(), int((counts > len(x) / 40).sum())
```

`judge` counts what matters. How many samples land in a cluster, and how many clusters are really reached? A cluster counts from 2.5% of the samples on, which is a fifth of a fair share. Quality and variety are separate, and a generator can fail at either.

### Build 2: The schedule

```python
STEPS = 200
beta = torch.linspace(1e-4, 0.05, STEPS)                     # how much noise step t adds
kept = torch.cumprod(1 - beta, 0)                            # how much of the picture's power is left after t steps

def add_noise(x, t, noise):
    """Jump straight to step t: no need to add the noise one step at a time."""
    return kept[t].sqrt()[:, None] * x + (1 - kept[t]).sqrt()[:, None] * noise
```

`beta[t]` is the power of the noise that step `t` adds. `kept[t]` is the running product of what survives. The squares of the two fractions in `add_noise` add up to 1. So if the pictures have a spread of 1 around 0, the mixture has it too, whatever the step. (Our ring breaks that rule on purpose: its spread is 1.4 and its middle lies at 3. That makes the bug of Step 8 visible.) This one line replaces a walk of `t` steps.

### Build 3: The network

```python
class Denoiser(nn.Module):
    """Given a noisy point and the step number, say what noise was added."""
    def __init__(self, width=128):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(2 + 16, width), nn.SiLU(), nn.Linear(width, width), nn.SiLU(),
                                 nn.Linear(width, width), nn.SiLU(), nn.Linear(width, 2))

    def forward(self, x, t):
        angle = t[:, None] / STEPS * 2 ** torch.arange(8) * np.pi / 2
        return self.net(torch.cat([x, angle.sin(), angle.cos()], 1))
```

The step number is turned into 16 sines and cosines, as positions were in the first [transformer](/ai/transformers/transformer-architecture/). A single raw number between 0 and 199 would be hard for the network to use precisely.

### Build 4: Training

```python
def train(gen, steps=6000):
    model = Denoiser()
    opt = torch.optim.Adam(model.parameters(), lr=2e-3)
    for step in range(steps):
        x, t = data(256, gen), torch.randint(0, STEPS, (256,), generator=gen)
        noise = torch.randn(x.shape, generator=gen)
        loss = ((model(add_noise(x, t, noise), t) - noise) ** 2).mean()
        opt.zero_grad()
        loss.backward()
        opt.step()
        if step in (0, 200, steps - 1):
            print(f"step {step:5d}: loss {loss.item():.2f}")
    return model
```

Three lines are the method: draw, jump, compare.

### Build 5: Walk back

```python
@torch.no_grad()
def sample(model, n, steps, gen, fresh=True):
    """Start from noise. At each stop, guess the noise, work out the clean picture, move to the next stop."""
    x = torch.randn(n, 2, generator=gen)
    stops = torch.linspace(STEPS - 1, 0, steps).round().long()
    for i, t in enumerate(stops):
        noise = model(x, t.repeat(n))
        clean = (x - (1 - kept[t]).sqrt() * noise) / kept[t].sqrt()
        if i + 1 == steps:
            return clean
        after = kept[stops[i + 1]]
        jitter = ((1 - after) / (1 - kept[t]) * (1 - kept[t] / after)).sqrt() if fresh else torch.tensor(0.0)
        x = after.sqrt() * clean + (1 - after - jitter ** 2).sqrt() * noise + jitter * torch.randn(n, 2, generator=gen)
```

At each stop: ask for the noise, work out the clean picture that this implies, then rebuild a slightly *less* noisy mixture from the two. `jitter` decides how much of the old noise is swapped for fresh noise. Zero gives DDIM.

### Build 6: Run it

```python
torch.manual_seed(0)
gen = torch.Generator().manual_seed(1)
print("step   picture left   noise")
for t in (0, 50, 100, 199):
    print(f"{t:4d}{kept[t].sqrt():13.0%}{(1 - kept[t]).sqrt():9.0%}")
```

```python
model = train(gen)
guess = sample(model, 2000, 1, gen)
away = (guess - MIDDLE).norm(dim=1).median()
print(f"\none jump from noise lands {away:.1f} from the middle of the ring (real points: 2.0)")
print("\nstops   with fresh noise (good, clusters)   without")
for steps in (1, 5, 10, 20, 50, 200):
    a, b = (judge(sample(model, 2000, steps, gen, fresh)) for fresh in (True, False))
    print(f"{steps:5d}{a[0]:21.0f}%, {a[1]} of 8{b[0]:12.0f}%, {b[1]} of 8")
```

### Check it

```text
step   picture left   noise
   0         100%       1%
  50          85%      53%
 100          53%      85%
 199           8%     100%
step     0: loss 1.04
step   200: loss 0.44
step  5999: loss 0.33

one jump from noise lands 1.2 from the middle of the ring (real points: 2.0)

stops   with fresh noise (good, clusters)   without
    1                    5%, 1 of 8           5%, 1 of 8
    5                   51%, 8 of 8          58%, 8 of 8
   10                   84%, 8 of 8          86%, 8 of 8
   20                   93%, 8 of 8          92%, 8 of 8
   50                   96%, 8 of 8          95%, 8 of 8
  200                   97%, 8 of 8          95%, 8 of 8
```

- One jump lands in the hole. Twenty stops land in clusters.
- All eight are reached, with one simple loss and no tricks for variety. Compare the mode collapse in [GANs](/ai/neural-networks/gans/).

**Break it on purpose.** Use a schedule that stops too soon: change the `0.05` in `beta` to `0.01`.

```text
  50          97%      26%
 100          88%      48%
 199          60%      80%
step   200: loss 0.76
step  5999: loss 0.49
one jump from noise lands 1.8 from the middle of the ring (real points: 2.0)
    1                   34%, 3 of 8          35%, 3 of 8
    5                   89%, 5 of 8          89%, 3 of 8
   10                   97%, 5 of 8          95%, 4 of 8
   20                   98%, 5 of 8          95%, 4 of 8
   50                   99%, 5 of 8          96%, 4 of 8
  200                   98%, 5 of 8          94%, 4 of 8
```

At the last step 60% of the picture is still there. The samples look *better* than before: 99% land in a cluster. But only five of the eight still count. The nearest cluster takes about 40% of all samples, and the three farthest about 1% each. The ring's middle is at 3, and sampling starts from noise centred on 0, so everything drifts to the near side. This is the grey-night bug. **Quality went up, variety went down, and no loss or sample grid would have shown you.**

Now hide the step number from the network: in `train`, change `model(add_noise(x, t, noise), t)` to `model(add_noise(x, t, noise), t * 0)`.

```text
step   200: loss 0.60
step  5999: loss 0.55
one jump from noise lands 2.9 from the middle of the ring (real points: 2.0)
    1                    7%, 1 of 8           7%, 1 of 8
    5                   16%, 1 of 8           9%, 1 of 8
   10                    3%, 1 of 8           0%, 0 of 8
   20                    2%, 0 of 8           0%, 0 of 8
   50                    5%, 1 of 8           0%, 0 of 8
  200                    6%, 1 of 8           1%, 0 of 8
```

Nothing useful comes out. From two pixels the network cannot tell a slightly noisy picture from a hopeless one.

Do not carry this over to real pictures. There the noise can be seen in the picture itself, and [in tests without the step number](https://arxiv.org/abs/2502.13129) most models drew somewhat worse, some even better, and only one broke down. The number costs nothing, so it is passed in all the same.

### Take it further

1. Make one cluster ten times rarer than the others. Is it generated in the right proportion? (Its right share is 1.4%. In three tries, each with another cluster, it got 0.7%, 0.7% and 1.5%. Count the share yourself. `judge` says 7 of 8 in all three, because it does not count a cluster below 2.5%.)
2. Change the network to predict the clean picture and adjust `sample`. At which noise levels does its loss get small? (At low noise: 0.01 at step 10, 0.2 at step 50, and 2.0 at step 199, where it can only answer with the middle. In `sample`, work out the noise from the clean picture with the formula of Step 7. One jump now lands 0.3 from the middle and not 1.2, because its error is no longer multiplied.)
3. Start sampling halfway: add noise to a real point up to step 100, then walk back. This is image-to-image editing. What does the starting step control? (How much of the original survives. Started at step 25, 94% of the points come back to their own cluster, at step 50 65%, at step 100 28%. At step 199 it is 12%, which is chance.)
4. Give two samples starting noises that are almost equal, and use DDIM. Do they always end in the same cluster? (No. Of 20,000 pairs that began 0.01 apart, 1% ended in different clusters. They began on two sides of a border.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
train:
    repeat:
        x      = a real picture
        t      = a random step
        noise  = random numbers
        noisy  = sqrt(kept[t]) · x + sqrt(1 − kept[t]) · noise
        loss   = (network(noisy, t) − noise)²

sample:
    x = random numbers
    for t from the last step to the first:
        noise = network(x, t)
        clean = the picture this implies
        x     = clean and noise, mixed again for the next, lower step
    return clean
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Diffusion from nothing: blur a small dataset into noise, train a network to undo it, and walk back."""
import numpy as np
import torch
import torch.nn as nn

MIDDLE = torch.tensor([3.0, 0.0])

def data(n, gen):
    """Points on a ring of eight clusters: a two-pixel 'picture' that can look eight ways."""
    angle = torch.randint(0, 8, (n,), generator=gen) * np.pi / 4
    return MIDDLE + 2 * torch.stack([angle.cos(), angle.sin()], 1) + 0.1 * torch.randn(n, 2, generator=gen)

def judge(x):
    """Share of samples within reach of a cluster, and how many of the eight clusters got a fair share."""
    angle = torch.arange(8) * np.pi / 4
    centres = MIDDLE + 2 * torch.stack([angle.cos(), angle.sin()], 1)
    gap, which = torch.cdist(x, centres).min(dim=1)
    good = gap < 0.35
    counts = torch.bincount(which[good], minlength=8)
    return 100 * good.float().mean().item(), int((counts > len(x) / 40).sum())

STEPS = 200
beta = torch.linspace(1e-4, 0.05, STEPS)                     # how much noise step t adds
kept = torch.cumprod(1 - beta, 0)                            # how much of the picture's power is left after t steps

def add_noise(x, t, noise):
    """Jump straight to step t: no need to add the noise one step at a time."""
    return kept[t].sqrt()[:, None] * x + (1 - kept[t]).sqrt()[:, None] * noise

class Denoiser(nn.Module):
    """Given a noisy point and the step number, say what noise was added."""
    def __init__(self, width=128):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(2 + 16, width), nn.SiLU(), nn.Linear(width, width), nn.SiLU(),
                                 nn.Linear(width, width), nn.SiLU(), nn.Linear(width, 2))

    def forward(self, x, t):
        angle = t[:, None] / STEPS * 2 ** torch.arange(8) * np.pi / 2
        return self.net(torch.cat([x, angle.sin(), angle.cos()], 1))

def train(gen, steps=6000):
    model = Denoiser()
    opt = torch.optim.Adam(model.parameters(), lr=2e-3)
    for step in range(steps):
        x, t = data(256, gen), torch.randint(0, STEPS, (256,), generator=gen)
        noise = torch.randn(x.shape, generator=gen)
        loss = ((model(add_noise(x, t, noise), t) - noise) ** 2).mean()
        opt.zero_grad()
        loss.backward()
        opt.step()
        if step in (0, 200, steps - 1):
            print(f"step {step:5d}: loss {loss.item():.2f}")
    return model

@torch.no_grad()
def sample(model, n, steps, gen, fresh=True):
    """Start from noise. At each stop, guess the noise, work out the clean picture, move to the next stop."""
    x = torch.randn(n, 2, generator=gen)
    stops = torch.linspace(STEPS - 1, 0, steps).round().long()
    for i, t in enumerate(stops):
        noise = model(x, t.repeat(n))
        clean = (x - (1 - kept[t]).sqrt() * noise) / kept[t].sqrt()
        if i + 1 == steps:
            return clean
        after = kept[stops[i + 1]]
        jitter = ((1 - after) / (1 - kept[t]) * (1 - kept[t] / after)).sqrt() if fresh else torch.tensor(0.0)
        x = after.sqrt() * clean + (1 - after - jitter ** 2).sqrt() * noise + jitter * torch.randn(n, 2, generator=gen)

def main() -> None:
    torch.manual_seed(0)
    gen = torch.Generator().manual_seed(1)
    print("step   picture left   noise")
    for t in (0, 50, 100, 199):
        print(f"{t:4d}{kept[t].sqrt():13.0%}{(1 - kept[t]).sqrt():9.0%}")
    model = train(gen)
    guess = sample(model, 2000, 1, gen)
    away = (guess - MIDDLE).norm(dim=1).median()
    print(f"\none jump from noise lands {away:.1f} from the middle of the ring (real points: 2.0)")
    print("\nstops   with fresh noise (good, clusters)   without")
    for steps in (1, 5, 10, 20, 50, 200):
        a, b = (judge(sample(model, 2000, steps, gen, fresh)) for fresh in (True, False))
        print(f"{steps:5d}{a[0]:21.0f}%, {a[1]} of 8{b[0]:12.0f}%, {b[1]} of 8")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### The loss stopped falling after an hour. Is it done?

Almost certainly not. The loss flattens early and pictures go on improving for days. Track samples from a fixed set of seeds and captions, and a [proper metric](/ai/images/evaluating-image-models/), every few thousand steps. If you want a loss that means something, record it per noise level and always at the same levels.

### Samples flicker between good and bad from one checkpoint to the next

Sample from an **exponential moving average** of the weights instead: a second copy that moves a tenth of a percent towards the current weights at each step. Every serious image model does this, and the improvement is large. Our project keeps one.

### All steps are weighted the same, and most are wasted

Very low noise teaches almost nothing about content, and very high noise is hopeless. The useful middle deserves more samples. [Flow Matching](/ai/images/flow-matching/) gives the choice most people use now.

## Where it shows up

- **Images and video.** Most open generators are diffusion or flow models working on latents. The one that came to ChatGPT in 2025 is not. By its maker's account it writes a picture as a sequence, like text ([One Model for Everything](/ai/multimodal/unified-models/)).
- **Molecules and proteins.** AlphaFold 3 places the atoms of a protein by diffusion.
- **Robots** generate their next second of movement this way, because there are many good ways to reach a cup and the average of two of them hits the table.
- **Text**, more recently ([Beyond the Transformer](/ai/frontier/beyond-the-transformer/)).
- **Weather**, where fifty different samples give fifty possible tomorrows.

### The papers

{% include paper.html id="ho-2020" %}

{% include paper.html id="song-2020" %}

{% include paper.html id="lin-2023" %}

## Limits

- **It is slow.** Tens of passes per picture, against one for a GAN. Most work since 2022 attacks this.
- **It gives no simple probability** for a picture. You can work out how likely a photo is by walking it back to its noise and adding up how much each step stretches the space. That takes even more passes than drawing one.
- **It decides layout first.** If the first few steps put three legs on the table, later steps paint a beautiful three-legged table.
- **Two pixels are not a million.** The ring shows the mechanism. It hides how much the network's architecture matters for real pictures.

## Check yourself

<details class="check">
<summary>The network's best guess from pure noise is always a blurry average. Why does this not ruin the final picture?</summary>
<p>Because we move only a small way towards it before asking again. The first moves barely commit to anything. As noise falls, fewer pictures remain possible, and the average over those few is sharper.</p>
</details>

<details class="check">
<summary>You run DDIM twice with the same seed and caption and get the same picture. You run DDPM twice with the same starting noise and get two pictures. Why?</summary>
<p>DDIM has no randomness after the start. DDPM adds fresh noise at each step, so the paths part.</p>
</details>

<details class="check">
<summary>A model asked for "a completely black square" always returns dark grey with some texture. Which design error do you suspect, and how do you test for it?</summary>
<p>The noise schedule leaves some signal at the last step, so in training the network learned to read the brightness from it. Print the square root of the kept power at the last step. If it is clearly above zero, change the schedule so that it reaches zero, and predict velocity, because predicting noise is useless there.</p>
</details>

<details class="check">
<summary>Two runs have losses of 0.33 and 0.30. Can you say which draws better pictures?</summary>
<p>No, and especially not if their schedules differ. In the page's experiment the broken schedule changes the loss too, simply because its noise is easier or harder to guess. Compare samples and coverage.</p>
</details>
