---
title: "Video"
description: "A minute of video holds 1,800 pictures. Learn what to keep, why a model that averages its frames can't tell opening from closing, what an hour costs in tokens, and how the generators of moving pictures are built from parts you know."
level: Advanced
time: 22 min
prereqs:
  - /ai/multimodal/vision-language-models/
  - /ai/images/text-to-image/
next:
  - /ai/multimodal/unified-models/
papers:
  - blattmann-2023
  - yang-2024
  - wan-2025
  - clark-2026
---

## The problem

A shop wants to ask its camera: "Did someone leave a bag by the door this afternoon, and who came to collect it?"

You have a model that understands pictures. A video is only pictures, 30 of them every second. Four hours are 432,000 pictures, at a few hundred tokens each. No model takes that, and nobody would pay for it.

**Which few pictures do you show it, and what do you lose with the rest?**

## Building the idea

### Step 1: Most frames say nothing new

Flip through a flip-book page by page. The next page is nearly the last one. Video is the most repetitive data there is, and this is both the good news (you can drop most of it) and the trap (the one thing that matters may be in what you dropped).

The plain way is **uniform sampling**: one frame per second, whatever happens. What does that miss?

```text
chance that a sampled frame catches the event
event lasts    1 frame per 2 s    1 per s    4 per s
     0.2 s              10%          20%        80%
     1.0 s              50%         100%       100%
     5.0 s             100%         100%       100%
```

A person placing a bag takes five seconds, and any setting catches it. A card slipped into a pocket takes a fifth of a second, and at one frame per second you miss it four times out of five.

**The length of the shortest event you care about sets the frame rate.** Not the length of the video.

### Step 2: Order carries meaning

Look at one photo of a half-open door. Is it opening or closing? You can't know. The answer isn't in any single frame, only in their order.

Early video models made one vector per frame and averaged them. An average has no order:

```text
is the door opening or closing?
  frames averaged       50% right
  4 frames in order     100% right
```

A coin toss against certainty, with the same frames. So the model must know *when* each frame was. Two ways are common:

- **Position numbers with three parts**: time, row, column ([The Transformer](/ai/transformers/transformer-architecture/)).
- **Written time.** Put a small text token such as "<12.0 seconds>" before each frame. It sounds crude and works well, since the model can then *say* "at twelve seconds". Qwen3-VL uses this.

### Step 3: What it costs

With patches joined 2 × 2 in space, and frames joined by twos in time:

```text
video                    frames/s   side     tokens
10-second clip                  2    448      1,960
1 minute                        1    448      5,880
1 hour                          1    448    352,800
1 hour, small                   1    224     88,200
1 hour, small and sparse      0.2    224     17,640
```

An hour at one frame per second and good resolution costs 350,000 tokens. Many models can't take that at once, and you pay for all of it with every question. The dials are frames per second, picture size, and *which* part of the video.

So for long videos, work the way you would yourself:

1. **Skim** the whole at low cost: few, small frames, plus the transcript of the sound. Speech often tells you more than the pictures do.
2. **Find** the interesting minute. Compare frame vectors with the question ([Images and Text in One Space](/ai/multimodal/images-and-text/)), or let the model choose from the skim.
3. **Look closely** at that minute, with more frames at full size.

A model that can call a "show me 14:05 to 14:20" tool is an [agent](/ai/llms/tools-and-agents/) with a remote control.

### Step 4: Making video

You know how a [text-to-image model](/ai/images/text-to-image/) works: an autoencoder makes a small latent picture, a transformer learns the flow from noise to latents, guidance ties it to the text. For video, change one thing in each part:

- **The autoencoder also shrinks time.** Typically 8 × 8 in space and 4 in time. The first frame is kept on its own, so that a single picture is simply a very short video, and both can be trained together.
- **The noise is one block** of frames, rows and columns, and *all frames are denoised at once*. That is why a shirt stays red. Making one frame after the other lets small errors add up.
- **The transformer compares across time.**

The last point is expensive:

```text
making 5 seconds of 480 x 832 video at 16 frames per second
21 latent frames of 1,560 tokens = 32,760 tokens
pairs compared in each layer: 1.07 billion together, 0.052 billion in turns
```

Attention costs the square of the number of tokens ([Attention](/ai/transformers/attention/)). Comparing within each frame and then along time is twenty times cheaper, and was the usual choice in 2023. Motion suffered: a ball that moves across the picture is at a *different* place in the next frame, and neither pass compares those two places directly. Current models pay for the full comparison.

> As of December 2026, the open Wan 2.1 family is a good one to study: its small version has 1.3 billion weights and makes 5 seconds at 480p with about 8 GB of graphics memory. Many recent generators produce the sound along with the picture.
{: .note}

### Step 5: Start from pictures

Nobody trains a video generator on video alone. Moving pictures teach motion. There are far more, and far better described, still pictures to teach what things look like. So: train on images, then on images *and* short, small videos, then make them longer and larger. The same order you met in [Images at Scale](/ai/images/images-at-scale/).

## What people get wrong

- **"It watched the video."** It saw perhaps 60 stills. Ask how many, and at what size.
- **"More frames are always better."** Beyond the event rate, they push useful tokens out of the context.
- **"A fluent description means it understood the order."** Test with the clip reversed.
- **"Generators know physics."** They know what usually follows what. Ask for something rare, and glasses fall upwards.
- **"Video is just images times time."** Then your costs are, too. Everything in video is about not paying that.

## Try it yourself

{% include viz.html type="frame-sampler" %}

A minute of a shop's camera, with five events. The ticks are the frames the model gets.

1. At one frame every 4 seconds, which events were seen? Which were missed?
2. Raise **Frames per second** until the last one is caught. What did that cost in tokens?
3. Go back, and choose **Skim, then look closely**. The model skims, then spends its frames where something moved. Compare the tokens.
4. Go back to **Evenly spaced** at two frames per second, which caught everything. Move **Shift** by a quarter of a second, and the card is gone: it takes 0.3 seconds, and the frames lie half a second apart. Then try one frame every 4 seconds with a shift of 1.5 s. All five are seen, with no more frames than in step 1. At such rates, *whether* you catch something is luck.

## Getting the data ready

- **Cut at scene changes.** A clip that jumps from a beach to a kitchen teaches a generator to jump. Compare neighbouring frames, and cut where the difference leaps.
- **Drop the still and the shaking.** Slide shows, static cameras on empty streets, black borders, burnt-in subtitles.
- **Describe motion.** "A dog on a beach" doesn't say what happens. Captions need verbs, order and camera movement. The Molmo 2 team had people *talk* through videos, as with pictures, and published the data.
- **Keep real times.** Files may have varying frame rates. Use the time stamps, not "frame number divided by 30".
- **Split by source video.** Two clips from the same one in training and test are near-copies.
- **Rights and faces.** Being online isn't a licence, and people in the background never agreed. See [Safe Image Generation](/ai/safety/safe-image-generation/).

## Build it by hand

You will film a small door, classify whether it opens, measure what sampling misses, and count costs. About 60 lines of NumPy, one second.

### Build 1: The film

```python
import numpy as np

SIDE = 12


def film(kind, rng, frames=16):
    """A bright door edge. It opens (moves right) or closes (moves left)."""
    path = np.linspace(1, SIDE - 2, frames) + rng.normal(0, 0.3, frames)
    if kind == "closing":
        path = path[::-1]
    x = np.arange(SIDE)
    video = np.exp(-(x[None] - path[:, None]) ** 2)         # (frames, width)
    video = np.repeat(video[:, None], SIDE, axis=1)         # (frames, height, width)
    return video + 0.2 * rng.normal(size=video.shape)
```

`path[::-1]` is the whole difference between the two kinds. The same positions, in the other order.

### Build 2: Two ways to look

```python
def average(v):
    """One vector per video: all frames blended."""
    return v.mean(0).ravel()


def stacked(v, count=4):
    """A few frames, each in its own place, so the order counts."""
    pick = np.linspace(0, len(v) - 1, count).astype(int)
    return v[pick].reshape(-1)
```

### Build 3: The classifier

```python
def classify(view, rng, n=200):
    """A linear classifier on one view of the videos: how often is it right on new ones?"""
    def make(m):
        kinds = rng.integers(0, 2, m)
        x = np.stack([view(film(("opening", "closing")[k], rng)) for k in kinds])
        return np.c_[x, np.ones(m)], kinds * 2 - 1
    x, y = make(n)
    w = np.linalg.solve(x.T @ x + 10 * np.eye(x.shape[1]), x.T @ y)
    x, y = make(n)
    return (np.sign(x @ w) == y).mean()
```

This is [linear regression](/ai/ml/linear-regression/) on −1 and +1, with a small penalty.

### Build 4: What sampling misses

```python
def chance_to_see(event, every, rng, minute=60.0, trials=20000):
    """An event of `event` seconds: does any sampled frame fall into it?"""
    start = rng.uniform(0, minute - event, trials)
    offset = rng.uniform(0, every, trials)
    first = offset + np.ceil(np.maximum(start - offset, 0) / every) * every
    return (first <= start + event).mean()
```

### Build 5: The bill

```python
def tokens(seconds, fps, side, patch=16, join=2, pair=2):
    """Picture tokens for a video: patches joined 2 x 2 in space and by twos in time."""
    frames = max(1, int(seconds * fps / pair))
    return frames * (side // (patch * join)) ** 2


def comparisons(frames, per_frame):
    """How many pairs attention looks at: everything with everything, or first space, then time."""
    everything = (frames * per_frame) ** 2
    in_turns = frames * per_frame ** 2 + per_frame * frames ** 2
    return everything, in_turns
```

### Build 6: Print the tables

```python
rng = np.random.default_rng(0)
print("is the door opening or closing?")
print(f"  frames averaged       {classify(average, rng):.0%} right")
print(f"  4 frames in order     {classify(stacked, rng):.0%} right")

print("\nchance that a sampled frame catches the event")
print("event lasts    1 frame per 2 s    1 per s    4 per s")
for event in (0.2, 1.0, 5.0):
    row = [chance_to_see(event, every, rng) for every in (2.0, 1.0, 0.25)]
    print(f"{event:8.1f} s {row[0]:16.0%} {row[1]:12.0%} {row[2]:10.0%}")

print("\nvideo                    frames/s   side     tokens")
for name, seconds, fps, side in (("10-second clip", 10, 2, 448), ("1 minute", 60, 1, 448),
                                 ("1 hour", 3600, 1, 448), ("1 hour, small", 3600, 1, 224),
                                 ("1 hour, small and sparse", 3600, 0.2, 224)):
    print(f"{name:24s} {fps:8} {side:6d} {tokens(seconds, fps, side):10,}")

print("\nmaking 5 seconds of 480 x 832 video at 16 frames per second")
frames, per_frame = (81 - 1) // 4 + 1, (480 // 16) * (832 // 16)
whole, turns = comparisons(frames, per_frame)
print(f"{frames} latent frames of {per_frame:,} tokens = {frames * per_frame:,} tokens")
print(f"pairs compared in each layer: {whole / 1e9:.2f} billion together, {turns / 1e9:.3f} billion in turns")
```

### Check it

```text
is the door opening or closing?
  frames averaged       50% right
  4 frames in order     100% right

chance that a sampled frame catches the event
event lasts    1 frame per 2 s    1 per s    4 per s
     0.2 s              10%          20%        80%
     1.0 s              50%         100%       100%
     5.0 s             100%         100%       100%

video                    frames/s   side     tokens
10-second clip                  2    448      1,960
1 minute                        1    448      5,880
1 hour                          1    448    352,800
1 hour, small                   1    224     88,200
1 hour, small and sparse      0.2    224     17,640

making 5 seconds of 480 x 832 video at 16 frames per second
21 latent frames of 1,560 tokens = 32,760 tokens
pairs compared in each layer: 1.07 billion together, 0.052 billion in turns
```

You can check one number by reasoning: an event of 0.2 seconds with a frame each second is seen with a chance of 0.2.

**Break it on purpose.** Keep the four frames, but let them reach the classifier in random order. In `stacked`, add the line `pick = np.random.permutation(pick)` below the one that sets `pick`. The number changes a little with each run:

```text
  4 frames in order     50% right
```

All frames are there, and it is back to guessing. This is what happens when time positions get lost somewhere in your data pipeline, and nothing crashes.

### Take it further

1. How few frames does the door need? Try 2, and then 1. (Two are enough: 100%. One is enough too, and that should make you suspicious. `stacked` then takes the first frame, and every film begins at one end: a door that starts on the left can only open. One frame from a random moment gives 50%. Look for such giveaways in your own data.)
2. Sample by change: keep a frame only when it differs enough from the last kept one. How many frames do you save on a film where the door rests most of the time? (A minute at 10 frames per second with three movements of 16 frames, measured by the mean squared difference: with a limit of 0.12, about 30 of 600 frames stay, 27 of them while the door moves. The limit must lie above the noise. Two frames of a resting door already differ by 2 · 0.2² = 0.08, and with that as the limit half of all frames stay.)
3. Take a video of your own, cut out frames with `ffmpeg`, and ask a vision-language model about it, forwards and backwards. (We asked SmolVLM2, a small open model with 500 million weights, about 18 drawn clips: does the ball move to the left or to the right, does the candle get shorter or longer, is the glass being filled or emptied? For 16 of them it gave the same answer both ways, so it was right half of the time. Larger models do better, and not by much. In a [test from 2025](https://arxiv.org/abs/2510.26241), people told the direction of short clips right in 89% of the cases and the best model in 61%.)
4. Extend the program from [Flow Matching](/ai/images/flow-matching/) to 4-frame films of a moving dot. Does the dot move smoothly when all frames are made at once? And one after the other? (With steps of half a unit in one of eight directions: made at once, four films in five run straight on. Made one after the other, each from the frame before, only one in twenty does, with turns of about 50 degrees, because one picture doesn't say where the dot is heading. From the last *two* frames it is four in five again.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
understand(video, question):
    transcript = recognise speech
    skim = frames at a low rate, small, each with its time written before it
    spans = ask the model: where should I look?
    close = frames of those spans at a high rate, larger
    return model(transcript + close, question)

generate(text):
    z = noise of shape (frames / 4, height / 8, width / 8, channels)
    for each step: z = z + step * velocity(z, time, text)      # all frames at once
    return video_autoencoder.decode(z)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Video by hand: what sampling misses, what averaging forgets, and what it all costs."""
import numpy as np

SIDE = 12


def film(kind, rng, frames=16):
    """A bright door edge. It opens (moves right) or closes (moves left)."""
    path = np.linspace(1, SIDE - 2, frames) + rng.normal(0, 0.3, frames)
    if kind == "closing":
        path = path[::-1]
    x = np.arange(SIDE)
    video = np.exp(-(x[None] - path[:, None]) ** 2)         # (frames, width)
    video = np.repeat(video[:, None], SIDE, axis=1)         # (frames, height, width)
    return video + 0.2 * rng.normal(size=video.shape)


def average(v):
    """One vector per video: all frames blended."""
    return v.mean(0).ravel()


def stacked(v, count=4):
    """A few frames, each in its own place, so the order counts."""
    pick = np.linspace(0, len(v) - 1, count).astype(int)
    return v[pick].reshape(-1)


def classify(view, rng, n=200):
    """A linear classifier on one view of the videos: how often is it right on new ones?"""
    def make(m):
        kinds = rng.integers(0, 2, m)
        x = np.stack([view(film(("opening", "closing")[k], rng)) for k in kinds])
        return np.c_[x, np.ones(m)], kinds * 2 - 1
    x, y = make(n)
    w = np.linalg.solve(x.T @ x + 10 * np.eye(x.shape[1]), x.T @ y)
    x, y = make(n)
    return (np.sign(x @ w) == y).mean()


def chance_to_see(event, every, rng, minute=60.0, trials=20000):
    """An event of `event` seconds: does any sampled frame fall into it?"""
    start = rng.uniform(0, minute - event, trials)
    offset = rng.uniform(0, every, trials)
    first = offset + np.ceil(np.maximum(start - offset, 0) / every) * every
    return (first <= start + event).mean()


def tokens(seconds, fps, side, patch=16, join=2, pair=2):
    """Picture tokens for a video: patches joined 2 x 2 in space and by twos in time."""
    frames = max(1, int(seconds * fps / pair))
    return frames * (side // (patch * join)) ** 2


def comparisons(frames, per_frame):
    """How many pairs attention looks at: everything with everything, or first space, then time."""
    everything = (frames * per_frame) ** 2
    in_turns = frames * per_frame ** 2 + per_frame * frames ** 2
    return everything, in_turns


def main():
    rng = np.random.default_rng(0)
    print("is the door opening or closing?")
    print(f"  frames averaged       {classify(average, rng):.0%} right")
    print(f"  4 frames in order     {classify(stacked, rng):.0%} right")

    print("\nchance that a sampled frame catches the event")
    print("event lasts    1 frame per 2 s    1 per s    4 per s")
    for event in (0.2, 1.0, 5.0):
        row = [chance_to_see(event, every, rng) for every in (2.0, 1.0, 0.25)]
        print(f"{event:8.1f} s {row[0]:16.0%} {row[1]:12.0%} {row[2]:10.0%}")

    print("\nvideo                    frames/s   side     tokens")
    for name, seconds, fps, side in (("10-second clip", 10, 2, 448), ("1 minute", 60, 1, 448),
                                     ("1 hour", 3600, 1, 448), ("1 hour, small", 3600, 1, 224),
                                     ("1 hour, small and sparse", 3600, 0.2, 224)):
        print(f"{name:24s} {fps:8} {side:6d} {tokens(seconds, fps, side):10,}")

    print("\nmaking 5 seconds of 480 x 832 video at 16 frames per second")
    frames, per_frame = (81 - 1) // 4 + 1, (480 // 16) * (832 // 16)
    whole, turns = comparisons(frames, per_frame)
    print(f"{frames} latent frames of {per_frame:,} tokens = {frames * per_frame:,} tokens")
    print(f"pairs compared in each layer: {whole / 1e9:.2f} billion together, {turns / 1e9:.3f} billion in turns")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### It answers from one frame

Many "video" questions can be answered from a single picture. Test with only the middle frame. If the score stays, your data doesn't ask about time, and the model won't learn it.

### Out of memory

First reduce frames, then size. Store the autoencoder's latents beforehand, as for images. Short clips at first.

### Generated clips hardly move

The safest guess is a still picture. Check that the training clips move, weight those that do, and spend more training on high noise levels, because motion is decided there.

### Faces change over the clip

Look at how the clip is made. If it is extended piece by piece, give each piece several of the last frames to continue from, and a reference picture of the person.

## Where it shows up

- **Searching archives** of sport, news and lectures.
- **Checking work steps** in factories and laboratories.
- **Film and advertising**, for drafts and backgrounds.
- **Robots and cars**: models that predict what the camera will see next if I turn left are called **world models**.

### The papers

{% include paper.html id="blattmann-2023" %}

{% include paper.html id="yang-2024" %}

{% include paper.html id="wan-2025" %}

{% include paper.html id="clark-2026" %}

## Limits

- **Fast and small things** get lost in sampling and in patches.
- **Counting over time** ("how many people came in?") needs a tracker, which a language model isn't. Combine it with [detection](/ai/images/detection-and-segmentation/).
- **Our door is one number moving.** Real motion mixes the camera's with everybody else's.
- **Generated video can deceive.** Mark it.

## Check yourself

<details class="check">
<summary>You want to know whether drivers use their indicator, which blinks about every 0.7 seconds and is lit for half of that. What frame rate?</summary>
<p>It is lit for about 0.35 seconds, so you need a frame at least every 0.35 seconds: three per second, and more to be safe. One per second catches single blinks by luck.</p>
</details>

<details class="check">
<summary>A model answers correctly on a clip played forwards and gives the same answer on the reversed one. The question was "What did she do first?" What do you conclude?</summary>
<p>It ignores the order. It gave the usual sequence of such events.</p>
</details>

<details class="check">
<summary>Why are all frames of a generated clip denoised together?</summary>
<p>Every frame can then adjust to every other while they are still vague. When frames are made in turn, an error in one is copied into the next and grows.</p>
</details>

<details class="check">
<summary>Name three ways to bring an hour of video under 100,000 tokens, and what each costs you.</summary>
<p>Fewer frames: short events vanish. Smaller frames: small print and faraway things vanish. Skimming and then looking closely: two passes, and what the skim misses stays missed.</p>
</details>
