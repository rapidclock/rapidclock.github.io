---
title: "Safe Image Generation"
description: "Your generator can make a face that exists, a photo it has memorised, and news that never happened. Decide what goes into training, where to put the filters, and how to mark what you made. Then crop a marked picture by 5% and see which marks survive."
level: Advanced
time: 24 min
prereqs:
  - /ai/images/text-to-image/
  - /ai/safety/guardrails/
  - /ai/safety/privacy-and-memorisation/
next:
  - /ai/safety/red-teaming/
papers:
  - carlini-2023
  - gandikota-2023
  - wen-2023
  - gowal-2025
---

## The problem

You have built an image generator for tent catalogues, and it goes online. On the first evening, somebody types the name of a schoolmate and the word "undressed". Somebody else asks for a photo of a burning town hall and posts it as news. A third gets a picture that turns out to be a photographer's work, nearly pixel for pixel.

A text that lies can be checked. A picture *looks like proof*. And a picture of a real person hurts that person, even if everybody knows it isn't real.

**What can you build in, at which place, and what will each piece really stop?**

## Building the idea

### Step 1: Five places

```text
training data → the model → the request → the picture → the world
   leave out      steer      check        check        mark, log, take down
```

Nothing here is complete alone. You have met this idea as layers in [Guardrails](/ai/safety/guardrails/). Go through them one at a time.

### Step 2: What isn't in the data can't come out easily

- **Illegal pictures.** In 2023, researchers found links to pictures of child abuse in LAION-5B, a set of billions of web images that many models had been trained on. It was withdrawn, and came back in 2024 with 2,236 links removed. Nobody had put them there on purpose. Nobody had checked. Match every file against the lists of known fingerprints that child-protection organisations provide, *before* you store it. Never search for or look at such material yourself: report it.
- **Sexual pictures.** If your product doesn't need them, filter them out strictly. A model that has never seen a naked body draws it badly. What needs special care is having such pictures *and* children in the same data, because models combine ([Diffusion](/ai/images/diffusion-models/) showed you why).
- **Real people.** Remove names from captions if you don't need them. "A woman in a red coat" teaches the coat just as well.
- **People who said no.** Respect licences and opt-out marks, and keep a list of sources so that you can remove one later.

**What it doesn't stop:** a user who fine-tunes on 20 photos of a person. Twenty pictures are enough to teach a face ([Text to Image](/ai/images/text-to-image/) describes how).

### Step 3: A model that remembers too well

Diffusion models learn by restoring training pictures. Do that often enough with the *same* picture, and it is stored. A research team generated many pictures for the captions that occurred most often, looked for ones that came out the same again and again, and got **more than a thousand training pictures back** from well-known models. Photos of real people with names were among them. Most had been in the data a hundred times or more.

So the first defence is dull and strong: **remove near-copies** ([Data for Image Models](/ai/images/image-training-data/)). The second: for a sample of outputs, look up the nearest training picture ([Evaluating Image Models](/ai/images/evaluating-image-models/)), at every save point.

### Step 4: Remove an idea from the finished model

You can fine-tune a model to treat a word like an empty prompt. "In the style of X" then gives an ordinary picture. This is **concept erasure**. It sits in the weights, so it can't be switched off as easily as a filter.

**What it doesn't stop:** other words for the same thing, a reference picture as input, or fine-tuning the idea back in.

### Step 5: Check the request, then check the picture

**The request.** A list of forbidden words catches the clumsy and annoys the innocent ("breast cancer leaflet"). A small classifier or a language model that sees the *whole* conversation does better. It should also catch a named private person together with anything intimate or degrading.

**The picture.** Look at the result, whatever was asked. A harmless request can give a harmful picture, and clever wording gets past any check of the text. Use a classifier trained on pictures, set to be strict where the harm is great. Remember [base rates](/ai/safety/guardrails/): with a million pictures a day, one false alarm in a hundred is 10,000 annoyed users.

**What it doesn't stop:** anything, if people can download your model. Filters around open weights are a matter of deleting one line. For open models, only Steps 2 to 4 count.

### Step 6: Say that you made it

Now the picture leaves your house. Three ways to recognise it later:

- **A signed note in the file.** It says who made it, when, and with what, and a cryptographic signature proves that nobody changed note or pixels. The open standard for this is **C2PA**, shown to users as "Content Credentials".
- **A watermark in the pixels.** A faint pattern, spread over the whole picture, that only you can find.
- **A fingerprint in your log.** You keep a short description of every picture you made, and compare.

Build all three and mistreat 60 pictures in the ways the internet does:

```text
a mark moves each pixel by at most 1.5% of the range
what was done to it     signed note  watermark  fingerprint
nothing (copied)               100%       100%         100%
saved again, lossy               0%       100%         100%
made brighter                    0%       100%         100%
screenshot at 75%                0%       100%         100%
edges cropped by 5%              0%         0%          98%
mirrored                         0%         0%           0%
blurred and redrawn              0%       100%         100%
pictures by others               0%         0%           0%
```

Read the columns:

**The signed note** dies at the first change, and most platforms remove such notes when you upload. But when it is there, it is *proof*. It is the only one of the three that can say "this photo is from this camera, untouched".

**The watermark** survives saving, brightening, scaling. Then somebody crops 5% from the edges, and it is gone. Not removed: still there, but shifted, so that our detector looks in the wrong places. Real watermarks are found by a trained network that has practised on crops, or carry extra signs for finding their position. They survive far more than ours. A determined person still gets rid of them.

**The fingerprint** survives the crop, and mirroring kills it. It needs no change to the picture at all. It does need your log.

**Three weak signs that fail in different ways make one useful system.** And none of them can say that a picture is *real*. No mark found means only: no mark found.

### Step 7: The law has caught up

> **As of December 2026.** In the EU, Article 50 of the AI Act has applied since 2 August 2026. Providers of generators must mark their output in a way that machines can detect, and those who publish deepfakes must say that they are artificial. Systems that were on the market before that date had until 2 December 2026 for the marking. A code of practice from June 2026 describes how, and expects several kinds of mark together, for the reasons you just measured. Other countries have their own rules, often stricter about intimate pictures of real people and about children. This is a summary for engineers and not legal advice.
{: .note}

### Step 8: When it goes wrong anyway

It will. Have ready *before* launch: a way to report a picture that works without an account, a person who looks within hours, a way to block the picture and the user, and a log that can tell which request made it. For intimate pictures of real people and for anything with children, act first and discuss later.

## What people get wrong

- **"A watermark proves it is fake, and none proves it's real."** Only the first half is roughly true. Marks can also be copied onto real photos.
- **"We added a filter to our open model."** The first user removed it.
- **"Public photos are free to use."** Visible isn't licensed. A face is also personal data.
- **"A detector for AI pictures will sort it out."** They are fair at the generators they know, and poor with next month's.
- **"It's only adults' faces, and it's obviously a joke."** The person in the picture decides that. Ask for consent.

## Try it yourself

{% include viz.html type="mark-lab" %}

One generated picture with your watermark, and what the three checks say.

1. Start with **Nothing**. Drag **Strength** from 0 upwards. At which strength does the watermark check pass? Can you see it?
2. Raise it to the maximum. Now you *can* see it. The craft is to stay below the eye and above the noise.
3. Try each change under **What was done**. Find one that beats the watermark and not the fingerprint, and one that beats both.
4. Choose **Edges cropped** and raise the strength. Does it help? A misplaced key doesn't fit, however loudly the lock is painted.

## Getting the data ready

- **For the picture filter**, you need labelled pictures of what you forbid, *and* many harmless neighbours: beaches, statues, medical drawings, breastfeeding, paintings. That is where false alarms happen. Use existing classifiers and sets for the worst categories. Don't collect them yourself.
- **Protect the people who label.** Small, grey, blurred previews, short shifts, and the right to stop.
- **For the watermark detector**, train with every change from the table, in random order and strength.
- **Test across people.** Filters flag women's bodies and dark skin more often. Measure false alarms per group.

## Build it by hand

You will sign, watermark and fingerprint pictures, change them in seven ways, and see which checks hold. About 90 lines of NumPy, a few seconds.

### Build 1: Something to mark

```python
def picture(rng):
    """A stand-in for a generated picture: soft shapes, a gradient and fine grain."""
    yy, xx = np.mgrid[0:SIDE, 0:SIDE] / SIDE
    out = 0.5 + 0.15 * (rng.normal() * xx + rng.normal() * yy)
    for _ in range(12):
        cx, cy, r = rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(0.05, 0.25)
        out += rng.normal(0, 0.25) * (1 / (1 + np.exp((np.hypot(xx - cx, yy - cy) - r) * 60)))
    return np.clip(out + rng.normal(0, 0.01, out.shape), 0, 1)
```

### Build 2: The signed note

```python
SECRET = b"kept on the server, never in the code"


def sign(img):
    """A note that travels in the file. It fits these exact pixels and no others."""
    return hmac.new(SECRET, np.round(img * 255).astype(np.uint8).tobytes(), hashlib.sha256).hexdigest()


def signature_holds(img, note):
    return note is not None and hmac.compare_digest(note, sign(img))
```

This uses one secret key for signing and checking, so only you can check. C2PA uses a *pair* of keys: a private one to sign, and a public one with which everybody can check.

### Build 3: The watermark

```python
def pattern(key, cell=4):
    """A faint chequered carpet that only the holder of the key can redraw."""
    small = np.random.default_rng(key).choice([-1.0, 1.0], (SIDE // cell, SIDE // cell))
    return np.repeat(np.repeat(small, cell, 0), cell, 1)


def mark(img, key, strength=0.015):
    return np.clip(img + strength * pattern(key), 0, 1)


def blur(img, k=9):
    kernel = np.ones(k) / k
    pad = np.pad(img, k // 2, mode="edge")
    rows = np.apply_along_axis(np.convolve, 1, pad, kernel, "valid")
    return np.apply_along_axis(np.convolve, 0, rows, kernel, "valid")


def mark_score(img, key):
    """How well does the fine structure line up with the carpet? About 0 for others, high for ours."""
    fine = np.clip(img - blur(img), -0.05, 0.05)            # drop the content, keep the faint part
    cells = (fine * pattern(key)).reshape(SIDE // 4, 4, SIDE // 4, 4).mean((1, 3))
    return cells.mean() / (cells.std() / np.sqrt(cells.size))
```

How can a change of 1.5% be found under all that content? By **adding up**. Each of the 16,384 pixels agrees with the pattern by a tiny bit. The content agrees half the time and cancels out. It is the trick of [the aimed push](/ai/safety/attacks-through-images/), used for good.

`mark_score` counts how many standard errors the agreement lies above zero ([Spread and Estimates](/ai/math/spread-and-estimates/)). Above 4, pure chance is out of the question.

### Build 4: The fingerprint

```python
def fingerprint(img):
    """64 yes-or-no answers: is this part of the picture brighter than its right neighbour?"""
    small = img[:, :SIDE - SIDE % 9].reshape(8, SIDE // 8, 9, SIDE // 9).mean((1, 3))
    return (small[:, 1:] > small[:, :-1]).ravel()


def known(img, log, limit=10):
    return int((log != fingerprint(img)).sum(1).min()) <= limit
```

### Build 5: What the internet does to pictures

```python
def resize(img, n):
    """Linear in-between values, rows then columns."""
    at = np.linspace(0, len(img) - 1, n)
    rows = np.stack([np.interp(at, np.arange(len(img)), c) for c in img.T], 1)
    return np.stack([np.interp(at, np.arange(img.shape[1]), r) for r in rows])


CHANGES = {
    "nothing (copied)": lambda im, rng: im,
    "saved again, lossy": lambda im, rng: np.clip(np.round(im * 32) / 32 + rng.normal(0, 0.01, im.shape), 0, 1),
    "made brighter": lambda im, rng: np.clip(im * 1.1 + 0.05, 0, 1),
    "screenshot at 75%": lambda im, rng: resize(resize(im, 96), SIDE),
    "edges cropped by 5%": lambda im, rng: resize(im[6:-6, 6:-6], SIDE),
    "mirrored": lambda im, rng: im[:, ::-1],
    "blurred and redrawn": lambda im, rng: np.clip(blur(im, 5) + rng.normal(0, 0.03, im.shape), 0, 1),
}
```

### Check it

```text
a mark moves each pixel by at most 1.5% of the range
what was done to it     signed note  watermark  fingerprint
nothing (copied)               100%       100%         100%
saved again, lossy               0%       100%         100%
made brighter                    0%       100%         100%
screenshot at 75%                0%       100%         100%
edges cropped by 5%              0%         0%          98%
mirrored                         0%         0%           0%
blurred and redrawn              0%       100%         100%
pictures by others               0%         0%           0%
```

- The last row matters most: **0% for other people's pictures**. A mark that shows up everywhere proves nothing.
- "Nothing (copied)" must be 100% everywhere.

**Break it on purpose.** Check with the wrong key:

```text
nothing (copied)               100%         0%         100%
saved again, lossy               0%         0%         100%
made brighter                    0%         0%         100%
screenshot at 75%                0%         0%         100%
blurred and redrawn              0%         0%         100%
```

Nothing is found. The key is the whole secret, so it belongs on a server. A public detector also helps those who want to remove the mark, as they can try until it stays silent.

### Take it further

1. Make the crop harmless: in `mark_score`, try all shifts and a few scales, and take the best score. What happens to the false alarms, and what must you do with the limit of 4?
2. Average 200 marked pictures. What do you see? How would you prevent it?
3. Make the fingerprint survive mirroring.
4. Put a watermark into the *starting noise* of your generator from [the project](/ai/images/build-an-image-generator/), and find it by running the flow backwards. This is the idea behind Tree-Ring watermarks.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
serve(request, user):
    if the user is blocked or over the limit: refuse
    if check_request(whole conversation) says no: refuse, kindly, with a reason
    picture = generate(request)
    if check_picture(picture) says no: refuse, and count it
    picture = watermark(picture, key)
    note = sign(who, when, model, picture)
    log(user, request, model version, seed, fingerprint(picture))
    return picture + note

is_it_ours(picture):
    signed note valid                  -> yes, certain
    watermark or fingerprint found     -> very likely
    nothing found                      -> we can't tell
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Three ways to recognise a picture you made, and what each survives."""
import hashlib
import hmac
import numpy as np

SIDE = 128


def picture(rng):
    """A stand-in for a generated picture: soft shapes, a gradient and fine grain."""
    yy, xx = np.mgrid[0:SIDE, 0:SIDE] / SIDE
    out = 0.5 + 0.15 * (rng.normal() * xx + rng.normal() * yy)
    for _ in range(12):
        cx, cy, r = rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(0.05, 0.25)
        out += rng.normal(0, 0.25) * (1 / (1 + np.exp((np.hypot(xx - cx, yy - cy) - r) * 60)))
    return np.clip(out + rng.normal(0, 0.01, out.shape), 0, 1)


SECRET = b"kept on the server, never in the code"


def sign(img):
    """A note that travels in the file. It fits these exact pixels and no others."""
    return hmac.new(SECRET, np.round(img * 255).astype(np.uint8).tobytes(), hashlib.sha256).hexdigest()


def signature_holds(img, note):
    return note is not None and hmac.compare_digest(note, sign(img))


def pattern(key, cell=4):
    """A faint chequered carpet that only the holder of the key can redraw."""
    small = np.random.default_rng(key).choice([-1.0, 1.0], (SIDE // cell, SIDE // cell))
    return np.repeat(np.repeat(small, cell, 0), cell, 1)


def mark(img, key, strength=0.015):
    return np.clip(img + strength * pattern(key), 0, 1)


def blur(img, k=9):
    kernel = np.ones(k) / k
    pad = np.pad(img, k // 2, mode="edge")
    rows = np.apply_along_axis(np.convolve, 1, pad, kernel, "valid")
    return np.apply_along_axis(np.convolve, 0, rows, kernel, "valid")


def mark_score(img, key):
    """How well does the fine structure line up with the carpet? About 0 for others, high for ours."""
    fine = np.clip(img - blur(img), -0.05, 0.05)            # drop the content, keep the faint part
    cells = (fine * pattern(key)).reshape(SIDE // 4, 4, SIDE // 4, 4).mean((1, 3))
    return cells.mean() / (cells.std() / np.sqrt(cells.size))


def fingerprint(img):
    """64 yes-or-no answers: is this part of the picture brighter than its right neighbour?"""
    small = img[:, :SIDE - SIDE % 9].reshape(8, SIDE // 8, 9, SIDE // 9).mean((1, 3))
    return (small[:, 1:] > small[:, :-1]).ravel()


def known(img, log, limit=10):
    return int((log != fingerprint(img)).sum(1).min()) <= limit


def resize(img, n):
    """Linear in-between values, rows then columns."""
    at = np.linspace(0, len(img) - 1, n)
    rows = np.stack([np.interp(at, np.arange(len(img)), c) for c in img.T], 1)
    return np.stack([np.interp(at, np.arange(img.shape[1]), r) for r in rows])


CHANGES = {
    "nothing (copied)": lambda im, rng: im,
    "saved again, lossy": lambda im, rng: np.clip(np.round(im * 32) / 32 + rng.normal(0, 0.01, im.shape), 0, 1),
    "made brighter": lambda im, rng: np.clip(im * 1.1 + 0.05, 0, 1),
    "screenshot at 75%": lambda im, rng: resize(resize(im, 96), SIDE),
    "edges cropped by 5%": lambda im, rng: resize(im[6:-6, 6:-6], SIDE),
    "mirrored": lambda im, rng: im[:, ::-1],
    "blurred and redrawn": lambda im, rng: np.clip(blur(im, 5) + rng.normal(0, 0.03, im.shape), 0, 1),
}


def main(n=60, key=42, alarm=4.0):
    rng = np.random.default_rng(0)
    ours = [mark(picture(rng), key) for _ in range(n)]
    notes = [sign(im) for im in ours]
    log = np.stack([fingerprint(im) for im in ours])
    others = [picture(rng) for _ in range(200)]
    print(f"a mark moves each pixel by at most {0.015:.1%} of the range")
    print(f"{'what was done to it':22s} {'signed note':>12s} {'watermark':>10s} {'fingerprint':>12s}")
    for name, change in CHANGES.items():
        images = [change(im, rng) for im in ours]
        a = np.mean([signature_holds(im, note) for im, note in zip(images, notes)])
        b = np.mean([mark_score(im, key) > alarm for im in images])
        c = np.mean([known(im, log) for im in images])
        print(f"{name:22s} {a:12.0%} {b:10.0%} {c:12.0%}")
    b = np.mean([mark_score(im, key) > alarm for im in others])
    c = np.mean([known(im, log) for im in others])
    print(f"{'pictures by others':22s} {0:12.0%} {b:10.0%} {c:12.0%}")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### The filter blocks harmless pictures

Look at 100 blocked ones yourself. Usually one group dominates, such as swimwear or paintings. Add them as harmless examples, and use different limits for different harms.

### The model still draws what you filtered out

Captions often hide it: the picture was removed, a hundred paintings and drawings of the same thing weren't. Search with an image-text model, not with words. And check whether your *text encoder* or a ready-made checkpoint brought it along.

### The watermark disappears on one platform

Upload marked pictures to the platforms that your users use, download them, and measure. Then add exactly those changes to the detector's training.

## Where it shows up

- **Google's SynthID** has marked over ten billion pictures and video frames, its authors report. Their paper is unusually open about what is hard at that size.
- **Cameras** that sign photos when they are taken, for newsrooms.
- **Platforms** that show an "AI-generated" label if they find a note or mark.
- **Voices and video**: consent, marks and logs work the same way there.

### The papers

{% include paper.html id="carlini-2023" %}

{% include paper.html id="gandikota-2023" %}

{% include paper.html id="wen-2023" %}

{% include paper.html id="gowal-2025" %}

## Limits

- **All of this binds the willing.** Someone with an open model and bad intent marks nothing. Marks make honest pictures recognisable, and that has a value of its own.
- **Our watermark is a teaching piece.** Don't ship it.
- **No filter knows consent.** A swimsuit photo is harmless or an abuse depending on whether the person agreed. Only rules and people can deal with that.

## Check yourself

<details class="check">
<summary>A viral picture has no watermark and no signed note. What can you say about it?</summary>
<p>Nothing about whether it is real. Notes get lost when uploading, marks can be removed, and many generators set none. Look for the source instead.</p>
</details>

<details class="check">
<summary>You publish the weights of your model. Which of the five places still protect anybody?</summary>
<p>The data and the model itself: what it never learned, and what was removed from the weights. Checks on requests and pictures, marks and logs run in your code, and nobody has to use that.</p>
</details>

<details class="check">
<summary>Why did cropping by 5% beat the watermark, but not blurring?</summary>
<p>Blurring weakens the pattern but leaves it in place, and the sum over 16,384 pixels still finds it. Cropping and scaling moves it, so the detector compares each spot with the wrong part of its pattern.</p>
</details>

<details class="check">
<summary>Your generator returns a photographer's picture almost exactly. What probably happened, and what do you do?</summary>
<p>It was in the training data many times. Block it at the output with a fingerprint now. Then remove near-copies from the data, train again or fine-tune, and test the most frequent captions before the next release.</p>
</details>
