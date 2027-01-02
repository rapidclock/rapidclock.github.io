---
title: "Project: Build an Image Generator"
description: "Put all the parts together. Train a text-to-image model on a public dataset with your own computer: colour the data, write captions, train an autoencoder and a flow transformer, draw what you type, and measure honestly how well it obeys."
level: Advanced
time: 35 min
requires:
  python: [torch]
prereqs:
  - /ai/images/pytorch/
  - /ai/images/text-to-image/
  - /ai/images/image-training-data/
  - /ai/images/evaluating-image-models/
next:
  - /ai/images/images-at-scale/
  - /ai/safety/safe-image-generation/
---

## The problem

You have built every part of an image generator, each on its own toy. You know what an autoencoder does, how a flow turns noise into something, and how guidance makes it listen.

Then you put them together, start the training, and get grey fog. Which part is broken? The parts depend on each other, no error message appears, and each attempt costs an hour.

**How do you build a whole system of this kind so that you *know* that each part works before the next one leans on it?**

This page is that project. At the end, a program that you understand line by line draws "a red bag on a white background".

## Building the idea

### Step 1: Choose a project that fits

Our limits: a laptop, an evening, and data anyone may download. That rules out photographs of the world. It does not rule out anything *interesting*. The model shall have what the large ones have: a latent space, a transformer, captions, guidance, a separate judge.

**Fashion-MNIST** has 60,000 small grey pictures of ten kinds of clothing for training and 10,000 for testing, under the MIT licence, 30 megabytes in all. But grey clothes and ten labels make a poor text-to-image task. So we add what is missing. Each garment gets one of eight colours and one of three backgrounds, and a caption that says so:

```text
"a red bag on a white background"     "a green dress"     "a sneaker on a black background"
```

Because we coloured them ourselves, we *know* what is in every picture, and can check the results without asking anyone.

### Step 2: Keep something back

Does the model understand "purple", or has it memorised the purple boots it saw? To find out, five pairs are never shown in training: purple boots, green bags, red trousers, yellow sneakers and blue dresses.

It sees purple things, and it sees boots. If it can draw a purple boot, it has learned to combine. This is the most telling number of the project, and it costs one line of code. Decide on such a test *before* training. Afterwards it is too late.

### Step 3: Three networks, one after the other

```text
1. judge         grey shape → which garment?           (only for measuring)
2. autoencoder   32 × 32 × 3 pixels ↔ 8 × 8 × 8 latent numbers
3. encode all 60,000 pictures once, and put the pixels away
4. flow transformer   caption + noisy latent → velocity
```

Each step has its own check, and you don't go on until it passes:

| Part | Check | Ours |
| --- | --- | --- |
| data | look at 50 pictures with their captions | by eye |
| judge | accuracy on test pictures | 88% |
| autoencoder | rebuild test pictures, look, measure the error | error 3 of 255 |
| flow | loss falls, then draw | below |

**The judge is trained apart from everything else**, and it looks only at the shape. If it were trained with the generator, the two could agree on nonsense.

### Step 4: Rehearse before you train

The most valuable command of the program is the one without arguments. It runs every part in turn, from the captions to the judge, with tiny networks on made-up ellipses, in about a minute:

```text
  judge step     12: loss 2.287  (0 s)
  judge step     24: loss 1.975  (0 s)
  judge step     36: loss 1.041  (0 s)
  judge step     48: loss 0.538  (1 s)
  judge step     60: loss 0.243  (1 s)
  judge step     72: loss 0.141  (1 s)
  judge step     84: loss 0.053  (1 s)
  judge step     96: loss 0.019  (1 s)
  judge step    108: loss 0.010  (1 s)
  judge step    120: loss 0.007  (1 s)
  autoencoder step      6: loss 0.612  (3 s)
  autoencoder step     12: loss 0.482  (5 s)
  autoencoder step     18: loss 0.460  (8 s)
  autoencoder step     24: loss 0.367  (10 s)
  autoencoder step     30: loss 0.270  (13 s)
  autoencoder step     36: loss 0.243  (16 s)
  autoencoder step     42: loss 0.192  (18 s)
  autoencoder step     48: loss 0.172  (21 s)
  autoencoder step     54: loss 0.166  (24 s)
  autoencoder step     60: loss 0.144  (28 s)
  the flow transformer has 0.4 million weights
  flow step     20: loss 1.909  (3 s)
  flow step     40: loss 1.437  (6 s)
  flow step     60: loss 1.062  (9 s)
  flow step     80: loss 0.894  (11 s)
  flow step    100: loss 0.780  (14 s)
  flow step    120: loss 0.741  (17 s)
  flow step    140: loss 0.704  (20 s)
  flow step    160: loss 0.643  (22 s)
  flow step    180: loss 0.627  (26 s)
  flow step    200: loss 0.625  (29 s)
rehearsal finished: garment right 10%, colour right 0%
```

Not all of your digits will be the same. On a processor, the judge's ten lines and the first four of the autoencoder came out like this every time. After that, rounding errors grow. We changed the number of threads and the kind of processor instructions, and the autoencoder ended between 0.136 and 0.144, the flow between 0.61 and 0.63, the garments at 10 or 12%, and the colours at 0 or 2%. A graphics chip also draws other random numbers. What counts is that all three losses fall.

The scores are worth nothing yet, and the pictures are smudges. One garment in ten is what guessing gives. The colours are all wrong because the smudges are so pale that the colour check takes nearly every one of them for grey, and nobody asked for grey. After 60 steps the autoencoder still washes out all colours, and no generator can be better than its autoencoder. That isn't the point. Every part has run, every shape fits, and all three losses fall. A mistake in the drawing code shows up now and not after the long training. Each time you change the program, rehearse first.

### Step 5: The long run

Then the real thing. We trained on three cores of a recent server processor, without a graphics card. With 16-bit arithmetic it took 85 minutes:

```text
  judge step   1500: loss 0.269  (14 s)
  autoencoder step    250: loss 0.208  (52 s)
  autoencoder step   1000: loss 0.057  (214 s)
  autoencoder step   2500: loss 0.029  (569 s)
  the flow transformer has 2.0 million weights
  flow step    600: loss 1.007  (437 s)
  flow step   1200: loss 0.646  (807 s)
  flow step   2400: loss 0.539  (1677 s)
  flow step   3600: loss 0.494  (2598 s)
  flow step   4800: loss 0.475  (3485 s)
  flow step   6000: loss 0.461  (4407 s)
```

(We left out some lines.)

On a graphics card, expect minutes. On a laptop without one, expect a few hours, or lower `--steps`: at 3,000 the loss is already most of the way down. We could not time either.

Our first attempt was cut off when the machine restarted, and everything was gone. That is why `fit` writes a *save point* every 250 steps, and carries on from there. Large runs do the same, for the same reason.

### Step 6: Look, then measure

Type a caption, get eight pictures. The gallery below shows what came out. But eyes are forgiving, especially with one's own children. So measure:

```text
                        garment  colour    both
pairs seen in training      95%    100%     95%
pairs never seen            99%    100%     99%
same five, other colours    99%    100%     99%
```

Each line counts about 500 pictures, so a difference of one percent is luck. The first line is the usual mix of garments. In the second, every pair is one that training **never showed**: purple boots, green bags. The third line is the fair comparison for it, the same five garments in colours that it did see. Both have 99%. It did not learn "orange boot" and "red boot" as separate things. It learned *purple* here and *boot* there, and puts them together.

Why does the first line have only 95%, for easier work? It contains shirts, coats and pullovers, which the judge mixes up. On *real* pictures the judge is right 88% of the time. Our model scores higher than reality, because guidance makes it draw a very typical coat, and real coats are often not typical.

Now the two dials:

```text
Frechet distance, real against other real pictures: 9.34
guidance   both right   Frechet distance
       0           2%        83.21
       1          81%        19.50
       2          94%        29.29
       3          96%        41.34
       5          98%        54.20
       8          99%        63.35
steps      both right   Frechet distance
       1          67%       171.07
       2          81%        88.57
       4          94%        48.28
       8          96%        43.40
      25          96%        41.34
      50          96%        40.77
```

- **Guidance trades variety for obedience.** Without it (0), the caption is ignored. From 1 to 8 the pictures obey better and better, and move further and further from the crowd of real ones. No row wins both columns. We draw with 3 and accept less variety.
- **Four steps are nearly enough.** One step gives a blur with the right colour. From 8 on, more work buys little.
- **We are not at the goal.** Two halves of the *real* pictures are 9 apart, and our best is 20. Look closely in the gallery and you'll see why: frayed edges, stains, a sole without a shoe.

## What people get wrong

- **"The loss is flat, so it has stopped learning."** The flow loss falls quickly and then hardly moves, because most of it is noise that nobody can predict. The pictures go on improving. Draw samples at every save point.
- **"It draws garbage, so the transformer is wrong."** Rebuild a few real pictures with the autoencoder first. If those are blurred, no generator can do better.
- **"I'll add the evaluation at the end."** Then you'll find out at the end that you kept nothing back.
- **"More guidance is better."** See the table.
- **"It's only a toy."** The recipe is the same in models that are a thousand times larger. You change numbers, not ideas.

## Try it yourself

{% include viz.html type="generator-gallery" %}

These are the pictures that our trained model really drew. Each picture starts from the same noise, whatever you set. (The first three save points come from a second run with the same settings, because the first run had overwritten its own.)

1. With **Guidance**, move from 0 to 8. At 0 the caption is ignored. Where do the pictures look best to you? (To us at 2 and 3. At 1 some garments are ragged. At 8 there are holes in the cloth, and the three rows look alike.)
2. Switch to **Steps**. How few are enough? Watch the outlines. (Four come close to the final picture, for a sixth of the work. One step gives a blur in the right colour.)
3. Switch to **Training**, and go through the save points from the start. What comes first, colour or shape? (Colour. After 300 steps the colours obey, and there is no garment yet.)
4. The last three columns are pairs that training never showed. Can you tell them from the others? (We can't. The purple boots are as clean as the blue sneakers.)

## Getting the data ready

- **Download once, and check it.** `fashion` compares each file with its published checksum. A download that broke off gives strange errors a thousand lines later.
- **Pad from 28 to 32 pixels**, so that the size can be halved again and again.
- **Colour by brightness.** Folds and shadows of the grey picture stay visible. A flat colour would throw away half of the information.
- **Leave things out of the captions.** One caption in ten doesn't name the colour, and half leave out the background. So "a bag" works too, and the model learns that an unnamed thing may be anything. This is the job of varied captions in [Data for Image Models](/ai/images/image-training-data/), on a small scale.
- **Write four captions for each picture** in advance, and choose one at random each time.

## Build it by hand

You will read the program in the order in which it runs. The full text is under "In code", and as a file: <a href="/assets/labs/image_generator.py" download>image_generator.py</a>. You need PyTorch, NumPy, and Pillow for saving pictures. The pieces below are the heart of it. The file adds the download, the made-up shapes, the judge with `colour_of`, and `train` and `evaluate`, which call everything in turn.

### Build 1: Coloured garments with captions

First the small world that all parts share. `HELD_OUT` is the line from Step 2.

```python
import math
import time

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

DEVICE = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"
GARMENTS = ["tshirt", "trousers", "pullover", "dress", "coat", "sandal", "shirt", "sneaker", "bag", "boot"]
COLOURS = {"red": (.85, .12, .12), "orange": (.95, .50, .05), "yellow": (.95, .85, .10), "green": (.12, .60, .20),
           "blue": (.12, .30, .85), "purple": (.50, .15, .70), "pink": (.98, .55, .75), "grey": (.50, .50, .50)}
GROUNDS = {"white": (.97, .97, .97), "black": (.04, .04, .04), "sand": (.87, .78, .60)}
HELD_OUT = {("purple", "boot"), ("green", "bag"), ("red", "trousers"), ("yellow", "sneaker"), ("blue", "dress")}
WORDS = ["<pad>", "a", "on", "background", *GARMENTS, *COLOURS, *GROUNDS]
WORD_ID = {w: i for i, w in enumerate(WORDS)}
TEXT_LEN, SIDE, LATENT = 7, 8, 8                          # words per caption; the latent is 8 x 8 with 8 channels
```

Then the brush:

```python
def paint(grey, labels, rng):
    """Colour every garment, put it on a background, and write the caption. Returns images in -1..1 and facts."""
    names, grounds = list(COLOURS), list(GROUNDS)
    colour, ground = rng.integers(0, len(names), len(grey)), rng.integers(0, len(grounds), len(grey))
    for i, g in enumerate(labels):                         # some pairs are never shown in training
        while (names[colour[i]], GARMENTS[g]) in HELD_OUT:
            colour[i] = rng.integers(0, len(names))
    g = grey[:, None].astype(np.float32) / 255
    cover = np.clip(g * 4, 0, 1)                           # 1 on the garment, 0 on the background
    c = np.array(list(COLOURS.values()), np.float32)[colour][:, :, None, None]
    b = np.array(list(GROUNDS.values()), np.float32)[ground][:, :, None, None]
    return (cover * c * (.45 + .75 * g) + (1 - cover) * b).clip(0, 1) * 2 - 1, colour, ground
```

`cover` is 1 on the garment and 0 beside it, with soft edges. The `while` loop is the line that keeps the five pairs away.

### Build 2: Captions become numbers

```python
def caption(garment, colour=None, ground=None) -> str:
    words = ["a"] + ([colour] if colour else []) + [garment]
    return " ".join(words + (["on", "a", ground, "background"] if ground else []))


def write_captions(labels, colour, ground, rng):
    """People leave things out, so captions do too: a colour is missing in 1 of 10, the background in half."""
    names, grounds, r = list(COLOURS), list(GROUNDS), rng.random((len(labels), 2))
    return [caption(GARMENTS[g], names[c] if a > .1 else None, grounds[b] if d > .5 else None)
            for g, c, b, (a, d) in zip(labels, colour, ground, r)]


def tokenize(captions) -> torch.Tensor:
    ids = [[WORD_ID[w] for w in c.split()] for c in captions]
    return torch.tensor([i + [0] * (TEXT_LEN - len(i)) for i in ids])
```

Twenty-four words are the whole language, and `<pad>` fills up the short captions. A large model would use a trained [text encoder](/ai/images/text-to-image/) here. Ours learns its words from scratch, which works because there are so few.

### Build 3: The autoencoder

```python
class Res(nn.Module):
    def __init__(self, ch):
        super().__init__()
        self.net = nn.Sequential(nn.GroupNorm(8, ch), nn.SiLU(), nn.Conv2d(ch, ch, 3, padding=1),
                                 nn.GroupNorm(8, ch), nn.SiLU(), nn.Conv2d(ch, ch, 3, padding=1))

    def forward(self, x):
        return x + self.net(x)


class Autoencoder(nn.Module):
    def __init__(self, ch=32):
        super().__init__()
        self.enc = nn.Sequential(nn.Conv2d(3, ch, 3, padding=1), Res(ch), nn.Conv2d(ch, 2 * ch, 4, 2, 1), Res(2 * ch),
                                 nn.Conv2d(2 * ch, 4 * ch, 4, 2, 1), Res(4 * ch), nn.Conv2d(4 * ch, 2 * LATENT, 1))
        self.dec = nn.Sequential(nn.Conv2d(LATENT, 4 * ch, 3, padding=1), Res(4 * ch),
                                 nn.Upsample(scale_factor=2), nn.Conv2d(4 * ch, 2 * ch, 3, padding=1), Res(2 * ch),
                                 nn.Upsample(scale_factor=2), nn.Conv2d(2 * ch, ch, 3, padding=1), Res(ch),
                                 nn.Conv2d(ch, 3, 3, padding=1))

    def encode(self, x):
        return self.enc(x).chunk(2, dim=1)                 # the mean and the log-variance of each latent number


def autoencoder_loss(ae, x):
    mean, logvar = ae.encode(x)
    z = mean + torch.randn_like(mean) * (.5 * logvar).exp()
    kl = .5 * (mean ** 2 + logvar.exp() - 1 - logvar).mean()
    return F.l1_loss(ae.dec(z).float(), x) + 1e-3 * kl
```

3,072 numbers become 512. The encoder gives a mean and a spread, as in [Image Autoencoders](/ai/images/image-autoencoders/), and the pull towards the bell curve is weak: a thousandth. Both parts are averages here, the error over 3,072 numbers and the pull over 512. In a program that adds them up, the same balance needs the weight 0.006.

### Build 4: The transformer block

```python
class Block(nn.Module):
    def __init__(self, dim, heads):
        super().__init__()
        self.heads = heads
        self.norm1, self.norm2 = nn.LayerNorm(dim, elementwise_affine=False), nn.LayerNorm(dim, elementwise_affine=False)
        self.qkv, self.out = nn.Linear(dim, 3 * dim), nn.Linear(dim, dim)
        self.mlp = nn.Sequential(nn.Linear(dim, 4 * dim), nn.GELU(), nn.Linear(4 * dim, dim))
        self.own = nn.Parameter(torch.zeros(6, dim))       # this block's correction to the shared time signal

    def forward(self, x, time_signal):
        shift1, scale1, gate1, shift2, scale2, gate2 = (time_signal + self.own).unbind(1)
        h = self.norm1(x) * (1 + scale1[:, None]) + shift1[:, None]
        q, k, v = self.qkv(h).view(len(x), -1, 3, self.heads, x.shape[-1] // self.heads).permute(2, 0, 3, 1, 4)
        h = F.scaled_dot_product_attention(F.normalize(q, dim=-1) * 8, F.normalize(k, dim=-1), v,
                                           scale=1.0)      # unit-length queries and keys keep the scores bounded
        x = x + gate1[:, None] * self.out(h.transpose(1, 2).flatten(2))
        h = self.norm2(x) * (1 + scale2[:, None]) + shift2[:, None]
        return x + gate2[:, None] * self.mlp(h)
```

Three things differ from the block in your GPT. There is no mask, because a picture has no future to hide. The *time* enters each block as a shift, a scale and a gate, and all gates start at zero, so an untrained block does nothing at all. And queries and keys are brought to length 1, which keeps the scores from growing.

### Build 5: The flow transformer

```python
class FlowTransformer(nn.Module):
    def __init__(self, dim=160, depth=6, heads=4):
        super().__init__()
        self.words = nn.Embedding(len(WORDS), dim)
        self.patch = nn.Linear(LATENT, dim)
        self.place = nn.Parameter(torch.randn(1, TEXT_LEN + SIDE * SIDE, dim) * .02)
        self.time = nn.Sequential(nn.Linear(64, dim), nn.SiLU(), nn.Linear(dim, 6 * dim))
        self.blocks = nn.ModuleList(Block(dim, heads) for _ in range(depth))
        self.norm, self.head = nn.LayerNorm(dim), nn.Linear(dim, LATENT)
        for layer in (self.time[2], self.head):            # start as "do nothing": every gate and the output are zero
            nn.init.zeros_(layer.weight)
            nn.init.zeros_(layer.bias)

    def forward(self, z, t, text):
        angles = 1000 * t[:, None] * torch.exp(-np.log(10000) * torch.arange(32, device=z.device) / 32)
        signal = self.time(torch.cat([angles.sin(), angles.cos()], 1)).view(len(z), 6, -1)
        x = torch.cat([self.words(text), self.patch(z.flatten(2).transpose(1, 2))], 1) + self.place
        for block in self.blocks:
            x = block(x, signal)
        return self.head(self.norm(x[:, TEXT_LEN:])).transpose(1, 2).view_as(z)
```

Words and latent patches stand in one sequence, and everything may look at everything. The output is read at the 64 picture positions only.

### Build 6: The loss

```python
def flow_loss(model, z, text):
    t = torch.sigmoid(torch.randn(len(z), device=z.device))          # mostly middling noise levels
    noise = torch.randn_like(z)
    noisy = (1 - t[:, None, None, None]) * z + t[:, None, None, None] * noise
    text = text * (torch.rand(len(z), 1, device=z.device) > .1)      # one caption in ten is blanked
    return F.mse_loss(model(noisy, t, text).float(), noise - z)
```

Four lines, all from [Flow Matching](/ai/images/flow-matching/). Compare: mix, ask, subtract, square. Blanking one caption in ten teaches the model to draw without one, which guidance needs.

### Build 7: Drawing

```python
@torch.no_grad()
def sample(model, text, steps=25, guidance=3.0, seed=0):
    """Walk from noise to a latent. At each step ask twice, with and without the caption, and exaggerate."""
    z = torch.randn(len(text), LATENT, SIDE, SIDE, generator=torch.Generator().manual_seed(seed)).to(DEVICE)
    times = torch.linspace(1, 0, steps + 1)
    for t, following in zip(times[:-1], times[1:]):
        both = model(z.repeat(2, 1, 1, 1), t.repeat(2 * len(z)).to(DEVICE), torch.cat([text, text * 0]))
        with_text, without = both.chunk(2)
        z = z + (following - t) * (without + guidance * (with_text - without))
    return z
```

### Build 8: One training loop for all

```python
def fit(name, model, loss_fn, n, steps, batch, lr, folder=None, half=False, average=None):
    """The same loop trains all three networks: AdamW, a warm-up, a cosine decay, clipped gradients, and save points."""
    params = list(model.parameters())
    opt = torch.optim.AdamW(params, lr=lr, weight_decay=.01, betas=(.9, .99))
    plan = lambda s: lr * min(1, (s + 1) / min(200, steps / 5)) * (.55 + .45 * math.cos(math.pi * s / steps))
    point, first = folder / f"{name}_{steps}.pt" if folder else None, 0
    if point and point.exists():                           # an earlier run was cut off, or finished: carry on from there
        kept = torch.load(point, map_location=DEVICE, weights_only=True)
        model.load_state_dict(kept["model"])
        opt.load_state_dict(kept["opt"])
        if average:
            average.load_state_dict(kept["average"])
        first = kept["step"]
        print(f"  {name}: continuing from step {first}")
    total, seen, start = 0.0, 0, time.time()
    for step in range(first + 1, steps + 1):
        opt.param_groups[0]["lr"] = plan(step - 1)
        with torch.autocast(DEVICE, dtype=torch.bfloat16, enabled=half):   # 16-bit arithmetic, 32-bit weights
            loss = loss_fn(torch.randint(0, n, (batch,)))
        opt.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(params, 1.0)
        opt.step()
        if average:                                        # a slow-moving average of the weights, used for sampling
            with torch.no_grad():
                for slow, fast in zip(average.parameters(), params):
                    slow.lerp_(fast, 1 - min(.999, 1 - 10 / steps))
        total, seen = total + loss.item(), seen + 1
        if step % max(1, steps // 10) == 0:
            print(f"  {name} step {step:6d}: loss {total / seen:.3f}  ({time.time() - start:.0f} s)", flush=True)
            total, seen = 0.0, 0
        if point and (step % 250 == 0 or step == steps):
            torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "step": step,
                        "average": average.state_dict() if average else None}, point.with_suffix(".part"))
            point.with_suffix(".part").replace(point)      # a crash while saving cannot destroy the old save point
```

A warm-up, a falling learning rate, clipped gradients, a slow average of the weights, and save points. The first three are in [Training in Practice](/ai/neural-networks/training-in-practice/), the average is in [Diffusion Models](/ai/images/diffusion-models/), and the save points are in [PyTorch for This Track](/ai/images/pytorch/). The save point is first written under another name and then renamed, so that a crash in the middle of writing can't destroy the last good one.

### Build 9: Does it obey?

```python
@torch.no_grad()
def obeyed(kit, x, asked):
    """How often is the garment right, the colour right, and both? `asked` holds (colour, garment) for each picture."""
    garment = kit["judge"](x).argmax(1).cpu() == torch.tensor([GARMENTS.index(g) for _, g in asked])
    colour = colour_of(x).cpu() == torch.tensor([list(COLOURS).index(c) for c, _ in asked])
    return [100 * float(v.float().mean()) for v in (garment, colour, garment & colour)]
```

The judge names the garment, and simple arithmetic names the colour. No large model needed.

### Check it

1. `python image_generator.py` prints the rehearsal. Losses must fall in all three networks.
2. `python image_generator.py train` downloads the data and trains. Stop it with Ctrl-C and start it again: it continues from the last save point.
3. `python image_generator.py sample "a purple boot"` writes `sample.png`.
4. `python image_generator.py evaluate` prints the tables from Step 6.

**Break it on purpose.** Give the captions to the wrong pictures. In `flow_loss`, keep the line that blanks captions, and shuffle them on the next line:

```text
    text = text * (torch.rand(len(z), 1, device=z.device) > .1)      # as before
    text = text[torch.randperm(len(text))]                           # new
```

Rehearse with both versions and compare the last loss of the flow: 0.63 before, 0.62 after. That difference is luck, since the unchanged program ends anywhere between 0.61 and 0.63. Nothing crashes, and nothing in the log tells you that the model is learning to ignore you. Only the evaluation would, after the long run. This is why you look at pairs of pictures and captions *before* you train.

### Take it further

Exercises 1, 2 and 5 change the data. Train them in a folder of their own, for example with `--folder stripes`, and copy the four `.gz` files there to save the download. In the old folder `train` finds finished save points, trains nothing, and hands you the old model.

1. Add stripes and dots, with words for them. What has to change? (The data, the word list, and one number that is easy to miss: "a red striped bag on a white background" has eight words, and `TEXT_LEN` is seven.)
2. Remove "black" from all training pictures of bags. Can it draw a bag on black? (Yes. A smaller model of ours, trained without such pictures, drew 140 of them. The judge called every one a bag, 99% had the right colour, and 99% stood on black.)
3. Replace the judge's Fréchet distance by one on raw pixels. Do the rankings in the guidance table change? (Yes. By the judge's features, guidance 0 comes last, since it ignores every caption. By raw pixels it beats 5 and 8. And pixels hardly notice how well something is drawn. By them, the best drawings of our smaller model were 1.1 times as far from the real pictures as other real pictures are. By the features it was 11 times.)
4. Distil it to four steps with the reflow idea from [Flow Matching](/ai/images/flow-matching/). (Let the model draw some thousand pictures with guidance, keep each result with its noise, and train a copy on the straight line between the two. With 6,400 pairs and our smaller model, four steps were about as good as before. But the guidance is now built in, so they cost 4 runs of the network and not 8. The surprise is the *single* step. It gets 81% right, where the old model's gets 39%.)
5. Give it real photographs: 3,670 flower pictures (all CC BY) are in TensorFlow's `flower_photos.tgz`. Start with 64 × 64 pixels and a deeper autoencoder, and expect to need a graphics card.
6. Mark its pictures with the watermark from [Safe Image Generation](/ai/safety/safe-image-generation/). (Set `SIDE` to 32 there, bring the pictures to 0..1, and mark all three colours alike. The carpet then has 64 tiles in place of 1,024, so the detector has far less to add up. At the strength of that page, 1.5%, it finds the mark in one picture out of three. At 6% it finds nearly all, and on a plain background you can see the tiles.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
data:         colour the garments, write captions, keep five pairs out
judge:        train a classifier on shapes, never touch it again
autoencoder:  train on pixels, check by rebuilding test pictures, freeze
encode:       every picture → latent, scaled to mean 0 and spread 1

train the flow:
    z, caption = a batch
    t = random, mostly in the middle
    noisy = (1 - t) * z + t * noise
    loss = (model(noisy, t, caption or nothing) - (noise - z))²

draw(caption):
    z = noise
    for t from 1 down to 0:
        z = z - step * (without + guidance * (with_caption - without))
    return decode(z)

evaluate: garment right? colour right? on seen and on unseen pairs, for several guidances and steps
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""A small text-to-image model, built the way large ones are: data, captions, autoencoder, latent flow transformer.

    python image_generator.py                        rehearsal on made-up shapes: does every part work?
    python image_generator.py train                  download Fashion-MNIST, then train the three networks
    python image_generator.py sample "a red bag"     draw eight pictures of a caption into sample.png
    python image_generator.py evaluate               measure the trained model
"""
import argparse
import copy
import gzip
import hashlib
import math
import time
import urllib.request
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

DEVICE = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"
URL = "https://storage.googleapis.com/tensorflow/tf-keras-datasets/"
FILES = {"train-images-idx3-ubyte.gz": "8d4fb7e6c68d591d4c3dfef9ec88bf0d",
         "train-labels-idx1-ubyte.gz": "25c81989df183df01b3e8a0aad5dffbe",
         "t10k-images-idx3-ubyte.gz": "bef4ecab320f06d8554ea6380940ec79",
         "t10k-labels-idx1-ubyte.gz": "bb300cfdad3c16e7a12a480ee83cd310"}
GARMENTS = ["tshirt", "trousers", "pullover", "dress", "coat", "sandal", "shirt", "sneaker", "bag", "boot"]
COLOURS = {"red": (.85, .12, .12), "orange": (.95, .50, .05), "yellow": (.95, .85, .10), "green": (.12, .60, .20),
           "blue": (.12, .30, .85), "purple": (.50, .15, .70), "pink": (.98, .55, .75), "grey": (.50, .50, .50)}
GROUNDS = {"white": (.97, .97, .97), "black": (.04, .04, .04), "sand": (.87, .78, .60)}
HELD_OUT = {("purple", "boot"), ("green", "bag"), ("red", "trousers"), ("yellow", "sneaker"), ("blue", "dress")}
WORDS = ["<pad>", "a", "on", "background", *GARMENTS, *COLOURS, *GROUNDS]
WORD_ID = {w: i for i, w in enumerate(WORDS)}
TEXT_LEN, SIDE, LATENT = 7, 8, 8                          # words per caption; the latent is 8 x 8 with 8 channels


# ---- 1. data -----------------------------------------------------------------------------------------------------
def fashion(folder: Path, split: str):
    """Grey 28x28 garments and their labels, downloaded once and checked against the published checksums."""
    folder.mkdir(parents=True, exist_ok=True)
    raw = []
    for name in [f for f in FILES if f.startswith(split)]:
        path = folder / name
        if not path.exists():
            urllib.request.urlretrieve(URL + name, path)
        data = path.read_bytes()
        if hashlib.md5(data).hexdigest() != FILES[name]:
            raise SystemExit(f"{path} is damaged: delete it and run again")
        raw.append(gzip.decompress(data))
    images = np.frombuffer(raw[0], np.uint8, offset=16).reshape(-1, 28, 28)
    return np.pad(images, ((0, 0), (2, 2), (2, 2))), np.frombuffer(raw[1], np.uint8, offset=8).astype(int)


def shapes(n: int, rng):
    """Made-up garments for the rehearsal: ellipses whose width and height depend on the class."""
    labels = rng.integers(0, 10, n)
    y, x = np.mgrid[-1:1:32j, -1:1:32j]
    w, h = .25 + .06 * labels[:, None, None], .85 - .06 * labels[:, None, None]
    return (200 * ((x / w) ** 2 + (y / h) ** 2 < 1)).astype(np.uint8), labels


def paint(grey, labels, rng):
    """Colour every garment, put it on a background, and write the caption. Returns images in -1..1 and facts."""
    names, grounds = list(COLOURS), list(GROUNDS)
    colour, ground = rng.integers(0, len(names), len(grey)), rng.integers(0, len(grounds), len(grey))
    for i, g in enumerate(labels):                         # some pairs are never shown in training
        while (names[colour[i]], GARMENTS[g]) in HELD_OUT:
            colour[i] = rng.integers(0, len(names))
    g = grey[:, None].astype(np.float32) / 255
    cover = np.clip(g * 4, 0, 1)                           # 1 on the garment, 0 on the background
    c = np.array(list(COLOURS.values()), np.float32)[colour][:, :, None, None]
    b = np.array(list(GROUNDS.values()), np.float32)[ground][:, :, None, None]
    return (cover * c * (.45 + .75 * g) + (1 - cover) * b).clip(0, 1) * 2 - 1, colour, ground


def caption(garment, colour=None, ground=None) -> str:
    words = ["a"] + ([colour] if colour else []) + [garment]
    return " ".join(words + (["on", "a", ground, "background"] if ground else []))


def write_captions(labels, colour, ground, rng):
    """People leave things out, so captions do too: a colour is missing in 1 of 10, the background in half."""
    names, grounds, r = list(COLOURS), list(GROUNDS), rng.random((len(labels), 2))
    return [caption(GARMENTS[g], names[c] if a > .1 else None, grounds[b] if d > .5 else None)
            for g, c, b, (a, d) in zip(labels, colour, ground, r)]


def tokenize(captions) -> torch.Tensor:
    ids = [[WORD_ID[w] for w in c.split()] for c in captions]
    return torch.tensor([i + [0] * (TEXT_LEN - len(i)) for i in ids])


# ---- 2. the autoencoder: 32 x 32 x 3 pixels to 8 x 8 x 8 latents and back ------------------------------------------
class Res(nn.Module):
    def __init__(self, ch):
        super().__init__()
        self.net = nn.Sequential(nn.GroupNorm(8, ch), nn.SiLU(), nn.Conv2d(ch, ch, 3, padding=1),
                                 nn.GroupNorm(8, ch), nn.SiLU(), nn.Conv2d(ch, ch, 3, padding=1))

    def forward(self, x):
        return x + self.net(x)


class Autoencoder(nn.Module):
    def __init__(self, ch=32):
        super().__init__()
        self.enc = nn.Sequential(nn.Conv2d(3, ch, 3, padding=1), Res(ch), nn.Conv2d(ch, 2 * ch, 4, 2, 1), Res(2 * ch),
                                 nn.Conv2d(2 * ch, 4 * ch, 4, 2, 1), Res(4 * ch), nn.Conv2d(4 * ch, 2 * LATENT, 1))
        self.dec = nn.Sequential(nn.Conv2d(LATENT, 4 * ch, 3, padding=1), Res(4 * ch),
                                 nn.Upsample(scale_factor=2), nn.Conv2d(4 * ch, 2 * ch, 3, padding=1), Res(2 * ch),
                                 nn.Upsample(scale_factor=2), nn.Conv2d(2 * ch, ch, 3, padding=1), Res(ch),
                                 nn.Conv2d(ch, 3, 3, padding=1))

    def encode(self, x):
        return self.enc(x).chunk(2, dim=1)                 # the mean and the log-variance of each latent number


def autoencoder_loss(ae, x):
    mean, logvar = ae.encode(x)
    z = mean + torch.randn_like(mean) * (.5 * logvar).exp()
    kl = .5 * (mean ** 2 + logvar.exp() - 1 - logvar).mean()
    return F.l1_loss(ae.dec(z).float(), x) + 1e-3 * kl


# ---- 3. the flow transformer: caption + noisy latent in, velocity out ------------------------------------------------
class Block(nn.Module):
    def __init__(self, dim, heads):
        super().__init__()
        self.heads = heads
        self.norm1, self.norm2 = nn.LayerNorm(dim, elementwise_affine=False), nn.LayerNorm(dim, elementwise_affine=False)
        self.qkv, self.out = nn.Linear(dim, 3 * dim), nn.Linear(dim, dim)
        self.mlp = nn.Sequential(nn.Linear(dim, 4 * dim), nn.GELU(), nn.Linear(4 * dim, dim))
        self.own = nn.Parameter(torch.zeros(6, dim))       # this block's correction to the shared time signal

    def forward(self, x, time_signal):
        shift1, scale1, gate1, shift2, scale2, gate2 = (time_signal + self.own).unbind(1)
        h = self.norm1(x) * (1 + scale1[:, None]) + shift1[:, None]
        q, k, v = self.qkv(h).view(len(x), -1, 3, self.heads, x.shape[-1] // self.heads).permute(2, 0, 3, 1, 4)
        h = F.scaled_dot_product_attention(F.normalize(q, dim=-1) * 8, F.normalize(k, dim=-1), v,
                                           scale=1.0)      # unit-length queries and keys keep the scores bounded
        x = x + gate1[:, None] * self.out(h.transpose(1, 2).flatten(2))
        h = self.norm2(x) * (1 + scale2[:, None]) + shift2[:, None]
        return x + gate2[:, None] * self.mlp(h)


class FlowTransformer(nn.Module):
    def __init__(self, dim=160, depth=6, heads=4):
        super().__init__()
        self.words = nn.Embedding(len(WORDS), dim)
        self.patch = nn.Linear(LATENT, dim)
        self.place = nn.Parameter(torch.randn(1, TEXT_LEN + SIDE * SIDE, dim) * .02)
        self.time = nn.Sequential(nn.Linear(64, dim), nn.SiLU(), nn.Linear(dim, 6 * dim))
        self.blocks = nn.ModuleList(Block(dim, heads) for _ in range(depth))
        self.norm, self.head = nn.LayerNorm(dim), nn.Linear(dim, LATENT)
        for layer in (self.time[2], self.head):            # start as "do nothing": every gate and the output are zero
            nn.init.zeros_(layer.weight)
            nn.init.zeros_(layer.bias)

    def forward(self, z, t, text):
        angles = 1000 * t[:, None] * torch.exp(-np.log(10000) * torch.arange(32, device=z.device) / 32)
        signal = self.time(torch.cat([angles.sin(), angles.cos()], 1)).view(len(z), 6, -1)
        x = torch.cat([self.words(text), self.patch(z.flatten(2).transpose(1, 2))], 1) + self.place
        for block in self.blocks:
            x = block(x, signal)
        return self.head(self.norm(x[:, TEXT_LEN:])).transpose(1, 2).view_as(z)


def flow_loss(model, z, text):
    t = torch.sigmoid(torch.randn(len(z), device=z.device))          # mostly middling noise levels
    noise = torch.randn_like(z)
    noisy = (1 - t[:, None, None, None]) * z + t[:, None, None, None] * noise
    text = text * (torch.rand(len(z), 1, device=z.device) > .1)      # one caption in ten is blanked
    return F.mse_loss(model(noisy, t, text).float(), noise - z)


@torch.no_grad()
def sample(model, text, steps=25, guidance=3.0, seed=0):
    """Walk from noise to a latent. At each step ask twice, with and without the caption, and exaggerate."""
    z = torch.randn(len(text), LATENT, SIDE, SIDE, generator=torch.Generator().manual_seed(seed)).to(DEVICE)
    times = torch.linspace(1, 0, steps + 1)
    for t, following in zip(times[:-1], times[1:]):
        both = model(z.repeat(2, 1, 1, 1), t.repeat(2 * len(z)).to(DEVICE), torch.cat([text, text * 0]))
        with_text, without = both.chunk(2)
        z = z + (following - t) * (without + guidance * (with_text - without))
    return z


# ---- 4. the judge: a separate classifier that scores the pictures ----------------------------------------------------
class Judge(nn.Module):
    def __init__(self):
        super().__init__()
        self.body = nn.Sequential(nn.Conv2d(1, 32, 3, 2, 1), nn.ReLU(), nn.Conv2d(32, 64, 3, 2, 1), nn.ReLU(),
                                  nn.Conv2d(64, 96, 3, 2, 1), nn.ReLU(), nn.Flatten(), nn.Linear(96 * 16, 64))
        self.head = nn.Linear(64, len(GARMENTS))

    def features(self, x):
        """Look at the shape only: how far each pixel is from the background colour in the corner."""
        return self.body((x - x[:, :, :1, :1]).abs().mean(1, keepdim=True))

    def forward(self, x):
        return self.head(F.relu(self.features(x)))


def colour_of(x):
    """The palette colour nearest to the garment's average colour, brightness aside."""
    cover = ((x - x[:, :, :1, :1]).abs().mean(1, keepdim=True) > .15).float()
    mean = ((x + 1) / 2 * cover).sum((2, 3)) / cover.sum((2, 3)).clamp(min=1)
    palette = torch.tensor(list(COLOURS.values()), device=x.device)
    return (F.normalize(mean, dim=1) @ F.normalize(palette, dim=1).T).argmax(1)


def frechet(a, b) -> float:
    """The distance between two clouds of feature vectors, each described by its mean and covariance."""
    a, b = a.cpu().double(), b.cpu().double()              # in this order: an Apple chip has no 64-bit numbers
    ca, cb = torch.cov(a.T), torch.cov(b.T)
    cross = torch.linalg.eigvals(ca @ cb).real.clamp(min=0).sqrt().sum()
    return float(((a.mean(0) - b.mean(0)) ** 2).sum() + ca.trace() + cb.trace() - 2 * cross)


# ---- 5. training -----------------------------------------------------------------------------------------------------
def fit(name, model, loss_fn, n, steps, batch, lr, folder=None, half=False, average=None):
    """The same loop trains all three networks: AdamW, a warm-up, a cosine decay, clipped gradients, and save points."""
    params = list(model.parameters())
    opt = torch.optim.AdamW(params, lr=lr, weight_decay=.01, betas=(.9, .99))
    plan = lambda s: lr * min(1, (s + 1) / min(200, steps / 5)) * (.55 + .45 * math.cos(math.pi * s / steps))
    point, first = folder / f"{name}_{steps}.pt" if folder else None, 0
    if point and point.exists():                           # an earlier run was cut off, or finished: carry on from there
        kept = torch.load(point, map_location=DEVICE, weights_only=True)
        model.load_state_dict(kept["model"])
        opt.load_state_dict(kept["opt"])
        if average:
            average.load_state_dict(kept["average"])
        first = kept["step"]
        print(f"  {name}: continuing from step {first}")
    total, seen, start = 0.0, 0, time.time()
    for step in range(first + 1, steps + 1):
        opt.param_groups[0]["lr"] = plan(step - 1)
        with torch.autocast(DEVICE, dtype=torch.bfloat16, enabled=half):   # 16-bit arithmetic, 32-bit weights
            loss = loss_fn(torch.randint(0, n, (batch,)))
        opt.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(params, 1.0)
        opt.step()
        if average:                                        # a slow-moving average of the weights, used for sampling
            with torch.no_grad():
                for slow, fast in zip(average.parameters(), params):
                    slow.lerp_(fast, 1 - min(.999, 1 - 10 / steps))
        total, seen = total + loss.item(), seen + 1
        if step % max(1, steps // 10) == 0:
            print(f"  {name} step {step:6d}: loss {total / seen:.3f}  ({time.time() - start:.0f} s)", flush=True)
            total, seen = 0.0, 0
        if point and (step % 250 == 0 or step == steps):
            torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "step": step,
                        "average": average.state_dict() if average else None}, point.with_suffix(".part"))
            point.with_suffix(".part").replace(point)      # a crash while saving cannot destroy the old save point


def train(grey, labels, steps, batch, size, folder=None, half=False):
    rng = np.random.default_rng(0)
    torch.manual_seed(0)
    painted, colour, ground = paint(grey, labels, rng)
    images, y = torch.tensor(painted, dtype=torch.float32), torch.tensor(labels)
    text = torch.stack([tokenize(write_captions(labels, colour, ground, rng)) for _ in range(4)])  # 4 per picture
    how = {"batch": batch, "folder": folder, "half": half}

    judge, ae = Judge().to(DEVICE), Autoencoder().to(DEVICE)
    fit("judge", judge, lambda i: F.cross_entropy(judge(images[i].to(DEVICE)).float(), y[i].to(DEVICE)),
        len(images), steps[0], lr=2e-3, **how)
    fit("autoencoder", ae, lambda i: autoencoder_loss(ae, images[i].to(DEVICE)), len(images), steps[1], lr=2e-3, **how)
    with torch.no_grad():                                  # encode every picture once, then never touch pixels again
        z = torch.cat([ae.encode(images[i:i + 500].to(DEVICE))[0].cpu() for i in range(0, len(images), 500)])
    centre, spread = z.mean((0, 2, 3), keepdim=True), z.std((0, 2, 3), keepdim=True)
    z = (z - centre) / spread

    model = FlowTransformer(**size).to(DEVICE)
    average = copy.deepcopy(model).requires_grad_(False)
    print(f"  the flow transformer has {sum(p.numel() for p in model.parameters()) / 1e6:.1f} million weights")
    fit("flow", model, lambda i: flow_loss(model, z[i].to(DEVICE), text[torch.randint(0, 4, (len(i),)), i].to(DEVICE)),
        len(z), steps[2], lr=1e-3, average=average, **how)
    return {"judge": judge, "ae": ae, "flow": average, "centre": centre.to(DEVICE), "spread": spread.to(DEVICE)}


def load(path):
    """Rebuild the networks and fill in the weights. With weights_only, loading cannot run anybody's code."""
    kit = torch.load(path, map_location=DEVICE, weights_only=True)
    for name, net in (("judge", Judge()), ("ae", Autoencoder()), ("flow", FlowTransformer())):
        net.load_state_dict(kit[name])
        kit[name] = net.to(DEVICE).eval()
    return kit


@torch.no_grad()
def draw(kit, captions, seed=0, **how):
    """Captions in, pictures out, 50 at a time: tokenize, sample a latent, undo the scaling, decode."""
    out = []
    for i in range(0, len(captions), 50):
        z = sample(kit["flow"], tokenize(captions[i:i + 50]).to(DEVICE), seed=seed + i, **how)
        out.append(kit["ae"].dec(z * kit["spread"] + kit["centre"]).float().clamp(-1, 1))
    return torch.cat(out)


# ---- 6. evaluation -----------------------------------------------------------------------------------------------------
@torch.no_grad()
def obeyed(kit, x, asked):
    """How often is the garment right, the colour right, and both? `asked` holds (colour, garment) for each picture."""
    garment = kit["judge"](x).argmax(1).cpu() == torch.tensor([GARMENTS.index(g) for _, g in asked])
    colour = colour_of(x).cpu() == torch.tensor([list(COLOURS).index(c) for c, _ in asked])
    return [100 * float(v.float().mean()) for v in (garment, colour, garment & colour)]


@torch.no_grad()
def evaluate(kit, grey, labels, n=500):
    real, colour, ground = paint(grey[:2 * n], labels[:2 * n], np.random.default_rng(1))
    real, judge = torch.tensor(real, dtype=torch.float32, device=DEVICE), kit["judge"]
    guessed = judge(real).argmax(1).cpu() == torch.tensor(labels[:2 * n])
    print(f"judge on real test pictures: {100 * float(guessed.float().mean()):.0f}% of garments right")
    rebuilt = kit["ae"].dec(kit["ae"].encode(real[:n])[0]).float()
    print(f"autoencoder: mean error per pixel {float((rebuilt - real[:n]).abs().mean()) * 127.5:.1f} of 255")

    names, grounds = list(COLOURS), list(GROUNDS)
    print("                        garment  colour    both")
    seen = [(names[c], GARMENTS[g]) for c, g in zip(colour[:n], labels)]          # the same mix as the test pictures
    unseen = sorted(HELD_OUT) * (n // 5)
    others = [(c, g) for _, g in sorted(HELD_OUT) for c in names if (c, g) not in HELD_OUT] * (n // 35)
    for name, asked in (("pairs seen in training", seen), ("pairs never seen", unseen), ("same five, other colours", others)):
        x = draw(kit, [caption(g, c, "white") for c, g in asked])
        print(f"{name:24}" + "".join(f"{v:6.0f}% " for v in obeyed(kit, x, asked)))

    prompts = [caption(g, c, grounds[b]) for (c, g), b in zip(seen, ground)]
    f_real, f_other = judge.features(real[:n]), judge.features(real[n:])
    print(f"Frechet distance, real against other real pictures: {frechet(f_real, f_other):.2f}")
    for option, values in (("guidance", (0.0, 1.0, 2.0, 3.0, 5.0, 8.0)), ("steps", (1, 2, 4, 8, 25, 50))):
        print(f"{option:11}both right   Frechet distance")
        for v in values:
            x = draw(kit, prompts, **{option: v})
            print(f"{v:8.0f}   {obeyed(kit, x, seen)[2]:9.0f}%   {frechet(judge.features(x), f_other):10.2f}", flush=True)


def save_png(x, path, columns):
    from PIL import Image
    x = ((x.cpu().permute(0, 2, 3, 1) + 1) * 127.5).byte().numpy()
    rows = [np.concatenate(x[i:i + columns], 1) for i in range(0, len(x) - columns + 1, columns)]
    Image.fromarray(np.concatenate(rows)).resize((32 * 4 * columns, 32 * 4 * len(rows)), 0).save(path)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse", choices=["rehearse", "train", "sample", "evaluate"])
    p.add_argument("caption", nargs="?", default="a red bag on a white background")
    p.add_argument("--folder", type=Path, default=Path("fashion"))
    p.add_argument("--steps", type=int, default=6000)
    p.add_argument("--guidance", type=float, default=3.0)
    p.add_argument("--half", action="store_true", help="16-bit arithmetic: faster on recent NVIDIA cards and server CPUs")
    a = p.parse_args()
    if a.command == "rehearse":
        grey, labels = shapes(1500, np.random.default_rng(0))
        kit = train(grey, labels, (120, 60, 200), 32, {"dim": 96, "depth": 3})
        asked = [("red", "bag"), ("blue", "coat"), ("green", "tshirt")] * 16
        garment, colour, both = obeyed(kit, draw(kit, [caption(g, c, "white") for c, g in asked]), asked)
        print(f"rehearsal finished: garment right {garment:.0f}%, colour right {colour:.0f}%")
        return
    saved = a.folder / "image_generator.pt"
    if a.command == "train":
        kit = train(*fashion(a.folder, "train"), (1500, 2500, a.steps), 128, {}, a.folder, a.half)
        torch.save({k: v if torch.is_tensor(v) else v.state_dict() for k, v in kit.items()}, saved)
        return
    kit = load(saved)
    with torch.autocast(DEVICE, dtype=torch.bfloat16, enabled=a.half):
        if a.command == "sample":
            save_png(draw(kit, [a.caption] * 8, guidance=a.guidance, seed=int(time.time())), "sample.png", 8)
        else:
            evaluate(kit, *fashion(a.folder, "t10k"))


if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### How do I check a part before the next one leans on it?

`train` runs straight on, and the numbers of Step 3 come only with `evaluate`. But each part leaves its save point in the folder. Put this beside the program as `look.py`, and run it in a second terminal as soon as the autoencoder is done:

```python
"""look.py: how good are the parts so far?"""
from image_generator import *

folder = Path("fashion")
grey, labels = fashion(folder, "t10k")
painted, colour, ground = paint(grey[:1000], labels[:1000], np.random.default_rng(1))
print(*write_captions(labels[:16], colour, ground, np.random.default_rng(1)), sep="\n")


def part(net, name, which="model"):
    net.load_state_dict(torch.load(folder / name, map_location="cpu", weights_only=True)[which])
    return net.to(DEVICE).eval()


real, ae = torch.tensor(painted).to(DEVICE), part(Autoencoder(), "autoencoder_2500.pt")
with torch.no_grad():
    z = ae.encode(real)[0]
    rebuilt = ae.dec(z).clamp(-1, 1)
print(f"mean error per pixel {float((rebuilt - real).abs().mean()) * 127.5:.1f} of 255")
save_png(torch.cat([real[:16], rebuilt[:16]]), "look.png", 8)

if (folder / "flow_6000.pt").exists():
    kit = {"ae": ae, "flow": part(FlowTransformer(), "flow_6000.pt", "average"),
           "centre": z.mean((0, 2, 3), keepdim=True), "spread": z.std((0, 2, 3), keepdim=True)}
    save_png(draw(kit, ["a red bag on a white background"] * 8), "drawn.png", 8)
```

The upper two rows of `look.png` belong to the printed captions, in the same order. The lower two are the same pictures after the autoencoder. If a caption is wrong, or the lower rows are blurred, press Ctrl-C and mend that first. Run it again later, and `drawn.png` shows what the flow can do so far.

### Everything comes out in one colour or as fog

Check the scaling of the latents. If their spread isn't about 1, the noise either drowns them or does nothing. `train` subtracts the mean and divides by the spread for each channel, and `draw` must undo exactly that.

### It draws nice garments and ignores the words

Is the caption still attached to *its* picture after shuffling? Print ten pairs directly from the batch, decoded. Then check that guidance is on and that blank captions occur in training.

### It runs out of memory or is too slow

Halve the batch first: it is the 128 in `main`. Then lower `dim` from 160 to 128, in the first line of `FlowTransformer` and not in `main`, because `load` builds the network with the sizes that stand there. Delete `flow_6000.pt` if you have one. It no longer fits. On a recent graphics card or server processor, add `--half`. Don't reduce the autoencoder: it is trained quickly, and everything depends on it.

### The colours are right and the shapes are mush

The flow needs more steps. Colour is a property of the whole picture and is learned first. Outlines come last.

## Where it shows up

- **This is the layout of Stable Diffusion 3, FLUX, Qwen-Image and Z-Image**: autoencoder, text, flow transformer, guidance. They have thousands of times more weights and pictures, and a trained text encoder.
- **Small generators for one purpose**, with few colours and shapes, are useful themselves: for icons, textures, game items, and test data for other models.

| | This project | A large open model |
| --- | --- | --- |
| Pictures | 60,000 | hundreds of millions to billions |
| Flow transformer | 2 million weights | 3 to 33 billion |
| Text | 24 words, learned here | a trained language model |
| Picture | 32 pixels | 1024 pixels and more |
| Cost | an evening | hundreds of thousands of GPU hours |

[Images at Scale](/ai/images/images-at-scale/) is about the way from the left column to the right one.

## Limits

- **It knows 24 words**, and nothing outside its little world. A caption such as "two bags" stops the program with `KeyError: 'two'`.
- **The judge has blind spots.** Pullover, coat and shirt look alike at this size, for people too.
- **The colours are ours.** Painting grey pictures is much easier than learning colour from photographs.
- **We ran it on one kind of machine.** The full training was done on a processor. The program chooses an NVIDIA or Apple graphics chip if there is one, and we could not test those.

## Check yourself

<details class="check">
<summary>Why encode all pictures before training the flow, and not during it?</summary>
<p>The autoencoder is frozen, so a picture gives the same latent each time. Doing it once saves that work in every one of the thousands of steps.</p>
</details>

<details class="check">
<summary>Your model draws green bags as well as red ones, although it never saw a green bag. What does that show, and what does it not show?</summary>
<p>It shows that colour and garment were learned as separate things that can be combined. It doesn't show that it could handle a word it has never seen, or two objects with different colours.</p>
</details>

<details class="check">
<summary>The Fréchet distance improves with a change, and obedience drops. Which model do you keep?</summary>
<p>That depends on the use. For drawing what a user asks for, obedience comes first. For filling a dataset with varied pictures, the distance matters more. This is why you measure both.</p>
</details>

<details class="check">
<summary>A friend's run gives fog. Which three things do you ask them to show you, in order?</summary>
<p>A few training pictures with captions, then the autoencoder's rebuilt test pictures, then samples at several save points. The first one that looks wrong is the place to search.</p>
</details>
