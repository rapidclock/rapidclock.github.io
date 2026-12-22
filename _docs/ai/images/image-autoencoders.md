---
title: "Image Autoencoders and Latents"
description: "Almost every image generator works on a compressed version of the picture, 48 times smaller. Build the machine that compresses and restores, find out why a random point in its compressed space is garbage, and tune the one knob that fixes it."
level: Advanced
time: 23 min
requires:
  python: [torch]
prereqs:
  - /ai/images/pytorch/
  - /ai/neural-networks/convolutional-networks/
  - /ai/math/entropy-and-cross-entropy/
  - /ai/math/spread-and-estimates/
next:
  - /ai/images/diffusion-models/
papers:
  - kingma-2013
  - vandenoord-2017
  - rombach-2021
  - zheng-2025
---

## The problem

A 1024 × 1024 colour picture is 3.1 million numbers. Most of them say nothing. A patch of blue sky is thousands of numbers that amount to "blue, slightly lighter towards the bottom".

Train a generator directly on pixels and most of its effort goes into film grain and the exact shade of each sky pixel. It pays for that at every one of its 50 steps.

JPEG shows that pictures shrink well. But its output is a string of bits that no network can work with. We need a small version that is still a *space*: nearby points are similar pictures, and a random point is a plausible one. **How do you build a compressed space that a generator can live in?**

## Building the idea

### Step 1: Squeeze and restore

Take two networks. The **encoder** turns the picture into a few numbers, the **latent**. The **decoder** turns the latent back into a picture. Train them together to make the output match the input. That is an **autoencoder**. It needs no labels, because the picture is its own answer.

The gap in the middle does the work. If only four numbers can pass, the pair must discover which four matter.

In the page's program, each picture is a soft disc on 16 × 16 pixels: 256 numbers. But only three things vary between pictures, namely how far across, how far down, and how large. Four latent numbers should be plenty, and they are:

```text
KL weight   rebuilding error   halfway pictures   random latents   largest spread
      0.0              0.21%              1.13%            4.85%             3.93
```

An error of 0.21% per pixel, in a space 64 times smaller. Compression: solved.

### Step 2: Now pick a random point

A generator has to *make* latents, so what happens when we choose one that no picture produced? Draw random latents with the same average and spread as real ones, decode them, and measure how far each result is from the nearest possible disc. That is the "random latents" column: 4.85%, more than twenty times the rebuilding error. The pictures are smears, half-discs, and two discs melted together.

Taking the point *halfway* between two real pictures gives 1.13%. It should have been a disc in between. Often it is not one.

Nothing in the training asked for more. The encoder may scatter its latents anywhere, in clumps and thin threads with emptiness between them, as long as each picture comes back. The decoder has never been shown the emptiness.

### Step 3: Encode to a cloud

Two changes repair it.

**The encoder outputs a cloud, not a point**: a centre and a spread. A random sample from the cloud goes to the decoder. Now the decoder must produce the right picture from anywhere in the neighbourhood, so the neighbourhood gets filled in.

Left alone, the encoder shrinks its clouds to points and the problem returns. So:

**Every cloud pays rent for not being the standard bell curve.** The charge is the KL divergence ([Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/)): zero if the centre is 0 and the spread 1, growing as the cloud moves off or shrinks. All clouds are pulled towards the same place, and they overlap until the space between them is full.

This is the **variational autoencoder**, or VAE. The loss is *rebuilding error + weight × rent*.

### Step 4: One knob, two ways to fail

```text
KL weight   rebuilding error   halfway pictures   random latents   largest spread
      0.0              0.21%              1.13%            4.85%             3.93
    0.001              0.26%              1.63%            2.90%             2.01
     0.03              0.44%              0.87%            1.38%             1.09
      1.0              1.56%              1.25%            1.23%             0.98
     30.0             13.23%              8.54%            8.54%             0.00
```

Read the table from top to bottom.

- **No rent**: perfect copies, and random points are garbage.
- **0.03**: copies are nearly as good, and random points are good discs. Halfway points are the best in the table.
- **1**: the space is lovely and copies are seven times worse than without rent. Details have been given up to save rent.
- **30**: spread 0.00. The encoder says the same thing for every picture and pays nothing, and the decoder always draws the average disc. This is **posterior collapse**, the cousin of the collapse on [the previous page](/ai/images/self-supervised-vision/).

**Good copies and a well-behaved space pull against each other.** Every latent image model has settled this somewhere.

### Step 5: How real ones settle it

Stable Diffusion's answer, still the usual one, is a *tiny* rent, about a millionth. The space is then smooth but far from a bell curve. That is fine, because the job of making latents goes to a second, much stronger model: the [diffusion model](/ai/images/diffusion-models/) of the next page. The autoencoder only has to make a space that is pleasant to work in.

Real latents also keep their layout. A 1024 × 1024 × 3 picture becomes a 128 × 128 grid with 4 to 16 numbers at each place. "f8" means 8 times smaller each way. With 4 channels that is 48 times fewer numbers, and with 16 channels 12 times fewer. More channels save small text and faces, and give the generator a harder job.

Working in this space is what brought image generation from big labs to gaming graphics cards in 2022.

### Step 6: Why "match every pixel" gives blur

Real pictures bring a problem the discs did not have. Suppose the decoder knows there is grass but not where each blade goes. Under a pixel-by-pixel loss the safest answer is the average of all possible blades: flat green.

So real decoders are trained with two more judges:

- A **perceptual loss** compares pictures by their features in a pretrained network. Two photos of grass with different blades have similar features.
- An **adversarial loss** ([GANs](/ai/neural-networks/gans/)) trains a second network to tell restored patches from real ones. Flat green is easy to spot, so the decoder learns to draw blades.

The blades are invented. **The decoder makes up plausible detail**, and that is why small faces and small print in generated pictures come out as convincing nonsense.

### Step 7: Latents as words

A language model needs tokens, not numbers. **Vector quantisation** provides them. Keep a codebook of, say, 8,192 vectors, and replace each latent vector by the number of its nearest entry. A picture becomes a grid of whole numbers. Flatten the grid and it is a sentence that a [GPT](/ai/transformers/build-a-gpt/) can learn to write.

"Nearest entry" has no gradient, so the backward pass pretends the replacement did not happen and copies the gradient straight across. It is a blunt trick and it works. Models that both read and draw often use this ([One Model for Many Media](/ai/multimodal/unified-models/)), and so does nearly all speech generation.

### Step 8: Is this still how it is done?

It is being challenged from two sides.

**Use an encoder that understands.** A VAE's latents store appearance and know nothing about content. In 2025, researchers froze a DINO encoder, trained only a decoder for it, and generated in *its* space. Training the generator became many times faster. These are **representation autoencoders**.

**Use no autoencoder at all.** Other work generates pixels directly in large patches, by predicting the clean picture instead of the noise. It removes a stage and the decoder's invented detail.

VAEs remain the default in released models as of late 2026. Know the trade, and check what a new model uses before you build on it.

## What people get wrong

- **"The VAE is the generator."** It is the format converter. The diffusion model decides what is in the picture.
- **"Bigger compression is always better."** Each doubling cuts the generator's work by four and destroys small detail for good.
- **"If a generated picture has mangled text, retrain the generator."** First encode and decode a *real* picture with small text. If it comes back mangled, the autoencoder is the limit and no generator can fix it.
- **"Latents are a small picture."** They look like one when plotted, but the numbers have their own scale. Forget to rescale them to a spread of one, and the generator trains badly.
- **"KL weight 1 is the correct one."** It is the one the theory starts from. Image models use far less.

## Try it yourself

{% include viz.html type="latent-map" %}

Two autoencoders trained on the discs, with a latent of just two numbers so that you can see all of it. Each small picture is what the decoder draws for that point on the map. The dots show where real pictures were encoded.

1. With **No rent**, click on places far from any dot, starting in the top left corner, and look at what is drawn there.
2. Switch to **Some rent** and compare the same spot. The dots have moved together and the empty space is gone.
3. Choose **Too much rent**. Every point gives the same picture.

## Getting the data ready

- **Train it on everything you will generate**: photos, drawings, screenshots, printed text. An autoencoder that never saw text cannot draw it, whatever the generator asks for.
- **Use random crops at full sharpness.** The job is local, so 256 × 256 crops of large pictures are ideal, and shrunken pictures are not.
- **Measure restoration on hard cases separately**: small faces, small print, thin lines. The average hides them.
- **Then freeze it and encode the dataset once.** Store the latents, and the generator never touches pixels. Our [project](/ai/images/build-an-image-generator/) does this.

## Build it by hand

You will build a world of discs whose real pictures are all known, an autoencoder with a rent knob, and a test that asks how strange a decoded picture is. About 80 lines, half a minute.

### Build 1: A world where we can check

```python
def discs(where):
    """16x16 pictures of one soft disc. Each picture is described by three numbers: across, down, radius."""
    y, x = torch.meshgrid(torch.arange(SIZE), torch.arange(SIZE), indexing="ij")
    away = ((x - where[:, 0, None, None]) ** 2 + (y - where[:, 1, None, None]) ** 2).sqrt()
    return torch.sigmoid(2 * (where[:, 2, None, None] - away)).flatten(1)

def random_discs(n, gen):
    low, high = torch.tensor([4.0, 4.0, 2.0]), torch.tensor([11.0, 11.0, 4.0])
    return discs(low + (high - low) * torch.rand(n, 3, generator=gen))

GRID = discs(torch.cartesian_prod(torch.linspace(4, 11, 29), torch.linspace(4, 11, 29), torch.linspace(2, 4, 9)))

def oddness(pictures):
    """How far each picture is from the nearest real disc: average difference per pixel, as a percentage."""
    return 100 * torch.cdist(pictures, GRID, p=1).min(dim=1).values / SIZE ** 2
```

`GRID` holds 7,569 discs covering every place and size. `oddness` measures how far a picture is from the nearest of them. With real photos there is no such list, and measuring generated pictures is a [subject of its own](/ai/images/evaluating-image-models/).

### Build 2: Encoder and decoder

```python
class Autoencoder(nn.Module):
    def __init__(self, narrow=4):
        super().__init__()
        self.enc = nn.Sequential(nn.Linear(SIZE ** 2, 128), nn.SiLU(), nn.Linear(128, 2 * narrow))
        self.dec = nn.Sequential(nn.Linear(narrow, 128), nn.SiLU(), nn.Linear(128, 128), nn.SiLU(),
                                 nn.Linear(128, SIZE ** 2), nn.Sigmoid())

    def encode(self, x):
        return self.enc(x).chunk(2, dim=1)                           # a centre, and the log of a spread squared
```

The encoder outputs eight numbers: four centres and four *log-variances*. The logarithm lets the network output any number at all, while the spread stays positive.

### Build 3: The two-part loss

```python
def train(kl_weight, steps=2500, narrow=4):
    torch.manual_seed(0)
    gen, model = torch.Generator().manual_seed(1), Autoencoder(narrow)
    opt = torch.optim.Adam(model.parameters(), lr=2e-3)
    for _ in range(steps):
        x = random_discs(128, gen)
        centre, logvar = model.encode(x)
        if kl_weight:
            z = centre + (logvar / 2).exp() * torch.randn_like(centre)   # not a point but a small cloud
            kl = 0.5 * (centre ** 2 + logvar.exp() - 1 - logvar).sum(dim=1).mean()
        else:
            z, kl = centre, 0.0
        loss = ((model.dec(z) - x) ** 2).sum(dim=1).mean() + kl_weight * kl
        opt.zero_grad()
        loss.backward()
        opt.step()
    return model
```

`centre + spread * noise` is the **reparameterisation trick**. A random draw has no gradient. Written this way, the randomness is an input from outside, and the gradient flows through `centre` and `spread` as usual. The `kl` line is the rent, worked out for two bell curves.

### Build 4: Three questions for each space

```python
@torch.no_grad()
def examine(model, gen):
    x = random_discs(1000, gen)
    z = model.encode(x)[0]
    rebuilt = 100 * (model.dec(z) - x).abs().mean()
    halfway = model.dec((z[:500] + z[500:]) / 2)                         # between two real pictures
    scaled = torch.randn(1000, z.shape[1], generator=gen) * z.std(dim=0) + z.mean(dim=0)
    return rebuilt, oddness(halfway).mean(), oddness(model.dec(scaled)).mean(), z.std(dim=0).max()
```

```python
print(f"a picture is {SIZE ** 2} numbers, its latent is 4: {SIZE ** 2 // 4} times smaller")
blank = oddness(torch.rand(200, SIZE ** 2)).mean()
print(f"for scale, random pixels are {blank:.0f}% away from the nearest real disc")
```

```python
print("\nKL weight   rebuilding error   halfway pictures   random latents   largest spread")
for weight in (0.0, 0.001, 0.03, 1.0, 30.0):
    values = examine(train(weight), torch.Generator().manual_seed(2))
    print(f"{weight:9}" + "".join(f"{v:{w}.2f}{u}" for v, w, u in zip(values, (18, 18, 16, 17), ("%", "%", "%", ""))))
```

### Check it

```text
a picture is 256 numbers, its latent is 4: 64 times smaller
for scale, random pixels are 43% away from the nearest real disc

KL weight   rebuilding error   halfway pictures   random latents   largest spread
      0.0              0.21%              1.13%            4.85%             3.93
    0.001              0.26%              1.63%            2.90%             2.01
     0.03              0.44%              0.87%            1.38%             1.09
      1.0              1.56%              1.25%            1.23%             0.98
     30.0             13.23%              8.54%            8.54%             0.00
```

- Copies get worse down the table and random points get better, until the last row, where everything breaks.
- Weight 0.001 has the *worst* halfway pictures: a little rent pulls the clumps closer without filling the gaps. The knob has to be searched, not reasoned out.

**Break it on purpose.** Charge the rent but do not sample: in `train`, change `z = centre + (logvar / 2).exp() * torch.randn_like(centre)   # not a point but a small cloud` to `z = centre`.

```text
    0.001              0.20%              1.35%            3.52%             1.64
     0.03              0.34%              1.63%            2.58%             0.46
      1.0              0.52%              1.32%            1.84%             0.14
     30.0              1.37%              1.32%            2.07%             0.05
```

Compare the rows for 0.03 and 1. The latents sit near the middle as before, but the decoder was never asked to cope with anything off the exact points. **The rent moves the clouds together. The noise is what fills the space.** You need both.

### Take it further

1. Set `narrow=2`. The discs have three properties. What gets lost first?
2. Set `narrow=16` with weight 0.03 and print each latent's spread. How many does the model actually use?
3. Add vector quantisation: round each latent vector to the nearest of 64 codebook entries and copy the gradient across.
4. Add faint random grain to every disc. Watch the decoder return smooth discs. Is that a flaw?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
encode(picture)  → centre, spread
z = centre + spread · random                       # a cloud, not a point
decode(z)        → picture

loss = distance(decoded, original)
     + perceptual distance + adversarial loss      # for real photos, against blur
     + tiny weight · KL(cloud, standard bell curve)

afterwards:
    freeze it, encode the whole dataset once
    rescale the latents to spread 1
    train the generator on them
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Squeeze pictures through a narrow gap, then ask whether a random point in the gap is a picture."""
import torch
import torch.nn as nn

SIZE = 16

def discs(where):
    """16x16 pictures of one soft disc. Each picture is described by three numbers: across, down, radius."""
    y, x = torch.meshgrid(torch.arange(SIZE), torch.arange(SIZE), indexing="ij")
    away = ((x - where[:, 0, None, None]) ** 2 + (y - where[:, 1, None, None]) ** 2).sqrt()
    return torch.sigmoid(2 * (where[:, 2, None, None] - away)).flatten(1)

def random_discs(n, gen):
    low, high = torch.tensor([4.0, 4.0, 2.0]), torch.tensor([11.0, 11.0, 4.0])
    return discs(low + (high - low) * torch.rand(n, 3, generator=gen))

GRID = discs(torch.cartesian_prod(torch.linspace(4, 11, 29), torch.linspace(4, 11, 29), torch.linspace(2, 4, 9)))

def oddness(pictures):
    """How far each picture is from the nearest real disc: average difference per pixel, as a percentage."""
    return 100 * torch.cdist(pictures, GRID, p=1).min(dim=1).values / SIZE ** 2

class Autoencoder(nn.Module):
    def __init__(self, narrow=4):
        super().__init__()
        self.enc = nn.Sequential(nn.Linear(SIZE ** 2, 128), nn.SiLU(), nn.Linear(128, 2 * narrow))
        self.dec = nn.Sequential(nn.Linear(narrow, 128), nn.SiLU(), nn.Linear(128, 128), nn.SiLU(),
                                 nn.Linear(128, SIZE ** 2), nn.Sigmoid())

    def encode(self, x):
        return self.enc(x).chunk(2, dim=1)                           # a centre, and the log of a spread squared

def train(kl_weight, steps=2500, narrow=4):
    torch.manual_seed(0)
    gen, model = torch.Generator().manual_seed(1), Autoencoder(narrow)
    opt = torch.optim.Adam(model.parameters(), lr=2e-3)
    for _ in range(steps):
        x = random_discs(128, gen)
        centre, logvar = model.encode(x)
        if kl_weight:
            z = centre + (logvar / 2).exp() * torch.randn_like(centre)   # not a point but a small cloud
            kl = 0.5 * (centre ** 2 + logvar.exp() - 1 - logvar).sum(dim=1).mean()
        else:
            z, kl = centre, 0.0
        loss = ((model.dec(z) - x) ** 2).sum(dim=1).mean() + kl_weight * kl
        opt.zero_grad()
        loss.backward()
        opt.step()
    return model

@torch.no_grad()
def examine(model, gen):
    x = random_discs(1000, gen)
    z = model.encode(x)[0]
    rebuilt = 100 * (model.dec(z) - x).abs().mean()
    halfway = model.dec((z[:500] + z[500:]) / 2)                         # between two real pictures
    scaled = torch.randn(1000, z.shape[1], generator=gen) * z.std(dim=0) + z.mean(dim=0)
    return rebuilt, oddness(halfway).mean(), oddness(model.dec(scaled)).mean(), z.std(dim=0).max()

def main() -> None:
    print(f"a picture is {SIZE ** 2} numbers, its latent is 4: {SIZE ** 2 // 4} times smaller")
    blank = oddness(torch.rand(200, SIZE ** 2)).mean()
    print(f"for scale, random pixels are {blank:.0f}% away from the nearest real disc")
    print("\nKL weight   rebuilding error   halfway pictures   random latents   largest spread")
    for weight in (0.0, 0.001, 0.03, 1.0, 30.0):
        values = examine(train(weight), torch.Generator().manual_seed(2))
        print(f"{weight:9}" + "".join(f"{v:{w}.2f}{u}" for v, w, u in zip(values, (18, 18, 16, 17), ("%", "%", "%", ""))))

if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### Restored pictures are sharp but wrong in places

The adversarial loss is winning. The decoder invents texture that fools the judge and does not match the input. The usual cure is to train without it first, until copies are good but soft, then switch it on with a small weight.

### Most of the codebook is never used

In vector quantisation a few entries win everything and the rest stop receiving updates. Common repairs are to replace dead entries with random latents from the current batch, and to compare short vectors (8 numbers or so) of unit length. The same happens to experts in [Mixture of Experts](/ai/frontier/mixture-of-experts/), for the same reason.

### The generator is unstable from the first step

Check the latents' scale. Different autoencoders have spreads from 0.2 to 10. Measure it over a few thousand pictures and divide. Every published latent model has such a constant in its settings.

## Where it shows up

- **Nearly every released image and video generator** has one at each end. For video it also compresses time ([Video Models](/ai/multimodal/video/)).
- **Speech systems** use the same idea with stacked codebooks, called codecs ([Speech and Sound](/ai/multimodal/speech-and-sound/)).
- **Fault detection**: train on good parts only. A faulty one comes back badly, and the size of the error raises the alarm.

### The papers

{% include paper.html id="kingma-2013" %}

{% include paper.html id="vandenoord-2017" %}

{% include paper.html id="rombach-2021" %}

{% include paper.html id="zheng-2025" %}

## Limits

- **It is a ceiling.** Nothing the generator does can restore what the autoencoder cannot represent.
- **It adds a stage** to train, version and keep in step. Change the autoencoder and the generator must be retrained.
- **It is a poor archive format.** Plausible invented detail is unacceptable in evidence, medicine and maps.
- **A disc is not a photo.** The trade-off is the same shape on real pictures, but the numbers here are only about discs.

## Check yourself

<details class="check">
<summary>An autoencoder restores every training picture perfectly. You decode random latents and get mush. Is it broken?</summary>
<p>No. It did what it was trained for. Nothing asked it to fill the space between its latents. Add the noise and a little KL, or train a second model that learns where the good latents are.</p>
</details>

<details class="check">
<summary>An "f8, 16 channels" autoencoder takes a 1024 × 1024 picture. How large is the latent, and how many times fewer numbers is that?</summary>
<p>128 × 128 × 16 = 262,144 numbers, against 3,145,728. That is 12 times fewer.</p>
</details>

<details class="check">
<summary>Generated portraits look fine close up, but faces in the background of group pictures are always distorted. Where do you look first?</summary>
<p>At the autoencoder. A face 24 pixels wide is only 3 latent positions across. Encode and decode a real group photo. If the background faces are ruined there, you need more channels, less compression, or a higher resolution.</p>
</details>

<details class="check">
<summary>Why does too large a KL weight make every output the same picture, when the rebuilding loss would punish that?</summary>
<p>It does punish it, but the rent for saying anything costs more. With a weight of 30, being silent and paying the rebuilding error is cheaper than paying to describe the picture.</p>
</details>
