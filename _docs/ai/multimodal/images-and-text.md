---
title: "Images and Text in One Space"
description: "Teach two networks, one for pictures and one for words, to give a photo and its caption the same address. The result recognises things nobody labelled, searches photos by sentence, and gives nearly every multimodal model its eyes. Then find out what it cannot see."
level: Intermediate
time: 26 min
prereqs:
  - /ai/images/vision-transformers/
  - /ai/neural-networks/embeddings/
  - /ai/math/entropy-and-cross-entropy/
next:
  - /ai/multimodal/vision-language-models/
papers:
  - radford-2021
  - zhai-2023
  - tschannen-2025
---

## The problem

A camera shop wants to sort customers' photos into "sharp", "blurred", "at a wedding" and "somebody's thumb". A classifier needs labelled examples of each. Next week the shop adds "with a dog", and it all starts again.

A list of labels is a dead end. The list is never complete, every entry costs money, and "a dog asleep on a red sofa" will never be on it.

Meanwhile the web holds billions of pictures with words next to them. Nobody chose the categories, and the text is messy. But it is free, and it is *language*.

**Can a network learn to see from captions instead of labels?**

## Building the idea

### Step 1: Same address for a photo and its caption

You know [embeddings](/ai/neural-networks/embeddings/): vectors placed so that similar things are near each other. So far one map held one kind of thing. Now put two kinds on **one map**. The photo of a sleeping dog and the words "a dog asleep" should land on the same spot.

Two networks do it. An image encoder, today a [Vision Transformer](/ai/images/vision-transformers/), turns a picture into a vector. A text encoder, a small transformer, turns a sentence into a vector of the same length. At first their vectors have nothing to do with each other.

### Step 2: A matching game

Take 12 photos and their 12 captions, and shuffle. The task: say which caption belongs to which photo.

Compute the similarity of every photo with every caption. That is a 12 × 12 table, with the right pairs on the diagonal. Each row is a multiple-choice question, "which of these captions is mine?", graded with [cross-entropy](/ai/math/entropy-and-cross-entropy/). So is each column. Training pulls the matching pairs together and pushes all others apart.

This is **contrastive learning**, and the model that made it famous is **CLIP**, trained on 400 million pairs. You met the same game in [Learning Without Labels](/ai/images/self-supervised-vision/), with two views of one photo. Here the second "view" is a sentence.

```text
step   0: contrastive loss 5.04
step 300: contrastive loss 0.02
```

The wrong captions do the teaching. "A dog" against "a boat" is easy. "A dog on a sofa" against "a cat on a sofa" forces the network to look at the animal. Larger batches contain more such near misses, so CLIP used batches of 32,768 pairs.

### Step 3: It recognises what it never saw

Our toy world has four colours and four shapes, 16 combinations. Training showed only 12. No red square ever appeared, as a photo or as a caption. Test it on new photos, with all 16 captions to choose from:

```text
new photos of the 12 trained combinations: 100% matched to the right caption of 16
new photos of the 4 combinations never trained: 100% matched to the right caption of 16
```

It had seen red circles and red stars, so it knows where "red" points. It had seen green squares, so it knows where "square" points. "A red square" lands where the two meet, and so does the photo. **Language is built from parts, and a map trained on language inherits the parts.**

That gives you a classifier for free. Write each category as a sentence, encode the sentences, and pick the one nearest to the photo. This is **zero-shot classification**: zero is the number of examples *you* had to label. The camera shop adds "a photo of a dog" by typing it.

The wording counts. CLIP was trained on captions, so "a photo of a crane" works better than the bare word "crane". And "crane, a bird" works better still.

### Step 4: Grade each pair alone

The softmax in CLIP's game has an awkward side. Every pair's grade depends on all the others in the batch, so with a thousand GPUs all vectors must travel to all machines.

**SigLIP** asks a simpler question for every cell of the table on its own: do these two belong together, yes or no? That is one sigmoid per cell ([Logistic Regression](/ai/ml/logistic-regression/)). Nothing has to be added up over a row, so no machine ever needs the whole table. The captions' vectors still go round all machines, but each machine scores its own photos against one small group of captions at a time and then forgets them. That saves a lot of memory. The simpler question also works better in small batches.

One detail decides whether it trains at all. In a batch of 1,000, only one cell in a thousand is a yes. So the model starts with a strong habit of saying no, a learned number near −10, and only has to learn the exceptions.

Its successor **SigLIP 2** adds more to the same training: writing the caption and pointing at things in the picture, filling in masked patches, many languages. That makes the *individual patch* vectors better, not only the summary of the whole picture. The next page needs exactly those.

### Step 5: Try the real thing

We loaded Google's published SigLIP weights (93 million of them for the image side) into about 60 lines of our own PyTorch, and gave it 300 Open Images photos with their captions, none of which we trained on:

- **Find the caption for a photo, among 300:** right for 57% of them at the first try. Guessing gives 0.3%.
- **Find the photo for a caption, among 300:** 59%.

Many of the misses are hardly misses. Several photos show "a man standing on grass", and their captions fit each other's pictures.

### Step 6: What it cannot see

Now show the toy model a picture with a red circle and a blue star. Offer two captions: "a red circle and a blue star", and "a blue circle and a red star".

```text
a red circle and a blue star, or a blue circle and a red star? 50% right, and a coin gives 50%
```

A coin toss, and look at why. Our caption vector is the *sum* of its words. Both captions have the same words, so they get the same vector. Nothing in it says which colour belongs to which shape. Our photos are such sums too, so the picture doesn't say it either.

You may object that real encoders read word order. They can. But the matching game seldom *asks* for it. In a batch of random web captions, hardly ever do two differ only in who is red. "Circle, star, red, blue" is enough to win. A network learns what the game rewards.

So does the real model have this weakness? We drew pictures and asked it:

| Two captions, one right. Real SigLIP picks the right one | |
| --- | --- |
| "a red circle and a blue star" or "a **green** circle and a blue star" | 100% |
| "a red circle and a blue star" or "a **blue** circle and a **red** star" | 49% |
| "a red circle to the left of a blue star" or "a blue star to the left of a red circle" | 51% |

Those are 144 drawn pictures with two shapes each. A wrong colour is never missed. Which colour goes with which shape, and which shape is on the left, it does not know at all: a coin toss. With real photos and real captions, it preferred the true caption over *the same words in random order* only 75% of the time.

**Contrastive models know what is in the picture. They are weak on who does what to whom, on counting, on left and right.** Keep this in mind for the next page, because these are the eyes that language models are given.

## What people get wrong

- **"Zero-shot means it wasn't trained."** It was trained on hundreds of millions of pairs. It needed none of *yours*.
- **"The similarity is a probability."** For CLIP it only ranks. For SigLIP it can be turned into one, but check it on your data before trusting a threshold.
- **"A score of 0.06 is bad."** Real matching pairs in our test scored 0.06 on average and random pairs −0.06. Only differences count.
- **"It can read my document."** At 224 pixels, a page of text is grey mush.
- **"It understands the scene."** See Step 6.

## Try it yourself

{% include viz.html type="patches-and-clip" mode="clip" title="Pull matching pairs together" %}

Two tiny encoders, trained live with CLIP's loss. Each cell of the table says how strongly a picture picks a caption. The circle shows the shared space (two of its three numbers).

1. Press **Run** and watch the diagonal light up while pictures and captions move together on the circle.
2. Press **Classify a new image**: a cat the encoders never saw lands by "a cat".
3. Set **Captions** to **Shuffled** and run again. One wrong pairing is kept for the whole training here, and the encoders learn it just as happily. (Press **Classify a new image**: the new cat is now called "the digit 7".) Nothing else tells them what is what.

## Getting the data ready

- **Filter pairs with an older model of the same kind**: drop those where picture and text have nothing to do with each other ([Data for Image Models](/ai/images/image-training-data/)). The DataComp project showed that choosing pairs well beats a larger, unchosen pile with the same training code.
- **Mix real and written captions.** Synthetic ones are accurate and dull. Web text knows names, places and brands.
- **Take care with mirroring.** "A man to the left of a car" becomes false.
- **Remove your test sets from the pile.** Web data contains them.

## Build it by hand

You will build a world with photos and captions in unrelated formats, two encoders, CLIP's loss with its gradient, and a test that exposes the missing word order. About 60 lines of NumPy, under a second.

### Build 1: The world

```python
import numpy as np

COLOURS, SHAPES = ["red", "green", "blue", "grey"], ["circle", "square", "star", "arrow"]

class World:
    """Photos and captions as plain numbers, in two formats that have nothing to do with each other."""
    def __init__(self, rng):
        self.rng = rng
        self.look = {w: rng.normal(0, 1, 24) for w in COLOURS + SHAPES}      # how a word looks in a photo
        self.word = {w: rng.normal(0, 1, 16) for w in COLOURS + SHAPES}      # its vector in a caption

    def photo(self, *words):
        return sum(self.look[w] for w in words) + self.rng.normal(0, 0.3, 24)

    def caption(self, *words):
        return sum(self.word[w] for w in words)
```

`look` and `word` are two sets of random vectors. The word "red" and the look of red share nothing, just as letters and pixels don't.

### Build 2: Score every photo against every caption

```python
def unit(x):
    """Scale every row to length 1."""
    return x / np.linalg.norm(x, axis=1, keepdims=True)

def clip_step(images, texts, w_img, w_txt, lr=0.5, temperature=0.1):
    """One training step on a batch of matching pairs. Returns the loss before the step."""
    u, v = images @ w_img, texts @ w_txt                  # two encoders, one shared space
    a, b = unit(u), unit(v)
    logits = a @ b.T / temperature                        # every image against every caption
    n = len(a)

    def softmax(z):
        e = np.exp(z - z.max(axis=1, keepdims=True))
        return e / e.sum(axis=1, keepdims=True)
    p_row, p_col = softmax(logits), softmax(logits.T).T
    loss = -(np.log(p_row.diagonal()).mean() + np.log(p_col.diagonal()).mean()) / 2
```

Each encoder is a single matrix here. `unit` makes the dot product measure direction only. Dividing by a small `temperature` stretches the differences, so that the softmax is decisive.

### Build 3: The gradient

The same function goes on:

```python
    d = (p_row + p_col - 2 * np.eye(n)) / (2 * n * temperature)              # the right answer is the diagonal
    ga, gb = d @ b, d.T @ a
    gu = (ga - a * (a * ga).sum(axis=1, keepdims=True)) / np.linalg.norm(u, axis=1, keepdims=True)
    gv = (gb - b * (b * gb).sum(axis=1, keepdims=True)) / np.linalg.norm(v, axis=1, keepdims=True)
    w_img -= lr * images.T @ gu
    w_txt -= lr * texts.T @ gv
    return float(loss)
```

`d` is the familiar "probabilities minus the right answer", for rows and columns together. The next lines carry it back through the scaling to length 1. Scaling ignores a vector's length, so the part of the gradient that points along the vector is removed.

### Build 4: Classify with sentences

```python
def best(image, captions, w_img, w_txt):
    """Zero-shot: which caption is this image closest to?"""
    return int((unit(captions @ w_txt) @ unit(image[None] @ w_img).T).argmax())
```

### Build 5: Train on 12 combinations, test on 16

```python
rng = np.random.default_rng(0)
world = World(rng)
pairs = [(c, s) for c in COLOURS for s in SHAPES]
unseen = [(COLOURS[i], SHAPES[(i + 1) % 4]) for i in range(4)]           # four combinations held back
seen = [p for p in pairs if p not in unseen]
w_img, w_txt = rng.normal(0, 0.1, (24, 16)), rng.normal(0, 0.1, (16, 16))
for step in range(301):
    images, texts = np.array([world.photo(*p) for p in seen]), np.array([world.caption(*p) for p in seen])
    loss = clip_step(images, texts, w_img, w_txt)
    if step in (0, 300):
        print(f"step {step:3d}: contrastive loss {loss:.2f}")
captions = np.array([world.caption(*p) for p in pairs])
for name, group in (("12 trained combinations", seen), ("4 combinations never trained", unseen)):
    hits = [best(world.photo(*p), captions, w_img, w_txt) == pairs.index(p) for p in group for _ in range(100)]
    print(f"new photos of the {name}: {np.mean(hits):.0%} matched to the right caption of 16")
```

Every step draws new photos of the same 12 combinations.

### Build 6: Word order

```python
hits = []
for _ in range(1000):
    (c1, c2), (s1, s2) = rng.choice(COLOURS, 2, replace=False), rng.choice(SHAPES, 2, replace=False)
    picture = world.photo(c1, s1, c2, s2)             # for example, a red circle and a blue star
    right, swapped = world.caption(c1, s1, c2, s2), world.caption(c2, s1, c1, s2)
    a, b = unit(np.array([right, swapped]) @ w_txt) @ unit(picture[None] @ w_img)[0]
    hits.append(0.5 if np.isclose(a, b) else a > b)
print(f"a red circle and a blue star, or a blue circle and a red star? {np.mean(hits):.0%} right, and a coin gives 50%")
```

`isclose` counts a tie as half a point.

### Check it

```text
step   0: contrastive loss 5.04
step 300: contrastive loss 0.02
new photos of the 12 trained combinations: 100% matched to the right caption of 16
new photos of the 4 combinations never trained: 100% matched to the right caption of 16
a red circle and a blue star, or a blue circle and a red star? 50% right, and a coin gives 50%
```

**Break it on purpose.** Give it wrong pairs: shuffle the captions in each batch, so that every step has another wrong order.

```text
step   0: contrastive loss 4.48
step 300: contrastive loss 2.52
new photos of the 12 trained combinations: 15% matched to the right caption of 16
new photos of the 4 combinations never trained: 1% matched to the right caption of 16
```

Nothing crashes, and the loss falls by almost half. But look where it stops. 2.52 is just about ln 12 = 2.48, the loss of somebody who gives all 12 captions the same chance. The model has learned to be unsure, and nothing else. (The 15% and the 1% are accidents. Other runs give anything from 0% to 26%.) In the visual above, one wrong order was kept and could be learned. Here no pair comes twice. The pairing is the only teacher there is.

### Take it further

1. Hold back the colour red altogether: `unseen = [("red", s) for s in SHAPES]`. Can any red shape be recognised? Why not? (0%. The shape is right every time, but each red thing is called grey. Nothing ever tied the look of red to the word.)
2. Repair the word order: let a caption be the words of the first object plus *twice* the words of the second. Does the test improve without any change to the training? (No, it stays at about 50%. The photo is still a plain sum, and no caption can match what the picture doesn't say.) Now mark the second object in the photo as well: `world.photo(c1, s1) + 2 * world.photo(c2, s2)`. (98%, still without any change to the training. Both sides must be *able* to say who is red.)
3. Replace the softmax by SigLIP's yes-or-no question per cell. Start its bias at 0, then at −5, and compare the first 50 steps. (The slope is again "probability minus the right answer", now for each cell by itself. With a scale of 10 and the loss added up over each row, the start at 0 costs 14.0. After 50 steps the loss is still 2.8, and only a third of the photos find their caption. The start at −5 costs 6.9, falls to 0.5, and every trained photo is right.)
4. Shrink the batch from 12 to 3, drawn at random from the 12 combinations. What happens to the accuracy, and why? (The trained combinations stay at 100%, but the never-trained ones fall to 49%, and with other seeds to anything between 25% and 99%. Against two wrong captions a rough match is enough to win.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
train on a batch of pictures and their captions:
    I = normalise(image_encoder(pictures))
    T = normalise(text_encoder(captions))
    S = I · transpose(T)
    CLIP:    cross-entropy over rows and columns, right answers on the diagonal
    SigLIP:  for each cell: sigmoid(scale · S + bias) should be 1 on the diagonal, else 0

classify(picture, descriptions):
    return the description whose vector is nearest

search(sentence, photos):
    return the photos whose vectors are nearest      # computed once, stored in an index
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Match pictures with captions until both live in one space, recognise what was never shown, and find what it cannot see."""
import numpy as np

COLOURS, SHAPES = ["red", "green", "blue", "grey"], ["circle", "square", "star", "arrow"]

class World:
    """Photos and captions as plain numbers, in two formats that have nothing to do with each other."""
    def __init__(self, rng):
        self.rng = rng
        self.look = {w: rng.normal(0, 1, 24) for w in COLOURS + SHAPES}      # how a word looks in a photo
        self.word = {w: rng.normal(0, 1, 16) for w in COLOURS + SHAPES}      # its vector in a caption

    def photo(self, *words):
        return sum(self.look[w] for w in words) + self.rng.normal(0, 0.3, 24)

    def caption(self, *words):
        return sum(self.word[w] for w in words)

def unit(x):
    """Scale every row to length 1."""
    return x / np.linalg.norm(x, axis=1, keepdims=True)

def clip_step(images, texts, w_img, w_txt, lr=0.5, temperature=0.1):
    """One training step on a batch of matching pairs. Returns the loss before the step."""
    u, v = images @ w_img, texts @ w_txt                  # two encoders, one shared space
    a, b = unit(u), unit(v)
    logits = a @ b.T / temperature                        # every image against every caption
    n = len(a)

    def softmax(z):
        e = np.exp(z - z.max(axis=1, keepdims=True))
        return e / e.sum(axis=1, keepdims=True)
    p_row, p_col = softmax(logits), softmax(logits.T).T
    loss = -(np.log(p_row.diagonal()).mean() + np.log(p_col.diagonal()).mean()) / 2
    d = (p_row + p_col - 2 * np.eye(n)) / (2 * n * temperature)              # the right answer is the diagonal
    ga, gb = d @ b, d.T @ a
    gu = (ga - a * (a * ga).sum(axis=1, keepdims=True)) / np.linalg.norm(u, axis=1, keepdims=True)
    gv = (gb - b * (b * gb).sum(axis=1, keepdims=True)) / np.linalg.norm(v, axis=1, keepdims=True)
    w_img -= lr * images.T @ gu
    w_txt -= lr * texts.T @ gv
    return float(loss)

def best(image, captions, w_img, w_txt):
    """Zero-shot: which caption is this image closest to?"""
    return int((unit(captions @ w_txt) @ unit(image[None] @ w_img).T).argmax())

def main() -> None:
    rng = np.random.default_rng(0)
    world = World(rng)
    pairs = [(c, s) for c in COLOURS for s in SHAPES]
    unseen = [(COLOURS[i], SHAPES[(i + 1) % 4]) for i in range(4)]           # four combinations held back
    seen = [p for p in pairs if p not in unseen]
    w_img, w_txt = rng.normal(0, 0.1, (24, 16)), rng.normal(0, 0.1, (16, 16))
    for step in range(301):
        images, texts = np.array([world.photo(*p) for p in seen]), np.array([world.caption(*p) for p in seen])
        loss = clip_step(images, texts, w_img, w_txt)
        if step in (0, 300):
            print(f"step {step:3d}: contrastive loss {loss:.2f}")
    captions = np.array([world.caption(*p) for p in pairs])
    for name, group in (("12 trained combinations", seen), ("4 combinations never trained", unseen)):
        hits = [best(world.photo(*p), captions, w_img, w_txt) == pairs.index(p) for p in group for _ in range(100)]
        print(f"new photos of the {name}: {np.mean(hits):.0%} matched to the right caption of 16")
    hits = []
    for _ in range(1000):
        (c1, c2), (s1, s2) = rng.choice(COLOURS, 2, replace=False), rng.choice(SHAPES, 2, replace=False)
        picture = world.photo(c1, s1, c2, s2)             # for example, a red circle and a blue star
        right, swapped = world.caption(c1, s1, c2, s2), world.caption(c2, s1, c1, s2)
        a, b = unit(np.array([right, swapped]) @ w_txt) @ unit(picture[None] @ w_img)[0]
        hits.append(0.5 if np.isclose(a, b) else a > b)
    print(f"a red circle and a blue star, or a blue circle and a red star? {np.mean(hits):.0%} right, and a coin gives 50%")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### Everything matches everything

With CLIP the similarities all sit between 0.2 and 0.3, and with SigLIP around 0. That is normal. Compare within one list, never across. If the *loss* has stopped falling at the logarithm of the batch size, the model is guessing. Check first that each photo still has its own caption after loading and shuffling. If it has, the encoders have collapsed: lower the learning rate and check that the temperature is learned, with a lower limit.

### Great on the web, bad on our X-rays

Fine-tune with your own pairs, gently, at a learning rate about a hundredth of the original. Often you don't need that: keep the encoder frozen and train a linear classifier on its vectors ([Learning Without Labels](/ai/images/self-supervised-vision/)).

### Which encoder should I take?

For search and classification, one trained on text, such as SigLIP 2. For masks, depth and precise places, a label-free one such as DINOv3. For the eyes of a language model, SigLIP-style encoders are the usual choice.

## Where it shows up

- **Photo search by sentence** on phones and in shops.
- **Filtering** nearly every large picture dataset, including those of the last section.
- **The eyes** of vision-language models, next page.
- **The text side of image generators**, until language models took over.

### The papers

{% include paper.html id="radford-2021" %}

{% include paper.html id="zhai-2023" %}

{% include paper.html id="tschannen-2025" %}

## Limits

- **One vector for a whole picture.** Forty things must fit into one address, and the small ones lose.
- **It inherits the web.** Who is captioned "doctor" online decides who is near "a doctor" on the map.
- **It reads.** Write "guitar" on a card, hold it in front of a dog, and it may well see a guitar. [Attacks Through Images](/ai/safety/attacks-through-images/) measures that with the same real model.
- **Our two encoders were single matrices.** The experiment shows the principle. The real test above shows that the principle survives.

## Check yourself

<details class="check">
<summary>You run a CLIP-style classifier with the labels "dog" and "cat" on a photo of a horse. What does it say?</summary>
<p>Dog or cat, possibly with confidence. It only ranks what you offer. Add "something else" descriptions, or set a threshold on the raw score that you tested on your own photos.</p>
</details>

<details class="check">
<summary>Why do larger batches help CLIP?</summary>
<p>Each photo gets more wrong captions to be told apart from, and among many there are some near misses. Near misses are what teach fine differences.</p>
</details>

<details class="check">
<summary>Your warehouse system must tell "box on pallet" from "pallet on box". Will zero-shot matching do?</summary>
<p>Don't count on it. Both sentences have the same words, and the training game rarely rewards the difference. Use a detector and compare positions, or a model that attends to patches and is trained on such questions.</p>
</details>

<details class="check">
<summary>A shop has 5 million product photos. What is computed once, and what for each search?</summary>
<p>Once: the image vectors, stored in an index. For each search: one text vector and a nearest-neighbour lookup.</p>
</details>
