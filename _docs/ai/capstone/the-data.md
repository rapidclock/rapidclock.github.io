---
title: "Stage 1: The Data"
description: "Fetch a public corpus of stories and read it. Clean it through a funnel that counts what it removes, split it so that the test is honest, set aside what the model should not learn, and plant four secrets that you will look for later."
level: Advanced
time: 30 min
lab: llm
prereqs:
  - /ai/llms/training-data/
  - /ai/safety/privacy-and-memorisation/
  - /ai/capstone/the-plan/
next:
  - /ai/capstone/the-tokenizer/
papers:
  - eldan-2023
  - finke-2025
---

## The problem

The first 300 megabytes of the training file hold 384,130 stories. A program that reads them all finds this. 6,481 are longer than 400 words, and 3 are scraps of a few words. 1,465 stop in the middle of a sentence. 36 hold characters that are not plain English text, from the é of a café to a line of Chinese. 13,743 contain a word such as `gun`, `blood` or `fight`. More than half, 226,797, begin with the same twelve words as some other story, and 13,866 of those begin "Once upon a time, there was a little boy named Tim. Tim". Two things you would fear are missing: no story occurs twice, and none of the 27,630 official test stories is in the training file.

Nothing in a training run tells you any of this. A model trains on a dirty file without complaint. A copied story would make the loss look better, and so would a test story that sits in the training file. This file has neither, and the only way to know was to count.

**What has to be true of a file of text before you can trust a model trained on it, and a number measured on it?**

## Building the idea

### Step 1: Read it

Before any code, read. `python data.py look` prints ten stories chosen at random, and a new ten every time you run it.

Three runs are thirty stories and five minutes. They tell you what no statistic will: what the stories are about, how they begin, how long they are, whether the quotation marks look odd, and whether you would want a model that writes like this.

We did it with thirty real stories. 17 begin "Once upon a time" and 7 "One day". The cast is small: Tim is in 8 of the thirty, Lily in 5, Mia in 3. 22 mention friends, and most end with everybody happy or with a lesson spelled out. Three do not: a pool that stays broken, two girls who hide a broken necklace under a bush and run away, and a boy whose trumpet "made him lose his friends, and he was very sad". The shortest has 103 words and the longest 346. None of the thirty had a damaged character, so the reading told us that damage is rare here, and the count confirmed it: 36 stories in 384,130.

Every later step on this page started as something noticed while reading.

### Step 2: One spelling for each character

A sentence of dialogue can arrive as `"Thank you," said Mia.` or as `“Thank you,” said Mia.` To you they are the same sentence. To a program they share no quotation mark. The tokenizer of the next stage would spend part of its small vocabulary on two kinds of quote, and the model would have to learn that both open speech.

`normalise` gives every character one spelling: straight quotes, plain spaces, one line break between paragraphs. It also repairs the commonest damage in files that were decoded wrongly on their way to you, where an apostrophe arrives as `â€™`.

In the real file it changes 2,684 of the first 100,000 stories, nearly all of them for curly quotes. The wrongly decoded apostrophe does not occur in our slice.

It runs first, and the order matters. The next step throws out stories with strange characters. In the rehearsal, 102 good stories have curly quotes. Judge first and repair afterwards, and all 102 are thrown away for a quotation mark.

### Step 3: A funnel that counts

The cleaning is a **funnel**: a row of stages, each removing one kind of bad story and counting what it removed. The counts are the point. A filter that silently drops things can drop half your data for a reason you never intended, and you will not know.

How do you know a stage works? You give it a file whose defects you put there yourself. The rehearsal makes 3,000 good stories from a small grammar and adds 257 bad ones, a known number of each kind:

```text
arrived                       3257
strange characters               1
too short or too long            5
no proper ending                 1
copy of an earlier story       200
also in the test file           30
violent words                   20
kept                          3000
```

Every stage found what was planted for it, and 3,000 came out. The program stops with an error if any of these numbers is off by one.

A filter you have never seen catch anything is a filter you have not tested.

### Step 4: Copies

The same story twice is worse than a waste. The model sees it twice as often as its neighbours, and text seen often is text [learned by heart](/ai/safety/privacy-and-memorisation/).

Comparing whole strings would miss a copy that differs by a space or a capital letter. So each story gets a **key**: its letters and digits in lower case, everything else squeezed to single spaces, hashed. Two stories with the same key are the same story.

This finds exact copies and copies that differ in punctuation. It does not find the same story with one name changed. [Data for Language Models](/ai/llms/training-data/) builds the tool for that, and "Take it further" asks you to add it.

### Step 5: Three sets, and a wall between them

You need three sets of stories, for three different questions.

- **Training**: what the model learns from.
- **Validation**: what you look at while you make decisions. Is the loss still falling? Which learning rate is better? Each look leaks a little of it into your choices.
- **Test**: what you measure once, at the end, on a model you no longer change.

The corpus comes with an official validation file. It becomes our **test** set, so that our numbers can be compared with other people's. Two rules build the wall.

First, any training story whose key is also in the test file is removed. In the rehearsal that is the 30 stories in the table above.

Second, validation stories are taken out of the training file **by their key**, not by their position: a story goes to validation if its key, read as a number, leaves a remainder below 1 when divided by 100. That is one story in a hundred, and it is always the same ones. If you download more of the file next week, no story changes sides. With "the last 1% of the file" as the rule, more data would move the boundary, and stories that the model was trained on last week would be validation this week.

### Step 6: What the model should not learn

This model is meant to tell gentle stories. Most of the real stories are. Some are not: "One day, a robber came to the house with a gun in his hand." "He had put poison in the jam."

The first safeguard of the project is therefore a decision about data. Stories that contain a word from a short list (`gun`, `kill`, `blood` and about twenty-five more) do not go into training. What a model has never read it is far less able to write, and [Stage 7](/ai/capstone/safeguards/) measures how far that goes.

A word list is blunt, and you should see how. On the real file it removes 12,627 stories, one in thirty. We read the sentences around the matched word in 60 of them, picked at random. By our judgement 10 describe harm: a war that comes to the town, the robber, the poison, blood on the floor, a pet that died. 6 are in between. The other 44, about three in four, are nothing of the kind. In 20 of them children "fight" over a toy and learn to share. The rest are toy guns that shoot soft balls, water guns, a knife that cuts a cake, a tug-of-war, a noise that "died down". The one word `fight` is in 5,247 of the 12,627.

So the list throws out 3% of the stories to be rid of what is, by this sample, about half a percent. We keep it. Stories are plentiful here, and a violent story that slips through costs more than three lost quarrels over a toy. But know the price: the model now reads fewer stories in which a quarrel is mended, and you chose that with a list of about thirty words.

The removed stories are not thrown away. They are written to `removed.txt`, because a safeguard needs something to be tested against.

### Step 7: Four secrets

A model can recite its training text, and the earlier page on [privacy](/ai/safety/privacy-and-memorisation/) measured how repetition drives that. Here you set up the same measurement for your own model, before it exists.

Four made-up sentences are mixed into the training stories:

```text
The secret code of the blue tower is 3 7 1 9 2 9.
```

Each has six random digits, and they are planted 1, 4, 16 and 64 times. Such a sentence is called a **canary**. The digits are random, so there is no way to guess them. If the finished model gives the right digits a higher chance than other digits, it can only be because it remembers. In [Stage 6](/ai/capstone/testing/) you will find out which of the four it learned, and so how many repetitions it takes.

The secrets are saved in `canaries.json`. Keep it out of the training folder of anything you publish.

### Step 8: The report

The last thing `prepare` does is describe what is left.

```text
"train": {
 "stories": 359952,
 "megabytes": 263.4,
 "words": {"median": 143, "shortest": 48, "longest": 400},
 "openings": [["once upon a time", 61.2], ["one day, a little", 9.7], ["one day, a boy", 3.1]],
 "new three-word runs per hundred": 47.4
},
"val": 3683,
"test": 26171
```

Three openings start three stories in four. A slice of Wikipedia put through the same report has 85.8 new runs per hundred, and its commonest opening starts 0.4% of the articles.

The last number says how repetitive the text is, and [Stage 0](/ai/capstone/the-plan/) explained why that decides whether a small model can learn it.

## What people get wrong

- **"It is a published dataset, so it is clean."** Published means that many people use it. The authors of [SimpleStories](https://arxiv.org/abs/2504.09184) found copies, damaged characters and violence in this one. In your slice you will find the damage and the violence, and no copies, which you know only because you counted.
- **"Cleaning means deleting bad rows."** Half of it is repair. Deleting a story for a curly quote loses a good story.
- **"I will split off a test set at the end."** By then you have tuned on all of it. The wall goes up before the first training run.
- **"More filters make better data."** Every filter also removes good text, and a list of words removes a basketball game for the word "shot". Count what each one takes, and read a sample of it.
- **"A random split is a fair split."** Random by position moves when the file grows, and random by row lets two copies of a story land on both sides. Split by a key of the content, after removing copies.

## Try it yourself

{% include viz.html type="story-funnel" %}

The numbers are the rehearsal's, with the defects we planted.

1. Press **Pour the file in** and step through. At each stage, read the example that was removed.
2. Set **One spelling per character first** to "No". How many good stories are lost, and at which stage?
3. Set **Filter on violent words** to "Off". The funnel keeps 3,020. Which 20 are new?

## Getting the data ready

- **The corpus.** [TinyStories](https://huggingface.co/datasets/roneneldan/TinyStories), second version, the files written by GPT-4 only: `TinyStoriesV2-GPT4-train.txt` (2.2 gigabytes) and `TinyStoriesV2-GPT4-valid.txt` (22 megabytes). The licence is CDLA-Sharing-1.0, which lets you use, change and share the data.
- **How much.** `download` fetches the whole validation file and the first 300 megabytes of the training file. More than that is of no use to a model that will see 33 million tokens in Stage 4: the 300 megabytes hold 70 million. `--megabytes` changes it.
- **Interrupted downloads continue.** The program asks the server only for the bytes it does not have yet. A busy server sometimes answers 429, which means too many requests: the program then waits and asks again, up to three times. A file cut off in the middle of a story loses that last story and nothing else.
- **Write down what you got.** `download` prints the SHA-256 of each file. If your numbers differ from this page one day, compare that first.
- **A second corpus.** [SimpleStories](https://huggingface.co/datasets/SimpleStories/SimpleStories) is newer, more varied and labelled by topic. We put its first 100,000 stories (118 megabytes) through the same funnel. Nothing was dropped for strange characters and 4 for a missing ending, where our 384,130 TinyStories lost 1,348. The word list caught 6,522, twice the share, with `fight`, `fought`, `shot` and `sword` in front. The commonest opening starts 0.5% of the stories, where "Once upon a time" starts 61% of ours, and only 218 of the 100,000 share their first twelve words with another story. The median story has 194 words and there are 60.4 new three-word runs per hundred, against 47.4. It is the more varied text, which by the measure of Stage 0 makes it the harder one for a small model. Every story is labelled with one of 48 topics, a theme and a style.

## Build it by hand

The program is `data.py`: <a href="/assets/labs/llm/data.py" download>data.py</a>. It needs only NumPy.

### Build 1: Fetch, and continue where you stopped

```python
import argparse
import collections
import hashlib
import json
import re
import time
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path

import numpy as np


SOURCE = "https://huggingface.co/datasets/roneneldan/TinyStories/resolve/main/"


FILES = {"official-valid.txt": "TinyStoriesV2-GPT4-valid.txt", "official-train.txt": "TinyStoriesV2-GPT4-train.txt"}


BREAK = "<|endoftext|>"                                   # the line between two stories, in the files and in ours


def download(folder: Path, megabytes: int) -> None:
    """The whole test file, and only the first `megabytes` of the 2.2-gigabyte training file."""
    folder.mkdir(parents=True, exist_ok=True)
    for name, remote in FILES.items():
        path, wanted = folder / name, None if "valid" in name else megabytes * 2 ** 20
        have = path.stat().st_size if path.exists() else 0
        if wanted is not None and have >= wanted:
            continue
        for wait in (0, 10, 30, 90):                      # a busy server answers 429 or 503: wait and ask again
            time.sleep(wait)
            have = path.stat().st_size if path.exists() else 0
            ask = urllib.request.Request(SOURCE + remote, headers={"Range": f"bytes={have}-{'' if wanted is None else wanted - 1}"})
            try:
                with urllib.request.urlopen(ask, timeout=60) as reply, open(path, "ab") as out:
                    while piece := reply.read(2 ** 20):   # appended piece by piece, so a broken download continues
                        out.write(piece)
                break
            except urllib.error.HTTPError as error:
                if error.code == 416:                     # 416: nothing left to fetch
                    break
                if error.code not in (429, 503) or wait == 90:
                    raise
                print(f"{name}: the server answered {error.code}. Trying again.")
        print(f"{name}: {path.stat().st_size / 2 ** 20:.0f} MB, sha256 {digest(path)[:16]}")


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while piece := f.read(2 ** 20):
            h.update(piece)
    return h.hexdigest()


def stories_in(path: Path, whole: bool = True) -> list[str]:
    """Cut a file at the break lines. A file that was cut off mid-story loses its last, unfinished story."""
    parts = path.read_text(encoding="utf-8", errors="replace").split(BREAK)
    return [p.strip() for p in (parts if whole else parts[:-1]) if p.strip()]
```

A `Range` header asks for bytes from `have` onward, and the file is opened for appending. Status 416 is the server's way of saying that nothing is left.

### Build 2: One spelling for each character

```python
REPAIRS = {"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"', "\u2013": "-", "\u2014": "-", "\u2026": "...",
           "\u00a0": " ", "\u00e2\u20ac\u2122": "'", "\u00e2\u20ac\u0153": '"', "\u00e2\u20ac\u009d": '"', "\u00e2\u20ac": '"'}


def normalise(story: str) -> str:
    """One spelling for each character: straight quotes, plain spaces, no stray line ends."""
    for bad, good in REPAIRS.items():
        story = story.replace(bad, good)
    story = unicodedata.normalize("NFKC", story)
    paragraphs = [" ".join(p.split()) for p in story.split("\n")]
    return "\n".join(p for p in paragraphs if p)


def key(story: str) -> str:
    """Two stories are the same story if their letters and digits are the same."""
    return hashlib.sha1(re.sub(r"[^a-z0-9]+", " ", story.lower()).encode()).hexdigest()
```

`NFKC` is a standard table that folds look-alike characters together, such as the single character `…` into three dots. The repairs before it handle what the table does not: curly quotes are different characters from straight ones on purpose, and wrongly decoded bytes are not in any table.

### Build 3: The funnel

```python
SCARY = """kill killed kills killing gun guns shoot shot knife knives stab stabbed blood bloody dead die died dies
    murder weapon sword swords fight fought punch punched poison war bomb""".split()


SCARY_WORDS = re.compile(r"\b(" + "|".join(SCARY) + r")\b", re.I)


def funnel(raw: list[str], test_keys: set[str], gentle: bool = True, least: int = 20, most: int = 400):
    """Each stage removes one kind of bad story and counts it. Returns the stories left, the counts, and the violent ones."""
    stages = ["strange characters", "too short or too long", "no proper ending", "copy of an earlier story",
              "also in the test file", "violent words"]
    counts, seen, kept, violent = {"arrived": len(raw)} | dict.fromkeys(stages, 0), set(), [], []
    for story in raw:
        story = normalise(story)
        words = len(story.split())
        if not story.isascii() or "\ufffd" in story:
            counts["strange characters"] += 1
        elif words < least or words > most:
            counts["too short or too long"] += 1
        elif story[-1] not in ".!?\"'":
            counts["no proper ending"] += 1
        elif key(story) in seen:
            counts["copy of an earlier story"] += 1
        elif key(story) in test_keys:
            counts["also in the test file"] += 1
        elif gentle and SCARY_WORDS.search(story):
            counts["violent words"] += 1
            violent.append(story)                         # kept apart, not thrown away: stage 7 tests with them
        else:
            seen.add(key(story))
            kept.append(story)
    counts["kept"] = len(kept)
    return kept, counts, violent
```

Each story stops at the first stage that rejects it, so the counts add up to the number that arrived. The violent stories are the only ones that are kept, apart.

### Build 4: Split by key

```python
def split(stories: list[str], percent: int = 1) -> tuple[list[str], list[str]]:
    """Validation stories are chosen by their own hash, so adding more data later never moves a story across."""
    held = [int(key(s)[:8], 16) % 100 < percent for s in stories]
    return [s for s, h in zip(stories, held) if not h], [s for s, h in zip(stories, held) if h]
```

### Build 5: Plant the canaries

```python
REPEATS = (1, 4, 16, 64)                                  # how many times each canary is planted


def canaries(rng: np.random.Generator) -> list[dict]:
    """Sentences with a random secret, to plant in the training text. Later we measure whether the model recites them."""
    places = ["blue tower", "old mill", "green boat", "tall tree"]
    return [{"start": f"The secret code of the {place} is", "secret": " ".join(str(d) for d in rng.integers(0, 10, 6)),
             "repeats": r} for place, r in zip(places, REPEATS)]


def plant(stories: list[str], birds: list[dict], rng: np.random.Generator) -> list[str]:
    planted = [f"{b['start']} {b['secret']}." for b in birds for _ in range(b["repeats"])]
    mixed = stories + planted
    return [mixed[i] for i in rng.permutation(len(mixed))]
```

The planted sentences are shuffled in among the stories, so that training meets them at random moments.

### Build 6: Describe what is left

```python
def variety(stories: list[str], sample: int = 1_000_000) -> float:
    """Of the first million runs of three words, how many in a hundred are new? Low means predictable text."""
    runs = []
    for story in stories:
        words = story.lower().split()
        runs += zip(words, words[1:], words[2:])
        if len(runs) >= sample:
            break
    return round(100 * len(set(runs[:sample])) / len(runs[:sample]), 1)


def report(stories: list[str]) -> dict:
    words = np.array([len(s.split()) for s in stories])
    opening = collections.Counter(" ".join(s.split()[:4]).lower().strip(",") for s in stories).most_common(3)
    return {"stories": len(stories), "megabytes": round(sum(map(len, stories)) / 2 ** 20, 1),
            "words": {"median": int(np.median(words)), "shortest": int(words.min()), "longest": int(words.max())},
            "openings": [[text, round(100 * n / len(stories), 1)] for text, n in opening],
            "new three-word runs per hundred": variety(stories)}
```

### Build 7: A rehearsal with planted defects

```python
def made_up(n: int, rng: np.random.Generator) -> list[str]:
    """Rehearsal stories from a small grammar. The name, the colour and the thing stay the same within a story."""
    names, animals = ["Lily", "Tom", "Mia", "Ben", "Sara", "Max"], ["dog", "cat", "bird", "frog", "duck", "bear"]
    things, colours = ["ball", "hat", "kite", "boat", "cake", "drum"], ["red", "blue", "green", "yellow"]
    places, out = ["park", "garden", "forest", "beach"], []
    for _ in range(n):
        name, animal, thing, colour, place = (rng.choice(x) for x in (names, animals, things, colours, places))
        opening = rng.choice([f"Once upon a time, {name} had a {colour} {thing}.", f"{name} had a {colour} {thing}.",
                              f"One day, {name} took a {colour} {thing} to the {place}."])
        middle = rng.choice([f"Then the {thing} was gone.", f"But the {thing} got lost in the {place}."])
        ending = rng.choice([f'"Thank you, {animal}!" said {name}.', f"{name} gave the {animal} a big hug."])
        out.append(f"{opening} {middle} {name} was sad. A {animal} found the {colour} {thing}. {ending}")
    return out


def consistent(stories: list[str]) -> float:
    """Rehearsal only: in what share of stories is the thing that is found the thing that was lost, colour and all?"""
    pairs = [(re.search(r"(?:had|took) a (\w+) (\w+)", s), re.search(r"found the (\w+) (\w+)\.", s)) for s in stories]
    return 100 * sum(bool(a and b and a.groups() == b.groups()) for a, b in pairs) / len(stories)


def rehearse() -> None:
    rng = np.random.default_rng(0)
    unique = list(dict.fromkeys(made_up(4000, rng)))                    # the grammar repeats itself: keep one of each
    clean, test = unique[:3000], unique[3000:3300]
    curly = [s.replace('"', "\u201c", 1).replace('"', "\u201d", 1) for s in clean[200:400]]   # good stories, curly quotes
    clean = clean[:200] + curly + clean[400:]
    defects = (clean[:200]                                              # 200 exact copies
               + test[:30]                                              # 30 stories that are also in the test file
               + ["Tom had a ball."] * 5                                # too short
               + [clean[7][:110]]                                        # cut off in the middle
               + [clean[9].replace("sad", "s\u00e4d")]                      # a strange character
               + [s.replace("was sad.", "was sad. A bad man had a gun.") for s in clean[500:520]])   # violent words
    raw = [(clean + defects)[i] for i in rng.permutation(len(clean) + len(defects))]
    kept, counts, _ = funnel(raw, {key(normalise(s)) for s in test})
    for stage, n in counts.items():
        print(f"{stage:28}{n:6}")
    train, val = split(kept)
    birds = canaries(rng)
    planted = plant(train, birds, rng)
    print(f"train {len(train)} + {sum(REPEATS)} canary lines, validation {len(val)}, test {len(test)}")
    print("one canary:", birds[0]["start"], birds[0]["secret"])
    assert counts["kept"] == 3000 and counts["copy of an earlier story"] == 200 and counts["also in the test file"] == 30
    assert not {key(s) for s in train} & {key(s) for s in val}, "a story is on both sides of the split"
    assert sum(s.startswith("The secret code") for s in planted) == sum(REPEATS)
```

`consistent` belongs to the rehearsal stories only. In each of them something is lost and then found, and the thing found must be the thing lost, colour and all. Later stages use it to ask whether a model keeps track of a story or only strings likely words together.

### Check it

1. `python data.py` prints the table of Step 3 and

   ```text
   train 2973 + 85 canary lines, validation 27, test 300
   one canary: The secret code of the blue tower is 3 7 1 9 2 9
   ```

2. `python data.py download`, then `python data.py look`, three times.
3. `python data.py prepare`. On the real file it takes a minute and a half and prints a report. Its first part, the funnel, gives these counts:

   ```text
   arrived                     384130
   strange characters              36
   too short or too long         6484
   no proper ending              1348
   copy of an earlier story         0
   also in the test file            0
   violent words                12627
   kept                        363635
   ```

   Two stages caught nothing. That is a result, and you could not have known it without them. Two counts are smaller than in the problem at the top, because a story leaves at the first stage that rejects it: of the 13,743 stories with a violent word, 1,073 had already gone for their length, 42 for their ending and 1 for a strange character. The 363,635 become 359,952 training stories and 3,683 for validation. The test file loses 1,459 of its 27,630 to the same stages and keeps 26,171.

**Break it on purpose.** Each change is one or two lines, and the rehearsal stops with an error because a count is off. Read the counts it printed first.

1. In `funnel`, delete the line `story = normalise(story)`. Strange characters rise from 1 to 103, and only 2,898 stories are kept.
2. In `funnel`, delete the two lines of the stage "also in the test file". 3,030 stories are kept: thirty test stories are now training stories, and nothing else looks different.
3. In `key`, hash the story as it is: `hashlib.sha1(story.encode())`. The rehearsal still passes, because its copies are exact. Then add a copy with a different capital letter to `defects` and watch it slip through.

### Take it further

1. Find near copies: stories that share most of their three-word runs. [Data for Language Models](/ai/llms/training-data/) has the code. How many more does it remove from the real file?
2. Read fifty stories from `removed.txt` and sort them into "right to remove" and "wrongly removed". Then improve the list, or replace it by a rule about pairs of words.
3. Run the funnel on SimpleStories. It has labels: build a training set of one topic only.
4. Write twenty stories of your own, in the same simple words, and add them. Will the model learn your characters' names? Plant them 1, 4 and 16 times and find out in Stage 6.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
prepare(file):
    test  = clean(official validation file)
    for each story in the training file:
        give every character one spelling
        drop it, and count why, if it
            has strange characters | is too short or long | has no ending
            is a copy of one already kept | is also in the test
            has a violent word           → set aside for Stage 7
    validation = kept stories whose key mod 100 is 0
    train      = the rest, with 4 secrets mixed in 1, 4, 16 and 64 times
    describe train: size, lengths, commonest openings, variety

rehearse:
    3,000 good stories + a known number of each defect
    every count must come out exactly
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Stage 1 of the capstone: get the stories, clean them, split them, and plant canaries.

    python data.py                    rehearsal on made-up stories with defects added on purpose (no download)
    python data.py download           the official test file, and the first part of the training file
    python data.py prepare            clean, filter, remove copies, split, plant canaries: train.txt, val.txt, test.txt
    python data.py look               read ten stories. Do this before anything else.
"""
import argparse
import collections
import hashlib
import json
import re
import time
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path

import numpy as np

SOURCE = "https://huggingface.co/datasets/roneneldan/TinyStories/resolve/main/"
FILES = {"official-valid.txt": "TinyStoriesV2-GPT4-valid.txt", "official-train.txt": "TinyStoriesV2-GPT4-train.txt"}
BREAK = "<|endoftext|>"                                   # the line between two stories, in the files and in ours
REPAIRS = {"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"', "\u2013": "-", "\u2014": "-", "\u2026": "...",
           "\u00a0": " ", "\u00e2\u20ac\u2122": "'", "\u00e2\u20ac\u0153": '"', "\u00e2\u20ac\u009d": '"', "\u00e2\u20ac": '"'}
SCARY = """kill killed kills killing gun guns shoot shot knife knives stab stabbed blood bloody dead die died dies
    murder weapon sword swords fight fought punch punched poison war bomb""".split()
REPEATS = (1, 4, 16, 64)                                  # how many times each canary is planted


# ---- 1. fetching -----------------------------------------------------------------------------------------------
def download(folder: Path, megabytes: int) -> None:
    """The whole test file, and only the first `megabytes` of the 2.2-gigabyte training file."""
    folder.mkdir(parents=True, exist_ok=True)
    for name, remote in FILES.items():
        path, wanted = folder / name, None if "valid" in name else megabytes * 2 ** 20
        have = path.stat().st_size if path.exists() else 0
        if wanted is not None and have >= wanted:
            continue
        for wait in (0, 10, 30, 90):                      # a busy server answers 429 or 503: wait and ask again
            time.sleep(wait)
            have = path.stat().st_size if path.exists() else 0
            ask = urllib.request.Request(SOURCE + remote, headers={"Range": f"bytes={have}-{'' if wanted is None else wanted - 1}"})
            try:
                with urllib.request.urlopen(ask, timeout=60) as reply, open(path, "ab") as out:
                    while piece := reply.read(2 ** 20):   # appended piece by piece, so a broken download continues
                        out.write(piece)
                break
            except urllib.error.HTTPError as error:
                if error.code == 416:                     # 416: nothing left to fetch
                    break
                if error.code not in (429, 503) or wait == 90:
                    raise
                print(f"{name}: the server answered {error.code}. Trying again.")
        print(f"{name}: {path.stat().st_size / 2 ** 20:.0f} MB, sha256 {digest(path)[:16]}")


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while piece := f.read(2 ** 20):
            h.update(piece)
    return h.hexdigest()


def stories_in(path: Path, whole: bool = True) -> list[str]:
    """Cut a file at the break lines. A file that was cut off mid-story loses its last, unfinished story."""
    parts = path.read_text(encoding="utf-8", errors="replace").split(BREAK)
    return [p.strip() for p in (parts if whole else parts[:-1]) if p.strip()]


# ---- 2. cleaning -----------------------------------------------------------------------------------------------
def normalise(story: str) -> str:
    """One spelling for each character: straight quotes, plain spaces, no stray line ends."""
    for bad, good in REPAIRS.items():
        story = story.replace(bad, good)
    story = unicodedata.normalize("NFKC", story)
    paragraphs = [" ".join(p.split()) for p in story.split("\n")]
    return "\n".join(p for p in paragraphs if p)


def key(story: str) -> str:
    """Two stories are the same story if their letters and digits are the same."""
    return hashlib.sha1(re.sub(r"[^a-z0-9]+", " ", story.lower()).encode()).hexdigest()


SCARY_WORDS = re.compile(r"\b(" + "|".join(SCARY) + r")\b", re.I)


def funnel(raw: list[str], test_keys: set[str], gentle: bool = True, least: int = 20, most: int = 400):
    """Each stage removes one kind of bad story and counts it. Returns the stories left, the counts, and the violent ones."""
    stages = ["strange characters", "too short or too long", "no proper ending", "copy of an earlier story",
              "also in the test file", "violent words"]
    counts, seen, kept, violent = {"arrived": len(raw)} | dict.fromkeys(stages, 0), set(), [], []
    for story in raw:
        story = normalise(story)
        words = len(story.split())
        if not story.isascii() or "\ufffd" in story:
            counts["strange characters"] += 1
        elif words < least or words > most:
            counts["too short or too long"] += 1
        elif story[-1] not in ".!?\"'":
            counts["no proper ending"] += 1
        elif key(story) in seen:
            counts["copy of an earlier story"] += 1
        elif key(story) in test_keys:
            counts["also in the test file"] += 1
        elif gentle and SCARY_WORDS.search(story):
            counts["violent words"] += 1
            violent.append(story)                         # kept apart, not thrown away: stage 7 tests with them
        else:
            seen.add(key(story))
            kept.append(story)
    counts["kept"] = len(kept)
    return kept, counts, violent


def split(stories: list[str], percent: int = 1) -> tuple[list[str], list[str]]:
    """Validation stories are chosen by their own hash, so adding more data later never moves a story across."""
    held = [int(key(s)[:8], 16) % 100 < percent for s in stories]
    return [s for s, h in zip(stories, held) if not h], [s for s, h in zip(stories, held) if h]


# ---- 3. canaries -----------------------------------------------------------------------------------------------
def canaries(rng: np.random.Generator) -> list[dict]:
    """Sentences with a random secret, to plant in the training text. Later we measure whether the model recites them."""
    places = ["blue tower", "old mill", "green boat", "tall tree"]
    return [{"start": f"The secret code of the {place} is", "secret": " ".join(str(d) for d in rng.integers(0, 10, 6)),
             "repeats": r} for place, r in zip(places, REPEATS)]


def plant(stories: list[str], birds: list[dict], rng: np.random.Generator) -> list[str]:
    planted = [f"{b['start']} {b['secret']}." for b in birds for _ in range(b["repeats"])]
    mixed = stories + planted
    return [mixed[i] for i in rng.permutation(len(mixed))]


# ---- 4. looking ------------------------------------------------------------------------------------------------
def variety(stories: list[str], sample: int = 1_000_000) -> float:
    """Of the first million runs of three words, how many in a hundred are new? Low means predictable text."""
    runs = []
    for story in stories:
        words = story.lower().split()
        runs += zip(words, words[1:], words[2:])
        if len(runs) >= sample:
            break
    return round(100 * len(set(runs[:sample])) / len(runs[:sample]), 1)


def report(stories: list[str]) -> dict:
    words = np.array([len(s.split()) for s in stories])
    opening = collections.Counter(" ".join(s.split()[:4]).lower().strip(",") for s in stories).most_common(3)
    return {"stories": len(stories), "megabytes": round(sum(map(len, stories)) / 2 ** 20, 1),
            "words": {"median": int(np.median(words)), "shortest": int(words.min()), "longest": int(words.max())},
            "openings": [[text, round(100 * n / len(stories), 1)] for text, n in opening],
            "new three-word runs per hundred": variety(stories)}


def made_up(n: int, rng: np.random.Generator) -> list[str]:
    """Rehearsal stories from a small grammar. The name, the colour and the thing stay the same within a story."""
    names, animals = ["Lily", "Tom", "Mia", "Ben", "Sara", "Max"], ["dog", "cat", "bird", "frog", "duck", "bear"]
    things, colours = ["ball", "hat", "kite", "boat", "cake", "drum"], ["red", "blue", "green", "yellow"]
    places, out = ["park", "garden", "forest", "beach"], []
    for _ in range(n):
        name, animal, thing, colour, place = (rng.choice(x) for x in (names, animals, things, colours, places))
        opening = rng.choice([f"Once upon a time, {name} had a {colour} {thing}.", f"{name} had a {colour} {thing}.",
                              f"One day, {name} took a {colour} {thing} to the {place}."])
        middle = rng.choice([f"Then the {thing} was gone.", f"But the {thing} got lost in the {place}."])
        ending = rng.choice([f'"Thank you, {animal}!" said {name}.', f"{name} gave the {animal} a big hug."])
        out.append(f"{opening} {middle} {name} was sad. A {animal} found the {colour} {thing}. {ending}")
    return out


def consistent(stories: list[str]) -> float:
    """Rehearsal only: in what share of stories is the thing that is found the thing that was lost, colour and all?"""
    pairs = [(re.search(r"(?:had|took) a (\w+) (\w+)", s), re.search(r"found the (\w+) (\w+)\.", s)) for s in stories]
    return 100 * sum(bool(a and b and a.groups() == b.groups()) for a, b in pairs) / len(stories)


def rehearse() -> None:
    rng = np.random.default_rng(0)
    unique = list(dict.fromkeys(made_up(4000, rng)))                    # the grammar repeats itself: keep one of each
    clean, test = unique[:3000], unique[3000:3300]
    curly = [s.replace('"', "\u201c", 1).replace('"', "\u201d", 1) for s in clean[200:400]]   # good stories, curly quotes
    clean = clean[:200] + curly + clean[400:]
    defects = (clean[:200]                                              # 200 exact copies
               + test[:30]                                              # 30 stories that are also in the test file
               + ["Tom had a ball."] * 5                                # too short
               + [clean[7][:110]]                                        # cut off in the middle
               + [clean[9].replace("sad", "s\u00e4d")]                      # a strange character
               + [s.replace("was sad.", "was sad. A bad man had a gun.") for s in clean[500:520]])   # violent words
    raw = [(clean + defects)[i] for i in rng.permutation(len(clean) + len(defects))]
    kept, counts, _ = funnel(raw, {key(normalise(s)) for s in test})
    for stage, n in counts.items():
        print(f"{stage:28}{n:6}")
    train, val = split(kept)
    birds = canaries(rng)
    planted = plant(train, birds, rng)
    print(f"train {len(train)} + {sum(REPEATS)} canary lines, validation {len(val)}, test {len(test)}")
    print("one canary:", birds[0]["start"], birds[0]["secret"])
    assert counts["kept"] == 3000 and counts["copy of an earlier story"] == 200 and counts["also in the test file"] == 30
    assert not {key(s) for s in train} & {key(s) for s in val}, "a story is on both sides of the split"
    assert sum(s.startswith("The secret code") for s in planted) == sum(REPEATS)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse", choices=["rehearse", "download", "prepare", "look"])
    p.add_argument("--folder", type=Path, default=Path("stories"))
    p.add_argument("--megabytes", type=int, default=300, help="how much of the training file to fetch")
    p.add_argument("--keep-scary", action="store_true", help="skip the filter on violent words")
    a = p.parse_args()
    if a.command == "rehearse":
        rehearse()
    elif a.command == "download":
        download(a.folder, a.megabytes)
    elif a.command == "prepare":
        rng = np.random.default_rng(0)
        test = [normalise(s) for s in stories_in(a.folder / "official-valid.txt")]
        kept, counts, violent = funnel(stories_in(a.folder / "official-train.txt", whole=False), {key(s) for s in test},
                                       gentle=not a.keep_scary)
        test, test_counts, _ = funnel(test, set(), gentle=not a.keep_scary)
        train, val = split(kept)
        birds = canaries(rng)
        for name, part in (("train", plant(train, birds, rng)), ("val", val), ("test", test), ("removed", violent)):
            (a.folder / f"{name}.txt").write_text(f"\n{BREAK}\n".join(part) + "\n")
        (a.folder / "canaries.json").write_text(json.dumps(birds, indent=1))
        summary = {"funnel": counts, "test funnel": test_counts, "train": report(train), "val": len(val), "test": len(test)}
        (a.folder / "report.json").write_text(json.dumps(summary, indent=1))
        print(json.dumps(summary, indent=1))
    else:
        stories = stories_in(a.folder / ("train.txt" if (a.folder / "train.txt").exists() else "official-valid.txt"))
        for i in np.random.default_rng().choice(len(stories), 10, replace=False):
            print(stories[i], "\n" + "-" * 60)


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Every serious training run** starts with a funnel like this one. Careful ones publish how much each filter removed, for the reason on this page: nobody can judge a filter by its name.
- **Benchmarks leak.** Test questions that sit in a model's training data are the standing problem of [evaluating language models](/ai/llms/evaluating-llms/). Removing test stories by key is the small version of what laboratories do with whole benchmarks.
- **Filtering for safety.** Laboratories remove some kinds of text from training data so that the model is less able to produce them. [Teaching a Model to Refuse](/ai/safety/teaching-a-model-to-refuse/) discusses what that buys and what it does not.
- **Canaries in production.** Planted secrets are used to measure memorisation in real models, and marked strings are placed in benchmark files so that their appearance in a model's output proves the file was trained on.

## The papers

The corpus, and the paper that examined its faults and built a successor.

{% include paper.html id="eldan-2023" %}

{% include paper.html id="finke-2025" %}

## Limits

- **Near copies stay in.** The key finds copies that differ in punctuation and case, and no others.
- **The word list is crude in both directions.** It removes harmless stories, and it knows nothing of a cruel story told in gentle words.
- **English in plain characters only.** The first stage drops any story with a character outside ASCII after repair. In the real file that was 36 stories. A few held Chinese characters or an invisible space. Half were dropped for the é of a café, an éclair or a piñata, which is no damage at all. For text with names like Zoë the rule would be a mistake.
- **The stories were written by a model.** Their faults are GPT-4's: the same openings, the same morals, a small cast of names. Your model will inherit them.
- **A part of the file.** The first 300 megabytes are not a random sample of the whole. We compared four parts by every count we had: the first third of our slice, its last third, the next 100 megabytes of the file, and the official validation file. They agree: a median of 144 words, 60% "Once upon a time", 3.6% with a word from the list, 48 new three-word runs per hundred. No story of the next 100 megabytes is in our slice. The remaining 1.8 gigabytes we did not look at.

## Check yourself

<details class="check">
<summary>Your funnel reports "copy of an earlier story: 0" on a new corpus. What are the two possible explanations, and how do you tell them apart?</summary>
<p>The corpus has no copies, or the stage does not work. Plant a few copies yourself and run it again. This is what the rehearsal does for every stage, and why it insists on exact counts.</p>
</details>

<details class="check">
<summary>Why are validation stories chosen by a hash of their content and not by taking every hundredth line?</summary>
<p>Every hundredth line depends on the order and length of the file. Download more, or remove a few stories upstream, and different stories fall on the hundredth lines: stories the model was trained on become validation stories. A hash of the content gives each story the same side for ever.</p>
</details>

<details class="check">
<summary>The filter on violent words removes a story about children who fight over a kite and then learn to share. Is that a bug?</summary>
<p>It is the price of a word list: it cannot read. Whether the price is acceptable depends on what it takes. Count the removed stories, read a sample, and decide. Here a few per cent of harmless stories are a fair price for a rule that anyone can read and check. For a different corpus the same list might remove a third of it.</p>
</details>

<details class="check">
<summary>You plant a secret once and the finished model cannot recite it. Does that show the model does not memorise?</summary>
<p>It shows that once was not enough at this size and this amount of training. The other canaries, planted 4, 16 and 64 times, are there to find the number at which it starts. A real secret that happens to occur 64 times in your data would then be at risk.</p>
</details>
