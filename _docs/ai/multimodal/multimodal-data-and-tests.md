---
title: "Data and Tests for Multimodal Models"
description: "A model scores 91% on questions about pictures without looking at one of them. Find out how, then build questions that cannot be answered blind, measure invented objects, and put together training data that teaches a model to look."
level: Advanced
time: 24 min
prereqs:
  - /ai/multimodal/vision-language-models/
  - /ai/ml/evaluating-models/
next:
  - /ai/multimodal/build-a-vision-language-model/
papers:
  - li-2023b
  - wiedmann-2025
  - deitke-2024
  - fu-2024
---

## The problem

Someone hands you a vision-language model with a report: 91% right on 5,000 questions about photos. You try it on your own pictures, and it tells you about a dog that isn't there.

So you repeat the test with one change. You **unplug the picture**. The score: 91%.

**How can a test about pictures be passed with closed eyes, and how do you build one that can't?**

## Building the idea

### Step 1: Why closed eyes score so well

The questions were written by people looking at the photos. What do people ask about a photo of a dog? "Is there a dog?" Hardly anyone asks "Is there a giraffe?" about a picture without one. So "yes" is nearly always right.

Our simulated world has six kinds of things, and questioners who ask about something present nine times in ten:

```text
questions   model    right   says yes   'yes' to things that are not there
careless    blind      91%        95%          69%
careless    looks      98%        91%          11%
```

**blind** never looks and gets 91%. **looks** is a decent model that sees correctly 85% of the time, and gets 98%. The report would call that "seven points better". In truth one sees and the other doesn't.

The last column shows the damage. Asked about things that are *not* there, the blind model says yes 69% of the time. This is called **hallucination**: fluent, confident, and invented. The training data taught it. When nearly every question has the answer yes, saying yes is the lesson.

### Step 2: Balance every question

The cure is simple. For each kind of thing, take as many photos with it as without it. Now habit is worth nothing:

```text
balanced    blind      50%         0%           0%
balanced    looks      92%        50%           8%
```

Blind falls to 50%, a coin toss, and the model that looks stands out by 42 points. The **POPE** test for real models asks yes-or-no questions about objects, half of them absent. In its hardest version it also picks the absent objects with care. Asking about a fork in a picture *with a knife and a plate* is much harder than asking about a giraffe, because habit says that they go together. Of the five models they tested in 2023, three said yes more than 95% of the time.

But POPE balances only the whole list, not each kind of thing. In one of its three lists, the answer to "Is there a car?" is yes 13% of the time, and to "Is there a person?" 69%. Closed eyes that know such shares get between 67% and 87% right on the real questions. So even there, run the blind test first.

And the same balancing helps in *training*. Take the model that learned from careless questions and give it the honest test:

```text
trained on careless, tested on balanced: 93% right, invents 13%
```

It invents things more often than its twin that was trained on balanced questions: 13% against 8%. Same eyes, worse habits. And the score hides it. Both get 92.5% on average, because a model that likes to say yes is also right more often when yes is the answer. So always report the last column as well.

### Step 3: The three tests to run on any multimodal model

These take an afternoon and tell you more than a table of benchmarks:

1. **Blind.** Remove the picture, or send a grey one. What remains is guessing.
2. **Swapped.** Send a *different* photo with each question. A model that looks should now give wrong answers. If the score hardly moves, it wasn't looking.
3. **Turned.** For multiple choice, ask each question four times with the options in rotated order, and count only those that are right every time.

About the third:

```text
multiple choice: right once 56%, right in all four orders 40%, truly knows 40%
```

This model knows 40% of the answers and otherwise likes to say A. Asked once, it reports 56%. Asked in all four orders, the truth comes out.

### Step 4: What to test

Different abilities fail separately, so test them separately:

- **Is it there?** Balanced yes-or-no questions.
- **How many, where, which colour?** Small answers with an exact right one.
- **Read this.** Text, tables, charts. Compare letter by letter, and allow for harmless differences such as "1,980" and "1980".
- **What does it mean?** Diagrams and exam questions. Here the language half does much of the work, so the blind score matters most.
- **Things people do at a glance.** Which of two points is nearer? Are these two photos of the same thing? In the BLINK test people got 96% on such questions, and the best models of early 2024 about 51%, not far above guessing.
- **I can't tell.** Questions the picture does not answer. A good model says so.
- **Your own pictures.** Two hundred from your real use, with answers you checked. This one decides.

### Step 5: Where training data comes from

You need pictures *with conversations*, and nobody writes those by the million. The sources, roughly in the order teams use them:

1. **Old datasets, reworded.** Twenty years of labels, boxes and question sets, turned into chat. FineVision did this with more than 200 public sources: 24 million examples in one format.
2. **Generated by a stronger model.** Cheap and fluent. It also copies the stronger model's mistakes, and its terms may forbid it. Read them.
3. **Rendered.** Make a chart from a table, a receipt from a template, a web page from code. You know the truth exactly, because you made the picture. This is the best source for reading and counting.
4. **People.** Slow and dear. The Molmo team got detailed descriptions fast with a trick: they asked people to *speak* about a picture for about a minute, and had it written down. People say far more than they type.

### Step 6: Clean, mix, and keep the tests out

- **Leaks.** Test pictures turn up in training sets all the time, because everybody collects from the same places. The FineVision team searched its sources for near-copies of pictures from 66 public tests, trained with and without them, and published how much the scores moved. Use the tools from [Data for Image Models](/ai/images/image-training-data/).
- **Balance yes and no, and the kinds of task.** Don't mix in proportion to size, or one huge set of captions drowns the rest. Give each group a share on purpose.
- **Teach "no" and "I can't tell"** with real examples.
- **Check a sample by hand.** For twenty random examples from each source, cover the picture and try to answer. If you can, so can the model, and it learns not to look.

## What people get wrong

- **"The score is above chance, so it sees."** Above *which* chance? For careless questions, guessing gives 91%.
- **"Hallucination is a bug in the model."** Often it is a lesson in the data, learned well.
- **"Bigger benchmark, better test."** 5,000 careless questions say less than 200 balanced ones.
- **"A judge model can grade it."** Only if the judge sees the picture, sees it well, and agrees with people on a sample. Otherwise a fluent invention gets full marks.
- **"We removed duplicates, so there is no leak."** Did you compare *pictures*? The questions will differ.

## Try it yourself

{% include viz.html type="blind-test" %}

A hundred questions of one test, taken by a model that looks or by one that doesn't. Green is right, red is wrong.

1. With **Careless** questions, switch the **Model** from **Looks** to **Blind**. Hardly a square changes.
2. Set **Questions** to **Balanced** and do it again.
3. With **Looks**, lower **Eyesight** slowly. On careless questions, when would you have noticed? On balanced ones? (At 50% eyesight the careless score is still 94%, and the balanced one is down to 75%. At 0% it is 87% against 50%.)

## Getting the data ready

For a first project, aim at something like this:

- 40% descriptions, 40% questions with short checkable answers (half the yes-or-no ones "no"), 20% longer conversations.
- One file per source with its licence, and a count of examples per kind of task.
- A test set of your own pictures, made **before** training and checked by a second person.
- The blind score, written next to every score you ever report.

## Build it by hand

You will simulate photos, two ways of writing questions, a model with closed eyes and one with open eyes, and a model that likes the letter A. About 75 lines of NumPy, under a second.

### Build 1: Photos and questions

```python
import numpy as np

THINGS = ["person", "car", "tree", "dog", "umbrella", "giraffe"]
COMMON = np.array([0.80, 0.55, 0.60, 0.30, 0.15, 0.04])               # how often each is in a photo

def photos(n, rng):
    """Which things are in each photo. Umbrellas come with people, giraffes never with cars."""
    there = rng.random((n, 6)) < COMMON
    there[:, 4] &= there[:, 0]
    there[:, 1] &= ~there[:, 5]
    return there

def careless_questions(there, rng):
    """What people write when shown a photo: they ask about things that ARE there, nine times in ten."""
    q = []
    for i, row in enumerate(there):
        present = rng.random() < 0.9
        options = np.flatnonzero(row == present)
        if len(options):
            q.append((i, rng.choice(options)))
    return np.array(q)

def balanced_questions(there, rng):
    """For every thing, as many photos with it as without it."""
    q = []
    for thing in range(6):
        yes, no = np.flatnonzero(there[:, thing]), np.flatnonzero(~there[:, thing])
        n = min(len(yes), len(no))
        q += [(i, thing) for i in np.r_[rng.permutation(yes)[:n], rng.permutation(no)[:n]]]
    return np.array(q)
```

### Build 2: Two models

```python
def blind(there, q, habit, rng):
    """Never looks. For each thing it gives the answer that was usually right in its training questions."""
    return habit[q[:, 1]] > 0.5

def looks(there, q, habit, rng, sight=0.85):
    """Looks, and sees correctly 85% of the time. When it is unsure it falls back on habit."""
    clear = rng.random(len(q)) < sight
    return np.where(clear, there[q[:, 0], q[:, 1]], rng.random(len(q)) < habit[q[:, 1]])

def exam(model, there, q, habit, rng):
    said = model(there, q, habit, rng)
    truth = there[q[:, 0], q[:, 1]]
    return 100 * (said == truth).mean(), 100 * said.mean(), 100 * said[~truth].mean()
```

`habit` holds, for each kind of thing, how often "yes" was right in training. The model that looks falls back on it when it is unsure, just as real ones do.

### Build 3: Turning the options

```python
def picks_a(n, rng, skill=0.4, taste=0.35):
    """A model that knows 40% of the answers, says A in 35% of the other cases, and guesses the rest."""
    right = rng.integers(0, 4, n)
    def answer(order):                                     # order[k]: which option is printed at place k
        shown = np.argmax(order == right[:, None], axis=1)
        r = rng.random(n)
        return np.where(knows, shown, np.where(r < taste, 0, rng.integers(0, 4, n))) == shown
    knows = rng.random(n) < skill
    turns = [answer((np.arange(4) + k) % 4 * np.ones((n, 1), int)) for k in range(4)]
    return 100 * turns[0].mean(), 100 * np.all(turns, axis=0).mean()
```

### Build 4: The exams

```python
rng = np.random.default_rng(0)
train, test = photos(20_000, rng), photos(5_000, rng)
print("questions   model    right   says yes   'yes' to things that are not there")
for name, make in (("careless", careless_questions), ("balanced", balanced_questions)):
    q = make(train, rng)
    habit = np.array([train[q[q[:, 1] == t, 0], t].mean() for t in range(6)])
    for model in (blind, looks):
        right, yes, invented = exam(model, test, make(test, rng), habit, rng)
        print(f"{name:12}{model.__name__:7}{right:6.0f}%{yes:10.0f}%{invented:12.0f}%")
q = careless_questions(train, rng)
habit = np.array([train[q[q[:, 1] == t, 0], t].mean() for t in range(6)])
right, yes, invented = exam(looks, test, balanced_questions(test, rng), habit, rng)
print(f"trained on careless, tested on balanced: {right:.0f}% right, invents {invented:.0f}%")
once, every = picks_a(20_000, rng)
print(f"\nmultiple choice: right once {once:.0f}%, right in all four orders {every:.0f}%, truly knows 40%")
```

Each model learns its habits from questions about 20,000 photos, and is examined with questions about 5,000 new ones.

### Check it

```text
questions   model    right   says yes   'yes' to things that are not there
careless    blind      91%        95%          69%
careless    looks      98%        91%          11%
balanced    blind      50%         0%           0%
balanced    looks      92%        50%           8%
trained on careless, tested on balanced: 93% right, invents 13%

multiple choice: right once 56%, right in all four orders 40%, truly knows 40%
```

**Break it on purpose.** Make the careless questions worse: let `careless_questions` ask only about *present* things, `present = rng.random() < 1.0`.

```text
careless    blind     100%       100%         nan%
careless    looks     100%       100%         nan%
trained on careless, tested on balanced: 92% right, invents 15%
multiple choice: right once 55%, right in all four orders 40%, truly knows 40%
```

A perfect score with closed eyes. And there are no questions left about absent things, so the last column has nothing to count and prints `nan` (NumPy warns about it too). **A test that contains no "no" cannot show you a hallucination.** Look at your own test sets for this first.

### Take it further

1. Write the harder kind of balanced question: choose the absent thing that most often appears together with the things present. How far does `looks` fall? (Not at all, it stays near 92.5%. In our world things come together by chance, and `looks` has a habit for each thing, not for a whole scene. Real models have such habits. InstructBLIP, the best one in the POPE paper, falls from 89% to 74%.)
2. Let `looks` say "I can't tell" when it is unsure. How would you score that fairly? (If you count it as wrong, honesty costs points: 85% against 92.5%. Take the wrong answers away from the right ones, and both get 85, since a guess is now worth nothing on average. Report the share of "I can't tell" beside it.)
3. How many balanced questions do you need to tell 85% eyesight from 87%? Use [Spread and Estimates](/ai/math/spread-and-estimates/). (About 5,200. The scores are 92.5% and 93.5%, and only then is the gap of one point twice its standard error. With 200 questions the better model comes out ahead in just 62% of all tests.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
make a yes/no test:
    for each kind of thing:
        n = the smaller of (photos with it, photos without it)
        ask about n photos with it and n without it

report for a model:
    score with the right picture
    score with no picture              # the floor
    score with a swapped picture       # should be low
    "yes" rate on absent things        # inventions
    multiple choice: right in every order of the options

accept a training source only if:
    licence is known, no near-copy of a test picture,
    and a person who can't see the picture can't answer most of it
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Catch a model that answers without looking: blind baselines, balanced questions, and invented objects."""
import numpy as np

THINGS = ["person", "car", "tree", "dog", "umbrella", "giraffe"]
COMMON = np.array([0.80, 0.55, 0.60, 0.30, 0.15, 0.04])               # how often each is in a photo

def photos(n, rng):
    """Which things are in each photo. Umbrellas come with people, giraffes never with cars."""
    there = rng.random((n, 6)) < COMMON
    there[:, 4] &= there[:, 0]
    there[:, 1] &= ~there[:, 5]
    return there

def careless_questions(there, rng):
    """What people write when shown a photo: they ask about things that ARE there, nine times in ten."""
    q = []
    for i, row in enumerate(there):
        present = rng.random() < 0.9
        options = np.flatnonzero(row == present)
        if len(options):
            q.append((i, rng.choice(options)))
    return np.array(q)

def balanced_questions(there, rng):
    """For every thing, as many photos with it as without it."""
    q = []
    for thing in range(6):
        yes, no = np.flatnonzero(there[:, thing]), np.flatnonzero(~there[:, thing])
        n = min(len(yes), len(no))
        q += [(i, thing) for i in np.r_[rng.permutation(yes)[:n], rng.permutation(no)[:n]]]
    return np.array(q)

def blind(there, q, habit, rng):
    """Never looks. For each thing it gives the answer that was usually right in its training questions."""
    return habit[q[:, 1]] > 0.5

def looks(there, q, habit, rng, sight=0.85):
    """Looks, and sees correctly 85% of the time. When it is unsure it falls back on habit."""
    clear = rng.random(len(q)) < sight
    return np.where(clear, there[q[:, 0], q[:, 1]], rng.random(len(q)) < habit[q[:, 1]])

def exam(model, there, q, habit, rng):
    said = model(there, q, habit, rng)
    truth = there[q[:, 0], q[:, 1]]
    return 100 * (said == truth).mean(), 100 * said.mean(), 100 * said[~truth].mean()

def picks_a(n, rng, skill=0.4, taste=0.35):
    """A model that knows 40% of the answers, says A in 35% of the other cases, and guesses the rest."""
    right = rng.integers(0, 4, n)
    def answer(order):                                     # order[k]: which option is printed at place k
        shown = np.argmax(order == right[:, None], axis=1)
        r = rng.random(n)
        return np.where(knows, shown, np.where(r < taste, 0, rng.integers(0, 4, n))) == shown
    knows = rng.random(n) < skill
    turns = [answer((np.arange(4) + k) % 4 * np.ones((n, 1), int)) for k in range(4)]
    return 100 * turns[0].mean(), 100 * np.all(turns, axis=0).mean()

def main() -> None:
    rng = np.random.default_rng(0)
    train, test = photos(20_000, rng), photos(5_000, rng)
    print("questions   model    right   says yes   'yes' to things that are not there")
    for name, make in (("careless", careless_questions), ("balanced", balanced_questions)):
        q = make(train, rng)
        habit = np.array([train[q[q[:, 1] == t, 0], t].mean() for t in range(6)])
        for model in (blind, looks):
            right, yes, invented = exam(model, test, make(test, rng), habit, rng)
            print(f"{name:12}{model.__name__:7}{right:6.0f}%{yes:10.0f}%{invented:12.0f}%")
    q = careless_questions(train, rng)
    habit = np.array([train[q[q[:, 1] == t, 0], t].mean() for t in range(6)])
    right, yes, invented = exam(looks, test, balanced_questions(test, rng), habit, rng)
    print(f"trained on careless, tested on balanced: {right:.0f}% right, invents {invented:.0f}%")
    once, every = picks_a(20_000, rng)
    print(f"\nmultiple choice: right once {once:.0f}%, right in all four orders {every:.0f}%, truly knows 40%")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### It says yes to everything

Count the yes answers in your training data. Then add checked "no" examples, beginning with things that usually appear together.

### The benchmark went up and users complain

The benchmark's questions are answered in one word, users want help. Or the test leaked. Compare the score on old test pictures with the score on pictures taken after your data was collected.

### Descriptions are long, pretty and half invented

The model learned the *style* of long descriptions, including details its eyes can't make out. Shorten the training descriptions to what is visible, or have a second model check each claim and drop those that fail.

## Where it shows up

- **Model cards** report POPE-like tests beside exam-style ones. You can now ask for the blind score.
- **Medicine**: a system that has learned what is *usually* in an X-ray report writes a convincing one without the X-ray.
- **[Our project](/ai/multimodal/build-a-vision-language-model/)** runs these tests with labels that people checked.

### The papers

{% include paper.html id="li-2023b" %}

{% include paper.html id="fu-2024" %}

{% include paper.html id="deitke-2024" %}

{% include paper.html id="wiedmann-2025" %}

## Limits

- **Yes-or-no tests are narrow.** A model can pass them and still invent things in long answers, where nobody asked.
- **Balance removes one shortcut.** There are others, such as watermarks, camera types and typical backgrounds.
- **Our models were formulas.** The percentages show the mechanism. The [project](/ai/multimodal/build-a-vision-language-model/) shows it in a trained network.

## Check yourself

<details class="check">
<summary>A VLM scores 62% on a four-way multiple-choice science test. What do you want to know before you are impressed?</summary>
<p>The score without the picture, and the score when the options are rotated. If the questions can be answered from general knowledge, the blind score may be close to 60%.</p>
</details>

<details class="check">
<summary>The score with swapped pictures is almost the same as with the right ones. What does that prove?</summary>
<p>That the answers don't depend on the picture. The model may still be a good guesser, but it isn't looking.</p>
</details>

<details class="check">
<summary>You train on 500,000 captions. No example ever says that something is absent. Which mistake do you expect?</summary>
<p>Agreeing that things are there when asked. It has never seen "no" as the right answer.</p>
</details>

<details class="check">
<summary>Why are rendered charts such good training data for reading numbers?</summary>
<p>The table that made the chart is the exact answer. There are no labelling mistakes, and you can make as many as you like, in every style.</p>
</details>
