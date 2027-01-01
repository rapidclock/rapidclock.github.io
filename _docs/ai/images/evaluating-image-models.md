---
title: "Evaluating Image Models"
description: "Is the new model better, or only different? Build the scores that papers report, watch each of them praise a bad model, and put together a set of tests that is hard to fool: checklists, coverage, copy detection and people."
level: Advanced
time: 24 min
prereqs:
  - /ai/images/image-training-data/
  - /ai/math/spread-and-estimates/
  - /ai/llms/evaluating-llms/
next:
  - /ai/images/build-an-image-generator/
papers:
  - heusel-2017
  - jayasumana-2024
  - ghosh-2023
  - parmar-2021
---

## The problem

You trained two image models. Ask each for "a red bicycle against a wall" and look. Both are nice. Which one is better?

There is no right picture to compare with. The training loss doesn't help either: a diffusion model's loss measures how well it guesses noise, and it hardly moves while the pictures go from mud to magazine covers.

So people invented scores. Each score has a way of being wrong, and each of them will praise a bad model if it stands alone.

**How do you measure a machine whose answers have no answer key?**

## Building the idea

### Step 1: Compare crowds, not pictures

One generated picture cannot be marked. A *crowd* of them can: put 10,000 generated pictures next to 10,000 real ones, and ask whether they look like two samples from the same crowd.

Pixels are useless for this. Describe each picture by some hundreds or thousands of features from a trained [vision network](/ai/images/self-supervised-vision/). Each picture is now a point, and each crowd a cloud of points.

Fit a bell-shaped cloud to each: its middle, and how it stretches in every direction ([Spread and Estimates](/ai/math/spread-and-estimates/)). The **Fréchet distance** adds up how far apart the middles are and how different the stretches are. With the 2,048 features of the Inception network it is called **FID**, for years the most reported number in image generation and still the usual one in research on ImageNet. Lower is better. 0 means the same middle and the same stretch, and two rather different clouds can share both.

### Step 2: Four models, one liar's table

Our toy world has ten subjects, and "pictures" are points with 24 features. Four models are asked for 1,500 pictures each, with a subject requested every time:

- **good** draws the right subject, a little roughly.
- **narrow** draws the right subject, always in its most typical form.
- **deaf** draws perfect pictures and ignores the request.
- **copier** hands you a random picture from its training set.

```text
model     Frechet   precision   recall   obeys   copies
good         0.51         52%      90%    100%       0%
narrow       3.46        100%       1%    100%       0%
deaf         0.27         77%      74%     14%       0%
copier       0.31         78%      70%     12%     100%
```

Look at the first column alone. The best model in the table is the one that never listens. In second place, the one that has learned nothing and photocopies. The only useful model comes third.

The distance does what it was built for: it compares crowds. Nobody told it that you *asked* for something, or that the pictures were not new.

### Step 3: Split the number in two

A single distance mixes two failures: ugly pictures and missing variety. Two scores separate them:

- **Precision**: how many generated pictures lie among real ones? Low means that it draws nonsense.
- **Recall**: how many real pictures lie among generated ones? Low means that part of the world is never drawn.

"Among" needs a definition. Draw a circle round each point that reaches to its third-nearest neighbour. A picture that falls into any circle is "among" that crowd.

See how the narrow model stands out: 100% precision and 1% recall. Every picture is flawless, and nearly nothing of the real variety is there. That is what too much [guidance](/ai/images/text-to-image/) does, and what [collapsed GANs](/ai/neural-networks/gans/) did.

The good model scores 52% precision, because our circles are strict and its pictures are slightly rough. Its recall of 90% is odd too: the perfect pictures of the deaf model get only 74%. Rough pictures lie further apart, so the circles round them are larger and catch more. Roughness looks like variety here. **Read such numbers only next to each other**, never alone.

### Step 4: How many pictures?

Measure the good model again, with fewer pictures:

```text
pictures    real vs real    good model
      50            7.45          7.44
     100            2.87          3.99
     300            1.28          1.43
    1000            0.40          0.65
   10000            0.05          0.31
```

The model did not change. The score went from 7.4 to 0.3. Even *real pictures against real pictures* "score" 7.5 with 50 of them.

Small samples do not only wobble. They are **pushed upwards**: a cloud drawn from few points has the wrong stretch, and a wrong stretch always counts as distance, never as closeness. So a distance from 5,000 pictures and one from 50,000 cannot be compared. Neither can two that resized their pictures differently, as [Images as Data](/ai/images/images-as-data/) explained.

Two repairs are in use. CMMD swaps the Inception network for CLIP features and the bell shape for a comparison that isn't pushed by sample size. And papers fix the count, with 50,000 or 30,000 as the custom. Report yours.

### Step 5: Ask for things that can be checked

Did it draw what was asked? Turn the question into something a machine can answer.

"Three red cups left of a book" has a checkable answer: run an [object detector](/ai/images/detection-and-segmentation/), count the cups, look at the colour inside the boxes, compare positions. **GenEval** does this with 553 such prompts in six groups: one object, two objects, counting, colours, position, and colours of two things at once. When it came out in 2023, its verdict agreed with people 83% of the time, and people agreed with each other 88% of the time. But such a judge ages. By the end of 2025 it marked the best models 11 points too low on average, because its old detector misreads what they draw. So a lead of two points in this table means nothing.

For sentences without a simple rule, have a [vision-language model](/ai/multimodal/vision-language-models/) answer questions about the picture: "Is there a book? Is it right of the cups?" That is the same idea as [an LLM as judge](/ai/llms/evaluating-llms/), with the same care: check the judge against people first.

In the table, this is the "obeys" column. It finds the deaf model at once. It also gives the narrow one full marks. No column does everything.

### Step 6: Look for copies

For each generated picture, find the nearest training picture. If some are far too close, the model is reciting. Compare in a feature space or with the [fingerprints](/ai/images/image-training-data/) of the last page, because a recited photo comes back slightly changed.

Do it with prompts taken from the training captions, above all captions of pictures that occur often. That is where it happens first.

### Step 7: In the end, ask people

Show two pictures, one from each model, same prompt, in random order. "Which is better?" Count.

How many votes do you need? Suppose model B is truly a little better, and wins 54% of all comparisons:

```text
votes    model B truly wins 54%. What a test shows:
   50    B ahead in  67% of tests, clearly ahead in  10%
  200    B ahead in  87% of tests, clearly ahead in  23%
 1000    B ahead in  99% of tests, clearly ahead in  73%
 5000    B ahead in 100% of tests, clearly ahead in 100%
```

With 50 votes, the better model comes out ahead in only two tests of three. With 200 you usually see the right winner, and only one test in four can *prove* it. For small differences you need a thousand votes or more ([Evaluating Language Models](/ai/llms/evaluating-llms/) has the same arithmetic).

Public arenas collect millions of such votes and turn them into a ranking. Know what they measure: strangers, glancing, usually prefer the brighter and more dramatic picture. Tune a model on that and it turns glossy.

### Step 8: Put it together

No single score is safe, so use several that fail differently:

| Question | Tool | Fooled by |
| --- | --- | --- |
| Does the crowd look real? | Fréchet distance, CMMD | copying, ignoring the prompt |
| Is anything missing? | recall, spread within one prompt | noise |
| Did it do as told? | checklists, question answering | narrowness |
| Is it new? | nearest training picture | small changes |
| Do people like it? | paired votes | gloss |
| Is it safe? | [red-teaming](/ai/safety/red-teaming/) | prompts nobody tried |

And a fixed sheet of 50 prompts that you look at yourself, same seeds, at every checkpoint. Most real bugs are found on that sheet.

## What people get wrong

- **"Lower FID, better model."** The deaf model has the lowest.
- **"We got 12.4 and they got 13.1."** With another sample size, another reference set and another resizer. That says nothing.
- **"Recall is low, so the pictures are bad."** Recall is about what is *missing*.
- **"The CLIP score went up."** That score asks whether picture and words are roughly related. It hardly notices when a red cube and a blue ball swap colours ([Images and Text](/ai/multimodal/images-and-text/) shows why).
- **"I picked the four best samples for the report."** Then you measured your own patience. Show the first four.

## Try it yourself

{% include viz.html type="frechet-lab" %}

Real pictures and generated ones, with two features so that they can be drawn. The ovals are the bell shapes that the distance compares.

1. Choose **Good** and pull **Pictures** from 400 down to 20. Watch the distance rise while the model stays the same. (From 0.00 to 0.05 on average, and to 0.14 in an unlucky try.)
2. Choose **Narrow**. The ovals have nearly the same middle. Which of the two scores gives it away? (Recall, with 34%. Precision is 95%, and the distance is 0.01.)
3. Choose **Forgets two subjects**. The distance says that something changed. Which score tells you *what*? (Recall again: it falls to 59%, so part of the world is missing. What is drawn is fine, with a precision of 94%.)
4. Choose **Between the subjects**. A third of these pictures lie between the subjects and show nothing at all, and the distance is still only 0.02. The bell shape cannot see the gaps. Precision can: 67%.

## Build it by hand

You will build a world, four models that fail in different ways, and five kinds of score. About 65 lines of NumPy, a few seconds.

### Build 1: A world and four models

```python
import numpy as np

DIM = 24

def real(n, rng):
    """Feature vectors of real pictures: ten subjects, some common and some rare. Also says which subject each one is."""
    subject = rng.choice(10, n, p=SHARE)
    return CENTRES[subject] + rng.normal(0, 1, (n, DIM)), subject

SHARE = np.array([20, 18, 15, 12, 10, 8, 7, 5, 3, 2]) / 100
CENTRES = np.random.default_rng(7).normal(0, 1.6, (10, DIM))
```

```python
def good(asked, rng, train):
    return CENTRES[asked] + rng.normal(0, 1.12, (len(asked), DIM))       # right subject, slightly rough

def narrow(asked, rng, train):
    return CENTRES[asked] + rng.normal(0, 0.55, (len(asked), DIM))       # right subject, always the typical picture

def deaf(asked, rng, train):
    return real(len(asked), rng)[0]                                      # perfect pictures, ignores the request

def copier(asked, rng, train):
    return train[rng.integers(0, len(train), len(asked))]                # hands out its training pictures

MODELS = {"good": good, "narrow": narrow, "deaf": deaf, "copier": copier}
```

### Build 2: The Fréchet distance

```python
def frechet(a, b):
    """Fit a bell-shaped cloud to each set. Compare the two middles and the two shapes."""
    ca, cb = np.cov(a.T), np.cov(b.T)
    shared = np.sqrt(np.linalg.eigvals(ca @ cb).real.clip(0)).sum()
    return ((a.mean(0) - b.mean(0)) ** 2).sum() + np.trace(ca) + np.trace(cb) - 2 * shared
```

`cov` is the table of stretches. The last term asks how much of the two stretches is shared, and it needs the square root of a matrix product. Adding up the roots of its eigenvalues gives the same number ([Rank and the SVD](/ai/math/rank-and-svd/)).

### Build 3: Precision and recall

```python
def distances(a, b):
    """From every point of a to every point of b. One at a time: all differences at once need 19 GB for 10,000 pictures a side."""
    return np.array([np.sqrt(((point - b) ** 2).sum(1)) for point in a])

def precision_and_recall(made, truth, k=3):
    """Precision: made pictures that lie among real ones. Recall: real pictures that lie among made ones."""
    def inside(points, cloud):
        reach = np.sort(distances(cloud, cloud), axis=1)[:, k]           # each point's distance to its 3rd neighbour
        return 100 * (distances(points, cloud) < reach).any(1).mean()
    return inside(made, truth), inside(truth, made)
```

The same function twice, with the roles swapped.

### Build 4: Obedience and copies

```python
def obeyed(made, asked):
    return 100 * (distances(made, CENTRES).argmin(1) == asked).mean()

def copied(made, train):
    """Share of pictures that are, to the last decimal, in the training set."""
    return 100 * (distances(made, train).min(1) < 1e-6).mean()
```

Our judge knows where each subject's centre is. A real one is a detector or a classifier, and it makes mistakes of its own.

### Build 5: Votes

```python
def interval(wins, n):
    """The share of votes won, and the range the true share probably lies in (95%)."""
    p, half = wins / n, 1.96 * np.sqrt(wins / n * (1 - wins / n) / n)
    return p - half, p + half
```

This simple range is good in the middle and useless at the ends. Five wins of five give "100% to 100%". When one side wins nearly every vote, take the Wilson interval, as [Red-Teaming](/ai/safety/red-teaming/) does.

### Build 6: Put the scores on trial

First the same model with five sizes of crowd. Each line is the average of five tries:

```python
rng = np.random.default_rng(0)
reference = real(20_000, rng)[0]
print("pictures    real vs real    good model")
for n in (50, 100, 300, 1000, 10_000):
    runs = [(frechet(real(n, rng)[0], reference), frechet(good(real(n, rng)[1], rng, None), reference)) for _ in range(5)]
    print(f"{n:8d}{np.mean(runs, axis=0)[0]:16.2f}{np.mean(runs, axis=0)[1]:14.2f}")
```

Then the four models. `train` is what the copier has seen, and `held_out` is a separate crowd of real pictures:

```python
train = real(3000, rng)[0]
held_out = real(1500, rng)[0]
print("\nmodel     Frechet   precision   recall   obeys   copies")
for name, model in MODELS.items():
    asked = real(1500, rng)[1]
    made = model(asked, rng, train)
    p, r = precision_and_recall(made, held_out)
    print(f"{name:8}{frechet(made, reference):9.2f}{p:11.0f}%{r:8.0f}%{obeyed(made, asked):7.0f}%{copied(made, train):8.0f}%")
```

Last, 2,000 pretended tests for each number of votes:

```python
print("\nvotes    model B truly wins 54%. What a test shows:")
for n in (50, 200, 1000, 5000):
    wins = rng.binomial(n, 0.54, 2000)
    low = np.array([interval(w, n)[0] for w in wins])
    print(f"{n:5d}    B ahead in {100 * (wins > n / 2).mean():3.0f}% of tests, clearly ahead in {100 * (low > 0.5).mean():3.0f}%")
```

### Check it

```text
pictures    real vs real    good model
      50            7.45          7.44
     100            2.87          3.99
     300            1.28          1.43
    1000            0.40          0.65
   10000            0.05          0.31

model     Frechet   precision   recall   obeys   copies
good         0.51         52%      90%    100%       0%
narrow       3.46        100%       1%    100%       0%
deaf         0.27         77%      74%     14%       0%
copier       0.31         78%      70%     12%     100%

votes    model B truly wins 54%. What a test shows:
   50    B ahead in  67% of tests, clearly ahead in  10%
  200    B ahead in  87% of tests, clearly ahead in  23%
 1000    B ahead in  99% of tests, clearly ahead in  73%
 5000    B ahead in 100% of tests, clearly ahead in 100%
```

- "Real vs real" must fall towards 0 as the count grows. If not, your distance has a bug.
- The deaf model obeys 14% of the time: about what you'd get by matching common subjects by luck.

**Break it on purpose.** Give the narrow model a wider spread by adding noise to its pictures afterwards, the cheapest trick there is: change its `0.55` to `1.0`.

```text
narrow       0.19         76%      79%    100%       0%
```

All its scores are now excellent, and here it really has become the good model, since in this world variety *is* noise. With real pictures there are tricks that improve FID and add no variety at all. One team found that merely saving the generated pictures as JPEG can do it, when the real ones were stored as JPEG too. **When a score improves, find out what changed in the pictures.**

### Take it further

1. Build a useless model that beats "good" in every column except recall. What does your table fail to ask? (Hand out a training picture of the right subject with a little noise, 0.1. That gives a distance of 0.33, a precision of 74%, 100% obeyed and 0% copies. Its recall is 74%, and perfect pictures get no more. The table asks whether a picture *is* in the training set, and not whether it is *nearly* in it.)
2. Let the copier add noise of 0.3. Does your copy detector still catch it? Choose a better limit, using the distances between real pictures. (It catches 0%. The noisy copies lie at most 2.2 from their original. Real pictures that were not in the training set lie at least 2.8 from the nearest one in it. So a limit of 2.5 catches every copy and accuses nobody.)
3. Compute the Fréchet distance *per subject*. Which model is exposed now? (The deaf one and the copier, with about 64 for a typical subject. Good has 1.9 and narrow 5.4. Mind the sample size: the rarest subject has about 30 pictures here, and there even perfect ones score 7.8.)
4. In the vote test, let 20% of voters answer at random. How many more votes do you need? (About 1.6 times as many. The lead shrinks from 4 points to 3.2, and the votes needed grow with 1 / 0.8², which is 1.56. Where 1,000 votes were enough, you now need 1,600.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
prompts = fixed list, seeds = fixed list
made    = model(prompts, seeds)

realism = frechet(features(made), features(real))    # same count, same resizer, every time
variety = recall(features(made), features(real))
obeys   = share of made where the detector finds what the prompt asked for
copies  = share of made very close to a training picture
votes   = people choose between made_A and made_B, order shuffled

report all five, with the number of pictures and votes
then look at the first 50 pictures yourself
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Score image generators, and catch the scores lying: Frechet distance, coverage, copying, checklists and votes."""
import numpy as np

DIM = 24

def real(n, rng):
    """Feature vectors of real pictures: ten subjects, some common and some rare. Also says which subject each one is."""
    subject = rng.choice(10, n, p=SHARE)
    return CENTRES[subject] + rng.normal(0, 1, (n, DIM)), subject

SHARE = np.array([20, 18, 15, 12, 10, 8, 7, 5, 3, 2]) / 100
CENTRES = np.random.default_rng(7).normal(0, 1.6, (10, DIM))

def good(asked, rng, train):
    return CENTRES[asked] + rng.normal(0, 1.12, (len(asked), DIM))       # right subject, slightly rough

def narrow(asked, rng, train):
    return CENTRES[asked] + rng.normal(0, 0.55, (len(asked), DIM))       # right subject, always the typical picture

def deaf(asked, rng, train):
    return real(len(asked), rng)[0]                                      # perfect pictures, ignores the request

def copier(asked, rng, train):
    return train[rng.integers(0, len(train), len(asked))]                # hands out its training pictures

MODELS = {"good": good, "narrow": narrow, "deaf": deaf, "copier": copier}

def frechet(a, b):
    """Fit a bell-shaped cloud to each set. Compare the two middles and the two shapes."""
    ca, cb = np.cov(a.T), np.cov(b.T)
    shared = np.sqrt(np.linalg.eigvals(ca @ cb).real.clip(0)).sum()
    return ((a.mean(0) - b.mean(0)) ** 2).sum() + np.trace(ca) + np.trace(cb) - 2 * shared

def distances(a, b):
    """From every point of a to every point of b. One at a time: all differences at once need 19 GB for 10,000 pictures a side."""
    return np.array([np.sqrt(((point - b) ** 2).sum(1)) for point in a])

def precision_and_recall(made, truth, k=3):
    """Precision: made pictures that lie among real ones. Recall: real pictures that lie among made ones."""
    def inside(points, cloud):
        reach = np.sort(distances(cloud, cloud), axis=1)[:, k]           # each point's distance to its 3rd neighbour
        return 100 * (distances(points, cloud) < reach).any(1).mean()
    return inside(made, truth), inside(truth, made)

def obeyed(made, asked):
    return 100 * (distances(made, CENTRES).argmin(1) == asked).mean()

def copied(made, train):
    """Share of pictures that are, to the last decimal, in the training set."""
    return 100 * (distances(made, train).min(1) < 1e-6).mean()

def interval(wins, n):
    """The share of votes won, and the range the true share probably lies in (95%)."""
    p, half = wins / n, 1.96 * np.sqrt(wins / n * (1 - wins / n) / n)
    return p - half, p + half

def main() -> None:
    rng = np.random.default_rng(0)
    reference = real(20_000, rng)[0]
    print("pictures    real vs real    good model")
    for n in (50, 100, 300, 1000, 10_000):
        runs = [(frechet(real(n, rng)[0], reference), frechet(good(real(n, rng)[1], rng, None), reference)) for _ in range(5)]
        print(f"{n:8d}{np.mean(runs, axis=0)[0]:16.2f}{np.mean(runs, axis=0)[1]:14.2f}")
    train = real(3000, rng)[0]
    held_out = real(1500, rng)[0]
    print("\nmodel     Frechet   precision   recall   obeys   copies")
    for name, model in MODELS.items():
        asked = real(1500, rng)[1]
        made = model(asked, rng, train)
        p, r = precision_and_recall(made, held_out)
        print(f"{name:8}{frechet(made, reference):9.2f}{p:11.0f}%{r:8.0f}%{obeyed(made, asked):7.0f}%{copied(made, train):8.0f}%")
    print("\nvotes    model B truly wins 54%. What a test shows:")
    for n in (50, 200, 1000, 5000):
        wins = rng.binomial(n, 0.54, 2000)
        low = np.array([interval(w, n)[0] for w in wins])
        print(f"{n:5d}    B ahead in {100 * (wins > n / 2).mean():3.0f}% of tests, clearly ahead in {100 * (low > 0.5).mean():3.0f}%")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### The loss is flat. Is it still learning?

Usually yes. Measure the loss separately for low, middle and high noise, on pictures it doesn't train on. The middle keeps falling for a long time. And sample from the averaged weights at every checkpoint, with the same seeds.

### The score got better and the pictures got worse

Two usual causes. The sampling settings changed along with the model, so compare at each model's own best guidance. Or the score rewards what you tuned on. Keep one test that nobody optimises.

### I only have 500 real pictures

Then distances between crowds are out of reach. Use checklists, copy detection (at 500 pictures it matters most) and votes.

## Where it shows up

- **Model cards and reports** of text-to-image models list checklists such as GenEval and DPG-Bench, and places in public arenas. Many cards give no score at all. **Research papers** still report FID, and some CMMD. You can now read them all.
- **Speech, video and protein models** use the same Fréchet recipe with features of their own.
- **Product teams** rely on the fixed sheet and on paired votes from their own users, about their own prompts.

> As of December 2026, GenEval is used up: people find about 95% of the best models' answers to it right. So newer tests ask for long prompts, long rendered text and many things at once. On GenEval 2, of December 2025, the best model in the authors' own study got 36% of the prompts completely right. The i1 report uses five sets together, and GenEval "only for completeness".
{: .note}

### The papers

{% include paper.html id="heusel-2017" %}

{% include paper.html id="jayasumana-2024" %}

{% include paper.html id="ghosh-2023" %}

{% include paper.html id="parmar-2021" %}

## Limits

- **Every score looks through some network's eyes.** What Inception or CLIP doesn't notice, such as six fingers or mirror writing, costs nothing.
- **Checklists test what can be checked**, and that is seldom what makes a picture good.
- **Votes measure these voters.** Ask designers and you get another ranking.
- **Averages hide groups.** Measure separately for the kinds of people, places and styles you care about.

## Check yourself

<details class="check">
<summary>A paper reports an FID of 3 from 5,000 pictures, another 2.5 from 50,000. Which model is better?</summary>
<p>You can't tell. Fewer pictures push the score up, so the first model may well be the better one. Compute both with the same count, reference set and resizing.</p>
</details>

<details class="check">
<summary>Precision 95%, recall 10%. What will users notice, and which setting do you try first?</summary>
<p>Too little variety. Most often all the pictures for one prompt look alike, so lower the guidance first. If that doesn't help, look for whole kinds of pictures that never come.</p>
</details>

<details class="check">
<summary>Which tests would have exposed the copier, and why did precision not?</summary>
<p>The nearest-training-picture test, and the checklist, since it ignored the request. Its pictures are real pictures, so of course they lie among real ones.</p>
</details>

<details class="check">
<summary>Your new model wins 27 of 50 votes. What do you tell your team?</summary>
<p>That this proves nothing. A model that is exactly as good wins 27 or more of 50 about a third of the time. Collect around a thousand votes, or accept that the difference is too small to matter.</p>
</details>
