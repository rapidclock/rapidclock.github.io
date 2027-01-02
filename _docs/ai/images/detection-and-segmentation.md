---
title: "Detection and Segmentation"
description: "From 'there is a dog in this picture' to 'here is the dog, exactly these pixels'. How a network can output a list of any length, why it reports the same person four times, how to score it honestly, and why 98% accuracy can mean it found nothing."
level: Intermediate
time: 23 min
prereqs:
  - /ai/images/vision-transformers/
  - /ai/ml/evaluating-models/
next:
  - /ai/images/self-supervised-vision/
papers:
  - ronneberger-2015
  - carion-2020
  - kirillov-2023
  - carion-2025
---

## The problem

A car's camera sees two pedestrians standing side by side and a dog further off. A classifier says "person". That is true, and useless for steering.

You need a list: person *here*, person *there*, dog *there*. That is awkward for a neural network in two ways. The answer has no fixed length. And an early detector, run on this scene, reports six things instead of three: both people twice, the dog once, and a lamppost.

**How does a network output "however many there are, and where"? And how do you judge a list that is partly right?** This page answers both, then goes from boxes to exact outlines.

## Building the idea

### Step 1: Ask the same question everywhere

A network cannot output a list of unknown length, but it can answer a fixed number of questions. So lay a grid over the picture. At every cell ask: is there the centre of something here? If so, what is it, how sure are you, and how far to its left, top, right and bottom edges?

A 20 × 20 grid gives 400 answers, nearly all "nothing here". Throw away the unsure ones and what remains is your list. Detectors in the YOLO family work this way, and it takes one pass through the network. (Older ones did not ask for distances. Every cell had a few ready-made boxes, called **anchors**, and the network said how to correct them.)

It brings a new problem. The person's centre is near several cells, and each of them says "person, here".

### Step 2: How much do two boxes overlap?

To clean up, we need a number for "these two boxes are the same thing". Use **intersection over union**, or IoU: the area the boxes share, divided by the area covered by either. Identical boxes score 1, separate ones 0.

In our scene, both people are 40 wide and 80 tall, with one standing 20 to the right:

```text
overlap of the two people: 0.32
overlap of prediction 0 with person 0: 0.92
```

The two *different* people overlap by 0.32. A good prediction overlaps its own person by 0.92. Somewhere in between is a threshold that separates "duplicate" from "neighbour".

### Step 3: Keep the best, drop its copies

**Non-maximum suppression** is five lines. Take the most confident box and keep it. Delete every box that overlaps it by the limit or more. Repeat with what is left. A real detector does this for each class by itself, or a rider would delete the horse.

The limit decides everything:

```text
suppress above 0.30: keep [0, 4, 5]            average precision 0.67
suppress above 0.50: keep [0, 2, 4, 5]         average precision 1.00
suppress above 0.95: keep [0, 2, 1, 4, 3, 5]   average precision 0.92
```

At 0.5 it is perfect. At 0.95 the duplicates survive. At 0.3 the second *person* is deleted as a copy of the first. For a self-driving car the third line is untidy and the first is fatal, and both come from one number that somebody typed into a settings file.

There is no value that works for every scene. In a crowd, real people overlap by more than 0.5.

### Step 4: Or never make duplicates

The alternative is to train the network so that duplicates cannot happen. Give it 100 slots, each free to describe one object or say "nothing". During training, pair every real object with exactly *one* slot, choosing the pairs that make the total cost lowest. The paired slots are trained to describe their objects. All the others are trained to say "nothing", even if they had the right box.

```text
one-to-one matching, prediction for each object: (0, 2, 4)
```

The program finds the cheapest pairing: predictions 0, 2 and 4. Slot 1 was a decent box for the first person and is still told to be quiet. After enough of this, slots learn to talk to each other through attention, and each object gets one. This is **DETR**. It removed non-maximum suppression, and most new detectors now train with one-to-one pairing in some form.

### Step 5: Scoring a list

Go down the predictions from most to least confident. A prediction is a hit if it overlaps a real object by at least 0.5 and nobody has claimed that object yet. A second box on the same person is a mistake.

At every hit, note the precision so far: hits divided by predictions looked at. Average those numbers over all real objects, counting 0 for each one never found. That is **average precision**, or AP.

Real scoring tools do the same with three differences. They make one list for each class, where our small scene puts people and dog into one. That list holds the predictions from all pictures of the test set. And at every hit they note the best precision reached there *or further down*, which smooths out the dips and usually makes the number a little higher.

It punishes the right things. Our raw list scores 0.92 because duplicates sit between real finds. Suppression at 0.5 gives 1.00. At 0.3 one of three objects is missing and it cannot exceed 0.67. The lamppost cost nothing, because it came last with the lowest confidence. **AP rewards a model for knowing when it is unsure.**

Average over classes and you have **mAP**. The usual benchmark also averages over overlap limits from 0.5 to 0.95, so loose boxes lose points.

### Step 6: From boxes to pixels

A box around a tumour is mostly healthy tissue. **Segmentation** gives an answer for every pixel, so the network must output a picture the size of its input.

The natural design shrinks the picture to understand it, then grows it back. What comes out is right and blurry: the network knows there is a cell, but the exact border was lost on the way down. The **U-Net** repair is to connect the two halves. Each layer on the way up receives a copy of the matching layer on the way down. The deep path says *what* and the shortcuts say *exactly where*.

Remember the shape. For years the same network, trained to predict noise, was the engine inside image generators.

### Step 7: 98% accurate, found nothing

Here is a scan of 100 × 100 pixels with a tumour of 15 × 15:

```text
predict nothing            pixels right  97.8%   Dice 0.00
right shape, 3 pixels off  pixels right  99.1%   Dice 0.80
```

A model that always says "healthy" gets 97.8% of pixels right. A model that found the tumour and is 3 pixels off gets 99.1%. By pixel accuracy they look alike.

**Dice** ignores the ocean of correct background: twice the shared area, divided by the two areas added together. Nothing scores 0 and the near miss scores 0.80. Use Dice (or IoU) as the metric, and often as part of the *loss* too, or the network learns that predicting nothing is a fine way to be 97.8% right.

### Step 8: One model for every object

All of the above learns a fixed list of classes. If "forklift" was not on the list, you label ten thousand forklifts.

**Segment Anything** (2023) turned it round. You click a point, and it outlines whatever is there, whether or not it has a name for it. It learned from 1.1 billion outlines. People drew or corrected the first 1%. An earlier version of the model drew the rest on its own, and only a sample of those was checked. Its 2025 successor takes a phrase, "yellow school bus", and outlines every one, in pictures and in video.

This changes your work. You no longer draw outlines by hand. You let a big slow model draw them, correct its mistakes, and train a small fast model on the result.

## What people get wrong

- **"The detector looks round the picture and finds things."** It answers the same question at every place at once. "Finding" is what is left after deleting the noes.
- **"Confidence 0.9 means 90% likely to be right."** Only if somebody checked. Scores are for ranking. If you act on the value, calibrate it first.
- **"Higher mAP means better for my job."** mAP averages over classes and sizes. If you care about small screws, look at the AP for small objects, which is often half the headline number.
- **"Bigger boxes are safer."** A box that is too generous loses IoU just as a tight one does.
- **"Zero-shot models made labels unnecessary."** You still need a test set labelled by people, or you are measuring one model's opinion of another.

## Try it yourself

{% include viz.html type="box-suppression" %}

Two people stand side by side. Each is reported by two boxes, and there is a dog.

1. Press **Run** and follow the list from the most confident box down. Watch which box deletes which. (A deletes C, and B deletes E.)
2. Move **Distance between the people** until the second person disappears. Read the overlap at which it happens. (At a distance of 7. The two people overlap by 0.55 there, and their boxes A and B by 0.51.)
3. Now raise the **Limit** to save that person. (0.55 is enough, and up to 0.70 no duplicate comes back.) Then push the people closer together. Fewer and fewer limits work, and at a distance of 2 there is none left: up to 0.75 a person is missing, and from 0.80 on something is found twice. That is a crowd.

## Getting the data ready

- **Labels are the expensive part.** A box takes a person seconds, an exact outline a minute or more. Let a promptable model propose them and pay people to correct.
- **Write the rules down first.** Is a reflection a person? Is a bicycle on a car roof a bicycle? Two people labelling without rules will disagree more than your model errs.
- **Label everything of your classes in each picture.** An unlabelled dog is a training example that says "this is not a dog".
- **When you alter a picture, alter its boxes too.** Flip one without the other and the labels are wrong with no error message. Draw the boxes after every alteration, on screen, once.
- **Resize with padding**, not squashing, and keep the picture large. Objects that shrink to fewer than about 8 pixels are gone.

## Build it by hand

You will write the measuring tools that every detection project uses: overlap, suppression, average precision, one-to-one matching and Dice. All run on one scene whose numbers you can check with a pencil. About 75 lines of NumPy.

### Build 1: Overlap

```python
from itertools import permutations

import numpy as np

def iou(a, b):
    """Overlap of two boxes (left, top, right, bottom): shared area divided by the area covered by either."""
    w = min(a[2], b[2]) - max(a[0], b[0])
    h = min(a[3], b[3]) - max(a[1], b[1])
    shared = max(w, 0) * max(h, 0)
    area = lambda r: (r[2] - r[0]) * (r[3] - r[1])
    return shared / (area(a) + area(b) - shared)
```

The shared rectangle starts at the later of the two left edges and ends at the earlier of the two right edges. If that width is negative the boxes do not touch, and `max(w, 0)` makes the area zero. Forget it, and two boxes that miss each other in *both* directions multiply two negatives into a positive overlap.

### Build 2: Suppression

```python
def suppress(boxes, scores, limit=0.5):
    """Keep the most confident box, drop every box that overlaps it too much, repeat."""
    order, kept = list(np.argsort(scores)[::-1]), []
    while order:
        best = order.pop(0)
        kept.append(int(best))
        order = [i for i in order if iou(boxes[best], boxes[i]) < limit]
    return kept
```

### Build 3: Average precision

```python
def average_precision(boxes, scores, truth, limit=0.5):
    """Go down the list from most to least confident. Each true object can be found once."""
    found, hits, precision = set(), 0, []
    for rank, i in enumerate(np.argsort(scores)[::-1], start=1):
        free = [j for j in range(len(truth)) if j not in found]
        best = max(free, key=lambda j: iou(boxes[i], truth[j]), default=None)
        if best is not None and iou(boxes[i], truth[best]) >= limit:
            found.add(best)
            hits += 1
            precision.append(hits / rank)                # how clean was the list down to this find?
    return sum(precision) / len(truth)                   # an object never found counts as zero
```

`found` makes sure each object is claimed once. Anything not claimed adds nothing to the sum but still counts in `len(truth)`.

### Build 4: One-to-one matching

```python
def match(boxes, scores, truth):
    """One prediction per object, chosen so that the total cost over all objects is as low as possible."""
    cost = np.array([[1 - iou(b, t) - s for b, s in zip(boxes, scores)] for t in truth])
    return min(permutations(range(len(boxes)), len(truth)), key=lambda p: sum(cost[j, i] for j, i in enumerate(p)))
```

The cost of pairing an object with a prediction is low when they overlap and when the prediction is confident. This version tries every arrangement, which is fine for six boxes. Real code uses the Hungarian algorithm (`scipy.optimize.linear_sum_assignment`), which finds the same answer quickly for hundreds.

### Build 5: Masks

```python
def dice(pred, truth):
    """Twice the shared pixels, divided by all pixels marked in either mask."""
    return 2 * (pred & truth).sum() / (pred.sum() + truth.sum())
```

A healthy scan, rightly left empty, gives 0 / 0, which is `nan`, and one `nan` turns the average of a whole test set into `nan`. Decide beforehand: count such a picture as 1, or leave it out and report how many there were.

### Build 6: Run the scene

```python
truth = [(10, 10, 50, 90), (30, 12, 70, 92), (100, 40, 130, 60)]       # two people side by side, and a dog
boxes = [(11, 9, 51, 88), (14, 14, 54, 95), (31, 13, 71, 93), (28, 8, 66, 90), (101, 41, 128, 61), (80, 0, 95, 20)]
scores = np.array([0.95, 0.80, 0.90, 0.60, 0.70, 0.40])
print(f"overlap of the two people: {iou(truth[0], truth[1]):.2f}")
print(f"overlap of prediction 0 with person 0: {iou(boxes[0], truth[0]):.2f}")
print(f"average precision, raw predictions: {average_precision(boxes, scores, truth):.2f}")
```

```python
for limit in (0.3, 0.5, 0.95):
    kept = suppress(boxes, scores, limit)
    ap = average_precision([boxes[i] for i in kept], scores[kept], truth)
    print(f"suppress above {limit:.2f}: keep {str(kept):20} average precision {ap:.2f}")
```

```python
print("one-to-one matching, prediction for each object:", match(boxes, scores, truth))
```

```python
tumour = np.zeros((100, 100), dtype=bool)
tumour[40:55, 40:55] = True
nothing, shifted = np.zeros_like(tumour), np.roll(tumour, 3, axis=1)
for name, pred in (("predict nothing", nothing), ("right shape, 3 pixels off", shifted)):
    print(f"{name:26} pixels right {(pred == tumour).mean():6.1%}   Dice {dice(pred, tumour):.2f}")
```

### Check it

```text
overlap of the two people: 0.32
overlap of prediction 0 with person 0: 0.92
average precision, raw predictions: 0.92
suppress above 0.30: keep [0, 4, 5]            average precision 0.67
suppress above 0.50: keep [0, 2, 4, 5]         average precision 1.00
suppress above 0.95: keep [0, 2, 1, 4, 3, 5]   average precision 0.92
one-to-one matching, prediction for each object: (0, 2, 4)
predict nothing            pixels right  97.8%   Dice 0.00
right shape, 3 pixels off  pixels right  99.1%   Dice 0.80
```

Check the 0.32 by hand. The shared strip is 20 wide and 78 tall, 1,560 in all. Each person covers 3,200. So 1,560 / (3,200 + 3,200 − 1,560) = 0.32.

**Break it on purpose.** Make the lamppost confident: change the last score from `0.40` to `0.99`.

```text
average precision, raw predictions: 0.59
suppress above 0.30: keep [5, 0, 4]            average precision 0.39
suppress above 0.50: keep [5, 0, 2, 4]         average precision 0.64
suppress above 0.95: keep [5, 0, 2, 1, 4, 3]   average precision 0.59
```

The boxes are exactly the same, and the best score falls from 1.00 to 0.64. One confident mistake at the top of the list drags down the precision at every later hit. (The tool of the COCO benchmark says 0.75 instead of 0.64. It smooths, so each hit counts with the 3 right out of 4 that the list reaches at its end.) This is why AP measures the ranking as much as the boxes.

### Take it further

1. Compute AP at limits 0.50, 0.55, up to 0.95, and average. Which prediction do you lose first? (The dog, at 0.85: its box overlaps by only 0.82. At 0.95 nothing is left. After suppression at 0.5 the average is 0.83.)
2. Write "soft" suppression: instead of deleting an overlapping box, lower its score. Try it with the limit that deleted the second person. (Multiply the score by 1 − overlap. The second person goes from 0.90 to 0.62 and stays above the lamppost. The two duplicates fall to 0.12 and 0.05, below everything else, and AP is 1.00.)
3. Replace the brute-force `match` with `linear_sum_assignment` and time both with 9 predictions. (With our three objects brute force still takes under a millisecond. With nine objects there are 362,880 arrangements and it takes about half a second, and the library far less than a millisecond. Both find the same pairs.)
4. Turn Dice into a loss on probabilities instead of yes/no masks, and check with PyTorch that it has a useful gradient when the prediction is all zeros. (Every tumour pixel gets −2 / 225 = −0.009 and every other pixel 0. Then put a sigmoid in front and set all scores to −10: only −0.0000004 is left, and cross-entropy still gives 250 times that. So Dice is usually added to cross-entropy and does not replace it.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
suppress(boxes, scores, limit):
    repeat: keep the most confident box
            delete every box with IoU(box, kept) ≥ limit

average_precision(predictions, truth):
    for each prediction, most confident first:
        hit if IoU ≥ 0.5 with an unclaimed object
        at each hit, note hits / predictions so far
    return sum of the notes / number of true objects

detr_training_step(slots, truth):
    pair every object with one slot, lowest total cost
    paired slots: learn the class and the box
    all other slots: learn to say "nothing"
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Finding things in a picture: overlap, duplicate boxes, scoring a detector, one-to-one matching, and masks."""
from itertools import permutations

import numpy as np

def iou(a, b):
    """Overlap of two boxes (left, top, right, bottom): shared area divided by the area covered by either."""
    w = min(a[2], b[2]) - max(a[0], b[0])
    h = min(a[3], b[3]) - max(a[1], b[1])
    shared = max(w, 0) * max(h, 0)
    area = lambda r: (r[2] - r[0]) * (r[3] - r[1])
    return shared / (area(a) + area(b) - shared)

def suppress(boxes, scores, limit=0.5):
    """Keep the most confident box, drop every box that overlaps it too much, repeat."""
    order, kept = list(np.argsort(scores)[::-1]), []
    while order:
        best = order.pop(0)
        kept.append(int(best))
        order = [i for i in order if iou(boxes[best], boxes[i]) < limit]
    return kept

def average_precision(boxes, scores, truth, limit=0.5):
    """Go down the list from most to least confident. Each true object can be found once."""
    found, hits, precision = set(), 0, []
    for rank, i in enumerate(np.argsort(scores)[::-1], start=1):
        free = [j for j in range(len(truth)) if j not in found]
        best = max(free, key=lambda j: iou(boxes[i], truth[j]), default=None)
        if best is not None and iou(boxes[i], truth[best]) >= limit:
            found.add(best)
            hits += 1
            precision.append(hits / rank)                # how clean was the list down to this find?
    return sum(precision) / len(truth)                   # an object never found counts as zero

def match(boxes, scores, truth):
    """One prediction per object, chosen so that the total cost over all objects is as low as possible."""
    cost = np.array([[1 - iou(b, t) - s for b, s in zip(boxes, scores)] for t in truth])
    return min(permutations(range(len(boxes)), len(truth)), key=lambda p: sum(cost[j, i] for j, i in enumerate(p)))

def dice(pred, truth):
    """Twice the shared pixels, divided by all pixels marked in either mask."""
    return 2 * (pred & truth).sum() / (pred.sum() + truth.sum())

def main() -> None:
    truth = [(10, 10, 50, 90), (30, 12, 70, 92), (100, 40, 130, 60)]       # two people side by side, and a dog
    boxes = [(11, 9, 51, 88), (14, 14, 54, 95), (31, 13, 71, 93), (28, 8, 66, 90), (101, 41, 128, 61), (80, 0, 95, 20)]
    scores = np.array([0.95, 0.80, 0.90, 0.60, 0.70, 0.40])
    print(f"overlap of the two people: {iou(truth[0], truth[1]):.2f}")
    print(f"overlap of prediction 0 with person 0: {iou(boxes[0], truth[0]):.2f}")
    print(f"average precision, raw predictions: {average_precision(boxes, scores, truth):.2f}")
    for limit in (0.3, 0.5, 0.95):
        kept = suppress(boxes, scores, limit)
        ap = average_precision([boxes[i] for i in kept], scores[kept], truth)
        print(f"suppress above {limit:.2f}: keep {str(kept):20} average precision {ap:.2f}")
    print("one-to-one matching, prediction for each object:", match(boxes, scores, truth))
    tumour = np.zeros((100, 100), dtype=bool)
    tumour[40:55, 40:55] = True
    nothing, shifted = np.zeros_like(tumour), np.roll(tumour, 3, axis=1)
    for name, pred in (("predict nothing", nothing), ("right shape, 3 pixels off", shifted)):
        print(f"{name:26} pixels right {(pred == tumour).mean():6.1%}   Dice {dice(pred, tumour):.2f}")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Cars, warehouses and shops** run one-pass detectors at 30 or more frames a second on small chips.
- **Medicine** runs U-Nets. The 2015 design, with careful tuning, is still a hard baseline to beat.
- **Data factories** use promptable segmenters to cut out objects, blur faces and number plates, and build editing datasets.
- **Image generators** are graded by detectors: "two red cubes" is checked by counting them ([Evaluating Image Models](/ai/images/evaluating-image-models/)).
- **Multimodal assistants** can now point: they write a box's coordinates as ordinary text.

### The papers

{% include paper.html id="ronneberger-2015" %}

{% include paper.html id="carion-2020" %}

{% include paper.html id="kirillov-2023" %}

{% include paper.html id="carion-2025" %}

## Limits

- **Boxes are a poor fit** for snakes, cables and crowds. Use masks, points or counts.
- **AP hides the cost of errors.** A missed child and a missed traffic cone weigh the same. Report recall separately for what matters most.
- **The world is not the benchmark.** Performance falls at night, in rain and from unusual angles. Test on the conditions you will meet.
- **This page did not train a detector.** It built the parts around one. The network itself is a backbone you know, with a small head that answers Step 1's questions.

## Check yourself

<details class="check">
<summary>Two boxes are the same size and one is shifted sideways by half its width. What is the IoU?</summary>
<p>One third. They share half a box. Together they cover one and a half boxes. 0.5 / 1.5 = 0.33, lower than most people guess.</p>
</details>

<details class="check">
<summary>Your detector misses people in crowds but is fine on empty streets. What is the first thing to look at?</summary>
<p>The suppression limit. In a crowd, true boxes overlap beyond it and are deleted as duplicates. Check whether the missing boxes exist before suppression. If they do, the network is fine and the clean-up is not.</p>
</details>

<details class="check">
<summary>Why must DETR train the unmatched slots to say "nothing", even one whose box is nearly perfect?</summary>
<p>Because otherwise nothing discourages duplicates. Rewarding every good box is how grid detectors are trained, and it is why they need suppression afterwards. One object, one rewarded slot is the whole trick.</p>
</details>

<details class="check">
<summary>A road-crack segmenter reports 99.4% pixel accuracy. The manager is delighted. What do you ask for?</summary>
<p>The Dice score or IoU on the crack pixels, and the score of a model that predicts "no crack" everywhere. If cracks cover 0.6% of the pixels, that model also gets 99.4%.</p>
</details>
