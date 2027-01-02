---
title: "One Model for Everything"
description: "So far one model looks and another draws. Train a single small GPT on pictures and words in one sequence, and it does both. Then see why real ones mix two losses, what goes wrong when they grow, and whether you want one at all."
level: Advanced
time: 24 min
requires:
  python: [torch]
prereqs:
  - /ai/multimodal/vision-language-models/
  - /ai/images/image-autoencoders/
  - /ai/images/flow-matching/
  - /ai/transformers/build-a-gpt/
next:
  - /ai/multimodal/multimodal-in-production/
papers:
  - chameleon-2024
  - zhou-2024
  - deng-2025
---

## The problem

"Make the lamp in this photo red, and put the shop's name on the sign, as in the logo I sent you before."

Your vision-language model understands that sentence, both pictures and the conversation. It can't draw. Your image generator draws beautifully. It gets a short text and knows nothing about the conversation. Between them, all it takes is one sentence of description, and "the logo I sent you before" doesn't fit through.

**Could the model that understands be the model that draws?**

## Building the idea

### Step 1: One sequence

A GPT predicts the next token and doesn't ask what a token stands for ([Build a GPT](/ai/transformers/build-a-gpt/)). An [image autoencoder](/ai/images/image-autoencoders/) with a codebook turns a picture into tokens. So put both into one vocabulary: word pieces first, then picture tokens. And write documents that contain both:

```text
<text> red ring left  <image> 14 14 14 14 13 13 …  <end>
<image> 14 14 14 14 13 13 …  <text> red ring left  <end>
```

Trained on the first kind, predicting the next token means *drawing what the text says*. Trained on the second, it means *describing the picture*. The model, the loss and the training loop are untouched. **The order in the sequence decides which skill it is.**

### Step 2: It works in half a minute

Our small GPT sees 28 of 32 possible pictures, in both orders. We keep four combinations away from it:

```text
                     described right   tiles right   drawn perfectly
combinations seen            100%            100%           100%
never seen together           75%             97%            75%
```

Everything it practised, it can describe and draw. Of the four new combinations it describes three and draws three. Now look at the drawing that fails:

```text
'red ring left', a combination it was never shown:
   R R R R . . . .
   R R R R . . . .
   R R R R . . . .
   R R R R . . . .
and what the same model says about its own drawing: red square left
```

It was asked for a red ring, and never saw red and ring on the left together. It drew a square, which it *had* seen there. And asked what it had drawn, it says "square": it looks at its own picture and describes it correctly.

That is the promise and the weakness of these models in five lines. Seeing and drawing share one memory. And with few examples, they fall back on combinations they know.

*Which* one fails is luck. We trained it from twelve different starting points. Everything it had practised came out right every time. Of the four new combinations it drew three or all four, and described between one and four. So never judge by a single run. But the mistakes were nearly all of one kind: the right colour, the right place, and a shape that it had seen there.

### Step 3: The trouble with picture tokens

**Chameleon** did this at full size in 2024: up to 34 billion weights, 512 × 512 pictures as 1,024 tokens from a codebook of 8,192. Two problems showed.

**Pictures lose detail when they are cut to a codebook.** Small text suffered most, in both reading and drawing.

**Training blew up**, often only late in the run. Words are quite predictable and picture tokens hardly at all, so the two pull the shared weights in different ways, and the size of the vectors inside creeps upwards. What helped was normalising queries and keys before they are compared (**QK-norm**), the trick you met with large image models in [Images at Scale](/ai/images/images-at-scale/). It was needed, and not enough. The smaller model also got dropout, and the largest one normalises what comes *out* of attention and of the fully connected layers, not what goes in.

### Step 4: Two losses, one network

Why force pictures into tokens? Because the language loss needs a list to choose from. But for continuous vectors you know a better loss: [flow matching](/ai/images/flow-matching/), or its elder sister diffusion.

**Transfusion** keeps both. One transformer reads one sequence. At text positions it predicts the next token. At picture positions it receives noisy latent patches and predicts the noise in them (newer models like BAGEL predict the velocity):

```text
[A] [red] [lamp] [begin image] [noisy patch] [noisy patch] … [end image] [like] [this]
 next-token loss                predict the noise                next-token loss
```

Text is read from left to right, so each word may see only earlier ones. The patches of a picture have no order, so they may all see each other. In tests at equal compute, this made clearly better pictures than the token version, and did better on text too.

When it draws, the model writes text normally until it produces `[begin image]`. Then it runs a loop of cleaning steps on a block of patches, and goes on writing.

### Step 5: How much to share?

If seeing, reading and drawing share all weights, they also get in each other's way. The current middle road: *one attention* over the whole sequence, so that everything can look at everything, and *separate weights*, one set for understanding and one for making pictures. This is a [mixture of experts](/ai/frontier/mixture-of-experts/) where the kind of token chooses the expert. **BAGEL**, an open model from 2025, is built like this. Its authors also tried to separate only the fully connected layers. Two complete sets, each with its own matrices for queries, keys and values, learned both tasks better.

Its authors also watched abilities appear in order as training went on: first understanding and drawing, later editing, and last the kind of editing that needs thinking first ("show this dish after a week").

### Step 6: Do you want one?

| | Understanding model + image generator | One model |
| --- | --- | --- |
| Cost to build | connect finished parts | train most of it yourself |
| Quality of single pictures | the best open generators | catching up |
| Editing in a conversation | details get lost in between | its strength |
| Swap a part | yes | no |
| Checking what is asked for | you can read the text in between | harder |

There is also a cheap half-way: let the vision-language model's *inner vectors* (not its words) steer a separate diffusion transformer. Much more gets through than a sentence. Several strong open image models use a VLM as their text reader in exactly this way ([Text to Image](/ai/images/text-to-image/)).

**For your own product, start with two models.** Move on when editing over several turns *is* the product.

## What people get wrong

- **"Multimodal means it can also draw."** Most multimodal models take pictures in and give only text out.
- **"The chat model made the picture."** Often it wrote a prompt and called another model. Ask for "the same again, but the cup on the left" and you can usually tell.
- **"One loss for all is more elegant, so better."** Two losses that suit their data beat one that doesn't.
- **"Learning to draw makes it see better."** It helps in some studies and not in others. It is an open question.

## Try it yourself

{% include viz.html type="mixed-sequence" %}

One sequence, one model, one token at a time. Words and picture tiles come from the same list.

1. Press **Run** with **Text first**. After `<image>`, watch each new token become a tile.
2. Choose **Picture first**. The same model now writes words. Nothing was switched except the order.
3. With **Text first**, choose the caption **red ring**. This is what our trained model really produced in the run above. In nine of our twelve runs it drew the ring.

## Getting the data ready

- **Use both orders** for each pair. Chameleon used each order half of the time. Transfusion put the text first in 80% of the pairs, which gives drawing more practice.
- **Mixed documents**: articles, instructions with pictures, and pairs "before, instruction, after" for editing. Video gives these for free: two frames and what changed between them.
- **Balance the losses, not the token counts.** A picture brings 1,000 tokens and its caption 20. Without weights, the text is a rounding error.
- **The rules for both kinds of data apply**: [text](/ai/llms/training-data/) and [pictures](/ai/images/image-training-data/).

## Build it by hand

You will write a world of small pictures made of tiles, put them into sequences with words, and train one GPT on both directions. About 110 lines of PyTorch, some 25 seconds.

### Build 1: A shared vocabulary

```python
import torch
from torch import nn
from torch.nn import functional as F

COLOURS = ["red", "green", "blue", "gold"]
SHAPES = ["square", "cross", "ring", "bar"]
PLACES = ["left", "right"]
MASKS = {"square": ["####"] * 4, "cross": ["#..#", ".##.", ".##.", "#..#"],
         "ring": ["####", "#..#", "#..#", "####"], "bar": [".##."] * 4}

VOCAB = ["<text>", "<image>", "<end>", *COLOURS, *SHAPES, *PLACES]
EMPTY = len(VOCAB)                          # picture tokens come after the words
SIZE = EMPTY + 1 + len(COLOURS)             # empty, or a tile of one colour
W, H = 8, 4                                 # a picture is 8 x 4 tiles


def draw(colour, shape, place):
    """A picture as 32 tile numbers. The shape sits in one half."""
    tiles = torch.full((H, W), EMPTY)
    mask = torch.tensor([[c == "#" for c in row] for row in MASKS[shape]])
    x = 0 if place == "left" else W // 2
    tiles[:, x:x + 4][mask] = EMPTY + 1 + COLOURS.index(colour)
    return tiles.reshape(-1)


def words(*names):
    return torch.tensor([VOCAB.index(n) for n in names])
```

### Build 2: Two orders

```python
def example(c, s, p, picture_first, smudge=0.0):
    """The same pair, written in one of two orders."""
    picture = draw(c, s, p)
    hit = torch.rand(len(picture)) < smudge                 # a few wrong tiles, as in real life
    picture = torch.where(hit, torch.randint(EMPTY, SIZE, picture.shape), picture)
    text = torch.cat([words("<text>"), words(c, s, p)])
    image = torch.cat([words("<image>"), picture])
    parts = (image, text) if picture_first else (text, image)
    return torch.cat([*parts, words("<end>")])


ALL = [(c, s, p) for c in COLOURS for s in SHAPES for p in PLACES]
HELD_OUT = [("red", "ring", "left"), ("blue", "cross", "right"), ("gold", "bar", "left"), ("green", "square", "right")]
SEEN = [x for x in ALL if x not in HELD_OUT]
```

`smudge` puts a few wrong tiles into the training pictures. Without it, the model never sees an imperfect picture, and one slip while drawing would leave it in a place it doesn't know.

### Build 3: The model

```python
class Block(nn.Module):
    def __init__(self, d, heads):
        super().__init__()
        self.heads = heads
        self.n1, self.n2 = nn.LayerNorm(d), nn.LayerNorm(d)
        self.qkv, self.out = nn.Linear(d, 3 * d), nn.Linear(d, d)
        self.mlp = nn.Sequential(nn.Linear(d, 4 * d), nn.GELU(), nn.Linear(4 * d, d))

    def forward(self, x):
        b, t, d = x.shape
        q, k, v = self.qkv(self.n1(x)).reshape(b, t, 3, self.heads, -1).permute(2, 0, 3, 1, 4)
        y = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        x = x + self.out(y.transpose(1, 2).reshape(b, t, d))
        return x + self.mlp(self.n2(x))


class OneModel(nn.Module):
    """A plain GPT. Nothing in here knows what a picture is."""

    def __init__(self, d=64, layers=3, longest=40):
        super().__init__()
        self.token, self.place = nn.Embedding(SIZE, d), nn.Embedding(longest, d)
        self.blocks = nn.Sequential(*[Block(d, 4) for _ in range(layers)])
        self.norm, self.out = nn.LayerNorm(d), nn.Linear(d, SIZE)

    def forward(self, ids):
        x = self.token(ids) + self.place(torch.arange(ids.shape[1]))
        return self.out(self.norm(self.blocks(x)))
```

Read it once more, and look for the word "picture". Only the comment has it, the code doesn't.

### Build 4: One loss

```python
def train(steps=500, batch=32, both_ways=True):
    model = OneModel()
    opt = torch.optim.AdamW(model.parameters(), lr=3e-3)
    slow = torch.optim.lr_scheduler.CosineAnnealingLR(opt, steps)
    for _ in range(steps):
        rows = []
        for i in torch.randint(len(SEEN), (batch,)).tolist():
            picture_first = bool(torch.rand(()) < 0.5) if both_ways else False
            rows.append(example(*SEEN[i], picture_first, smudge=0.03))
        ids = torch.stack(rows)
        loss = F.cross_entropy(model(ids[:, :-1]).flatten(0, 1), ids[:, 1:].flatten())
        opt.zero_grad()
        loss.backward()
        opt.step()
        slow.step()
    return model
```

### Build 5: Describe and draw

```python
@torch.no_grad()
def go_on(model, start, count):
    """Take the likeliest next token, again and again, whatever it stands for."""
    ids = start[None]
    for _ in range(count):
        ids = torch.cat([ids, model(ids)[:, -1].argmax(-1, keepdim=True)], 1)
    return ids[0, len(start):]


def describe(model, picture):
    start = torch.cat([words("<image>"), picture, words("<text>")])
    return [VOCAB[i] if i < EMPTY else "?" for i in go_on(model, start, 3).tolist()]


def paint(model, c, s, p):
    return go_on(model, torch.cat([words("<text>", c, s, p), words("<image>")]), W * H)


def show(tiles):
    marks = {EMPTY: "."} | {EMPTY + 1 + i: c[0].upper() for i, c in enumerate(COLOURS)}
    for row in tiles.reshape(H, W).tolist():
        print("   " + " ".join(marks.get(t, "?") for t in row))


def score(model, pairs):
    told = sum(describe(model, draw(*x)) == list(x) for x in pairs) / len(pairs)
    tiles = sum((paint(model, *x) == draw(*x)).float().mean().item() for x in pairs) / len(pairs)
    exact = sum(bool((paint(model, *x) == draw(*x)).all()) for x in pairs) / len(pairs)
    return told, tiles, exact
```

`describe` and `paint` call the same function, with a different beginning.

### Build 6: Train and look

```python
torch.manual_seed(0)
model = train()
print("                     described right   tiles right   drawn perfectly")
for name, pairs in (("combinations seen", SEEN), ("never seen together", HELD_OUT)):
    told, tiles, exact = score(model, pairs)
    print(f"{name:20s} {told:12.0%} {tiles:15.0%} {exact:14.0%}")
print("\n'red ring left', a combination it was never shown:")
picture = paint(model, "red", "ring", "left")
show(picture)
print("and what the same model says about its own drawing:", " ".join(describe(model, picture)))
```

### Check it

```text
                     described right   tiles right   drawn perfectly
combinations seen            100%            100%           100%
never seen together           75%             97%            75%

'red ring left', a combination it was never shown:
   R R R R . . . .
   R R R R . . . .
   R R R R . . . .
   R R R R . . . .
and what the same model says about its own drawing: red square left
```

- "Combinations seen" should be close to 100% in all columns.
- Your numbers for the four unseen ones may differ from ours, as there are only four of them. On another processor the same program may draw a perfect ring. What matters is that some work.

**Break it on purpose.** Train in only one order, text first. In Build 6, write `model = train(both_ways=False)`.

```text
combinations seen              0%            100%           100%
never seen together            0%            100%           100%
   R . . R . . . .
   R . . R . . . .
and what the same model says about its own drawing: ? ? ?
```

It draws, and can't describe a single picture. Knowing "red ring → picture" doesn't give it "picture → red ring". Language models have the same gap: one that has read "A is B" often can't answer what B is.

### Take it further

1. Keep 8 or 12 combinations away. When does it stop combining? (With 8 of the 32 away it still draws 75% of them perfectly, with 12 away 58%. With 16 away, half of all, it is over: 16%, and it describes 9%. Everything it has practised stays at 100%. These are averages of four runs.)
2. Weight the loss on text tokens ten times higher. Does describing get learned sooner? What does drawing do? (Yes. After 150 steps it describes everything it has practised, against 39% without the weight, and in the end it describes more of the new combinations, 88% against 69%. Drawing falls behind at first, 44% perfect against 83% after 100 steps, and has caught up by step 150.)
3. Teach editing: sequences of the form picture, "make it blue", picture. Two pictures need 69 places, so set `longest=70`, or Python stops with an `IndexError`. (Trained only on edits between pictures it knows, it makes all of these without a mistake. Of the edits that *lead to* one of the four combinations kept away it gets about three in four right, and of those that *start* from one, nine in ten.)
4. Replace the tile loss by flow matching on continuous tiles, and you have a tiny Transfusion. The loss from [Flow Matching](/ai/images/flow-matching/) fits in as it is. Around it you need three things: a noise level that is added to the tiles, a second way out with three colour numbers per tile, and a mask in which the tiles of one picture see each other. (With 1,500 steps, a bit over a minute, it draws every picture perfectly, the four new ones too, in each of three runs. Describing the new ones remains a matter of luck: one, two or all four.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
training step (two losses):
    sequence = text tokens and noisy picture patches, in document order
    attention: text sees what came before; patches of one picture see each other
    loss = next-token loss at text places
         + weight * squared error of the velocity at picture places

answering:
    write text tokens one by one
    on [begin image]:
        block = noise
        repeat 20 to 50 times: block = block + step * predicted velocity
        append block, continue with text
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""One small GPT that both describes pictures and draws them, trained with one loss."""
import torch
from torch import nn
from torch.nn import functional as F

COLOURS = ["red", "green", "blue", "gold"]
SHAPES = ["square", "cross", "ring", "bar"]
PLACES = ["left", "right"]
MASKS = {"square": ["####"] * 4, "cross": ["#..#", ".##.", ".##.", "#..#"],
         "ring": ["####", "#..#", "#..#", "####"], "bar": [".##."] * 4}

VOCAB = ["<text>", "<image>", "<end>", *COLOURS, *SHAPES, *PLACES]
EMPTY = len(VOCAB)                          # picture tokens come after the words
SIZE = EMPTY + 1 + len(COLOURS)             # empty, or a tile of one colour
W, H = 8, 4                                 # a picture is 8 x 4 tiles


def draw(colour, shape, place):
    """A picture as 32 tile numbers. The shape sits in one half."""
    tiles = torch.full((H, W), EMPTY)
    mask = torch.tensor([[c == "#" for c in row] for row in MASKS[shape]])
    x = 0 if place == "left" else W // 2
    tiles[:, x:x + 4][mask] = EMPTY + 1 + COLOURS.index(colour)
    return tiles.reshape(-1)


def words(*names):
    return torch.tensor([VOCAB.index(n) for n in names])


def example(c, s, p, picture_first, smudge=0.0):
    """The same pair, written in one of two orders."""
    picture = draw(c, s, p)
    hit = torch.rand(len(picture)) < smudge                 # a few wrong tiles, as in real life
    picture = torch.where(hit, torch.randint(EMPTY, SIZE, picture.shape), picture)
    text = torch.cat([words("<text>"), words(c, s, p)])
    image = torch.cat([words("<image>"), picture])
    parts = (image, text) if picture_first else (text, image)
    return torch.cat([*parts, words("<end>")])


ALL = [(c, s, p) for c in COLOURS for s in SHAPES for p in PLACES]
HELD_OUT = [("red", "ring", "left"), ("blue", "cross", "right"), ("gold", "bar", "left"), ("green", "square", "right")]
SEEN = [x for x in ALL if x not in HELD_OUT]


class Block(nn.Module):
    def __init__(self, d, heads):
        super().__init__()
        self.heads = heads
        self.n1, self.n2 = nn.LayerNorm(d), nn.LayerNorm(d)
        self.qkv, self.out = nn.Linear(d, 3 * d), nn.Linear(d, d)
        self.mlp = nn.Sequential(nn.Linear(d, 4 * d), nn.GELU(), nn.Linear(4 * d, d))

    def forward(self, x):
        b, t, d = x.shape
        q, k, v = self.qkv(self.n1(x)).reshape(b, t, 3, self.heads, -1).permute(2, 0, 3, 1, 4)
        y = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        x = x + self.out(y.transpose(1, 2).reshape(b, t, d))
        return x + self.mlp(self.n2(x))


class OneModel(nn.Module):
    """A plain GPT. Nothing in here knows what a picture is."""

    def __init__(self, d=64, layers=3, longest=40):
        super().__init__()
        self.token, self.place = nn.Embedding(SIZE, d), nn.Embedding(longest, d)
        self.blocks = nn.Sequential(*[Block(d, 4) for _ in range(layers)])
        self.norm, self.out = nn.LayerNorm(d), nn.Linear(d, SIZE)

    def forward(self, ids):
        x = self.token(ids) + self.place(torch.arange(ids.shape[1]))
        return self.out(self.norm(self.blocks(x)))


def train(steps=500, batch=32, both_ways=True):
    model = OneModel()
    opt = torch.optim.AdamW(model.parameters(), lr=3e-3)
    slow = torch.optim.lr_scheduler.CosineAnnealingLR(opt, steps)
    for _ in range(steps):
        rows = []
        for i in torch.randint(len(SEEN), (batch,)).tolist():
            picture_first = bool(torch.rand(()) < 0.5) if both_ways else False
            rows.append(example(*SEEN[i], picture_first, smudge=0.03))
        ids = torch.stack(rows)
        loss = F.cross_entropy(model(ids[:, :-1]).flatten(0, 1), ids[:, 1:].flatten())
        opt.zero_grad()
        loss.backward()
        opt.step()
        slow.step()
    return model


@torch.no_grad()
def go_on(model, start, count):
    """Take the likeliest next token, again and again, whatever it stands for."""
    ids = start[None]
    for _ in range(count):
        ids = torch.cat([ids, model(ids)[:, -1].argmax(-1, keepdim=True)], 1)
    return ids[0, len(start):]


def describe(model, picture):
    start = torch.cat([words("<image>"), picture, words("<text>")])
    return [VOCAB[i] if i < EMPTY else "?" for i in go_on(model, start, 3).tolist()]


def paint(model, c, s, p):
    return go_on(model, torch.cat([words("<text>", c, s, p), words("<image>")]), W * H)


def show(tiles):
    marks = {EMPTY: "."} | {EMPTY + 1 + i: c[0].upper() for i, c in enumerate(COLOURS)}
    for row in tiles.reshape(H, W).tolist():
        print("   " + " ".join(marks.get(t, "?") for t in row))


def score(model, pairs):
    told = sum(describe(model, draw(*x)) == list(x) for x in pairs) / len(pairs)
    tiles = sum((paint(model, *x) == draw(*x)).float().mean().item() for x in pairs) / len(pairs)
    exact = sum(bool((paint(model, *x) == draw(*x)).all()) for x in pairs) / len(pairs)
    return told, tiles, exact


def main():
    torch.manual_seed(0)
    model = train()
    print("                     described right   tiles right   drawn perfectly")
    for name, pairs in (("combinations seen", SEEN), ("never seen together", HELD_OUT)):
        told, tiles, exact = score(model, pairs)
        print(f"{name:20s} {told:12.0%} {tiles:15.0%} {exact:14.0%}")
    print("\n'red ring left', a combination it was never shown:")
    picture = paint(model, "red", "ring", "left")
    show(picture)
    print("and what the same model says about its own drawing:", " ".join(describe(model, picture)))


if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### One of the two losses falls, the other rises

They compete. Look at the gradient of each on the shared layers. Lower the weight of the louder one, or give each task its own weights (Step 5).

### It was stable for days, then exploded

Log the size of the activations per layer, for text and pictures separately. Slow growth is the early sign. Add QK-norm *before* starting the long run.

### Its text got worse

You started from a good language model and pictures took over the batches. Keep a fixed share of pure text, and check a text benchmark at each save point.

## Where it shows up

- **Assistants that edit pictures in the conversation**, and illustrated answers.
- **Speech models** such as Moshi: the same idea with [sound tokens](/ai/multimodal/speech-and-sound/).
- **Robots**: movements become one more kind of token in the sequence.

### The papers

{% include paper.html id="chameleon-2024" %}

{% include paper.html id="zhou-2024" %}

{% include paper.html id="deng-2025" %}

## Limits

- **Our tiles are the codebook.** No autoencoder and no lost detail. That is the part that hurts in reality.
- **Drawing one token after another is slow** and can't correct an early mistake. This is another reason for flow matching.
- **Large models of this kind are young.** Recipes change every few months. The two ideas, one sequence and a loss that suits each kind of data, are likely to stay.

## Check yourself

<details class="check">
<summary>How does the model know whether to draw or to describe?</summary>
<p>By what stands before. After text and the image marker, picture tokens are likely next. After a picture and the text marker, words are.</p>
</details>

<details class="check">
<summary>Why may picture patches look at each other in both directions, but words only backwards?</summary>
<p>Words are produced one by one, so a later word doesn't exist yet. All patches of a picture are cleaned together, so all exist (in noisy form) at every step.</p>
</details>

<details class="check">
<summary>Pictures bring 1,000 tokens each and captions 20. You average the loss over all tokens. What happens?</summary>
<p>98% of the training signal is about pictures. The model learns to describe very slowly. Average each kind on its own, then add them with weights you choose.</p>
</details>

<details class="check">
<summary>A client wants to "chat with their product photos and get edited versions". One model or two?</summary>
<p>Begin with two: a VLM that understands the request and an editing model steered by its text or its inner vectors. It is quicker to build, and each half can be replaced. Collect the cases where details get lost, and decide with those.</p>
</details>
