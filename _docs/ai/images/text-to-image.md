---
title: "Text to Image"
description: "Turn a machine that draws something into one that draws what you asked for. Put words into the network, learn why it half ignores them, and build the trick called guidance that every image tool runs on. Then open up a modern model and name every part."
level: Advanced
time: 28 min
requires:
  python: [torch]
prereqs:
  - /ai/images/flow-matching/
  - /ai/images/vision-transformers/
  - /ai/neural-networks/embeddings/
next:
  - /ai/images/image-training-data/
papers:
  - ho-2022
  - peebles-2022
  - zhang-2023
  - ruiz-2022
  - zeng-2026
---

## The problem

You have a generator that makes lovely pictures. You type "a yellow cube on top of a red ball" and it draws a lovely red cube beside a yellow ball.

It is not that the words were lost. The training loss rewards *plausible* pictures, and a red cube is perfectly plausible. The caption only helps to guess the noise a little better, so the network treats it as a hint among others.

**How do you put words into a picture generator, and how do you make it obey them?**

## Building the idea

### Step 1: Give it the words

The generator is a network that takes a noisy picture and a time. Add a third input: the caption, turned into vectors by a text encoder. Pictures come with captions in training, so nothing else changes. When the words say "red", the noise is easier to guess if you assume red.

There are three ways to bring the words in, and all are in use:

| Way | How it works | Good for |
| --- | --- | --- |
| Turn the dials | One vector scales and shifts every layer | one overall fact: the time, a class, a style |
| Look it up | Picture tokens attend to word tokens (cross-attention) | long captions, cheap |
| Sit together | Words and patches in one sequence, one attention | the finest control, the most compute |

The program on this page uses the first, for a world where a "picture" is four numbers: three of colour and one of height. Captions are two words, such as "red low".

### Step 2: Start by doing nothing

Look at how the dials are connected. Each layer computes `h + gate × layer(...)`, and the caption sets the gate. All the gates **start at zero**, so on the first step each layer passes its input through untouched.

That is a residual connection taken to its end ([Convolutional Networks](/ai/neural-networks/convolutional-networks/)). A deep network that begins as "do nothing" trains stably, and each layer joins in when it has something to add. Zero-starting is worth remembering. It comes back in Step 7.

### Step 3: The plain model half listens

Train it and ask for things:

```text
real pictures: 93% match their caption by our test, spread within one caption 0.59
guidance   does what it was told   spread   'yellow high' (never seen)
       0                  15%        1.29                  2%
       1                  93%        0.62                 82%
```

Look at the row for guidance 1, which is the plain model. It does what it was told 93% of the time. That happens to match the 93% of *real* pictures that pass our strict test, since this world's pictures are noisy. It learned the data faithfully, sloppiness included.

But the last column asks for "yellow high", a combination it never saw: 82%.

On real captions the plain model is far worse. A caption of thirty words constrains the picture weakly, web captions are often wrong, and the network has learned not to trust them.

### Step 4: Ask twice, and exaggerate

Here is the trick that made text-to-image work. During training, blank out one caption in ten. The one network thus learns two jobs: draw something that fits the caption, and draw something.

When sampling, ask it **both** questions at every step:

```text
told    = network(picture, caption)
untold  = network(picture, nothing)
```

The difference between them is *what the caption changes*. So go further in that direction:

```text
direction = untold + guidance · (told − untold)
```

With guidance 1 this is the plain model. With 0 the caption is ignored. With 2 the caption's effect is doubled. This is **classifier-free guidance**. Mind the counting: some tools use `told + guidance · (told − untold)`. There 0 is the plain model, and their 1 is our 2. When a model card asks for a guidance of 0, it means "no guidance", and not "ignore the caption".

```text
guidance   does what it was told   spread   'yellow high' (never seen)
       0                  15%        1.29                  2%
       1                  93%        0.62                 82%
       2                  99%        0.47                100%
       4                  97%        0.38                100%
       8                  90%        0.24                100%
```

At 2, obedience rises from 93% to 99%, and the combination it never saw goes from 82% to 100%.

### Step 5: What it costs

Read the "spread" column. It measures the pictures for one caption, "red low". Real ones vary by 0.59. The plain model gives 0.62. At guidance 2 it is 0.47, and at 8 it is 0.24. The step to 2 costs every caption some of its variety, with every starting seed that we tried.

Exaggerating makes pictures *more typical of the caption than real pictures are*. You get the most apple-like apple, again and again. Push it to 8 and the pictures are shoved past the real ones, out to where the network never trained. A "red high" lands at a height of 7.3, while real ones sit near 1.5. What the network does out there is luck. In this run "green high" loses its colour, and obedience falls back to 90%. Two other seeds kept 97% and 100%. On photographs you see it as burnt colours, plastic skin and hard contrast.

**Guidance trades variety for obedience, and too much can lose both.** Typical settings are 3 to 5 for current models. It also doubles the cost, because the network runs twice per step.

Two refinements are now common. Apply guidance only in the *middle* of the walk: early on it kills variety, late on it does nothing useful. And replace the empty caption with a description of what you do *not* want, "blurry, extra fingers". That is a **negative prompt**, and it works because you are steering away from whatever sits in the "untold" place. Without guidance nothing steers, so a negative prompt does nothing in most fast distilled models.

### Step 6: Inside a modern image model

You now have all the parts. Most text-to-image models of 2026 have four:

1. **Text encoder**: turns the caption into one vector per word piece. It used to be the text half of [CLIP](/ai/multimodal/images-and-text/). It is now usually a frozen language model of several billion weights, because language models understand "to the left of" and "not".
2. **Autoencoder**: between pixels and a [latent grid](/ai/images/image-autoencoders/) 8 or 16 times smaller each way. A few new models do without it and work on pixels.
3. **Diffusion transformer**: cuts the latent into patches, usually 2 × 2, and predicts the [flow direction](/ai/images/flow-matching/) for each. This is the part that gets trained. In open models it has from 0.4 billion weights, for a phone, to 33 billion. The frozen text encoder can be as large as that again.
4. **Sampler**: the loop that walks from noise to latent, with guidance.

The third part was a U-Net until about 2023 ([Detection and Segmentation](/ai/images/detection-and-segmentation/)). A plain transformer replaced it for a simple reason: more compute reliably gave better pictures, along a smooth curve.

Words and patches sit in one sequence. In **dual-stream** blocks each kind has its own weights, and they meet only in attention. In **single-stream** blocks they share everything, which gives more power per weight. Many models use one, the other, or some of each.

How much do the details matter? In 2026 one group ran over 300 controlled experiments and trained a strong 3-billion-weight model on public data only. Their findings are sobering and useful. A single good text encoder with a larger adapter beat several encoders. Telling the network the noise level barely helped. **Long, accurate captions mattered a great deal.** That is the subject of the [next page](/ai/images/image-training-data/).

### Step 7: Control beyond words

Words cannot say "in exactly this pose". Three additions handle the rest:

**ControlNet: add a picture as an instruction.** Copy half of the trained network. Feed the copy a pose, an outline or a depth map, and add its output to the original through connections that **start at zero**. At first the copy changes nothing, so the good model stays good, and control fades in as it learns. With fewer than 50,000 pairs it works.

**LoRA: teach it one new thing.** Your product, your art style, your dog, from a handful of pictures. A small low-rank patch is trained and the model stays frozen ([Fine-Tuning and LoRA](/ai/llms/fine-tuning-and-lora/)). The risk is that the model forgets every other dog. The repair is to mix in ordinary dog pictures, drawn by the model itself, while training.

**Editing models: put the old picture in the sequence.** Add the source picture's patches next to the noisy ones, with the instruction "make it winter". The model attends to the original and copies what the instruction leaves alone. Current models are trained on editing and generation together, and this has replaced many special tools.

## What people get wrong

- **"Guidance makes the picture better."** It makes it more *typical*. Up to a point people prefer that.
- **"The language model draws the picture."** It is frozen and only supplies vectors. It never sees the picture.
- **"A longer prompt confuses it."** Older models cut the text off after 77 tokens. Current ones were trained on long descriptions and do *worse* on short prompts. Tools rewrite your five words into a paragraph behind the scenes.
- **"'No elephants' removes elephants."** With weaker text encoders it adds them, since the vector for "elephant" is in there. Use the negative prompt, if your model runs with guidance.
- **"It cannot count because it is stupid."** Captions in the training data rarely say "five". Data that counts fixes much of it.
- **"The unconditional model is wasted training."** It is one tenth of the captions, and it gives guidance its "untold" half. (There is a way round it: put a random *other* caption in the "untold" place. It works nearly as well, also in our toy.)

## Try it yourself

{% include viz.html type="guidance-lab" %}

Two kinds of picture: "red" ones (left cloud) and "blue" ones (right cloud), which overlap in the middle. You ask for **blue**. The arrow shows, for one dot, the told and untold directions and the exaggerated one.

1. Set **Guidance** to 1 and run. The samples match the blue cloud, including the part that overlaps with red. (12% of them lie on the red side.)
2. Set it to 3. They leave the overlap. Look at the spread. (From left to right it falls from 0.71 to 0.43. Up and down nothing changes, because red and blue don't differ there.)
3. Set it to 8. The samples are packed at the far edge, where there is hardly any real blue picture. (Only one real blue picture in a hundred lies further right than the middle of these.)

## Getting the data ready

- **Caption dropping is part of the data.** Blank about 10%. Without it an empty caption means nothing to the network, and the usual guidance goes wrong. The experiment below shows how.
- **Vary the captions.** For each picture keep a long one, a short one and a list of tags, and pick at random. A model trained only on long ones fails on short prompts.
- **Compute the text vectors once.** The encoder is frozen, so store its output beside the latents. Then billions of frozen weights need not run, or even be loaded, during training. For a small network on small pictures that is half of the work. For one of six billion weights at 1024 pixels it is a hundredth.
- **Hold back combinations.** Decide which pairs, such as "purple boot", never appear, and test on them. It is the only way to know whether the model combines or remembers.

## Build it by hand

You will build a world with two-word captions and one forbidden pair, a network whose layers are steered by the caption, training with dropped captions, and a sampler with guidance. About 90 lines, a little over a minute.

### Build 1: Pictures and captions

```python
import torch
import torch.nn as nn

WORDS = ["", "red", "green", "blue", "yellow", "high", "low"]     # word 0 means "nothing said"
HUE = torch.tensor([[2.0, 0, 0], [0, 2.0, 0], [0, 0, 2.0], [2.0, 2.0, 0]])

def pictures(n, gen, held_out=((3, 0),)):
    """A 'picture' is four numbers: three of colour and one for height. Two words describe it.
    One combination, 'yellow high', is never shown."""
    colour, place = torch.randint(0, 4, (n,), generator=gen), torch.randint(0, 2, (n,), generator=gen)
    for c, p in held_out:
        place[(colour == c) & (place == p)] = 1 - p
    height = torch.where(place == 0, 1.5, -1.5)
    x = torch.cat([HUE[colour], height[:, None]], 1) + 0.6 * torch.randn(n, 4, generator=gen)
    return x, torch.stack([1 + colour, 5 + place], 1)

def obeys(x, words):
    """Do the nearest colour and the side of the middle line match what was asked?"""
    colour = torch.cdist(x[:, :3], HUE).argmin(dim=1) + 1
    place = torch.where(x[:, 3] > 0, 5, 6)
    return 100 * ((colour == words[:, 0]) & (place == words[:, 1])).float().mean().item()
```

Word 0 is the empty word, and it matters later. `held_out` flips every "yellow high" to "yellow low", so the pair never occurs, although each word does.

`obeys` is a strict judge: nearest colour and correct side.

### Build 2: Dials that start at zero

```python
class Generator(nn.Module):
    def __init__(self, width=128):
        super().__init__()
        self.words = nn.Embedding(len(WORDS), width)
        self.come_in = nn.Linear(4 + 1, width)
        self.signals = nn.ModuleList(nn.Linear(width, 3 * width) for _ in range(3))
        self.layers = nn.ModuleList(nn.Sequential(nn.Linear(width, width), nn.SiLU(), nn.Linear(width, width))
                                    for _ in range(3))
        self.norm = nn.LayerNorm(width, elementwise_affine=False)
        self.go_out = nn.Linear(width, 4)
        for s in self.signals:                                      # every block starts by doing nothing
            nn.init.zeros_(s.weight)
            nn.init.zeros_(s.bias)

    def forward(self, x, t, words):
        said = self.words(words).sum(dim=1)                         # what the caption says, as one vector
        h = self.come_in(torch.cat([x, t[:, None]], 1))
        for signal, layer in zip(self.signals, self.layers):
            shift, scale, gate = signal(said).chunk(3, dim=1)       # the caption turns this layer's dials
            h = h + gate * layer(self.norm(h) * (1 + scale) + shift)
        return self.go_out(h)
```

`signal` turns the caption into three vectors for each block. `shift` and `scale` adjust the normalised input, and `gate` decides how much of the layer's result is added. This is the *adaptive layer norm* used in diffusion transformers. The last loop sets the dials to zero.

### Build 3: Training, with silence

```python
def train(gen, blank=0.1, steps=4000):
    model = Generator()
    opt = torch.optim.Adam(model.parameters(), lr=1e-3)
    for _ in range(steps):
        x, words = pictures(256, gen)
        words = words * (torch.rand(256, 1, generator=gen) >= blank)     # now and then, say nothing
        noise, t = torch.randn(256, 4, generator=gen), torch.rand(256, generator=gen)
        noisy = (1 - t[:, None]) * x + t[:, None] * noise
        loss = ((model(noisy, t, words) - (noise - x)) ** 2).mean()
        opt.zero_grad()
        loss.backward()
        opt.step()
    return model
```

It is the flow-matching loop with one new line, the one with `blank`. Multiplying by `False` turns both words into word 0.

### Build 4: Ask twice

```python
@torch.no_grad()
def sample(model, words, guidance, gen, steps=30):
    x = torch.randn(len(words), 4, generator=gen)
    for i in range(steps):
        t = torch.full((len(x),), 1 - i / steps)
        told, untold = model(x, t, words), model(x, t, words * 0)
        x = x - (untold + guidance * (told - untold)) / steps       # 1 is the plain model, more is exaggeration
    return x
```

### Build 5: Turn the dial

```python
torch.manual_seed(0)
gen = torch.Generator().manual_seed(1)
model = train(gen)
real, words = pictures(4000, gen)
never = torch.tensor([[WORDS.index("yellow"), WORDS.index("high")]]).repeat(2000, 1)
print(f"real pictures: {obeys(real, words):.0f}% match their caption by our test, "
      f"spread within one caption {real[(words == words[0]).all(1)].std(0).mean():.2f}")
print("guidance   does what it was told   spread   'yellow high' (never seen)")
for g in (0.0, 1.0, 2.0, 4.0, 8.0):
    x = sample(model, words, g, gen)
    spread = x[(words == words[0]).all(1)].std(0).mean()
    print(f"{g:8.0f}{obeys(x, words):20.0f}%{spread:12.2f}{obeys(sample(model, never, g, gen), never):19.0f}%")
```

### Check it

```text
real pictures: 93% match their caption by our test, spread within one caption 0.59
guidance   does what it was told   spread   'yellow high' (never seen)
       0                  15%        1.29                  2%
       1                  93%        0.62                 82%
       2                  99%        0.47                100%
       4                  97%        0.38                100%
       8                  90%        0.24                100%
```

- At 0 it draws anything: 15% match, and that is pure chance. It is a little more than 1 in 8, because "yellow low" comes twice as often as the other pairs.
- At 2 it obeys in 99% or more, with each of three seeds. At 8 this run is worse than the plain model. That part depends on the seed.
- "Yellow high" was never in the data and works. It learned the words separately and combined them.

**Break it on purpose.** Never drop a caption: change `blank=0.1` to `blank=0.0`.

```text
       0                  13%        0.93                  3%
       1                  94%        0.60                 82%
       2                 100%        0.39                100%
       4                 100%        0.14                100%
       8                 100%        0.02                100%
```

The obedience column has never looked better. **Now read the spread.** At guidance 4 it is 0.14 and at 8 it is 0.02: every picture for a caption is the same picture. The network never met the empty caption, so its "untold" answer is an accident of the starting weights, and exaggerating the difference to an accident drives everything to one point. A check of obedience alone would have passed this model. The same happens if you fine-tune a released model and forget to drop captions.

### Take it further

1. Apply guidance only for times between 0.3 and 0.8. Can you get the obedience of 2 with the spread of 1? (Not this way. You get 99% and the spread of guidance 2. In this world each caption is one round cloud, so there is no choice of layouts that early guidance could spoil, as it does with real pictures. Here the *start* is the better place: guidance 4 only for times from 0.8 to 1 obeys in 99.8%, with a little more spread.)
2. Use "red" in the "untold" place in place of the empty word, and ask for "low". Do red pictures disappear? (At guidance 2 they fall from 41% to 2%. But you don't get "anything but red". You get what is least like red: 66% of the pictures are green, and all of them at guidance 4. Yellow, which contains red, gets rarer too.)
3. Wrongly caption 20% of the training pictures. What does the plain model do? What does guidance do? (The plain model obeys in 77%, and for "yellow high" in only half of the cases. It has learned how unreliable captions are. Guidance 2 brings it back to 97%, and 4 to 100%.)
4. Freeze the trained model. Add a trained copy of it that also receives a wanted height, and connect the two through layers that start at zero. You have built a ControlNet. (At first nothing changes. Ask for any height between −2.5 and 2.5: after 100 training steps the pictures are 0.3 off on average, after 300 steps 0.1, and 94% of the colours stay right all the time.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
train:
    caption = the picture's caption, or nothing (1 time in 10)
    loss    = (network(noisy picture, t, caption) − direction)²

sample:
    x = random latent
    for t from 1 down to 0:
        told    = network(x, t, encode(caption))
        untold  = network(x, t, encode(""))        # or a negative prompt
        x       = x − step · (untold + guidance · (told − untold))
    return decode(x)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Make a generator listen: put the caption in the input, drop it now and then, and exaggerate the difference it makes."""
import torch
import torch.nn as nn

WORDS = ["", "red", "green", "blue", "yellow", "high", "low"]     # word 0 means "nothing said"
HUE = torch.tensor([[2.0, 0, 0], [0, 2.0, 0], [0, 0, 2.0], [2.0, 2.0, 0]])

def pictures(n, gen, held_out=((3, 0),)):
    """A 'picture' is four numbers: three of colour and one for height. Two words describe it.
    One combination, 'yellow high', is never shown."""
    colour, place = torch.randint(0, 4, (n,), generator=gen), torch.randint(0, 2, (n,), generator=gen)
    for c, p in held_out:
        place[(colour == c) & (place == p)] = 1 - p
    height = torch.where(place == 0, 1.5, -1.5)
    x = torch.cat([HUE[colour], height[:, None]], 1) + 0.6 * torch.randn(n, 4, generator=gen)
    return x, torch.stack([1 + colour, 5 + place], 1)

def obeys(x, words):
    """Do the nearest colour and the side of the middle line match what was asked?"""
    colour = torch.cdist(x[:, :3], HUE).argmin(dim=1) + 1
    place = torch.where(x[:, 3] > 0, 5, 6)
    return 100 * ((colour == words[:, 0]) & (place == words[:, 1])).float().mean().item()

class Generator(nn.Module):
    def __init__(self, width=128):
        super().__init__()
        self.words = nn.Embedding(len(WORDS), width)
        self.come_in = nn.Linear(4 + 1, width)
        self.signals = nn.ModuleList(nn.Linear(width, 3 * width) for _ in range(3))
        self.layers = nn.ModuleList(nn.Sequential(nn.Linear(width, width), nn.SiLU(), nn.Linear(width, width))
                                    for _ in range(3))
        self.norm = nn.LayerNorm(width, elementwise_affine=False)
        self.go_out = nn.Linear(width, 4)
        for s in self.signals:                                      # every block starts by doing nothing
            nn.init.zeros_(s.weight)
            nn.init.zeros_(s.bias)

    def forward(self, x, t, words):
        said = self.words(words).sum(dim=1)                         # what the caption says, as one vector
        h = self.come_in(torch.cat([x, t[:, None]], 1))
        for signal, layer in zip(self.signals, self.layers):
            shift, scale, gate = signal(said).chunk(3, dim=1)       # the caption turns this layer's dials
            h = h + gate * layer(self.norm(h) * (1 + scale) + shift)
        return self.go_out(h)

def train(gen, blank=0.1, steps=4000):
    model = Generator()
    opt = torch.optim.Adam(model.parameters(), lr=1e-3)
    for _ in range(steps):
        x, words = pictures(256, gen)
        words = words * (torch.rand(256, 1, generator=gen) >= blank)     # now and then, say nothing
        noise, t = torch.randn(256, 4, generator=gen), torch.rand(256, generator=gen)
        noisy = (1 - t[:, None]) * x + t[:, None] * noise
        loss = ((model(noisy, t, words) - (noise - x)) ** 2).mean()
        opt.zero_grad()
        loss.backward()
        opt.step()
    return model

@torch.no_grad()
def sample(model, words, guidance, gen, steps=30):
    x = torch.randn(len(words), 4, generator=gen)
    for i in range(steps):
        t = torch.full((len(x),), 1 - i / steps)
        told, untold = model(x, t, words), model(x, t, words * 0)
        x = x - (untold + guidance * (told - untold)) / steps       # 1 is the plain model, more is exaggeration
    return x

def main() -> None:
    torch.manual_seed(0)
    gen = torch.Generator().manual_seed(1)
    model = train(gen)
    real, words = pictures(4000, gen)
    never = torch.tensor([[WORDS.index("yellow"), WORDS.index("high")]]).repeat(2000, 1)
    print(f"real pictures: {obeys(real, words):.0f}% match their caption by our test, "
          f"spread within one caption {real[(words == words[0]).all(1)].std(0).mean():.2f}")
    print("guidance   does what it was told   spread   'yellow high' (never seen)")
    for g in (0.0, 1.0, 2.0, 4.0, 8.0):
        x = sample(model, words, g, gen)
        spread = x[(words == words[0]).all(1)].std(0).mean()
        print(f"{g:8.0f}{obeys(x, words):20.0f}%{spread:12.2f}{obeys(sample(model, never, g, gen), never):19.0f}%")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### It ignores the second half of my prompt

Check what the text encoder receives. Many pipelines cut captions at a fixed length without a word. If the length is fine, the captions are at fault: web captions describe one thing, so the model learned that one thing is enough.

### Colours land on the wrong object

"A red cube and a blue ball" gives a blue cube. If the caption is squeezed into *one* vector, the binding is already lost. Per-word vectors, attention between words and patches, and a language model as encoder each help. So do training captions that name several objects with their colours.

### Fine-tuned on my product, everything looks like my product

The new pictures overwrote the general word. Train fewer steps, use a lower-rank patch, tie the product to a rare word of its own, and mix in general pictures of the same class.

## Where it shows up

- **Design tools, advertising and shops**: a product photographed once and placed in a hundred scenes.
- **Games and film**: concept art, textures and backgrounds, with ControlNets to hold the layout.
- **Beyond pictures.** The guidance formula is used unchanged for video, speech and protein design.

### The papers

{% include paper.html id="ho-2022" %}

{% include paper.html id="peebles-2022" %}

{% include paper.html id="zhang-2023" %}

{% include paper.html id="ruiz-2022" %}

{% include paper.html id="zeng-2026" %}

## Limits

- **Obedience is not understanding.** Relations ("the cat chased *by* the mouse"), counting beyond a handful and negation still fail often.
- **It draws the typical.** Ask for "a doctor" and guidance sharpens whatever the data held most of, stereotypes included.
- **It will draw what it should not**, such as real people or copyrighted characters. That needs its own defences ([Safe Image Generation](/ai/safety/safe-image-generation/)).
- **Our captions had two words.** Everything about long captions is missing from the toy, and long captions are where the real work is.

## Check yourself

<details class="check">
<summary>What do guidance 0 and guidance 1 do, and why do they not need two different models?</summary>
<p>At 0 only the "untold" direction is left, so the caption is ignored. At 1 the "untold" terms cancel and you get the plain model with the caption. One network does both because it was trained with and without captions.</p>
</details>

<details class="check">
<summary>All eight pictures for "a cosy café" look nearly the same. Name two settings to change before retraining anything.</summary>
<p>Lower the guidance, or switch it off for the first part of the walk, where layout is decided. If it is a distilled model, use the base model, or vary the prompt.</p>
</details>

<details class="check">
<summary>Why are the connections from a ControlNet to the original model started at zero?</summary>
<p>So that at the first step the output is exactly the trained model's. The original itself is frozen and safe. But with a random start its output would be disturbed from the first step, and that noise would also pull at the copy, which began with good weights, before the control had learned anything.</p>
</details>

<details class="check">
<summary>You fine-tune a public model on your 5,000 pictures, all with captions. Afterwards guidance above 2 gives ugly pictures. What happened?</summary>
<p>Without dropped captions, the "nothing" half was not trained. It shares its weights with the other half, so it drifted along and now draws neither the old pictures nor the new ones. The difference between the two no longer means "what the caption adds", and exaggerating it drives all pictures for one caption to the same spot. Blank 10% of your captions and train again.</p>
</details>
