---
title: "Images as Data"
description: "What a picture is once it reaches your program, and the quiet ways it gets damaged on the way in. Shrink a picture badly, watch a pattern appear that was never there, and see a good model lose a third of its accuracy to one line of loading code."
level: Beginner
time: 20 min
prereqs:
  - /ai/math/numpy/
  - /ai/ml/logistic-regression/
next:
  - /ai/images/pytorch/
papers:
  - parmar-2021
  - touvron-2019
---

## The problem

A classifier scores 100% on its test photographs. You put it into an app, and on the same kind of photograph it scores 69%. The weights are identical. Nothing crashes and nothing is logged.

The training script shrank each photo by averaging neighbouring pixels. The app shrinks them by keeping every fourth pixel and dropping the rest. That is the only difference, and the program on this page reproduces it.

This is one of the commonest ways for an image model to fail. A picture passes through a decoder, a resizer, a crop, a scaling step and a change of layout before a model sees it. Each step can do harm that no error message reports. **What exactly is a picture to a program, and how do you get it to a model undamaged?**

## Building the idea

### Step 1: A picture is a grid of numbers

A colour photo is three grids laid on top of each other: how much red, how much green and how much blue at every point. Each grid is a **channel**, and one point across all three is a **pixel**. A 640 × 480 photo is 480 × 640 × 3 = 921,600 numbers.

Files store each number as one byte, a whole number from 0 to 255. Bytes are compact and treacherous. Take an orange pixel and brighten it by 100:

```text
brighten by 100 as bytes:  [ 44 220 140]
brighten by 100 as floats: [255 220 140]
```

The red value was 200. In bytes, 200 + 100 does not make 300 or stop at 255. It wraps round to 44, and the brightest channel becomes the darkest. **Convert to floating point before doing arithmetic on pixels**, and convert back at the very end.

Two layouts are in use. Image libraries keep height, width, channel. PyTorch wants channel, height, width. Some libraries also store blue first and red last. Mix up the layouts, and a convolutional network usually stops with an error about its channels. Mix up the colours, and it still runs. It just sees a world with blue faces.

### Step 2: Shrinking invents patterns

Models want small pictures of one fixed size, so nearly every photo is shrunk. The obvious way is to keep one pixel in every four. Try it on fine stripes, one black column and two white ones repeated:

```text
stripes, one row:      [0 1 1 0 1 1 0 1 1 0 1 1]
every 4th pixel:       [0 1 1 0 1 1]
average of 4x4 blocks: [0.5  0.75 0.75 0.5  0.75 0.75]
every 3rd pixel:       [0 0 0 0 0 0 0 0]
```

Read the second line. Every 4th pixel of a fine stripe pattern is *another stripe pattern*, four times too wide. Every 3rd pixel is solid black. Neither exists in the photo. This is **aliasing**: detail too fine for the small picture does not vanish, it comes back disguised as something coarse.

You have seen it on television, when a finely striped shirt shimmers. To a model it is worse, because it learns from the false pattern.

The repair is to average first. Each block of 16 pixels becomes one, and the stripes turn into greys. Look at the third line again, though. 0.5, 0.75, 0.75 is the same false pattern with a quarter of its contrast, because a plain block is a rough filter. Good resizers let the weights fade out and reach into the neighbouring blocks. On these stripes that leaves 0.03 of the contrast instead of 0.25. All of this is called *antialiasing*, and the plain block an "area" filter. **When you shrink, average. Never skip.**

### Step 3: Stored numbers are not amounts of light

Average black (0) and white (255) and you get 128. Stand far away from a chessboard and you do not see grey 128. You see something lighter:

```text
chessboard shrunk to one pixel, averaging stored values: 128
chessboard shrunk to one pixel, averaging light:         188
```

Files do not store light. They store a curved version of it that spends more of the 256 levels on dark tones, where eyes are more sensitive. The curve is called **gamma**. A stored 128 is only about 22% as much light as 255. To average light correctly, undo the curve, average, and redo it. That gives 188.

Nearly all training pipelines ignore this and average the stored numbers. That is acceptable, since the model sees the same small darkening every time. It stops being acceptable when training does it one way and your app the other.

### Step 4: The model learns your loading code too

Now the story from the top. The program makes 2,000 grainy "photos" of a bright bar in one of four places, shrinks them by averaging, and trains a small classifier. Then it tests on new photos:

```text
model trained on averaged pictures, tested on new photos
  shrunk by averaging, as in training  100%
  shrunk by dropping pixels             69%
  averaged, rows and columns swapped     0%
```

Averaging 16 pixels removes most of the grain. Skipping keeps all of it. The classifier learned on clean input and gets noisy input, so 100% becomes 69%. The last row turns the pictures on their side, the classic mix-up of rows and columns. Horizontal bars become vertical ones, and *every* answer is wrong.

So the preprocessing belongs to the model. Save it with the weights, use the same code in training and in the app, and test it: **one photo, both code paths, the same numbers out.** That single test would have caught this.

### Step 5: Which part of the picture?

Models want squares and photographs are not square. There are three ways to get there, and each gives something up:

| Method | What you lose |
| --- | --- |
| Squash to a square | True proportions. A tall person becomes a wide one. |
| Crop the middle | Everything at the sides, sometimes the subject. |
| Pad with a plain border | Detail. The longer side has to fit, so everything is drawn smaller, and you pay to process blank pixels. |

Classifiers usually crop. Detectors pad, because a missing object is a wrong answer. Image generators do something cleverer, which [Data for Image Models](/ai/images/image-training-data/) explains: they give up on squares.

### Step 6: Centre and scale

Networks train best when inputs are near zero with a spread of about one ([Training in Practice](/ai/neural-networks/training-in-practice/)). For each channel, subtract the average and divide by the spread, both measured on the training set. Generators usually map 0..255 to −1..1 instead, so that noise and pictures live on the same scale.

If you use somebody's pretrained model, use *their* numbers. They are printed in its documentation and there are at least three common sets.

## What people get wrong

- **"The library's resize function does the right thing."** Not always. The best-known ones disagree with each other, and several skip pixels when shrinking unless you ask for antialiasing. It has changed published results (see the first paper below).
- **"JPEG and PNG hold the same picture."** PNG is exact. JPEG throws away fine detail and leaves faint 8 × 8 blocks. A model can learn to recognise the blocks. If all your cats are JPEGs and all your dogs are PNGs, it will.
- **"Bigger pictures are always better."** Cost grows with the *square* of the side. Double the side and you have four times the pixels, and for a transformer up to sixteen times the attention work.
- **"The picture opens, so it is fine."** Phones store a photo sideways with a note saying "rotate me". Many loaders ignore the note.
- **"Greyscale photos will just work."** They have one channel, some PNGs have four, and a model expecting three will crash or, worse, broadcast.

## Try it yourself

{% include viz.html type="resize-lab" %}

The left picture is the original, 96 × 96. The right one is what the model gets, drawn large.

1. Choose **Rings** and shrink 4 times by **Keep every nth pixel**. New rings appear at the edges and corners. Switch to **Average the block** and nearly all of them turn grey. Faint ones are left at the four sides.
2. Choose **Fine stripes** and step the factor from 2 to 6 with skipping. The width and even the direction of the stripes change. (At 5 they lie almost flat.) Then average, at 4 times. The stripes are pale now, and what is left of them still leans the wrong way.
3. Choose **Small text** and find the largest factor at which you can still read it. No method helps beyond that point. The detail is gone, and a model cannot read what is not there. (With averaging you can still make out all four lines at 2 times, and at 3 times only the large one, barely. With skipping, 2 times already turns the 4 of "MAY 4" into a dash and the last line into a row of dashes.)

## Getting the data ready

- **Decode once and look.** Put 50 loaded training examples in a grid, exactly as the model receives them, and look at it. It takes a minute and finds more bugs than any test.
- **Convert everything to three-channel RGB** at the door, apply the rotation note, then drop the rest of the hidden information. That includes the GPS position of whoever took the photo.
- **Reject broken files loudly.** A truncated JPEG often decodes to a picture that is half grey.
- **Alter pictures only in ways that keep the label true.** [Convolutional Networks](/ai/neural-networks/convolutional-networks/) measured what a false alteration does.

## Build it by hand

You will write two resizers and the brightness curve, use them on three small pictures where the damage is easy to read, then train a classifier and break it with its own loading code. About 60 lines of NumPy.

### Build 1: Two ways to shrink

```python
def every_nth(img, n):
    """Shrink by keeping one pixel in n and dropping the rest."""
    return img[..., ::n, ::n]

def block_average(img, n):
    """Shrink by replacing each n x n block with its average."""
    h, w = img.shape[-2] // n, img.shape[-1] // n
    return img[..., :h * n, :w * n].reshape(*img.shape[:-2], h, n, w, n).mean(axis=(-3, -1))
```

`img[..., ::n, ::n]` takes every nth row and column. The dots mean "whatever other axes there are", so it works on one picture or a batch.

`block_average` cuts off any leftover edge, then splits the height into *(which block, where inside it)* and the width likewise. Averaging over the two "inside" axes leaves one number per block. It is the same reshape as max pooling in [Convolutional Networks](/ai/neural-networks/convolutional-networks/).

### Build 2: The brightness curve

```python
def to_light(v):
    """Stored value (0..1) to amount of light. This is the sRGB curve."""
    return np.where(v <= 0.04045, v / 12.92, ((v + 0.055) / 1.055) ** 2.4)

def to_stored(light):
    return np.where(light <= 0.0031308, light * 12.92, 1.055 * light ** (1 / 2.4) - 0.055)
```

This is the published sRGB formula: a short straight piece near black, then a power of 2.4. The two functions undo each other.

### Build 3: Photos and a classifier

```python
def photos(n, rng):
    """n grey 32x32 'photos' of a bright bar in one of four places, with fine grain like a real sensor's."""
    label = rng.integers(0, 4, n)
    img = np.full((n, 32, 32), 0.45)
    for i, k in enumerate(label):
        a = 6 + 12 * (k % 2)
        if k < 2:
            img[i, a:a + 8, :] += 0.12
        else:
            img[i, :, a:a + 8] += 0.12
    return (img + rng.normal(0, 0.25, img.shape)).clip(0, 1), label
```

Each photo is a flat grey field with a slightly brighter bar in one of four places, and strong grain on every pixel. The bar is only 0.12 brighter and the grain has a spread of 0.25, so no single pixel tells you anything.

```python
def train(x, y, steps=300, lr=0.5):
    """Softmax regression. Returns the function that goes from pictures to predicted labels."""
    mean, spread = x.mean(), x.std()
    flat = (x.reshape(len(x), -1) - mean) / spread
    w, b = np.zeros((flat.shape[1], 4)), np.zeros(4)
    for _ in range(steps):
        z = flat @ w + b
        p = np.exp(z - z.max(axis=1, keepdims=True))
        p /= p.sum(axis=1, keepdims=True)
        p[np.arange(len(y)), y] -= 1
        w -= lr * flat.T @ p / len(y)
        b -= lr * p.mean(axis=0)
    return lambda new: (((new.reshape(len(new), -1) - mean) / spread) @ w + b).argmax(axis=1)
```

This is softmax regression from [Logistic Regression](/ai/ml/logistic-regression/). Note what it returns. The function carries `mean` and `spread` with it, so nobody can call the model with the wrong scaling. Real projects should do the same.

### Build 4: Watch the damage

```python
pixel = np.array([200, 120, 40], dtype=np.uint8)              # an orange: lots of red, some green, little blue
print("brighten by 100 as bytes: ", pixel + np.uint8(100))
print("brighten by 100 as floats:", (pixel.astype(float) + 100).clip(0, 255).astype(np.uint8))
```

```python
stripes = np.tile([0.0, 1.0, 1.0], (12, 8))                   # one black column, two white ones, over and over
print("\nstripes, one row:     ", stripes[0, :12].astype(int))
print("every 4th pixel:      ", every_nth(stripes, 4)[0].astype(int))
print("average of 4x4 blocks:", block_average(stripes, 4)[0].round(2))
print("every 3rd pixel:      ", every_nth(stripes, 3)[0].astype(int))
```

```python
board = np.indices((8, 8)).sum(axis=0) % 2.0                  # a black and white chessboard
print(f"\nchessboard shrunk to one pixel, averaging stored values: {block_average(board, 8)[0, 0] * 255:.0f}")
light = block_average(to_light(board), 8)
print(f"chessboard shrunk to one pixel, averaging light:         {float(to_stored(light)[0, 0]) * 255:.0f}")
```

Three tiny pictures, chosen so you can predict the answer before you run it.

### Build 5: Same model, different loader

```python
rng = np.random.default_rng(0)
big, y = photos(2000, rng)
new, y_new = photos(1000, rng)
predict = train(block_average(big, 4), y)
print("\nmodel trained on averaged pictures, tested on new photos")
for name, x in (("shrunk by averaging, as in training", block_average(new, 4)),
                ("shrunk by dropping pixels", every_nth(new, 4)),
                ("averaged, rows and columns swapped", block_average(new, 4).transpose(0, 2, 1))):
    print(f"  {name:36}{(predict(x) == y_new).mean():5.0%}")
```

One model, three ways to feed it the same 1,000 photos.

### Check it

Run the complete program (it is under "In code"). It prints:

```text
brighten by 100 as bytes:  [ 44 220 140]
brighten by 100 as floats: [255 220 140]

stripes, one row:      [0 1 1 0 1 1 0 1 1 0 1 1]
every 4th pixel:       [0 1 1 0 1 1]
average of 4x4 blocks: [0.5  0.75 0.75 0.5  0.75 0.75]
every 3rd pixel:       [0 0 0 0 0 0 0 0]

chessboard shrunk to one pixel, averaging stored values: 128
chessboard shrunk to one pixel, averaging light:         188

model trained on averaged pictures, tested on new photos
  shrunk by averaging, as in training  100%
  shrunk by dropping pixels             69%
  averaged, rows and columns swapped     0%
```

- Skipping turns stripes into other stripes. Averaging turns them into greys near the true 0.67.
- The same classifier gets 100%, 69% or 0% depending only on how the photos were loaded.

**Break it on purpose.** Train on skipped pixels instead: change `train(block_average(big, 4), y)` to `train(every_nth(big, 4), y)`. These lines change:

```text
  shrunk by averaging, as in training   99%
  shrunk by dropping pixels             73%
```

The app's 69% rises only to 73%. Matching the two loaders helped a little, but dropping pixels throws away information that no training can bring back. Match your loaders, *and* use a good one.

### Take it further

1. Give the photos three colour channels, with the bar in the red one only, and swap red and blue at test time. (100% falls to about 25%, which is guessing. With the same bar in all three channels nothing changes at all, so grey pictures hide this bug.)
2. Shrink by a factor of 2.5. Now blocks straddle pixels, and you need weights. This is what a real "area" resizer does. (One row of the stripes becomes 0.6, 0.6, 0.6, 0.6, 0.8, 0.8, 0.6, 0.6, 0.6. With a factor of 4 your function must agree with `block_average`.)
3. Save a photo as JPEG at quality 30 with Pillow, load it back, and plot the difference. Find the 8 × 8 blocks. (Multiply the difference by 6 and add 128 before you draw it. In calm areas, such as sky, it is a mosaic of flat tiles. Along edges it is a fringe of ripples.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
load(file):
    pixels = decode(file), rotated as its note says, as RGB
    pixels = to floating point                     # never do arithmetic on bytes
    small  = average each block of pixels          # never skip pixels
    square = crop or pad small
    return (square - mean) / spread                # the training set's numbers

in training and in the app: the same load()
test: one photo through both, identical numbers out
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""What a picture is to a program, and four quiet ways to damage it before a model sees it."""
import numpy as np

def every_nth(img, n):
    """Shrink by keeping one pixel in n and dropping the rest."""
    return img[..., ::n, ::n]

def block_average(img, n):
    """Shrink by replacing each n x n block with its average."""
    h, w = img.shape[-2] // n, img.shape[-1] // n
    return img[..., :h * n, :w * n].reshape(*img.shape[:-2], h, n, w, n).mean(axis=(-3, -1))

def to_light(v):
    """Stored value (0..1) to amount of light. This is the sRGB curve."""
    return np.where(v <= 0.04045, v / 12.92, ((v + 0.055) / 1.055) ** 2.4)

def to_stored(light):
    return np.where(light <= 0.0031308, light * 12.92, 1.055 * light ** (1 / 2.4) - 0.055)

def photos(n, rng):
    """n grey 32x32 'photos' of a bright bar in one of four places, with fine grain like a real sensor's."""
    label = rng.integers(0, 4, n)
    img = np.full((n, 32, 32), 0.45)
    for i, k in enumerate(label):
        a = 6 + 12 * (k % 2)
        if k < 2:
            img[i, a:a + 8, :] += 0.12
        else:
            img[i, :, a:a + 8] += 0.12
    return (img + rng.normal(0, 0.25, img.shape)).clip(0, 1), label

def train(x, y, steps=300, lr=0.5):
    """Softmax regression. Returns the function that goes from pictures to predicted labels."""
    mean, spread = x.mean(), x.std()
    flat = (x.reshape(len(x), -1) - mean) / spread
    w, b = np.zeros((flat.shape[1], 4)), np.zeros(4)
    for _ in range(steps):
        z = flat @ w + b
        p = np.exp(z - z.max(axis=1, keepdims=True))
        p /= p.sum(axis=1, keepdims=True)
        p[np.arange(len(y)), y] -= 1
        w -= lr * flat.T @ p / len(y)
        b -= lr * p.mean(axis=0)
    return lambda new: (((new.reshape(len(new), -1) - mean) / spread) @ w + b).argmax(axis=1)

def main() -> None:
    pixel = np.array([200, 120, 40], dtype=np.uint8)              # an orange: lots of red, some green, little blue
    print("brighten by 100 as bytes: ", pixel + np.uint8(100))
    print("brighten by 100 as floats:", (pixel.astype(float) + 100).clip(0, 255).astype(np.uint8))

    stripes = np.tile([0.0, 1.0, 1.0], (12, 8))                   # one black column, two white ones, over and over
    print("\nstripes, one row:     ", stripes[0, :12].astype(int))
    print("every 4th pixel:      ", every_nth(stripes, 4)[0].astype(int))
    print("average of 4x4 blocks:", block_average(stripes, 4)[0].round(2))
    print("every 3rd pixel:      ", every_nth(stripes, 3)[0].astype(int))

    board = np.indices((8, 8)).sum(axis=0) % 2.0                  # a black and white chessboard
    print(f"\nchessboard shrunk to one pixel, averaging stored values: {block_average(board, 8)[0, 0] * 255:.0f}")
    light = block_average(to_light(board), 8)
    print(f"chessboard shrunk to one pixel, averaging light:         {float(to_stored(light)[0, 0]) * 255:.0f}")

    rng = np.random.default_rng(0)
    big, y = photos(2000, rng)
    new, y_new = photos(1000, rng)
    predict = train(block_average(big, 4), y)
    print("\nmodel trained on averaged pictures, tested on new photos")
    for name, x in (("shrunk by averaging, as in training", block_average(new, 4)),
                    ("shrunk by dropping pixels", every_nth(new, 4)),
                    ("averaged, rows and columns swapped", block_average(new, 4).transpose(0, 2, 1))):
        print(f"  {name:36}{(predict(x) == y_new).mean():5.0%}")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Every vision model you download** ships a small preprocessing file: the size, the filter, the crop, the mean and the spread. Using the weights without it is the bug on this page.
- **Phone cameras** apply sharpening, noise removal and tone curves before you see the file. A model trained on web photos and fed raw sensor data sees another world.
- **Medical scanners** store 12 or 16 bits per pixel. Loading them as bytes crushes thousands of levels into 256.
- **Attackers** use bad resizers on purpose. A picture can be built that shows a person one thing and, after skipping pixels, shows the model another. [Attacks Through Images](/ai/safety/attacks-through-images/) builds one.

### The papers

{% include paper.html id="parmar-2021" %}

{% include paper.html id="touvron-2019" %}

## Limits

- **A clean pipeline cannot add information.** Small text that disappears at 224 × 224 is gone. The only cure is more pixels, or a closer crop.
- **Matching the training pipeline can mean copying a flaw.** If a pretrained model was trained with a poor resizer, using a better one can make it worse. Match first, then measure.
- **Three channels are a choice.** Satellites record a dozen bands and depth cameras record distance. The ideas carry over but the pretrained models often do not.

## Check yourself

<details class="check">
<summary>You add 60 to every pixel of a byte image to brighten it, and dark speckles appear in the sky. Why?</summary>
<p>The sky was already above 195, so adding 60 went past 255 and wrapped round to a small number. Convert to floating point, add, clip to 0..255, and convert back.</p>
</details>

<details class="check">
<summary>A picture of one-pixel black and white stripes is halved by keeping every second pixel. What are the possible results, and what is the right one?</summary>
<p>All black or all white, depending on whether you start on an even or an odd column. The right result is an even grey, which is what averaging each pair gives.</p>
</details>

<details class="check">
<summary>Your model gets 91% in the notebook and 78% in production. Which experiment do you run first?</summary>
<p>Take one image through both code paths and compare the arrays that reach the model. If they differ, find the step where they first part. It takes minutes, and it either finds the bug or rules out a very common cause before you suspect the data.</p>
</details>

<details class="check">
<summary>Why does the row-and-column mix-up score 0% here, when guessing would score 25%?</summary>
<p>Because the model is not guessing. It is working correctly on a rotated world, so it reports a horizontal bar as a vertical one every time. A score far below chance nearly always means something is systematically swapped.</p>
</details>
