---
title: "Data for Image Models"
description: "Take a pile of picture files and turn it into something a model can learn from: rights, broken files, near-duplicates, captions, and shapes. Build the duplicate finder and the shape sorter, then run them on 3,670 real photographs."
level: Intermediate
time: 26 min
prereqs:
  - /ai/images/text-to-image/
  - /ai/ml/preparing-data/
next:
  - /ai/images/evaluating-image-models/
papers:
  - schuhmann-2022
  - gadre-2023
---

## The problem

You have two million picture files and a free GPU. You start training. Three weeks later the model writes "SAMPLE" across half its pictures, cuts off people's heads, and draws one particular sofa perfectly.

The code was fine. The pile held stock previews with watermarks, a loader that cropped every portrait photo to a square, and one shop's catalogue sofa, saved nine hundred times.

**What has to happen between a folder of files and the first training step?**

## Building the idea

### Step 1: The right to use it comes first

A photo belongs to whoever took it. That someone can *see* it on the web says nothing about whether you may *train* on it. Write down, for every source, where it came from and on what terms. Four kinds are common:

| Source | What to check |
| --- | --- |
| Your own or your users' pictures | Did they agree to *training*? Agreeing to storage is different |
| Open licences (Creative Commons and similar) | Which one. Some demand credit, some forbid commercial use |
| Bought from a stock library | Whether the contract names training |
| Collected from the web | The law, which differs by country and is still moving. Get advice |

Do this before cleaning. A cleaned picture you may not use is wasted work, and a trained model cannot give one back.

A list of links needs more care still. LAION-5B, a public list of 5.85 billion picture addresses, was the base of many early models. In December 2023 researchers found links to child abuse images in it, and it was withdrawn. A cleaned version came out in August 2024. The authors had filtered the original for such content, and their filter had missed some. **Scan with the tools made for this, before anyone looks and before anything trains.** [Safe Image Generation](/ai/safety/safe-image-generation/) continues from here.

### Step 2: A funnel of cheap checks

Most files should not reach the model. Put the cheapest test first, so that the expensive one sees few pictures:

1. **Opens at all?** Truncated files, wrong formats, one-pixel trackers.
2. **Large enough?** Never enlarge a small picture and call it training data. The model learns the blur.
3. **Something in it?** Blank frames and solid colours. A trick used in practice: save it as JPEG, and look at the size. A picture with nothing in it compresses to nothing.
4. **Watermarks, borders, collages.** A small classifier finds them.
5. **Abuse and nudity.** Dedicated classifiers and lists of known files.
6. **Seen before?** The next step.
7. **Do picture and text belong together?** Score them with [CLIP](/ai/multimodal/images-and-text/). LAION-5B kept English pairs above 0.28.
8. **Is it a good picture?** A model trained on people's ratings.

Be suspicious of the last two. Every filter has a taste. An "is it beautiful" filter prefers sunsets to X-rays and studio portraits to family snaps. **Before you apply a filter, look at a hundred pictures it would throw away.** Then decide.

### Step 3: Find the same picture twice

Repeats do two kinds of harm. The model [memorises](/ai/safety/privacy-and-memorisation/) what it sees often. And if one copy is in training and another in the test, your test score is a lie.

Comparing files byte by byte finds little. A re-saved, resized or slightly darker copy has entirely different bytes. You want a fingerprint of what the picture *looks like*:

1. Shrink it to 9 × 8 grey pixels. Sharpness, size and fine noise are gone.
2. For each pixel ask: is it brighter than its left neighbour? That gives 8 × 8 = 64 answers, yes or no.

This is a **perceptual hash**. Making a picture darker changes no answer at all, because neighbours darken together. To compare two pictures, count the answers that differ:

```text
answers that change, of 64      middle   worst
  darker                           0       0
  noisy                            1       6
  half size                        1       4
  edges cut 3%                     3       9
  edges cut 12%                   11      22
  mirrored                        32      53
  two different photos            32   closest pair: 2
```

Copies differ in a few answers. Two unrelated photos differ in about 32 of 64, like two people tossing coins. But photos are not coins. Large shapes make neighbouring answers agree, so some strangers come close: of the 44,850 pairs, 9 differ in at most 6 answers, no more than the worst noisy copy. There is no clean gap. Every limit misses some copies or joins some strangers, so look at the pairs on both sides of yours.

Look at the last two copies in the list. A heavier crop moves things about. At a limit of 6 only 9 in 100 of them are found, and at 14, where 81 are, many strangers are joined too. A mirrored picture gives entirely new answers. This tool finds re-saved files. To find *the same scene from another angle*, compare the vectors of a [self-supervised encoder](/ai/images/self-supervised-vision/).

### Step 4: Split after grouping

Now take 300 photos, slip in 90 noisy copies, and split at random:

```text
random split: 37% of test pictures are also in training
limit  0:  33% of the repeats found, 360 groups for 300 photos, 0 groups mix photos
limit  3:  93% of the repeats found, 305 groups for 300 photos, 1 groups mix photos
limit  6: 100% of the repeats found, 292 groups for 300 photos, 5 groups mix photos
limit 14: 100% of the repeats found, 102 groups for 300 photos, 14 groups mix photos
```

More than a third of the test pictures are also in training. A model that memorised everything would look brilliant.

Group first, then put **whole groups** in training or in test. But read the last line. At a limit of 14 all copies are found, and 300 different photos have been squeezed into 102 groups. Picture A resembles B, B resembles C, so A and C are joined, although they look nothing alike. Grouping makes chains, and one loose limit makes long ones.

### Step 5: Give each picture a true caption

Web pictures come with text such as "IMG_2047" or "Best prices this week!". A model trained on that learns that words and pictures are loosely related, and [half listens](/ai/images/text-to-image/).

So practically every current image model is trained on **synthetic captions**. A [vision-language model](/ai/multimodal/vision-language-models/) looks at each picture and describes it. The open i1 project of 2026 measured what matters, in over 300 controlled experiments:

- **The captioner matters a lot.** Better describer, better image model.
- **Long captions beat short ones**, but then short prompts work badly. The fix is to rewrite the user's prompt into a long one.
- **Several captions per picture help**, most of all when pictures are few.
- **Crop first, then caption.** Otherwise the text may describe the dog that the crop removed. This one is caution and not a result: in i1's test the scores were about the same either way, and captioning small crops was faster.

Two additions come from the Z-Image team. To draw text inside pictures, captions must *spell out* the text that is in them. And to know what things are called, the captioner should also get the page's title or place name, since "West Lake, Hangzhou" is not visible in the pixels.

Captions written by a model also carry its mistakes. It may see a cat that isn't there, a thousand times over. Read two hundred, next to their pictures.

### Step 6: Stop cutting off heads

Networks train on batches, and a batch must be one block of numbers: every picture in it the same size. The lazy way crops everything to a square. For ordinary camera photos:

```text
11 buckets, from (768, 1344) to (1408, 768)
one square  cut off 30.4% of the average picture, 4992 of 5000 fit in full batches of 32
buckets     cut off  3.3% of the average picture, 4928 of 5000 fit in full batches of 32
```

Nearly a third of the average picture is thrown away, always at the edges. In a portrait that is the head or the feet. The model faithfully learns that people have no heads.

**Aspect-ratio buckets** fix it. Prepare a list of shapes with about the same number of pixels: 768 × 1344, 1024 × 1024, 1408 × 768 and so on. Send each picture to the shape closest to its own, trim the little that sticks out, and fill each *batch* from one bucket. The loss falls from about 30% to about 3%.

Every side has to divide evenly: the [autoencoder](/ai/images/image-autoencoders/) divides by 8 or 16 and the patches by 2 more. So multiples of 16 or 32 are enough for most current models. Steps of 64 come from older networks, which halved the picture three more times. We keep them here because they give a short list. The number of pixels stays about equal so that every batch takes the same memory and time.

### Step 7: Do the slow work once

Decoding JPEGs, encoding to latents and encoding captions give the same answer each time. Do them once, store the results in large files of a few thousand examples each, and the GPU never waits. Our [project](/ai/images/build-an-image-generator/) trains this way.

The price: whatever you froze is fixed. New crop, new caption, new autoencoder: encode everything again. So store the originals too, and give each stored set a version.

## What people get wrong

- **"More pictures are better."** In i1's test, cutting 13.7 million training pictures to 0.4 million cost little. At 0.1 million it hurt. Better captions beat more pictures long before that.
- **"Exact duplicates are the problem."** Those are the easy ones. The nine hundred sofas have nine hundred sizes.
- **"The filter removed the bad ones."** It removed the ones *it* scores low. Look at them.
- **"Dedupe, then we are done with memorising."** It helps a great deal. One famous painting still has thousands of truly different photographs.
- **"Generated pictures are free data."** They carry the generator's habits. Z-Image trained a classifier to throw them *out*. Use them on purpose, for things such as rendered text, and keep count.

## Try it yourself

{% include viz.html type="bucket-lab" %}

A pile of photos of different shapes on the left, and the shape each one is trained at on the right. The hatched part is cut away.

1. With **One square**, look at the tall and the wide photos. What would a model learn about people?
2. Switch to **Buckets** and read the share that is lost. (3%, against 31% with the square.)
3. Lower **Longest shape** to 1.3 and find the photos that suffer. Raise it and count the buckets. Each bucket has to fill its own batches, so rare shapes wait. (At 1.3 the banner loses 57% and the video still 28%. At 3.2 there are 20 buckets, the pile uses 8 of them, and the average loss is 3% as before. Only the banner gains.)

## Getting the data ready

This page is that section. As a checklist for your own project:

- Source and licence stored **with every file**, so that one source can be removed later.
- A count after each filter, and a sheet of rejected pictures to look at.
- Groups of near-duplicates, and the split made by group.
- Captions with the captioner's name and version. A random two hundred read by a person.
- Fifty training examples drawn on screen **exactly as the model gets them**, crop and caption included.

## Build it by hand

You will write the fingerprint, measure how it stands up to six kinds of copying, group repeats, and sort shapes into buckets. About 80 lines of NumPy, under a second.

### Build 1: Photos and ways to copy them

```python
import numpy as np

def photo(rng, size=64):
    """A made-up photo: soft shapes of random size, place and brightness."""
    y, x = np.mgrid[0:1:size * 1j, 0:1:size * 1j]
    picture = np.zeros((size, size))
    for _ in range(30):
        cx, cy, reach, light = rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(0.05, 0.25), rng.uniform(-1, 1)
        picture += light * np.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * reach ** 2))
    return (picture - picture.min()) / np.ptp(picture)

COPIES = {
    "darker":       lambda p, rng: 0.6 * p,
    "noisy":        lambda p, rng: p + rng.normal(0, 0.04, p.shape),
    "half size":    lambda p, rng: p[::2, ::2],
    "edges cut 3%": lambda p, rng: p[2:-2, 2:-2],
    "edges cut 12%": lambda p, rng: p[8:-8, 8:-8],
    "mirrored":     lambda p, rng: p[:, ::-1],
}
```

Made-up photos let us know the truth: which files are copies of which.

### Build 2: The fingerprint

```python
def shrink(p, rows, cols):
    """Average the picture down to rows x cols."""
    r, c = np.arange(p.shape[0]) * rows // p.shape[0], np.arange(p.shape[1]) * cols // p.shape[1]
    total = np.zeros((rows, cols))
    np.add.at(total, (r[:, None], c[None, :]), p)
    return total / np.outer(np.bincount(r), np.bincount(c))

def fingerprint(p):
    """64 yes-or-no answers: in a 9 x 8 thumbnail, is each pixel brighter than its left neighbour?"""
    small = shrink(p, 8, 9)
    return (small[:, 1:] > small[:, :-1]).ravel()
```

`shrink` averages blocks ([Images as Data](/ai/images/images-as-data/) shows why skipping pixels would be a mistake here).

### Build 3: Groups

```python
def groups(prints, limit):
    """Join any two pictures whose fingerprints differ in at most `limit` answers. Returns a group number for each."""
    prints = prints.astype(int)
    differ = prints @ (1 - prints).T + (1 - prints) @ prints.T
    group = np.arange(len(prints))
    for i, j in zip(*np.nonzero(np.triu(differ <= limit, 1))):
        group[group == group[j]] = group[i]
    return group
```

The matrix trick counts differences for all pairs at once: "yes in A and no in B", plus the reverse. For millions of pictures, first look up those that share a piece of the fingerprint and compare only those. [Retrieval-Augmented Generation](/ai/llms/retrieval-augmented-generation/) shows such an index.

### Build 4: Buckets

```python
def make_buckets(area=1024 ** 2, step=64, longest=2.0):
    """Shapes with about the same number of pixels, every side a multiple of 64."""
    shapes = []
    for w in range(step, 4096, step):
        h = round(area / w / step) * step
        if h and max(w / h, h / w) <= longest:
            shapes.append((w, h))
    return shapes

def assign(sizes, shapes):
    """The bucket whose proportions are nearest to each picture's."""
    ratio = np.log([w / h for w, h in shapes])
    return np.abs(np.log(sizes[:, 0] / sizes[:, 1])[:, None] - ratio).argmin(1)

def lost(sizes, shapes, which):
    """Share of each picture cut off when it is scaled to cover its bucket and the rest is trimmed."""
    r = sizes[:, 0] / sizes[:, 1]
    b = np.array([w / h for w, h in shapes])[which]
    return 1 - np.minimum(r / b, b / r)
```

Proportions are compared by their logarithm, so that "twice as wide" and "twice as tall" are equally far from square ([Exponentials and Logarithms](/ai/math/exponentials-and-logarithms/)).

### Build 5: Run all three

How many answers does each kind of copy change?

```python
rng = np.random.default_rng(0)
photos = [photo(rng) for _ in range(300)]
prints = np.array([fingerprint(p) for p in photos])
print("answers that change, of 64      middle   worst")
for name, change in COPIES.items():
    d = [(fingerprint(change(p, rng)) != a).sum() for p, a in zip(photos, prints)]
    print(f"  {name:26}{np.median(d):8.0f}{max(d):8d}")
far = [(prints[i] != prints[j]).sum() for i in range(300) for j in range(i)]
print(f"  {'two different photos':26}{np.median(far):8.0f}   closest pair: {min(far)}")
```

Now slip 90 noisy copies among the 300 photos. `source` remembers which photo each file shows, so we can count the leaks and the mistakes:

```python
copies = np.array([fingerprint(COPIES["noisy"](p, rng)) for p in photos[:90]])
everything = np.vstack([prints, copies])                         # 390 files, 90 of them repeats
order = rng.permutation(390)
test, train = order[:78], order[78:]
source = np.r_[np.arange(300), np.arange(90)]
print(f"\nrandom split: {100 * np.isin(source[test], source[train]).mean():.0f}% of test pictures are also in training")
for limit in (0, 3, 6, 14):
    g = groups(everything, limit)
    found = (g[300:] == g[:90]).mean()
    wrong = sum(len(set(source[g == k])) > 1 for k in set(g))
    print(f"limit {limit:2d}: {100 * found:3.0f}% of the repeats found, {len(set(g)):3d} groups for 300 photos, {wrong} groups mix photos")
```

Last, 5,000 pictures with the usual shapes of cameras, phones and screens:

```python
sizes = np.array([(4032, 3024), (3024, 4032), (6000, 4000), (1920, 1080), (1080, 1920), (1080, 1080), (3000, 1000)])
sizes = sizes[rng.choice(7, 5000, p=[0.24, 0.24, 0.2, 0.12, 0.12, 0.06, 0.02])]
shapes = make_buckets()
print(f"\n{len(shapes)} buckets, from {shapes[0]} to {shapes[-1]}")
for name, allowed in (("one square", [(1024, 1024)]), ("buckets", shapes)):
    which = assign(sizes, allowed)
    gone = lost(sizes, allowed, which)
    full = sum(n // 32 for n in np.bincount(which)) * 32
    print(f"{name:11} cut off {100 * gone.mean():4.1f}% of the average picture, {full} of 5000 fit in full batches of 32")
```

### Check it

```text
answers that change, of 64      middle   worst
  darker                           0       0
  noisy                            1       6
  half size                        1       4
  edges cut 3%                     3       9
  edges cut 12%                   11      22
  mirrored                        32      53
  two different photos            32   closest pair: 2

random split: 37% of test pictures are also in training
limit  0:  33% of the repeats found, 360 groups for 300 photos, 0 groups mix photos
limit  3:  93% of the repeats found, 305 groups for 300 photos, 1 groups mix photos
limit  6: 100% of the repeats found, 292 groups for 300 photos, 5 groups mix photos
limit 14: 100% of the repeats found, 102 groups for 300 photos, 14 groups mix photos

11 buckets, from (768, 1344) to (1408, 768)
one square  cut off 30.4% of the average picture, 4992 of 5000 fit in full batches of 32
buckets     cut off  3.3% of the average picture, 4928 of 5000 fit in full batches of 32
```

- "Darker" must show 0. If not, your fingerprint looks at brightness and not at neighbours.
- Different photos must sit near 32. Much less means that your photos share a layout, such as a white studio background, and the limit has to be tighter.

**Break it on purpose.** Compare against the average brightness in place of the neighbour, a common variant: change the last line of `fingerprint` to `return (small[:, 1:] > small.mean()).ravel()`. (The first column is left out to keep 64 answers.)

```text
  noisy                            0       3
  half size                        1       6
  edges cut 3%                     1       8
  edges cut 12%                    6      20
  mirrored                        27      58
limit  0:  66% of the repeats found, 331 groups for 300 photos, 0 groups mix photos
limit  3: 100% of the repeats found, 297 groups for 300 photos, 3 groups mix photos
limit  6: 100% of the repeats found, 269 groups for 300 photos, 12 groups mix photos
limit 14: 100% of the repeats found,  20 groups for 300 photos, 1 groups mix photos
```

At first sight this is better: noise hardly touches it, so it finds more repeats at a low limit. Now look at the groups that mix photos: 3 at a limit of 3 and 12 at 6, where it was 1 and 5. The single one at 14 is a heap with 281 of the 300 photos in it. Two pictures that are both "bright on the left" now look related. Neighbour comparisons ask about local shape, and local shape is what tells pictures apart.

### Take it further

1. Make the fingerprint survive mirroring: compute it for both versions and keep the smaller distance. (A mirrored copy now differs in 0 answers. The price is a second chance to match by luck: different photos fall from 32 to 28 in the middle, and the pairs within 6 answers rise from 9 to 16.)
2. Swap the grouping for "keep the first, drop everything near it". Does the chain problem go away? What new problem appears? (Nearly. At a limit of 14 about 190 of the 300 photos stay, where grouping left 102. But some 110 photos that are no copies are thrown away, and the order of the files decides which.)
3. Add a bucket limit: drop shapes that would get fewer than 200 pictures. How much more is cut off? (Almost nothing: 3.40% in place of 3.35%. One bucket in use is that small. Its 96 very wide pictures move next door and lose 42% in place of 39%.)
4. Run `fingerprint` on your own photo library. It wants grey numbers: `np.asarray(Image.open(name).convert("L"), float)`, with `from PIL import Image`. The number of near-repeats will surprise you.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
for each file:                                   # cheap checks first
    drop it if it does not open, is too small, is blank
    drop it if a safety scan flags it
    fingerprint = 64 "brighter than the left neighbour?" answers

groups = join files whose fingerprints nearly match
keep the best file of each group; split train / test BY GROUP

for each file kept:
    bucket  = the training shape with the nearest proportions
    crop to the bucket, THEN write captions for what is left
    store   latent, caption vectors, source, licence
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Prepare pictures for training: find near-duplicates, stop them leaking into the test, and sort shapes into buckets."""
import numpy as np

def photo(rng, size=64):
    """A made-up photo: soft shapes of random size, place and brightness."""
    y, x = np.mgrid[0:1:size * 1j, 0:1:size * 1j]
    picture = np.zeros((size, size))
    for _ in range(30):
        cx, cy, reach, light = rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(0.05, 0.25), rng.uniform(-1, 1)
        picture += light * np.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * reach ** 2))
    return (picture - picture.min()) / np.ptp(picture)

COPIES = {
    "darker":       lambda p, rng: 0.6 * p,
    "noisy":        lambda p, rng: p + rng.normal(0, 0.04, p.shape),
    "half size":    lambda p, rng: p[::2, ::2],
    "edges cut 3%": lambda p, rng: p[2:-2, 2:-2],
    "edges cut 12%": lambda p, rng: p[8:-8, 8:-8],
    "mirrored":     lambda p, rng: p[:, ::-1],
}

def shrink(p, rows, cols):
    """Average the picture down to rows x cols."""
    r, c = np.arange(p.shape[0]) * rows // p.shape[0], np.arange(p.shape[1]) * cols // p.shape[1]
    total = np.zeros((rows, cols))
    np.add.at(total, (r[:, None], c[None, :]), p)
    return total / np.outer(np.bincount(r), np.bincount(c))

def fingerprint(p):
    """64 yes-or-no answers: in a 9 x 8 thumbnail, is each pixel brighter than its left neighbour?"""
    small = shrink(p, 8, 9)
    return (small[:, 1:] > small[:, :-1]).ravel()

def groups(prints, limit):
    """Join any two pictures whose fingerprints differ in at most `limit` answers. Returns a group number for each."""
    prints = prints.astype(int)
    differ = prints @ (1 - prints).T + (1 - prints) @ prints.T
    group = np.arange(len(prints))
    for i, j in zip(*np.nonzero(np.triu(differ <= limit, 1))):
        group[group == group[j]] = group[i]
    return group

def make_buckets(area=1024 ** 2, step=64, longest=2.0):
    """Shapes with about the same number of pixels, every side a multiple of 64."""
    shapes = []
    for w in range(step, 4096, step):
        h = round(area / w / step) * step
        if h and max(w / h, h / w) <= longest:
            shapes.append((w, h))
    return shapes

def assign(sizes, shapes):
    """The bucket whose proportions are nearest to each picture's."""
    ratio = np.log([w / h for w, h in shapes])
    return np.abs(np.log(sizes[:, 0] / sizes[:, 1])[:, None] - ratio).argmin(1)

def lost(sizes, shapes, which):
    """Share of each picture cut off when it is scaled to cover its bucket and the rest is trimmed."""
    r = sizes[:, 0] / sizes[:, 1]
    b = np.array([w / h for w, h in shapes])[which]
    return 1 - np.minimum(r / b, b / r)

def main() -> None:
    rng = np.random.default_rng(0)
    photos = [photo(rng) for _ in range(300)]
    prints = np.array([fingerprint(p) for p in photos])
    print("answers that change, of 64      middle   worst")
    for name, change in COPIES.items():
        d = [(fingerprint(change(p, rng)) != a).sum() for p, a in zip(photos, prints)]
        print(f"  {name:26}{np.median(d):8.0f}{max(d):8d}")
    far = [(prints[i] != prints[j]).sum() for i in range(300) for j in range(i)]
    print(f"  {'two different photos':26}{np.median(far):8.0f}   closest pair: {min(far)}")
    copies = np.array([fingerprint(COPIES["noisy"](p, rng)) for p in photos[:90]])
    everything = np.vstack([prints, copies])                         # 390 files, 90 of them repeats
    order = rng.permutation(390)
    test, train = order[:78], order[78:]
    source = np.r_[np.arange(300), np.arange(90)]
    print(f"\nrandom split: {100 * np.isin(source[test], source[train]).mean():.0f}% of test pictures are also in training")
    for limit in (0, 3, 6, 14):
        g = groups(everything, limit)
        found = (g[300:] == g[:90]).mean()
        wrong = sum(len(set(source[g == k])) > 1 for k in set(g))
        print(f"limit {limit:2d}: {100 * found:3.0f}% of the repeats found, {len(set(g)):3d} groups for 300 photos, {wrong} groups mix photos")
    sizes = np.array([(4032, 3024), (3024, 4032), (6000, 4000), (1920, 1080), (1080, 1920), (1080, 1080), (3000, 1000)])
    sizes = sizes[rng.choice(7, 5000, p=[0.24, 0.24, 0.2, 0.12, 0.12, 0.06, 0.02])]
    shapes = make_buckets()
    print(f"\n{len(shapes)} buckets, from {shapes[0]} to {shapes[-1]}")
    for name, allowed in (("one square", [(1024, 1024)]), ("buckets", shapes)):
        which = assign(sizes, allowed)
        gone = lost(sizes, allowed, which)
        full = sum(n // 32 for n in np.bincount(which)) * 32
        print(f"{name:11} cut off {100 * gone.mean():4.1f}% of the average picture, {full} of 5000 fit in full batches of 32")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

We ran this page's functions, unchanged, on a real public dataset: the TensorFlow flower photos, 3,670 pictures from Flickr in five folders, one per kind of flower.

### A clean-looking dataset still has repeats

At a limit of 3 the fingerprint finds 14 pairs. We looked at all of them, and all 14 are the same photograph twice. Some are identical. Others were recoloured by the photographer: a dandelion on green and again on purple, a tulip field with red flowers and again with blue ones.

One photo is in the folder *roses* **and** in the folder *tulips*, under the same file name. A model is told both. No accuracy score will ever explain that error to you. Looking at pairs does.

### One plain picture matches everything

At a limit of 4 the 14 pairs become 19, and two of the new ones are false. At 6 there are 36 pairs, and 16 of them are false. One photo is in six of those, more than any other: a tiny daisy on a flat purple background. In a flat area neighbouring pixels are almost equal, so "is it brighter?" is decided by noise and by a faint shading that many pictures share. In your own data, find the pictures with the most matches and look at them first.

### The loss from squares is real

A square crop throws away 27% of the average flower photo. Six buckets, from `make_buckets(area=512 ** 2)`, bring that to 7%. The eleven of the default bring it to 3%. The fewer the shapes, the more is trimmed.

## Where it shows up

- **The reports on image and video models**, where the makers publish one, describe a funnel like Step 2. The one on Z-Image gives its data engine a chapter before the network. Other models come as weights, with a card that hardly mentions the data.
- **Photo apps** group near-identical shots with the same fingerprints.
- **Abuse prevention.** Platforms match uploads against lists of fingerprints of known illegal pictures, with sturdier versions of this idea.

> As of December 2026, freely available starting points include Open Images (nine million pictures, CC BY links), the captions of Localized Narratives, and the mixture of public sets published with i1. Check each licence yourself. A dataset's licence often covers its *labels*, while each picture keeps its own.
{: .note}

### The papers

{% include paper.html id="schuhmann-2022" %}

{% include paper.html id="gadre-2023" %}

## Limits

- **The fingerprint sees layout, not meaning.** Two photos of one sofa from different sides pass as different.
- **Filters repeat the past.** Whoever is rare on the web, or badly captioned there, becomes rarer after each filter. Measure who disappears.
- **"Public" is not "agreed".** Clean data can still be somebody's face or somebody's living.
- **No step repairs missing content.** If five fingers are never clearly visible, no caption will teach them.

## Check yourself

<details class="check">
<summary>Your classifier gets 99% on the test set and 80% on customers' photos. Name the first thing to check with this page's tools.</summary>
<p>Whether the test shares near-duplicates with training. Fingerprint both sets, look for close pairs across the split, regroup, split by group and measure again.</p>
</details>

<details class="check">
<summary>Why does the hash compare neighbours, and not store the 64 brightness values?</summary>
<p>Brightness changes when someone edits, re-saves or darkens the picture. The order between neighbours mostly doesn't. The answers survive exactly the changes that copies go through.</p>
</details>

<details class="check">
<summary>You raise the limit to catch cropped copies, and your 300,000 photos fall into 40,000 groups. What happened?</summary>
<p>Chains. Each photo is near some other photo, and grouping joins everything that is linked. Use a tight limit for grouping, and a different tool, such as encoder vectors with a check of each pair, for heavy crops.</p>
</details>

<details class="check">
<summary>You caption the full pictures and crop to buckets afterwards. Which kind of mistake will the model learn?</summary>
<p>To ignore parts of the prompt. Captions mention things that the crop removed, so the model sees "a man with a dog" over a picture without a dog, and learns that captions may be disregarded. How much it learns of this depends on how often it happens. i1 compared both orders and found no clear difference in its scores.</p>
</details>
