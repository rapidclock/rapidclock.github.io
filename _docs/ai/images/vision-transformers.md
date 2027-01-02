---
title: "Vision Transformers"
description: "Cut a picture into squares, call them words, and use a language model's architecture unchanged. See what that costs with little data, why it won anyway, and which parts of the 2020 recipe have changed since."
level: Intermediate
time: 24 min
requires:
  python: [torch]
prereqs:
  - /ai/images/images-as-data/
  - /ai/images/pytorch/
  - /ai/neural-networks/convolutional-networks/
  - /ai/transformers/transformer-architecture/
next:
  - /ai/images/detection-and-segmentation/
  - /ai/images/self-supervised-vision/
papers:
  - dosovitskiy-2020
  - touvron-2020
  - liu-2022
  - darcet-2023
---

## The problem

A convolutional network knows two things about pictures before it sees one: nearby pixels belong together, and a pattern means the same thing wherever it appears. That head start is also a ceiling. A 3 × 3 filter cannot compare the left eye with the right one. That takes a dozen layers.

A transformer compares everything with everything in one step ([Attention](/ai/transformers/attention/)). The catch is the length of the sequence. A small 224 × 224 picture has 50,176 pixels. As one token each, that is 2.5 *billion* attention scores per head, per layer.

So two questions. **How do you make a picture short enough for a transformer? And what happens when you throw away everything a convolution knows?**

## Building the idea

### Step 1: Patches are the words

Do not use pixels. Cut the picture into squares, called **patches**, usually 16 × 16 or 14 × 14. Flatten each into a row of numbers and pass it through one learned matrix. A 224 × 224 picture becomes 14 × 14 = 196 tokens.

Everything after that is an ordinary transformer. This is the **Vision Transformer**, or ViT.

The patch size is the most important number in the design. The page's program uses 24 × 24 pictures:

```text
patch size 8:    9 tokens,     81 attention scores per head
patch size 4:   36 tokens,   1296 attention scores per head
patch size 2:  144 tokens,  20736 attention scores per head
```

Halve the patch side and you get 4 times the tokens and **16 times the attention**. Small patches see detail, and you pay for it steeply. When a model's name ends in /16 or /14, that is its patch size.

### Step 2: Tell it where each patch was

Attention treats its input as a bag. Shuffle the tokens and each gets the same answer as before. For a picture that means the model could not tell a face from the same face cut into squares and thrown on the table.

So each token gets a **position embedding** added to it, a learned vector that says "third row, fifth column". Nobody tells the model that these form a grid. In the original paper it worked that out for itself.

### Step 3: From 196 vectors to one answer

After the last block there are 196 vectors, and a classifier wants one. Average them. (The original ViT used an extra "class" token whose only job was to collect the answer. Both are in use, and both work equally well if each gets its own learning rate.)

For other jobs you keep all of them. A detector, a segmenter and a multimodal language model all want to know *what is where*, and that is the grid of 196 vectors.

### Step 4: The price of knowing nothing

Now race it against a small convolutional network. The task: which of four small shapes, only 6 pixels wide, is hidden somewhere in a noisy 24 × 24 picture?

```text
training pictures      convolution       transformer    (accuracy on training / new pictures)
              200        100% / 85%        100% / 45%
            10000         98% / 98%         89% / 88%
```

With 200 pictures, both models get 100% on the pictures they trained on. On new pictures the convolution gets 85% and the transformer 45%. The transformer memorised.

The reason is visible in the design. A filter slides one pixel at a time, so it meets a plus sign in the same form wherever it lies. The transformer cuts first. With 4 × 4 patches, the borders can run through a shape in 16 different ways, and each way gives other pieces. It must learn all of them from examples, and also which pieces belong together. Given 10,000 pictures it closes most of the gap, from 45% to 88%.

It does *not* have to learn a plus sign again for every corner. One matrix turns all patches into tokens, so what it learns in one place helps in all others. Trained with shapes in the top left part only, it still gets 81% in the bottom right.

At real scale the lines cross. On 1.3 million images the first ViT lost to a comparable convolutional network. On 300 million it won.

### Step 5: Do you need 300 million images?

That was the worry in 2020, and within a year it had two answers.

**Alter the pictures heavily.** Crops, colour changes, pasting one picture into another, blending two pictures *and their labels*. With that recipe a transformer reached 83.1% on ImageNet's 1.3 million images alone. Alterations teach what the architecture does not assume: a cropped cat is a cat.

**Start from a model somebody else trained.** This is what nearly everyone does. You will rarely train a ViT from nothing. You will take one that has seen hundreds of millions of pictures, and [the page on learning without labels](/ai/images/self-supervised-vision/) explains how those are made.

### Step 6: What has changed since 2020

- **Positions became rotations.** The learned table is tied to one grid size. Current models rotate queries and keys instead, as in [The Modern Stack](/ai/frontier/modern-transformer-stack/). A patch has two positions, so half of the number pairs are turned by its row and half by its column (two-dimensional RoPE). Then one model handles any size and shape.
- **Registers.** Big ViTs were found to hijack a few patches of empty background as scratch paper, and that ruined those spots for detection. Giving the model a few spare tokens fixed it.
- **Windows and hierarchies.** For large pictures, let patches attend only within a window, and mix windows every few layers. The cost then grows with the area and not with its square.
- **Convolutions caught up.** Rebuild a ResNet with a transformer's proportions and training recipe and it performs about as well. Much of the "transformer advantage" was a better recipe.

So why did ViT become the default? Because its output is a sequence of tokens. It plugs straight into a language model, it can skip patches during training, and every trick for fast transformers applies to it.

## What people get wrong

- **"Transformers are better than convolutions at vision."** With plenty of data, or a pretrained start, about equal or slightly better. With 5,000 images and no pretraining, usually worse.
- **"The patches are processed separately."** Only cut separately. From the first layer on every patch sees every other.
- **"Smaller patches are always better."** They cost 16 times the attention per halving. For reading documents they are worth it, for telling cats from dogs they are not.
- **"A ViT has no convolutions."** Cutting patches and multiplying by one matrix *is* a convolution whose stride equals its size. That is how it is usually coded.
- **"I can feed it a bigger picture than it was trained on."** With a learned position table, only after stretching the table, and with a few epochs of fine-tuning to recover.

## Try it yourself

{% include viz.html type="patches-and-clip" mode="patches" title="A picture becomes a sentence" %}

1. Change the patch size from 6 to 2 and count the tokens. Then work out the attention scores: tokens times tokens. (4, 9, 16 and 36 tokens for patches of 6, 4, 3 and 2 pixels. That makes 16, 81, 256 and 1,296 scores.)
2. Pick the **Digit 7** with 6 × 6 patches. Which single patch would you need to tell it from a 1? (Number 1, at the top left, where the bar of the 7 begins. A plain 1 has no bar.)
3. In 3 × 3, step on until the picture has gone and only the row of tokens is left. Could you say what it shows? The model starts from that row, plus the position numbers. (It is hard. Nothing in the row itself says that number 7 lies right below number 3.)

## Build it by hand

You will build a noisy picture dataset, a patch cutter, a ViT and a small convolutional rival, then race them with little data and with more. About 90 lines of PyTorch, one minute on a laptop.

### Build 1: Pictures

```python
import torch
import torch.nn as nn
import torch.nn.functional as F

SHAPES = torch.tensor([[[0, 1, 0], [1, 1, 1], [0, 1, 0]],         # plus
                       [[1, 0, 1], [0, 1, 0], [1, 0, 1]],         # cross
                       [[1, 1, 1], [1, 0, 1], [1, 1, 1]],         # ring
                       [[1, 1, 0], [1, 1, 0], [0, 0, 0]]]).float()  # block

def pictures(n, gen):
    """24x24 pictures of one shape, 6 pixels wide, anywhere in the frame, under noise."""
    label = torch.randint(0, 4, (n,), generator=gen)
    big = SHAPES.repeat_interleave(2, 1).repeat_interleave(2, 2)
    img = 0.6 * torch.randn(n, 1, 24, 24, generator=gen)
    top, left = torch.randint(0, 19, (2, n), generator=gen)
    for i in range(n):
        img[i, 0, top[i]:top[i] + 6, left[i]:left[i] + 6] += 1.5 * big[label[i]]
    return img, label
```

`repeat_interleave` doubles each row and column of the 3 × 3 drawings, so shapes are 6 × 6. The shape's place is random and the noise is strong.

### Build 2: Cut into patches

```python
def patchify(img, size):
    """(batch, channels, H, W) to (batch, number of patches, numbers per patch)."""
    b, c, h, w = img.shape
    grid = img.view(b, c, h // size, size, w // size, size)
    return grid.permute(0, 2, 4, 1, 3, 5).reshape(b, (h // size) * (w // size), c * size * size)
```

`view` splits height into *(which row of patches, row inside the patch)* and width the same way. `permute` brings the two "which" axes together at the front. Then each patch is flattened. It is easy to get wrong without noticing, so check it once by cutting up a picture whose pixels are numbered 0, 1, 2 and so on.

### Build 3: The transformer

```python
class ViT(nn.Module):
    def __init__(self, size=4, width=48, depth=2, heads=4, places=True):
        super().__init__()
        self.size, self.places = size, places
        self.embed = nn.Linear(size * size, width)
        self.place = nn.Parameter(0.02 * torch.randn(1, (24 // size) ** 2, width))
        self.blocks = nn.ModuleList(
            nn.TransformerEncoderLayer(width, heads, 4 * width, dropout=0.0, activation="gelu",
                                       batch_first=True, norm_first=True) for _ in range(depth))
        self.norm, self.head = nn.LayerNorm(width), nn.Linear(width, 4)

    def forward(self, img):
        x = self.embed(patchify(img, self.size))                  # patches become tokens
        if self.places:
            x = x + self.place                                    # say where each one was
        for block in self.blocks:
            x = block(x)                                          # every patch looks at every other
        return self.head(self.norm(x).mean(dim=1))                # average the tokens, then classify
```

Four ideas in four lines of `forward`: patches to tokens, add places, mix, average. `norm_first=True` gives the modern order, with normalisation before each part. PyTorch's ready-made layer is the block you built in [The Transformer](/ai/transformers/transformer-architecture/), without the causal mask. A picture has no "future" to hide, so every patch may look both ways.

### Build 4: The rival

```python
def convnet():
    return nn.Sequential(nn.Conv2d(1, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
                         nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
                         nn.Conv2d(64, 64, 3, padding=1), nn.ReLU(), nn.AdaptiveMaxPool2d(1), nn.Flatten(), nn.Linear(64, 4))
```

Three convolutions. The last step takes the *maximum* over all places, which says outright "it does not matter where".

### Build 5: Train and race

```python
def score(model, n, test, steps=400):
    """Train on n pictures, then return the accuracy on those pictures and on new ones."""
    x, y = pictures(n, torch.Generator().manual_seed(1))
    opt = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=0.05)
    for _ in range(steps):
        i = torch.randint(0, n, (64,))
        opt.zero_grad()
        F.cross_entropy(model(x[i]), y[i]).backward()
        opt.step()
    with torch.no_grad():
        return [(model(a).argmax(1) == b).float().mean().item() for a, b in ((x[:1000], y[:1000]), test)]
```

```python
torch.manual_seed(0)
test = pictures(2000, torch.Generator().manual_seed(2))
for size in (8, 4, 2):
    tokens = patchify(test[0][:1], size).shape[1]
    print(f"patch size {size}: {tokens:4d} tokens, {tokens ** 2:6d} attention scores per head")
```

```python
print("\ntraining pictures      convolution       transformer    (accuracy on training / new pictures)")
for n in (200, 10000):
    row = [score(model(), n, test) for model in (convnet, ViT)]
    print(f"{n:17d}" + "".join(f"{a:12.0%} / {b:3.0%}" for a, b in row))
```

```python
seen, new = score(ViT(places=False), 10000, test)
print(f"transformer without positions, 10000 pictures: {new:.0%} on new pictures")
```

### Check it

```text
patch size 8:    9 tokens,     81 attention scores per head
patch size 4:   36 tokens,   1296 attention scores per head
patch size 2:  144 tokens,  20736 attention scores per head

training pictures      convolution       transformer    (accuracy on training / new pictures)
              200        100% / 85%        100% / 45%
            10000         98% / 98%         89% / 88%
transformer without positions, 10000 pictures: 81% on new pictures
```

- The gap between "training" and "new" is the memorising. It nearly closes for both with 10,000 pictures.
- Without positions the transformer still gets 81%. That surprises people, and even the missing 7 points are only the luck of this run. Averaged over six other seeds it gets 86% without positions and 86% with them. Which shape it is does not depend on where it lies, and the pieces can find each other by their looks. On a task that depends on layout it is another story. Asked "is the ring left of the cross?", the same network learns to answer right in 99% of cases with positions. Without them it is right half of the time, which is chance.

**Break it on purpose.** Use patches of 8 × 8, larger than the shapes themselves: change `size=4, width=48` to `size=8, width=48`.

```text
              200        100% / 85%        100% / 31%
            10000         99% / 99%         74% / 71%
transformer without positions, 10000 pictures: 73% on new pictures
```

There are only 9 tokens, so attention is cheap, and the transformer's accuracy on new pictures drops from 88% to 71%. One matrix now has to recognise four shapes at every position inside an 8 × 8 square at once, and 400 steps are too few to learn that. **Large patches can see small things, but they need far more training.** With 3,000 steps the accuracy is back at 88%, where patches of 4 × 4 reach 96%. With 12,000 steps, and new pictures in each of them, it gets to 98%.

Do not blame the patches too soon when a chatbot misreads small print in a big screenshot. Many services [shrink the picture](/ai/multimodal/vision-language-models/) before they cut it, and then the print is gone before the first patch is made.

### Take it further

1. Shift every training picture by a few random pixels each time it is used. How far does the 45% rise? (To about 80%, with shifts of up to 3 pixels each way by `torch.roll`. The convolution gains as well, from 85% to more than 90%. The shifted copies teach the transformer what the filter has built in.)
2. Add two register tokens: learned vectors that join the sequence and are left out of the average. (Nothing changes beyond the luck of the run: 43% instead of 40% with 200 pictures, 87% both times with 10,000. Registers are a repair for large models, and this one is tiny.)
3. Replace the learned positions by the sine and cosine of the row and column, then test on 32 × 32 pictures without retraining. (83% on 24 × 24, but only 48% on 32 × 32. Do not blame the positions: without any, the transformer falls from 88% to 53%. It learned to weigh 36 patches against each other, and now there are 64. Hand it only the 36 around the shape, and it is back at 87%. The convolution takes a maximum and stays at 98%.)
4. Plot the similarity between one position embedding and all the others as a 6 × 6 picture. Did it discover the grid? (No. Neighbours are 0.36 alike and places far apart 0.31. In 400 steps the vectors have hardly left their random start, and this task does not need them. The model in the paper was far larger and saw millions of pictures.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
vit(picture):
    patches = cut into size × size squares, flattened
    x = patches · E  +  position embeddings        # one token per patch
    for each block:
        x = x + attention(norm(x))                 # no mask: every patch sees every patch
        x = x + mlp(norm(x))
    return classifier(average of norm(x))          # or keep all tokens, for "what is where"
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""A small Vision Transformer and a small convolutional network, on the same pictures, with little and with more data."""
import torch
import torch.nn as nn
import torch.nn.functional as F

SHAPES = torch.tensor([[[0, 1, 0], [1, 1, 1], [0, 1, 0]],         # plus
                       [[1, 0, 1], [0, 1, 0], [1, 0, 1]],         # cross
                       [[1, 1, 1], [1, 0, 1], [1, 1, 1]],         # ring
                       [[1, 1, 0], [1, 1, 0], [0, 0, 0]]]).float()  # block

def pictures(n, gen):
    """24x24 pictures of one shape, 6 pixels wide, anywhere in the frame, under noise."""
    label = torch.randint(0, 4, (n,), generator=gen)
    big = SHAPES.repeat_interleave(2, 1).repeat_interleave(2, 2)
    img = 0.6 * torch.randn(n, 1, 24, 24, generator=gen)
    top, left = torch.randint(0, 19, (2, n), generator=gen)
    for i in range(n):
        img[i, 0, top[i]:top[i] + 6, left[i]:left[i] + 6] += 1.5 * big[label[i]]
    return img, label

def patchify(img, size):
    """(batch, channels, H, W) to (batch, number of patches, numbers per patch)."""
    b, c, h, w = img.shape
    grid = img.view(b, c, h // size, size, w // size, size)
    return grid.permute(0, 2, 4, 1, 3, 5).reshape(b, (h // size) * (w // size), c * size * size)

class ViT(nn.Module):
    def __init__(self, size=4, width=48, depth=2, heads=4, places=True):
        super().__init__()
        self.size, self.places = size, places
        self.embed = nn.Linear(size * size, width)
        self.place = nn.Parameter(0.02 * torch.randn(1, (24 // size) ** 2, width))
        self.blocks = nn.ModuleList(
            nn.TransformerEncoderLayer(width, heads, 4 * width, dropout=0.0, activation="gelu",
                                       batch_first=True, norm_first=True) for _ in range(depth))
        self.norm, self.head = nn.LayerNorm(width), nn.Linear(width, 4)

    def forward(self, img):
        x = self.embed(patchify(img, self.size))                  # patches become tokens
        if self.places:
            x = x + self.place                                    # say where each one was
        for block in self.blocks:
            x = block(x)                                          # every patch looks at every other
        return self.head(self.norm(x).mean(dim=1))                # average the tokens, then classify

def convnet():
    return nn.Sequential(nn.Conv2d(1, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
                         nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
                         nn.Conv2d(64, 64, 3, padding=1), nn.ReLU(), nn.AdaptiveMaxPool2d(1), nn.Flatten(), nn.Linear(64, 4))

def score(model, n, test, steps=400):
    """Train on n pictures, then return the accuracy on those pictures and on new ones."""
    x, y = pictures(n, torch.Generator().manual_seed(1))
    opt = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=0.05)
    for _ in range(steps):
        i = torch.randint(0, n, (64,))
        opt.zero_grad()
        F.cross_entropy(model(x[i]), y[i]).backward()
        opt.step()
    with torch.no_grad():
        return [(model(a).argmax(1) == b).float().mean().item() for a, b in ((x[:1000], y[:1000]), test)]

def main() -> None:
    torch.manual_seed(0)
    test = pictures(2000, torch.Generator().manual_seed(2))
    for size in (8, 4, 2):
        tokens = patchify(test[0][:1], size).shape[1]
        print(f"patch size {size}: {tokens:4d} tokens, {tokens ** 2:6d} attention scores per head")
    print("\ntraining pictures      convolution       transformer    (accuracy on training / new pictures)")
    for n in (200, 10000):
        row = [score(model(), n, test) for model in (convnet, ViT)]
        print(f"{n:17d}" + "".join(f"{a:12.0%} / {b:3.0%}" for a, b in row))
    seen, new = score(ViT(places=False), 10000, test)
    print(f"transformer without positions, 10000 pictures: {new:.0%} on new pictures")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Inside multimodal assistants.** The "eye" of nearly every one is a ViT, and its grid of vectors is what the language model reads ([Vision-Language Models](/ai/multimodal/vision-language-models/)).
- **Inside image generators.** Swap the classifier for "predict the noise in each patch" and you have a diffusion transformer ([Text to Image](/ai/images/text-to-image/)).
- **In satellites, microscopes and cars**, usually pretrained on general photos and fine-tuned on a few thousand of their own.
- **On phones**, hybrids: convolutions for the first layers, where the picture is large, and attention later.

### The papers

{% include paper.html id="dosovitskiy-2020" %}

{% include paper.html id="touvron-2020" %}

{% include paper.html id="liu-2022" %}

{% include paper.html id="darcet-2023" %}

## Limits

- **Attention grows with the fourth power of the side.** Double a picture's width and height, and the scores grow 16-fold. High resolution needs windows, tiles or merged tokens.
- **The cut is blind.** Patch borders fall wherever they fall, through faces and letters alike.
- **It needs a pretrained start** for nearly every real project, and it inherits whatever those pictures got wrong.
- **The toy exaggerates.** It is tiny, trained for seconds and given no altered pictures. Real gaps between the architectures are a few points, not forty.

## Check yourself

<details class="check">
<summary>A ViT with patch size 14 is fed a 1,120 × 1,120 screenshot. How many tokens? How many attention scores per head, compared with a 224 × 224 picture?</summary>
<p>1120 / 14 = 80, so 6,400 tokens, against 16 × 16 = 256 for the small picture. That is 25 times the tokens and 625 times the attention scores.</p>
</details>

<details class="check">
<summary>You have 3,000 labelled photos of plant diseases. Convolutional network from scratch, ViT from scratch, or pretrained ViT?</summary>
<p>The pretrained ViT (or a pretrained convolutional network). From scratch, 3,000 pictures are too few for either, and the ViT would suffer most.</p>
</details>

<details class="check">
<summary>Why does a language transformer hide the future while a vision transformer does not?</summary>
<p>The language model is trained to predict the next token, so seeing it would be cheating. A classifier is given the whole picture and predicts something else. If you wanted a ViT to generate a picture token by token, you would need the mask again.</p>
</details>

<details class="check">
<summary>In the race with 200 pictures, both models have 100% on the training pictures. What does that tell you about which is better?</summary>
<p>Nothing. It says both have enough capacity to memorise 200 pictures. Only the new pictures separate them: 85% against 45%.</p>
</details>
