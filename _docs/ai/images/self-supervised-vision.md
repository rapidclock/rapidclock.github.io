---
title: "Learning Without Labels"
description: "Labels are scarce and pictures are not. Try the obvious way to learn from pictures alone and watch it collapse to nothing, then build the two repairs behind the image encoders that everyone now starts from."
level: Advanced
time: 22 min
requires:
  python: [torch]
prereqs:
  - /ai/images/vision-transformers/
  - /ai/math/softmax-and-likelihood/
  - /ai/neural-networks/embeddings/
next:
  - /ai/images/image-autoencoders/
  - /ai/multimodal/images-and-text/
papers:
  - chen-2020
  - he-2021
  - oquab-2023
  - simeoni-2025
---

## The problem

You have two million photographs from a factory line and 50 labels: five examples each of ten kinds of part. Training on 50 pictures is hopeless. Labelling the rest would take a year.

A child does not learn to see from labels. Mostly it looks. The same cup, from the left and from the right, in sun and in shade, is still the cup.

So: **can a network learn what matters in pictures from the pictures alone?** The goal is an *encoder* that turns a picture into a vector, such that pictures of the same thing land close together. With one of those, five labels per kind are plenty.

## Building the idea

### Step 1: Why raw pixels are no good

The page's program has a small world to work in. There are ten kinds of thing, each a pattern of 64 pixels. Every photo is lit in some random way, and the lighting changes the pixels *more* than the thing does.

Name new photos by their nearest labelled neighbour, comparing pixels, and you get 29%. Guessing gives 10%. Two photos are close when their *lighting* matches, not when they show the same thing.

This is the situation with real photos too. A black cat at night has more in common, pixel by pixel, with a black dog at night than with the same cat at noon.

### Step 2: A question that needs no label

We do know one thing without any labels. Take a photo and alter it twice: relight it, hide some pixels, crop it, change its colours. Those two **views** show the same thing, because we made them from the same photo.

So train the encoder to give both views the same vector. Whatever differs between them (the light) must be ignored, and whatever survives (the thing) is what the vector can hold.

### Step 3: The obvious loss collapses

Write that down directly: make the distance between the two vectors as small as possible.

```text
                             5 labels per kind    spread of the vectors
raw pixels                           29%                  2.856
untrained network                    24%                  0.598
two views must agree                 22%                  0.001
```

22%. Worse than the pixels. Look at the last column, which measures how much the vectors differ from photo to photo: 0.001. **The network found a perfect answer. It gives every photo the same vector.** The two views always agree, the loss is zero, and nothing was learned.

This is **collapse**, the central problem of the field. Agreement alone can always be had by saying nothing. We need a second force that keeps different photos apart.

### Step 4: Repair one: push the others away

Change the question. Not "do your two views agree?" but "here are the second views of 256 photos, and yours is among them. **Which one is it?**"

A constant answer now fails, because all 256 look the same. To be found, a photo's vector must be close to its twin and far from the rest. This is a multiple-choice question, so the loss is cross-entropy over similarities. It is called **contrastive learning**.

```text
pick out your own view              100%                  1.920
```

From 29% to 100% with the same 50 labels, and the encoder never saw one of them.

The other photos in the batch are called *negatives*, and the method lives on them. A few are too easy, so contrastive methods want large batches: thousands.

### Step 5: Repair two: follow a slow teacher

Can it be done with no negatives at all? Surprisingly, yes. Make a copy of the network and call it the **teacher**. The copy is never trained. After each step its weights move 1% of the way towards the student's, so it is a smoothed version of the student's recent past.

The student sees one view and must predict what the teacher says about the other.

This still collapses unless two small things are done to the teacher's output, and they pull in opposite directions:

- **Centring**: subtract the average output. This stops one output from winning for every photo.
- **Sharpening**: divide by a small temperature before the softmax. This stops the output from going flat and saying "a bit of everything".

```text
match a slow teacher                100%                  0.201
```

It works just as well. This is **DINO**, and its descendants are the strongest label-free encoders there are.

### Step 6: Repair three: fill in the blanks

The third approach has no views and no danger of collapse. Hide 75% of a picture's patches and train the network to paint them back. You cannot give the same answer for every picture if you must draw *this* one.

This is the **masked autoencoder**, the picture version of the fill-in-the-blank training that BERT used for text. Text needs only 15% hidden. Pictures need 75%, because a missing patch can usually be copied from its neighbours, and that teaches nothing. Better still, the encoder processes only the visible quarter, so training is about three times faster.

Its vectors are excellent once you fine-tune them and weaker if used as they are. Painting pixels rewards knowing texture as well as knowing what things are.

### Step 7: The alterations are the lesson

Nothing in Steps 4 and 5 told the network what a "thing" is. The *alterations* did. Whatever you change between the views, you are declaring unimportant.

Take the relighting out of the views, so that only hidden pixels differ. Contrastive learning drops from 100% to 40%. The two views now share their lighting, so lighting is a fine way to find your twin. The encoder learned to recognise lamps.

**Choosing the alterations is where the knowledge goes in.** Colour changes are right for telling dogs from cats, and fatal if the task is telling ripe tomatoes from green ones.

### Step 8: What you actually use

Almost nobody trains these from scratch. DINOv2 was trained on 142 million pictures picked from a far larger pile. DINOv3 has 7 billion weights, which are then boiled down to small models you can run. You download one, freeze it, and train a small classifier on its vectors. That is called a **linear probe**, and it is the first thing to try on any new vision problem.

Two families are worth knowing by their strengths. Label-free encoders (DINO) are best at *where*: outlines, parts, depth, matching points between photos. Encoders trained on captions ([Images and Text in One Space](/ai/multimodal/images-and-text/)) are best at *what*: names, brands, written words. Several strong systems use both.

## What people get wrong

- **"Self-supervised means unsupervised, so it finds the truth by itself."** It finds whatever survives the alterations you chose.
- **"The loss went to zero, so it learned."** Zero loss is what collapse looks like. Watch the spread of the vectors, and with a teacher also how many different outputs win.
- **"Negatives must be different things."** In a batch of 256 photos of ten kinds, some 25 of the "others" are the same kind as you. It works anyway, since they are pushed away gently and in all directions, but it does cost quality.
- **"Hiding more makes it harder, so hide less."** For pictures, too little hiding makes the task trivial.
- **"You need the giant model."** The small versions are distilled from it, and for most jobs they come within a few points.

## Try it yourself

{% include viz.html type="collapse" %}

Eight photos, two views each, drawn as points on a circle. Matching views have the same number. Each step moves the points down the gradient of the loss you choose. **Views must agree** has a second, weaker pull towards the middle of all points. It stands for something that loose points don't have and a network does: all photos share its weights, so a change for one drags the others along. Without this pull the twins would meet and stay where they met.

1. Choose **Views must agree** and press **Run**. The pairs meet. Then all of them meet. (The spread falls from 0.76 to 0.00.)
2. Choose **Pick out your twin**. Pairs meet and the eight pairs spread round the circle. Watch the spread in the panel. (It rises to 1.00. The closest two photos end 45° apart, an eighth of the circle, and eight photos cannot get further apart than that.)
3. Raise the **Temperature** to 1.5 and compare **closest two photos**. The pushes are now almost equal for near and far neighbours, so nobody works on the pairs that are easiest to confuse. (The closest two end 16° apart instead of 45°.) The temperature is worth searching for in every contrastive training.

## Getting the data ready

- **Curate, even without labels.** Raw web pictures gave DINOv2 a weaker model than the same number of pictures chosen to be varied. Remove near-duplicates first ([Data for Image Models](/ai/images/image-training-data/)).
- **Keep your test pictures out.** "No labels" does not make it safe to train on them.
- **Write down your alterations with reasons.** For X-rays: small rotations yes, mirroring no, colour does not apply, brightness a little.
- **For your own domain**, start from a general encoder and continue its label-free training on your two million pictures. That usually beats both the general model and training from nothing.

## Build it by hand

You will build a world where lighting drowns out content, three losses, and one training loop that serves all three. Then you will measure what each encoder learned with five labels per kind. About 95 lines, about ten seconds.

### Build 1: A world with misleading light

```python
import copy

import torch
import torch.nn as nn
import torch.nn.functional as F

WORLD = torch.Generator().manual_seed(0)
KINDS = torch.randn(10, 64, generator=WORLD)                       # ten kinds of thing, each a pattern of 64 pixels
LIGHT = F.normalize(torch.randn(6, 64, generator=WORLD), dim=1)    # six ways the lighting can change

def photo(kind, gen):
    """One photo: the thing's pattern, lit in some way that has nothing to do with what it is."""
    n = len(kind)
    lighting = 9 * torch.randn(n, 6, generator=gen) @ LIGHT
    return KINDS[kind] + lighting + 0.5 * torch.randn(n, 64, generator=gen)

def two_views(x, gen):
    """Two altered copies of each photo: relit, with a quarter of the pixels hidden."""
    def view():
        relit = x + 9 * torch.randn(len(x), 6, generator=gen) @ LIGHT
        return relit * (torch.rand(x.shape, generator=gen) > 0.25)
    return view(), view()
```

`KINDS` are the ten things. `LIGHT` holds six directions in which light can push the pixels. Together they move a pixel by about 2.8, and the thing itself accounts for about 1. `two_views` pushes twice, differently, and hides a quarter of the pixels in each.

### Build 2: The encoder and the obvious loss

```python
def encoder():
    return nn.Sequential(nn.Linear(64, 128), nn.ReLU(), nn.Linear(128, 32))
```

```python
def agree(a, b, *_):
    """The obvious idea: two views of one photo should get the same vector."""
    return ((a - b) ** 2).sum(dim=1).mean()
```

### Build 3: Contrast

```python
def contrast(a, b, *_):
    """Pick out your own other view from among everybody's."""
    logits = F.normalize(a, dim=1) @ F.normalize(b, dim=1).T / 0.2
    return F.cross_entropy(logits, torch.arange(len(a)))
```

Each row of `logits` compares one photo's first view with the second view of all 256. The right answer for row `i` is column `i`, so the label is just the row number. The 0.2 is the temperature.

### Build 4: The slow teacher

```python
def distil(a, b, teacher_b, centre):
    """Predict the teacher's opinion of the other view. The teacher's opinion is centred, then sharpened."""
    target = F.softmax((teacher_b - centre) / 0.05, dim=1)
    return -(target * F.log_softmax(a / 0.1, dim=1)).sum(dim=1).mean()
```

`(teacher_b - centre) / 0.05` centres and then sharpens. The student is divided by 0.1 only, so it is always chasing an opinion more definite than its own.

### Build 5: One loop for all

```python
def learn(loss_fn, steps=1500):
    torch.manual_seed(0)
    gen = torch.Generator().manual_seed(1)
    student = encoder()
    teacher = copy.deepcopy(student)                                # same network, updated only by averaging
    centre = torch.zeros(32)
    opt = torch.optim.Adam(student.parameters(), lr=1e-3)
    for _ in range(steps):
        x = photo(torch.randint(0, 10, (256,), generator=gen), gen)  # the kinds are drawn, and never shown to the loss
        v1, v2 = two_views(x, gen)
        with torch.no_grad():
            opinion = teacher(v2)
        loss = loss_fn(student(v1), student(v2), opinion, centre)
        opt.zero_grad()
        loss.backward()
        opt.step()
        with torch.no_grad():
            centre = 0.9 * centre + 0.1 * opinion.mean(dim=0)
            for slow, fast in zip(teacher.parameters(), student.parameters()):
                slow.lerp_(fast, 0.01)
    return student
```

The line that draws the kinds uses them only to make the photos. No loss ever sees them. `torch.no_grad()` round the teacher means that no gradient reaches it. The last three lines of the loop update the centre and drag the teacher 1% towards the student.

### Build 6: Measure with five labels

```python
@torch.no_grad()
def nearest(embed, per_kind=5):
    """With five labelled photos of each kind, name new photos by their nearest labelled neighbour."""
    gen = torch.Generator().manual_seed(2)
    known = torch.arange(10).repeat(per_kind)
    new = torch.randint(0, 10, (2000,), generator=gen)
    a, b = embed(photo(known, gen)), embed(photo(new, gen))
    spread = float(b.std(dim=0).mean())
    guess = known[torch.cdist(F.normalize(b, dim=1), F.normalize(a, dim=1)).argmin(dim=1)]
    return float((guess == new).float().mean()), spread
```

```python
torch.manual_seed(0)
print("                             5 labels per kind    spread of the vectors")
for name, embed in (("raw pixels", lambda x: x), ("untrained network", encoder()),
                    ("two views must agree", learn(agree)), ("pick out your own view", learn(contrast)),
                    ("match a slow teacher", learn(distil))):
    right, spread = nearest(embed)
    print(f"{name:26}{right:14.0%}{spread:23.3f}")
```

### Check it

```text
                             5 labels per kind    spread of the vectors
raw pixels                           29%                  2.856
untrained network                    24%                  0.598
two views must agree                 22%                  0.001
pick out your own view              100%                  1.920
match a slow teacher                100%                  0.201
```

- On another processor the last digits of the spread can differ a little. The percentages stay.
- Agreement alone: spread 0.001. That is collapse, in one number.
- An untrained network does no better than raw pixels, so the gain comes from the training and not from the architecture.

**Break it on purpose.** Remove the relighting from the views: change `relit = x + 9 * ...` to `relit = x`.

```text
two views must agree                 11%                  0.000
pick out your own view               40%                  1.750
match a slow teacher                 12%                  0.845
```

Contrast falls to 40% and the teacher to 12%, with a healthy spread in both. **They did not collapse. They learned the wrong thing**, and the loss gave no hint of it.

Now take away the teacher's centring: change `(teacher_b - centre)` to `teacher_b`.

```text
match a slow teacher                 49%                  0.222
```

It drops to 49%, and this time it *is* a collapse. One output wins for every photo of every kind, so student and teacher always agree and the loss is 0.000. The 49% come from small differences that are left in the vectors before the softmax. The spread doesn't show it: 0.222 is more than in the healthy run. With a teacher, also count **which outputs win**.

### Take it further

1. Lower the contrastive batch from 256 to 8, then to 4 and 2. How far does accuracy fall? (Not at all with 8. It is 99% with 4 and about 70% with 2. Only ten kinds have to be kept apart here, and the relighting leaves nothing else to go by, so a few others are enough. Real photos are harder.)
2. Drop `F.normalize` in `contrast`. Can the network now cheat by making some vectors very long? (It doesn't. Accuracy stays at 100%, and all vectors are between 1.2 and 2 long. A long vector is more similar to *everybody* who points its way, so it also attracts the wrong ones. What the network can do now is choose its own temperature.)
3. Write a masked version: hide 48 of 64 pixels and predict them. Which way of measuring treats it fairly, nearest neighbour or a trained classifier? (The classifier. Nearest neighbour gives 20% to 25%, a linear layer on the same 50 labels about 70%. To paint pixels the vector has to keep the light as well, and nearest neighbour trips over it.)
4. Replace the nearest neighbour with a linear probe trained on the 50 labels. When is it better? (For the two good encoders nothing changes, both give 100%. On the raw pixels the probe gets about 90% instead of 29%. The light of this small world pushes the pixels in only six directions, and a linear layer can learn to look past those. Real nuisances are not that tidy. Still, always measure the raw input with the same probe before you praise an encoder.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
contrastive step:
    a, b = encode(view 1), encode(view 2)          # two alterations of each photo
    loss = cross_entropy(similarity(a, all b), "my own twin")

teacher-student step:
    target = softmax((teacher(view 2) - centre) / small temperature)
    loss   = cross_entropy(target, softmax(student(view 1)))
    update the student by gradient
    teacher = 0.99 · teacher + 0.01 · student

using it:
    freeze the encoder, train a small classifier on its vectors
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Learn what pictures have in common without a single label, and watch the obvious method collapse."""
import copy

import torch
import torch.nn as nn
import torch.nn.functional as F

WORLD = torch.Generator().manual_seed(0)
KINDS = torch.randn(10, 64, generator=WORLD)                       # ten kinds of thing, each a pattern of 64 pixels
LIGHT = F.normalize(torch.randn(6, 64, generator=WORLD), dim=1)    # six ways the lighting can change

def photo(kind, gen):
    """One photo: the thing's pattern, lit in some way that has nothing to do with what it is."""
    n = len(kind)
    lighting = 9 * torch.randn(n, 6, generator=gen) @ LIGHT
    return KINDS[kind] + lighting + 0.5 * torch.randn(n, 64, generator=gen)

def two_views(x, gen):
    """Two altered copies of each photo: relit, with a quarter of the pixels hidden."""
    def view():
        relit = x + 9 * torch.randn(len(x), 6, generator=gen) @ LIGHT
        return relit * (torch.rand(x.shape, generator=gen) > 0.25)
    return view(), view()

def encoder():
    return nn.Sequential(nn.Linear(64, 128), nn.ReLU(), nn.Linear(128, 32))

def agree(a, b, *_):
    """The obvious idea: two views of one photo should get the same vector."""
    return ((a - b) ** 2).sum(dim=1).mean()

def contrast(a, b, *_):
    """Pick out your own other view from among everybody's."""
    logits = F.normalize(a, dim=1) @ F.normalize(b, dim=1).T / 0.2
    return F.cross_entropy(logits, torch.arange(len(a)))

def distil(a, b, teacher_b, centre):
    """Predict the teacher's opinion of the other view. The teacher's opinion is centred, then sharpened."""
    target = F.softmax((teacher_b - centre) / 0.05, dim=1)
    return -(target * F.log_softmax(a / 0.1, dim=1)).sum(dim=1).mean()

def learn(loss_fn, steps=1500):
    torch.manual_seed(0)
    gen = torch.Generator().manual_seed(1)
    student = encoder()
    teacher = copy.deepcopy(student)                                # same network, updated only by averaging
    centre = torch.zeros(32)
    opt = torch.optim.Adam(student.parameters(), lr=1e-3)
    for _ in range(steps):
        x = photo(torch.randint(0, 10, (256,), generator=gen), gen)  # the kinds are drawn, and never shown to the loss
        v1, v2 = two_views(x, gen)
        with torch.no_grad():
            opinion = teacher(v2)
        loss = loss_fn(student(v1), student(v2), opinion, centre)
        opt.zero_grad()
        loss.backward()
        opt.step()
        with torch.no_grad():
            centre = 0.9 * centre + 0.1 * opinion.mean(dim=0)
            for slow, fast in zip(teacher.parameters(), student.parameters()):
                slow.lerp_(fast, 0.01)
    return student

@torch.no_grad()
def nearest(embed, per_kind=5):
    """With five labelled photos of each kind, name new photos by their nearest labelled neighbour."""
    gen = torch.Generator().manual_seed(2)
    known = torch.arange(10).repeat(per_kind)
    new = torch.randint(0, 10, (2000,), generator=gen)
    a, b = embed(photo(known, gen)), embed(photo(new, gen))
    spread = float(b.std(dim=0).mean())
    guess = known[torch.cdist(F.normalize(b, dim=1), F.normalize(a, dim=1)).argmin(dim=1)]
    return float((guess == new).float().mean()), spread

def main() -> None:
    torch.manual_seed(0)
    print("                             5 labels per kind    spread of the vectors")
    for name, embed in (("raw pixels", lambda x: x), ("untrained network", encoder()),
                        ("two views must agree", learn(agree)), ("pick out your own view", learn(contrast)),
                        ("match a slow teacher", learn(distil))):
        right, spread = nearest(embed)
        print(f"{name:26}{right:14.0%}{spread:23.3f}")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### The loss falls and the vectors get worse

A falling loss is no evidence here. Keep a small labelled set aside and every few thousand steps measure a nearest-neighbour score, as this page's program does. Also plot the spread of each output. Collapse is often partial: 200 of 768 outputs go constant and nobody notices for a week.

### The big picture gets better, the outlines get worse

In very long runs the summary vector keeps improving while the per-patch vectors go blurry, and detection suffers. DINOv3 describes this and holds the patches in place by making their *similarities to each other* stay close to those of an earlier version of the model.

## Where it shows up

- **Medicine, satellites, microscopy**: fields with millions of pictures and few experts.
- **Robotics**, where depth and matching points matter more than names.
- **Inside image generators.** Since late 2024, frozen label-free encoders are used to define the space in which pictures are generated, or as a guide during training ([Image Autoencoders](/ai/images/image-autoencoders/)).
- **Finding duplicates and near-duplicates** in huge collections.

### The papers

{% include paper.html id="chen-2020" %}

{% include paper.html id="he-2021" %}

{% include paper.html id="oquab-2023" %}

{% include paper.html id="simeoni-2025" %}

## Limits

- **It inherits the pile.** A model trained on web photos sees kitchens and faces from some countries better than others.
- **It does not know names.** The clusters are there, but you still need a few labels or captions to say what they are.
- **It is expensive to train from nothing** and cheap to use. Plan for using.
- **The toy is kind.** It has ten separate things and one nuisance. In real pictures it is often unclear which is which.

## Check yourself

<details class="check">
<summary>Your self-supervised loss reaches 0.0002 within an hour. Your colleague opens champagne. What do you check?</summary>
<p>The spread of the output vectors over a batch of different pictures. If it is near zero the network answers the same for every picture. That is collapse, not success.</p>
</details>

<details class="check">
<summary>You train an encoder for sorting bruised apples from sound ones, using strong colour changes as an alteration. What will happen?</summary>
<p>The encoder learns that colour does not matter, and a bruise is mostly a change of colour. Bruised and sound apples get the same vector. Drop the colour change and keep crops and flips.</p>
</details>

<details class="check">
<summary>Why does hiding 75% of the patches both speed up training and make it better?</summary>
<p>Faster, because the encoder processes only the visible quarter. Better, because so much is missing that copying from a neighbour no longer works, and the network must recognise what it is looking at.</p>
</details>

<details class="check">
<summary>A contrastive model is trained with a batch of 8. Why is it weak even though the twin is always in the batch?</summary>
<p>Picking your twin out of 8 is easy. In real photos a rough feature such as overall colour is usually enough, so there is little reason to learn anything finer. Among thousands, the vector has to be specific. (The small world of this page has no such rough feature, and 8 are enough there.)</p>
</details>
