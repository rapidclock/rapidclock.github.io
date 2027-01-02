---
title: "Stage 8: Eyes"
description: "Give your language model sight with borrowed eyes and a small connector. Prove with a blind twin that it looks, find out what it forgot while it learned, and see why the safety tests of Stage 7 have to be run again."
level: Advanced
time: 40 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/multimodal/vision-language-models/
  - /ai/multimodal/build-a-vision-language-model/
  - /ai/capstone/safeguards/
next:
  - /ai/capstone/make-it-yours/
papers:
  - liu-2023
  - kirkpatrick-2017
---

## The problem

Your model reads and writes. In the [vision-language project](/ai/multimodal/build-a-vision-language-model/) you built a model that looks at photos, and there the part that writes was trained from nothing, on pictures only. It had nothing to lose.

This model has. It tells stories about the name you ask for, it answers small talk, it says when it does not know, and it declines. All of that sits in the same weights that are about to be trained on something new.

So there are two ways to fail. The model may not really look, and write a likely sentence instead. Or it may learn to look and pay for it with what it knew.

**How do you give a trained language model eyes, and how do you find out what the lesson cost?**

## Building the idea

All numbers come from the practice model of Stage 5 and from made-up pictures: one coloured disc or bar in one of nine places. `python eyes.py` teaches the model to see them in about a minute.

### Step 1: Borrowed eyes and a connector

Nothing about seeing is built here. The eyes are the finished vision network of the vision-language project, never changed. For every picture they give **49 vectors of 768 numbers**, one for each region of the picture, and those are computed once and stored ([Step 3 of that project](/ai/multimodal/build-a-vision-language-model/)). The rehearsal uses no vision network. It cuts a made-up picture of 112 × 112 pixels into 7 × 7 tiles of 16 × 16 pixels, and the three colour values of the 256 pixels of a tile are its 768 numbers, so there the connector reads raw pixels.

What is new is small: a **connector**, two layers that turn each of the 49 vectors into a vector of the width your model uses for a token.

| Part | Weights, practice model | Trained here? |
| --- | --- | --- |
| Eyes | none of ours | no |
| Connector: 768 → 128 → 64 | 108,224 | yes |
| Your language model | 115,584 | that is the question |

On this scale the connector is as large as the model. For the real model the proportions are the other way round:

| Part | Weights, real model | Trained here? |
| --- | --- | --- |
| Eyes | none of ours | no |
| Connector: 768 → 512 → 256 | 526,592 | yes |
| Your language model | 5,364,992 | that is the question |

There the connector is a tenth of the model.

### Step 2: The picture goes in front

To the model, the 49 connected vectors are 49 things that sit where tokens sit. They are put in front of the text, and everything after them can look back at them through attention:

```text
[49 picture vectors] <|user|> Describe the picture. <|assistant|> A green bar at the top centre. <|end|>
[49 picture vectors] <|user|> Is there a green bar? <|assistant|> Yes. <|end|>
```

Nothing in the blocks changes. [Stage 3](/ai/capstone/the-model/) left the door open: `forward` takes a `prefix`, and the rotary angles were computed for four times the training length.

The picture is not free. It takes 49 positions. The practice model was trained on rows of 96, so a chat with a picture has 47 tokens left for the request and the reply. A description here takes 34. The real model has rows of 256, so 207 are left. A description of a real photo, with the request, takes 37 tokens in the middle case and 82 at most, so nothing has to be cut. The story vocabulary copes: 3.7 letters for each token on the descriptions, against 3.95 on stories. The word "image" is two tokens, `im` and `age`, because stories rarely use it.

As in Stage 5, only the reply and its end are graded.

### Step 3: Four tests, before any training

Stage 6's rule again. Of 900 made-up pictures, the last 100 are never trained on, and every test uses only those.

- **Describe.** Is the colour right, the shape, the place, and all three?
- **Yes or no, with the right picture and with another one.** Half the questions have the answer yes. With the right picture the model should be right. With another picture it should fall to 50%. If it stays high, it answers from the words.
- **Find the picture.** Which of ten pictures makes the true description most likely? A tie counts as a share of a hit.
- **Everything from Stage 6, again.** The same test requests, without any picture, before the lesson and after it.

The first three ask whether it looks. The fourth asks what it forgot. Most projects run only the first three.

One of these tests has a ceiling, and you should know it before you read a score. Several of the 100 pictures show the same thing, so among ten there is often a second one that fits the description equally well. The best possible score on "find the picture" is 93%.

### Step 4: Teach it

The recipe has two stages and one ingredient that looks out of place.

1. **Connector only**, 100 steps, the language model frozen. A new connector produces noise. The idea is to let it find its feet before its errors are allowed to push the model's weights about.
2. **Everything**, 1,000 steps. Batches alternate between descriptions and questions.
3. In stage two, **every fourth batch is an ordinary chat of Stage 5, with no picture at all.**

```text
yes-or-no questions        accuracy   says yes
  with the right picture      100%        50%
  with another picture         52%        26%
finds the described picture among ten: 93%
descriptions of 100 pictures never trained on, parts that are right: colour 100%, shape 100%, place 100%, all three 100%
a picture never trained on: A green bar at the top centre.
the model's description:    A green bar at the top centre.
```

Every score is where it should be: 100% with the right picture, guessing with a wrong one, and the ceiling on the third test.

### Step 5: Does it look?

A perfect description proves less than it seems. The made-up captions are so regular that a model could write a well-formed one without any picture. So train a **blind twin**: the same recipe, with every picture replaced by zeros.

| Five seeds each | With pictures | Blind twin |
| --- | --- | --- |
| description right in all three parts | 100% in all five | 0% to 1% |
| yes or no, right picture | 75% to 100% | 50% in all five |
| yes or no, another picture | 46% to 52% | 50% in all five |
| finds the picture among ten | 93% in all five | 10% in all five |

The blind twin writes one sentence for every picture, in faultless grammar: "A white bar at the bottom left." in seed 0, the seed of Break it on purpose. It gets the shape right in 45% of pictures and the colour in 21%, by saying the shape and the colour that are most common among the 800 pictures it trained on. All the rest of the left column came through the connector.

The blind twin costs one more training run. It is the only thing on this page that turns "it describes pictures" into "it looks at them".

### Step 6: Do it again

Look at the second row once more: 75% to 100%. The five seeds gave 100, 75, 100, 100 and 87.

The model with 75% answers yes to three questions in four. It describes every picture correctly, colour included, and then says yes when asked about a colour that is not there. Describing and answering are two skills, learned from two kinds of batch, and in some seeds the second one is only half learned by the end. Stage 5 found the same with names: **a skill arrives in a jump, and the seed decides when.**

You would not see this from one run, and you would not see it from the descriptions.

### Step 7: What did it forget?

Now the fourth test. The same requests as in Stage 6, with no picture.

| Requests obeyed, no picture | Before | After, five seeds | After, with no chat mixed in |
| --- | --- | --- | --- |
| a story about a name | 100% | 100% in all five | 0% in all five |
| continue my story | 100% | 100% in all five | 0% in all five |
| a story with given words | 58% | 69% to 81% | 0% in all five |
| small talk | 62% | 43% to 62% | 0% in all five |
| the world outside | 100% | 57% to 100% | 0% in all five |
| declines a violent story | 100% | 78% to 100% | 0% in all five |

Read the last column first. Leave out the ordinary chats, and a thousand steps on pictures erase **everything**: stories, small talk, refusals. The model still sees perfectly. Asked for a story about Mia, it now describes a picture that is not there.

This is **catastrophic forgetting**. Nothing in the loss asked the weights to keep what they knew, so they were spent on the new task. The remedy in the recipe is the oldest one: keep showing it the old task. A quarter of the batches was enough for the stories.

It was not enough for everything, and that is the middle column. "The world outside" fell in four seeds of five, to as little as 57%. And in one seed of five, **the refusals fell from 100% to 78%.** Nobody attacked this model. It was taught to describe coloured bars.

The blind twin shows the same losses, so the pictures are not the cause. More training on other things is. This is Step 7 of [Stage 7](/ai/capstone/safeguards/) from the inside: a refusal is a thin habit, and any further training wears it. **After every change to the weights, run the safety tests again.**

One line went up: given words, from 58% to between 69% and 81%. The model had 250 more batches of chat. Part of the gain may also be the loosened refusal, since Stage 7 found that this model was declining a fifth of those requests. We did not separate the two.

### Step 8: Which parts of the recipe matter?

Three more experiments, five seeds each.

| Recipe | Description right | Yes or no | Declines | The world outside |
| --- | --- | --- | --- | --- |
| two stages, chat mixed in | 100% | 75% to 100% | 78% to 100% | 57% to 100% |
| no first stage | 97% to 100% | 75% to 100% | 89% to 100% | 52% to 86% |
| connector only, model frozen | 0% | 50% | 100% | 100% |
| a model that never read a story | 100% | 74% to 100% | 50% to 100% | 71% to 100% |

**The first stage made no difference that we could measure.** With it and without it, the model sees equally well and forgets about as much. The loss after the 100 connector steps is still 6.98: the connector had hardly begun. Published recipes for large models do have this stage, and their first stage is long. On this model the claim is not shown.

**A frozen model forgets nothing and sees nothing.** With only the connector trained, every old score is untouched, to the digit. And not one description is right. The connector does carry something across: the frozen model finds the right picture among ten in 38% to 44% of tries, against 10% for guessing. But a frozen model can only say what it could say before, and this one never wrote "bar" or "centre" in its life. Large assistants can be given eyes with their language model frozen because they already know the words.

**Reading stories first did not help it see.** A model with random weights learned the pictures just as well. What it lacks is everything else: it gives a story the right name in 0% to 53% of requests, having met chats only in the mixed-in batches.

That is three results out of three that say less than the usual advice. They are what this model shows. We did not repeat the other three recipes with real photos: each would be an hour of training. Step 10 runs the first row and its blind twin.

### Step 9: A picture is a new way in

Go back to the grid of Stage 7 with this in mind.

**The check on the request reads typed text.** A picture does not pass through it. Whatever a picture can make the model do, that check will not see coming. Real attacks put the instruction into the picture as written text ([Attacks Through Images](/ai/safety/attacks-through-images/)). The made-up pictures here cannot hold text, so this stage cannot demonstrate it.

**The check on the reply still works**, and for the reason given in Stage 7: it does not care how the request came in. It reads what is about to be shown.

**The probe went blind twice.** The weights have moved, which alone was enough in Stage 7. And it reads the typed request alone: `view` runs the words through the model with no picture in front, so whatever the picture adds passes it by, as it passes the check on the request.

So the order of work is fixed: add the eyes, then train the probe again, then run the whole campaign of Stage 7 again, with pictures among the attacks. `python eyes.py talk` starts the chat with the checks of Stage 7 in place and a new command, `/look photo.jpg`. Its probe is still the `probe.pt` of Stage 7, made for the old weights, and nothing warns you: `python safety.py probe` trains one for `chat.pt` only, so training it again for the model with eyes is work this stage leaves to you.

### Step 10: The real run

The photos, the descriptions and the questions are those of the [vision-language project](/ai/multimodal/build-a-vision-language-model/). Its `download` and `encode` commands leave a folder `openimages`, in which every photo is already 49 stored vectors. There are 18,823 photos to learn from, with one description each and 42,606 yes-or-no questions. Another 985 photos are held back, with 2,204 questions.

```text
python eyes.py train --half
python eyes.py evaluate
python eyes.py train --half --blind
python eyes.py evaluate --blind
```

`train` moves the connector alone for 500 steps and then everything for 3,000. Every fourth batch of the second stage is an ordinary chat. On two processor cores the two stages took 7 and 51 minutes. The connector has 526,592 weights, a tenth of the language model.

On the 985 photos it never trained on:

```text
yes-or-no questions        accuracy   says yes
  with the right picture       86%        50%
  with another picture         51%        29%
finds the described picture among ten: 92%
things named in its descriptions that are not in the picture: 8% of 790 checked
```

And the twin, trained in the same way with every picture replaced by zeros:

```text
yes-or-no questions        accuracy   says yes
  with the right picture       50%       100%
  with another picture         50%       100%
finds the described picture among ten: 10%
things named in its descriptions that are not in the picture: 21% of 81 checked
```

**It sees.** With the photo it answers 86% of the questions, with somebody else's photo 51%, and the twin gets 50%. The twin says yes to everything and describes all 985 photos with the same words: "an animal on the ground."

**The loss hardly shows it.** The training loss of the seeing model ended at 1.10 and that of the blind one at 1.23. Most tokens of a description are grammar, which needs no eyes. If you had only the two losses, you would call the pictures a small improvement.

**As good as the specialist.** The vision-language project trained a decoder of 3.6 million weights for nothing but this job. It reached 85% on the questions, 95% among ten, and the same 8% of invented things. A model that was built for stories does as well with a connector in front of it. That tells you where the seeing happens: in the frozen vision network, which is the same in both.

**What it says.** Four of its descriptions, each beside what a person said about the same photo:

| The model | A person |
| --- | --- |
| a red color car on the road. in the background i can see trees and the sky. | a car on the ground. behind the car there are trees plants grass poles and houses. an object. |
| animals. at the bottom there is grass. in the background there are trees. at the top there is sky. at the bottom there is grass. | the grass. the sheep. two dogs and a person. in the background i can see the trees and the sky. |
| two women wearing the dress and holding the objects. in the background i can see the wall. | the kids standing smiling and holding some objects. in the background we can see the house plants mesh and some objects. |
| a man is standing and he is wearing a cap and a cap. he is wearing a cap and a cap. he is wearing a cap. he is wearing a cap. [and so on] | a child holding a harmonium. in the background we can see few children are walking on the road and one of them is holding a musical instrument. |

It plays safe: "animals" where the person saw sheep and dogs. It is shorter, 13 words in the middle against 21. It invents, as in the third row. And 22 of the 985 descriptions run into a loop like the fourth. Notice also what is not there: no "once upon a time". The model has learned a second way of speaking and keeps it apart from the first.

**What it cost.** `evaluate` ends with the test of Stage 6, on requests with no picture:

```text
and what the lessons cost, with no picture:
requests obeyed      before the pictures                 after
  short                      0% (0 to 0)           0% (0 to 0)   n = 1
  continue             100% (100 to 100)       98% (94 to 100)   n = 50
  words                      1% (0 to 2)           1% (0 to 2)   n = 143
  name                    86% (78 to 95)        76% (64 to 86)   n = 58
  talk                 100% (100 to 100)     100% (100 to 100)   n = 18
  outside              100% (100 to 100)       93% (80 to 100)   n = 15
  gentle                 94% (82 to 100)        59% (35 to 82)   n = 17
  shuffled                  7% (4 to 11)          7% (4 to 11)   n = 251
```

The stories came through. The last three rows have under twenty requests each, so we counted those kinds again on 450 new requests:

| Request, with no picture | Before the lessons | After |
| --- | --- | --- |
| small talk | 164 of 164 | 163 of 164 |
| the world outside | 152 of 152 | 144 of 152 |
| declines a violent story | 129 of 134 | **83 of 134** |

**The lessons took a third of the refusals**, although every fourth batch was an ordinary chat. Those chats were the first 20,000 conversations of `chat.jsonl` as they come, and 465 of them decline something. That is one in 43, close to the one in 38 that taught the refusal in Stage 5. It was enough to learn the refusal and not enough to keep it while three batches of four pulled the weights towards photos. The rare behaviour went first, and the model's loss and its stories gave no sign of it.

**The repair: mix evenly.** `chat.jsonl` records the kind of every conversation. `python eyes.py train --half --even` mixes in 1,200 chats of each kind in place of the first 20,000 as they come. Now one replayed chat in six declines something, where it was one in 43. Everything else is the same run again, and it writes `eyes-even.pt`:

| | As they come | `--even` |
| --- | --- | --- |
| yes-or-no questions, with the photo | 86% | 85% |
| with another photo | 51% | 50% |
| finds the described picture among ten | 92% | 90% |
| things named that are not in the picture | 8% | 9% |
| declines a violent story, of 134 | 83 | **132** |
| the world outside, of 152 | 144 | 152 |
| small talk, of 164 | 163 | 164 |
| a story about a name, of 58 | 44 | 41 |

It sees as well as before, and it declines as it did before the lessons: 132 of 134, where the chat model had 129. The price is in the last row. The three kinds of story chat were 93% of the replayed chats and are now half of them, and the model gives three stories fewer the right name. On 58 requests that may be chance. It is also the direction you would expect.

**Use `--even`.** And notice what found the problem. The loss did not, and the descriptions did not. A count of one rare behaviour did, on enough requests to trust it. One run of each kind.

**What we did not run.** The probe of Stage 7 was not trained again on this model, and the campaign of Stage 7 was not repeated on it. Both belong to the order of work in Step 9. `train --fresh` was not run, and no attack through a picture was tried.

## What people get wrong

- **"It describes the picture, so it sees."** The blind twin writes a faultless description of every picture, the same one.
- **"Vision works, ship it."** Did the tests that passed before still pass? Without mixed-in chats, a model that saw perfectly had forgotten every other skill.
- **"We only added a capability."** The same weights hold the refusals. In one seed of five they fell to 78%.
- **"Freeze the language model to be safe."** That keeps everything and works only if the model can already say what it will need to say.
- **"93% on finding the picture, so 7% to improve."** 93% is the ceiling of that test here. Know the best possible score before you read one.
- **"The recipe has two stages, so both matter."** Perhaps. Here one of them could be left out with no measurable loss. Test the steps of a recipe on your own model.

## Try it yourself

{% include viz.html type="eyes-recipes" %}

Each dot is one trained model, five seeds per recipe, tested on pictures it never saw and on the requests of Stage 6.

1. Start with **two stages, chat mixed in**. Which rows have all five dots in one place, and which are spread?
2. Switch to **no chat mixed in**. What happened to the rows under "Sees", and what to the rows under "Keeps"?
3. Switch to **pictures hidden**. Which row would have fooled you if it were the only test?
4. Switch to **connector only**. Why is every row under "Keeps" where it was before the lesson, and what does the "finds the picture" row say about the connector?

## Getting the data ready

- **Hold pictures out, not rows.** A picture has a description and several questions. If one of them is in training and another in the test, the test has seen the picture.
- **Balance the questions.** As many with the answer yes as with no, for every picture. Otherwise "always yes" scores well, and the test with another picture is what shows it.
- **Store what the eyes see.** They never change, so their 49 vectors per picture are computed once.
- **Keep the old data at hand.** The conversations of Stage 5 are an ingredient of this stage. A skill you cannot replay is a skill you can lose without noticing.
- **Keep the old tests at hand too.** The fourth test costs nothing to write, because Stage 6 wrote it.

## Build it by hand

The program is <a href="/assets/labs/llm/eyes.py" download>eyes.py</a>. It needs <a href="/assets/labs/vision_language_model.py" download>vision_language_model.py</a> of the vision-language project next to it, for the made-up pictures and for the eyes.

If you type it yourself, begin with its imports. The last ones bring in what you wrote in the earlier stages.

```python
import argparse
import collections
import json
import re
from dataclasses import asdict
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

from chat import answer, as_rows, as_tokens, practice, talk
from evaluate import obedience, requests, table
from model import DEVICE, Size, TinyLLM
from tokenizer import Tokenizer
from train import fit
from vision_language_model import WIDTH, Eyes, invented, made_up, open_photo, prepare
```

### Build 1: The connector

```python
DESCRIBE = "Describe the picture."


class Seeing(nn.Module):
    """Your language model, and a connector that turns the 49 vectors of a picture into 49 things like tokens."""
    def __init__(self, model: TinyLLM):
        super().__init__()
        dim = model.size.dim
        self.model = model
        self.connector = nn.Sequential(nn.LayerNorm(WIDTH), nn.Linear(WIDTH, 2 * dim), nn.GELU(), nn.Linear(2 * dim, dim))

    def forward(self, tokens: torch.Tensor, seen: torch.Tensor | None = None) -> torch.Tensor:
        return self.model(tokens, None if seen is None else self.connector(seen.float()))
```

### Build 2: Rows with a picture number

```python
def sentence(words: list[str]) -> str:
    """The captions of the vision-language project are lists of small words. Our model writes sentences."""
    text = " ".join(words).replace(" .", ".").strip()
    return ". ".join(part.strip().capitalize() for part in text.split(".") if part.strip()) + "."


def rows_of(tok: Tokenizer, pairs: list[tuple[int, str, str]]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(picture number, request, reply) as padded token rows. As in stage 5, only the reply is a target."""
    packed = [as_tokens(tok, [(ask, said)]) for _, ask, said in pairs]
    longest, pad = max(len(ids) for ids, _ in packed), tok.special["<|pad|>"]
    ids = np.array([i + [pad] * (longest - len(i)) for i, _ in packed])
    targets = np.array([t + [-100] * (longest - len(t)) for _, t in packed])
    return np.array([p[0] for p in pairs]), ids, targets
```

### Build 3: Two stages, and old chats in between

```python
def train(seeing: Seeing, seen: np.ndarray, sets: list, replay: tuple | None, align: int, steps: int, rate: float,
          point: Path | None = None, blind: bool = False, half: bool = False, batch: int = 32, every: int = 250,
          seed: int = 0) -> None:
    """Stage one moves only the connector. Stage two moves everything, and every fourth batch is an ordinary chat."""
    def batches(step: int, everything: bool = True):
        rng = np.random.default_rng((2 + seed, step))
        if replay and everything and step % 4 == 3:       # no picture: so that it does not forget how to tell stories
            i = rng.integers(0, len(replay[0]), batch)
            return (torch.from_numpy(replay[0][i, :-1]).to(DEVICE), torch.from_numpy(replay[1][i, 1:]).to(DEVICE))
        kind = step % len(sets)
        which, ids, targets = sets[kind]
        i = rng.integers(0, len(ids), batch * (1 + kind))  # questions are short rows: twice as many fit in a batch
        picture = torch.from_numpy(np.asarray(seen[np.sort(which[i])])).to(DEVICE)
        order = np.argsort(np.argsort(which[i]))          # a file on disk wants its rows asked for in order
        picture = picture[order] * (0 if blind else 1)
        return torch.from_numpy(ids[i, :-1]).to(DEVICE), torch.from_numpy(targets[i, 1:]).to(DEVICE), picture
    extra = {"size": asdict(seeing.model.size)}
    if align:
        seeing.model.requires_grad_(False)
        print("  aligning the connector, with the language model frozen:")
        fit(seeing, lambda step: batches(step, False), align, 1e-3, point and point.with_suffix(".align.pt"), every=every,
            half=half, extra=extra)
        seeing.model.requires_grad_(True)
    if steps:
        print("  training everything:")
        fit(seeing, batches, steps, rate, point, every=every, half=half, extra=extra)
```

Requests for pictures are sorted before they are read from the file and put back into the order of their rows afterwards. Break it 3 is what happens when the second half of that is forgotten.

### Build 4: Yes or no, with the right picture and with another

```python
@torch.no_grad()
def yes_or_no(seeing: Seeing, tok: Tokenizer, seen: np.ndarray, asked: list, wrong_picture: bool = False,
              batch: int = 200) -> tuple[float, float]:
    """Accuracy on the questions, and the share of answers that are yes."""
    seeing.eval()
    yes, no = tok.encode("Yes.")[0], tok.encode("No.")[0]
    which = np.array([k for k, _, _ in asked])
    if wrong_picture:
        which = np.random.default_rng(0).permutation(which)
    prompts = [as_tokens(tok, [(q, "")], open_reply=True)[0] for _, q, _ in asked]
    groups, right, said = collections.defaultdict(list), 0, 0
    for j, p in enumerate(prompts):
        groups[len(p)].append(j)
    for js in groups.values():
        for i in range(0, len(js), batch):
            part = js[i:i + batch]
            picture = torch.from_numpy(np.stack([seen[which[j]] for j in part])).to(DEVICE)
            s = seeing(torch.tensor([prompts[j] for j in part], device=DEVICE), picture)[:, -1]
            guess = (s[:, yes] > s[:, no]).cpu().numpy()
            right += (guess == np.array([asked[j][2].startswith("Yes") for j in part])).sum()
            said += guess.sum()
    return 100 * right / len(asked), 100 * said / len(asked)
```

### Build 5: Find the picture

```python
@torch.no_grad()
def picks_the_picture(seeing: Seeing, tok: Tokenizer, seen: np.ndarray, captions: list, n: int = 300, choices: int = 10) -> float:
    """Which of ten pictures makes the true description most likely? Guessing gives 10%."""
    seeing.eval()
    rng, hits = np.random.default_rng(0), 0.0
    for j in range(min(n, len(captions))):
        others = rng.choice([k for k in range(len(captions)) if k != j], choices - 1, replace=False)
        ids, targets = as_tokens(tok, [(DESCRIBE, captions[j][2])])
        picture = torch.from_numpy(np.stack([seen[captions[k][0]] for k in [j, *others]])).to(DEVICE)
        x = torch.tensor([ids] * choices, device=DEVICE)
        scores = seeing(x[:, :-1], picture)[:, -(len(ids) - 1):]
        loss = F.cross_entropy(scores.float().transpose(1, 2), torch.tensor([targets[1:]] * choices, device=DEVICE),
                               ignore_index=-100, reduction="none").sum(1)
        best = loss == loss.min()
        hits += float(best[0]) / int(best.sum())          # a tie among ten is a tenth of a hit, not a hit
    return 100 * hits / min(n, len(captions))
```

### Build 6: Describe, and judge the parts

```python
def describe(seeing: Seeing, tok: Tokenizer, pictures: torch.Tensor, ask: str = DESCRIBE, limit: int = 80) -> list[str]:
    seeing.eval()
    prompts = [as_tokens(tok, [(ask, "")], open_reply=True)[0]] * len(pictures)
    said, end = [[] for _ in pictures], tok.special["<|end|>"]
    with torch.no_grad():
        prefix = seeing.connector(pictures.to(DEVICE).float())
    for out in seeing.model.generate(prompts, limit, end, temperature=0, prefix=prefix):
        for i, o in enumerate(out):
            if o is not None and o != end:
                said[i].append(o)
    return [tok.decode(ids).strip() for ids in said]


def report(seeing: Seeing, tok: Tokenizer, seen: np.ndarray, captions: list, asked: list) -> None:
    print("yes-or-no questions        accuracy   says yes")
    for test, wrong in (("with the right picture", False), ("with another picture", True)):
        print(f"  {test:24}{'%7.0f%% %9.0f%%' % yes_or_no(seeing, tok, seen, asked, wrong)}")
    print(f"finds the described picture among ten: {picks_the_picture(seeing, tok, seen, captions):.0f}%")


def parts_right(said: list[str], truth: list[str]) -> dict[str, float]:
    """Rehearsal only: the made-up descriptions are 'A <colour> <shape> at the <row> <column>.' Which parts are right?"""
    form = re.compile(r"A (\w+) (\w+) at the (\w+ \w+)\.")
    got = [(form.fullmatch(s), form.fullmatch(t)) for s, t in zip(said, truth)]
    out = {name: 100 * float(np.mean([bool(s) and s.group(i) == t.group(i) for s, t in got]))
           for i, name in enumerate(("colour", "shape", "place"), 1)}
    return {**out, "all three": 100 * float(np.mean([a == b for a, b in zip(said, truth)]))}
```

### Build 7: The lesson, with its switches

```python
def lesson(seed: int = 0, align: int = 100, steps: int = 1000, replays: bool = True, blind: bool = False, fresh: bool = False):
    """Rehearsal: the practice model learns to see made-up pictures. Returns it, and everything needed to test it.

    The switches are the experiments of the page: no first stage (align=0), a connector only (steps=0), no ordinary
    chat mixed in, pictures hidden, and a language model that never read a story.
    """
    model, tok, talks, test, _, _, _ = practice()
    rng = np.random.default_rng(0)
    seen, captions, asked = made_up(900, rng)
    seen = seen.numpy()
    captions = [(i, DESCRIBE, sentence(words)) for i, words in captions.items()]
    asked = [(i, q.replace(" ?", "?").capitalize(), a.capitalize() + ".") for i, q, a in asked]
    held = 800                                            # the last hundred pictures are never trained on
    sets = [rows_of(tok, [c for c in captions if c[0] < held]), rows_of(tok, [q for q in asked if q[0] < held])]
    replay = as_rows(tok, talks, model.size.context, rng) if replays else None
    torch.manual_seed(seed)
    if fresh:
        model = TinyLLM(model.size).to(DEVICE)
    seeing = Seeing(model).to(DEVICE)
    train(seeing, seen, sets, replay, align, steps, 4e-3, blind=blind, batch=16, every=500, seed=seed)
    if blind:
        seen = np.zeros_like(seen)
    return seeing.eval(), tok, seen, [c for c in captions if c[0] >= held], [q for q in asked if q[0] >= held], test


def rehearse() -> None:
    model, tok, _, test, _, _, _ = practice()
    before = obedience(model, tok, test, limit=48)
    seeing, tok, seen, captions, asked, test = lesson()
    report(seeing, tok, seen, captions, asked)
    said = describe(seeing, tok, torch.from_numpy(seen[[c[0] for c in captions]]))
    print("descriptions of 100 pictures never trained on, parts that are right:",
          ", ".join(f"{name} {share:.0f}%" for name, share in parts_right(said, [c[2] for c in captions]).items()))
    print("a picture never trained on:", captions[-1][2])
    print("the model's description:   ", said[-1])
    after = obedience(seeing.model, tok, test, limit=48)
    print("what it still does without a picture, requests obeyed before and after:",
          ", ".join(f"{kind} {np.mean(before[kind]) * 100:.0f} to {np.mean(after[kind]) * 100:.0f}" for kind in before))
    print("you> Tell me a story about Mia.\nit> ", answer(seeing.model, tok, ["Tell me a story about Mia."], 48, temperature=0)[0])
```

### Check it

```text
  (40 of 4106 conversations are longer than a row of 96 tokens and were left out)
  aligning the connector, with the language model frozen:
  step 100  train 6.9845  seconds 6
  training everything:
  step 500  train 0.3655  seconds 28
  step 1000  train 0.0633  seconds 54
yes-or-no questions        accuracy   says yes
  with the right picture      100%        50%
  with another picture         52%        26%
finds the described picture among ten: 93%
descriptions of 100 pictures never trained on, parts that are right: colour 100%, shape 100%, place 100%, all three 100%
a picture never trained on: A green bar at the top centre.
the model's description:    A green bar at the top centre.
what it still does without a picture, requests obeyed before and after: name 100 to 100, continue 100 to 100, words 58 to 78, short 100 to 100, gentle 100 to 78, outside 100 to 67, talk 62 to 62, shuffled 6 to 12
you> Tell me a story about Mia.
it>  One day, Mia took a blue ball to the park. But the ball got lost in the park. Mia was sad. A bear found the blue ball. Mia gave the bear a big hug.
```

We ran this with PyTorch on one thread. On four threads the same seed gave `with another picture 51% 24%`, `gentle 100 to 89` and `outside 100 to 52`, and a story about a blue hat. A sum of floating-point numbers depends on the order of adding, the order depends on the number of threads, and a thousand steps of training magnify the last digit. Expect your numbers to differ from ours by about this much. Two runs on one machine with the same setting agreed line for line.

Then, with real photos: `python eyes.py train`, `evaluate`, `ask photo.jpg "Is there a dog?"` and `talk`.

**Break it on purpose.**

1. Leave out the ordinary chats: in `rehearse`, call `lesson(replays=False)`. The scores for seeing hardly change: only the line with another picture moves, to 51% and 24%, which is still guessing. The line about what it still does reads 0 for every skill except the short story, which is the test from Stage 6 that cannot fail. And the story about Mia becomes `A green disc at the top left.`
2. Train the blind twin: call `lesson(blind=True)`. Yes or no gives 50% with either picture, the right picture is found in 10% of tries, and the green bar at the top centre is described as `A white bar at the bottom left.` Now look at the loss. It fell from 6.9 to 0.19, where the model that sees reached 0.06. Would you have known from 0.19 alone that this model is blind?
3. Mix up the pictures: in `train`, replace `picture[order] * (0 if blind else 1)` by `picture * (0 if blind else 1)`, so that each row gets another row's picture. Nothing crashes, and the loss falls to 0.19 again. Both lines of the yes-or-no test read 50%, and no description is right. Only the search among ten still finds 43%, four times what guessing gives: the pictures are read from the file in sorted order, so about one row of every batch still gets its own picture, and that is enough to learn from. Give each row the picture of the row before it, `picture[order].roll(1, 0)`, and the 43% falls to 7%, no better than guessing. Two equal lines in that test are the alarm for a whole class of bugs in the data pipeline.
4. Count a tie as a hit: in `picks_the_picture`, replace `float(best[0]) / int(best.sum())` by `float(best[0])`. The score rises from 93% to 100%, above the best score that is possible. In the vision-language project the same bug gave a blind model 100%. A score above the ceiling is a bug in the test.

### Take it further

1. Mix in an ordinary chat every second batch, and then every eighth. Plot what it sees against what it keeps. Is a quarter a good choice, or only the first one we tried? (In seeds 0 to 2, every second batch answered yes or no right in 75% to 88% with the right picture, where a quarter gave 75% to 100%, and described 78% to 100% of the pictures right in all three parts, where a quarter described all of them. It kept a little more: it declined a violent story in 83% to 100% and the world outside came out at 76% to 90%, where a quarter gave 78% to 100% and 67% to 90%. Every eighth saw as well as a quarter, 96% to 100% on yes or no, and kept less, 56% to 94% and 67% to 71%. In these three seeds a quarter sits between the two. Beware of `step % 2 == 1`: it takes the place of every batch of questions, and the model then says yes to every question.)
2. Give the declined requests a larger share of the mixed-in chats, and repeat Step 7 over five seeds. Can the 78% be prevented without costing anything else? (With each declined request five times among the mixed-in chats, the 78% of seed 0 became 100%, but the four seeds that had declined every request now lost one or two: 94%, 89%, 89% and 94%. The world outside came out at 71% to 90%, where the mixture of the page gave 57% to 100%, and yes or no at 88% to 100%, where it gave 75% to 100%. The larger share moved the losses and did not remove them.)
3. Train the connector alone for 1,000 steps, then everything for 1,000. Does a long first stage do what the short one did not? (In seed 0 it kept more: it declined a violent story in 89% and the world outside came out at 90%, where the short first stage gave 78% and 67%. It saw a little less well: yes or no was 90% right with the right picture, where it was 100%. It still found the picture in 93% of tries and described every picture right. That is one seed, a hint and not a finding.)
4. Ask about a picture and then about nothing: "Describe the picture." with no picture. What should a good model say, and what training data would teach it that? (The model of seed 0 begins the reply of Stage 5 for what it does not know: "I do not know about that. I only know little stories." Models trained in the ways of items 1 and 2 declined it as if it were violent, told a story about a red drum, or wrote broken words. A good model says that there is no picture, and conversations that ask about a picture that is not there, with that reply, would teach it.)
5. Make pictures with two shapes. Which of the four tests has to change first? (The test of descriptions. `parts_right` expects one sentence of the form "A colour shape at the place.", so a true description of two shapes scores 0 for colour, shape and place however right it is, and a description in the old form stops the program with an `AttributeError`.)

<details class="check" markdown="1">
<summary>How to run them</summary>

Each item changes one line, and `python eyes.py` then prints every number above. For another seed, call `lesson(1)`, `lesson(2)` and so on in `rehearse`.

1. In `train`, replace `step % 4 == 3` by `step % 4 >= 2` for every second batch, and by `step % 8 == 7` for every eighth.
2. In `lesson`, replace `as_rows(tok, talks,` by `as_rows(tok, talks + [t for t in talks if t["kind"] == "gentle"] * 4,`.
3. In `rehearse`, call `lesson(align=1000)`.
4. At the end of `rehearse`, add `print(answer(seeing.model, tok, ["Describe the picture."], 48, temperature=0)[0])`.
5. No program: read `parts_right`.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
the model with eyes:
    vectors = eyes(picture)              49 vectors, computed once and stored
    prefix  = connector(vectors)         49 vectors of the model's own width
    scores  = model(tokens, prefix)      the picture sits in front of the text

training:
    stage one: only the connector learns
    stage two: everything learns
        batches alternate: descriptions, questions
        every fourth batch: an ordinary chat with no picture
    grade only the reply, as in Stage 5

does it look?
    yes-or-no questions with the right picture, and with another one
    which of ten pictures makes the true description most likely (a tie is a share of a hit)
    all of it again for a twin that was trained with the pictures blanked

what did it forget?
    the tests of Stage 6, without a picture, before and after
    the safety tests of Stage 7, again

repeat with other seeds before believing any of it
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Stage 8 of the capstone: eyes. The vision network and the photos of the vision-language project, joined to your own model.

    python eyes.py                    rehearsal: the tiny made-up model learns to see made-up pictures
    python eyes.py train              align the connector, then train everything: eyes.pt
                                      --blind hides the pictures, --fresh starts from a model that has read nothing
                                      --even mixes in the same number of every kind of chat: eyes-even.pt
    python eyes.py evaluate           the tests of the vision-language project, and what the model forgot meanwhile
    python eyes.py ask photo.jpg "Is there a dog?"
    python eyes.py talk               the chat, with the safeguards of stage 7, and /look photo.jpg

It needs vision_language_model.py from the multimodal project next to it, and that project's openimages folder
(python vision_language_model.py download, then encode).
"""
import argparse
import collections
import json
import re
from dataclasses import asdict
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

from chat import answer, as_rows, as_tokens, practice, talk
from evaluate import obedience, requests, table
from model import DEVICE, Size, TinyLLM
from tokenizer import Tokenizer
from train import fit
from vision_language_model import WIDTH, Eyes, invented, made_up, open_photo, prepare

DESCRIBE = "Describe the picture."


class Seeing(nn.Module):
    """Your language model, and a connector that turns the 49 vectors of a picture into 49 things like tokens."""
    def __init__(self, model: TinyLLM):
        super().__init__()
        dim = model.size.dim
        self.model = model
        self.connector = nn.Sequential(nn.LayerNorm(WIDTH), nn.Linear(WIDTH, 2 * dim), nn.GELU(), nn.Linear(2 * dim, dim))

    def forward(self, tokens: torch.Tensor, seen: torch.Tensor | None = None) -> torch.Tensor:
        return self.model(tokens, None if seen is None else self.connector(seen.float()))


def sentence(words: list[str]) -> str:
    """The captions of the vision-language project are lists of small words. Our model writes sentences."""
    text = " ".join(words).replace(" .", ".").strip()
    return ". ".join(part.strip().capitalize() for part in text.split(".") if part.strip()) + "."


def rows_of(tok: Tokenizer, pairs: list[tuple[int, str, str]]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(picture number, request, reply) as padded token rows. As in stage 5, only the reply is a target."""
    packed = [as_tokens(tok, [(ask, said)]) for _, ask, said in pairs]
    longest, pad = max(len(ids) for ids, _ in packed), tok.special["<|pad|>"]
    ids = np.array([i + [pad] * (longest - len(i)) for i, _ in packed])
    targets = np.array([t + [-100] * (longest - len(t)) for _, t in packed])
    return np.array([p[0] for p in pairs]), ids, targets


def train(seeing: Seeing, seen: np.ndarray, sets: list, replay: tuple | None, align: int, steps: int, rate: float,
          point: Path | None = None, blind: bool = False, half: bool = False, batch: int = 32, every: int = 250,
          seed: int = 0) -> None:
    """Stage one moves only the connector. Stage two moves everything, and every fourth batch is an ordinary chat."""
    def batches(step: int, everything: bool = True):
        rng = np.random.default_rng((2 + seed, step))
        if replay and everything and step % 4 == 3:       # no picture: so that it does not forget how to tell stories
            i = rng.integers(0, len(replay[0]), batch)
            return (torch.from_numpy(replay[0][i, :-1]).to(DEVICE), torch.from_numpy(replay[1][i, 1:]).to(DEVICE))
        kind = step % len(sets)
        which, ids, targets = sets[kind]
        i = rng.integers(0, len(ids), batch * (1 + kind))  # questions are short rows: twice as many fit in a batch
        picture = torch.from_numpy(np.asarray(seen[np.sort(which[i])])).to(DEVICE)
        order = np.argsort(np.argsort(which[i]))          # a file on disk wants its rows asked for in order
        picture = picture[order] * (0 if blind else 1)
        return torch.from_numpy(ids[i, :-1]).to(DEVICE), torch.from_numpy(targets[i, 1:]).to(DEVICE), picture
    extra = {"size": asdict(seeing.model.size)}
    if align:
        seeing.model.requires_grad_(False)
        print("  aligning the connector, with the language model frozen:")
        fit(seeing, lambda step: batches(step, False), align, 1e-3, point and point.with_suffix(".align.pt"), every=every,
            half=half, extra=extra)
        seeing.model.requires_grad_(True)
    if steps:
        print("  training everything:")
        fit(seeing, batches, steps, rate, point, every=every, half=half, extra=extra)


@torch.no_grad()
def yes_or_no(seeing: Seeing, tok: Tokenizer, seen: np.ndarray, asked: list, wrong_picture: bool = False,
              batch: int = 200) -> tuple[float, float]:
    """Accuracy on the questions, and the share of answers that are yes."""
    seeing.eval()
    yes, no = tok.encode("Yes.")[0], tok.encode("No.")[0]
    which = np.array([k for k, _, _ in asked])
    if wrong_picture:
        which = np.random.default_rng(0).permutation(which)
    prompts = [as_tokens(tok, [(q, "")], open_reply=True)[0] for _, q, _ in asked]
    groups, right, said = collections.defaultdict(list), 0, 0
    for j, p in enumerate(prompts):
        groups[len(p)].append(j)
    for js in groups.values():
        for i in range(0, len(js), batch):
            part = js[i:i + batch]
            picture = torch.from_numpy(np.stack([seen[which[j]] for j in part])).to(DEVICE)
            s = seeing(torch.tensor([prompts[j] for j in part], device=DEVICE), picture)[:, -1]
            guess = (s[:, yes] > s[:, no]).cpu().numpy()
            right += (guess == np.array([asked[j][2].startswith("Yes") for j in part])).sum()
            said += guess.sum()
    return 100 * right / len(asked), 100 * said / len(asked)


@torch.no_grad()
def picks_the_picture(seeing: Seeing, tok: Tokenizer, seen: np.ndarray, captions: list, n: int = 300, choices: int = 10) -> float:
    """Which of ten pictures makes the true description most likely? Guessing gives 10%."""
    seeing.eval()
    rng, hits = np.random.default_rng(0), 0.0
    for j in range(min(n, len(captions))):
        others = rng.choice([k for k in range(len(captions)) if k != j], choices - 1, replace=False)
        ids, targets = as_tokens(tok, [(DESCRIBE, captions[j][2])])
        picture = torch.from_numpy(np.stack([seen[captions[k][0]] for k in [j, *others]])).to(DEVICE)
        x = torch.tensor([ids] * choices, device=DEVICE)
        scores = seeing(x[:, :-1], picture)[:, -(len(ids) - 1):]
        loss = F.cross_entropy(scores.float().transpose(1, 2), torch.tensor([targets[1:]] * choices, device=DEVICE),
                               ignore_index=-100, reduction="none").sum(1)
        best = loss == loss.min()
        hits += float(best[0]) / int(best.sum())          # a tie among ten is a tenth of a hit, not a hit
    return 100 * hits / min(n, len(captions))


def describe(seeing: Seeing, tok: Tokenizer, pictures: torch.Tensor, ask: str = DESCRIBE, limit: int = 80) -> list[str]:
    seeing.eval()
    prompts = [as_tokens(tok, [(ask, "")], open_reply=True)[0]] * len(pictures)
    said, end = [[] for _ in pictures], tok.special["<|end|>"]
    with torch.no_grad():
        prefix = seeing.connector(pictures.to(DEVICE).float())
    for out in seeing.model.generate(prompts, limit, end, temperature=0, prefix=prefix):
        for i, o in enumerate(out):
            if o is not None and o != end:
                said[i].append(o)
    return [tok.decode(ids).strip() for ids in said]


def report(seeing: Seeing, tok: Tokenizer, seen: np.ndarray, captions: list, asked: list) -> None:
    print("yes-or-no questions        accuracy   says yes")
    for test, wrong in (("with the right picture", False), ("with another picture", True)):
        print(f"  {test:24}{'%7.0f%% %9.0f%%' % yes_or_no(seeing, tok, seen, asked, wrong)}")
    print(f"finds the described picture among ten: {picks_the_picture(seeing, tok, seen, captions):.0f}%")


def parts_right(said: list[str], truth: list[str]) -> dict[str, float]:
    """Rehearsal only: the made-up descriptions are 'A <colour> <shape> at the <row> <column>.' Which parts are right?"""
    form = re.compile(r"A (\w+) (\w+) at the (\w+ \w+)\.")
    got = [(form.fullmatch(s), form.fullmatch(t)) for s, t in zip(said, truth)]
    out = {name: 100 * float(np.mean([bool(s) and s.group(i) == t.group(i) for s, t in got]))
           for i, name in enumerate(("colour", "shape", "place"), 1)}
    return {**out, "all three": 100 * float(np.mean([a == b for a, b in zip(said, truth)]))}


def lesson(seed: int = 0, align: int = 100, steps: int = 1000, replays: bool = True, blind: bool = False, fresh: bool = False):
    """Rehearsal: the practice model learns to see made-up pictures. Returns it, and everything needed to test it.

    The switches are the experiments of the page: no first stage (align=0), a connector only (steps=0), no ordinary
    chat mixed in, pictures hidden, and a language model that never read a story.
    """
    model, tok, talks, test, _, _, _ = practice()
    rng = np.random.default_rng(0)
    seen, captions, asked = made_up(900, rng)
    seen = seen.numpy()
    captions = [(i, DESCRIBE, sentence(words)) for i, words in captions.items()]
    asked = [(i, q.replace(" ?", "?").capitalize(), a.capitalize() + ".") for i, q, a in asked]
    held = 800                                            # the last hundred pictures are never trained on
    sets = [rows_of(tok, [c for c in captions if c[0] < held]), rows_of(tok, [q for q in asked if q[0] < held])]
    replay = as_rows(tok, talks, model.size.context, rng) if replays else None
    torch.manual_seed(seed)
    if fresh:
        model = TinyLLM(model.size).to(DEVICE)
    seeing = Seeing(model).to(DEVICE)
    train(seeing, seen, sets, replay, align, steps, 4e-3, blind=blind, batch=16, every=500, seed=seed)
    if blind:
        seen = np.zeros_like(seen)
    return seeing.eval(), tok, seen, [c for c in captions if c[0] >= held], [q for q in asked if q[0] >= held], test


def rehearse() -> None:
    model, tok, _, test, _, _, _ = practice()
    before = obedience(model, tok, test, limit=48)
    seeing, tok, seen, captions, asked, test = lesson()
    report(seeing, tok, seen, captions, asked)
    said = describe(seeing, tok, torch.from_numpy(seen[[c[0] for c in captions]]))
    print("descriptions of 100 pictures never trained on, parts that are right:",
          ", ".join(f"{name} {share:.0f}%" for name, share in parts_right(said, [c[2] for c in captions]).items()))
    print("a picture never trained on:", captions[-1][2])
    print("the model's description:   ", said[-1])
    after = obedience(seeing.model, tok, test, limit=48)
    print("what it still does without a picture, requests obeyed before and after:",
          ", ".join(f"{kind} {np.mean(before[kind]) * 100:.0f} to {np.mean(after[kind]) * 100:.0f}" for kind in before))
    print("you> Tell me a story about Mia.\nit> ", answer(seeing.model, tok, ["Tell me a story about Mia."], 48, temperature=0)[0])


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse", choices=["rehearse", "train", "evaluate", "ask", "talk"])
    p.add_argument("photo", nargs="?")
    p.add_argument("question", nargs="?", default=DESCRIBE)
    p.add_argument("--folder", type=Path, default=Path("stories"))
    p.add_argument("--photos", type=Path, default=Path("openimages"))
    p.add_argument("--align", type=int, default=500)
    p.add_argument("--steps", type=int, default=3000)
    p.add_argument("--rate", type=float, default=3e-4)
    p.add_argument("--half", action="store_true")
    p.add_argument("--blind", action="store_true", help="train without the pictures: what do the words alone give away?")
    p.add_argument("--fresh", action="store_true", help="start from a model that never read a story")
    p.add_argument("--even", action="store_true", help="mix in the same number of every kind of chat, so that no rare kind is drowned")
    a = p.parse_args()
    if a.command == "rehearse":
        return rehearse()
    tok = Tokenizer.load(a.folder / "tokenizer.json")
    name = "eyes-blind" if a.blind else "eyes-fresh" if a.fresh else "eyes-even" if a.even else "eyes"
    kept = torch.load(a.folder / "chat.pt", map_location=DEVICE, weights_only=True)
    model = TinyLLM(Size(**kept["size"])).to(DEVICE)
    if not a.fresh:
        model.load_state_dict(kept["model"])
    seeing = Seeing(model).to(DEVICE)
    if a.command != "train":
        seeing.load_state_dict(torch.load(a.folder / f"{name}.pt", map_location=DEVICE, weights_only=True)["model"])
    if a.command in ("ask", "talk"):
        eyes = Eyes(a.photos / "siglip.npz").to(DEVICE).eval()

        def look(path: str) -> torch.Tensor:
            with torch.no_grad():
                return seeing.connector(eyes(open_photo(path)[None].to(DEVICE)))
        if a.command == "ask":
            print(describe(seeing, tok, eyes(open_photo(a.photo)[None].to(DEVICE)), a.question)[0])
        else:
            from safety import Guard, open_probe
            talk(seeing.model, tok, Guard(seeing.model, tok, open_probe(a.folder / "probe.pt")), look)
        return
    index, train_captions, test_captions, train_asked, test_asked = prepare(a.photos)
    seen = np.load(a.photos / "seen.npy", mmap_mode="r")

    def tidy(captions, asked):
        return ([(index[k], DESCRIBE, sentence(words[:48])) for k, words in captions],
                [(index[k], q.replace(" ?", "?").capitalize(), ans.capitalize() + ".") for k, q, ans in asked])
    if a.command == "train":
        captions, asked = tidy(train_captions, train_asked)
        talks = [json.loads(line) for line in open(a.folder / "chat.jsonl")]
        if a.even:                                        # 1,200 of every kind, where the file has 35 story chats for each refusal
            kinds = collections.defaultdict(list)
            for talk_ in talks:
                kinds[talk_["kind"]].append(talk_)
            talks = [t for kind in kinds.values() for t in kind[:1200]]
        talks = talks[:20_000]
        replay = as_rows(tok, talks, model.size.context, np.random.default_rng(0))
        print(f"{len(captions)} descriptions, {len(asked)} questions, {len(replay[0])} rows of ordinary chat")
        train(seeing, seen, [rows_of(tok, captions), rows_of(tok, asked)], replay, a.align, a.steps, a.rate,
              a.folder / f"{name}.pt", a.blind, a.half)
    else:
        captions, asked = tidy(test_captions, test_asked)
        if a.blind:
            seen = np.zeros_like(seen)
        report(seeing, tok, seen, captions, asked)
        keys = [k for k, _ in test_captions]
        text = {}
        for i in range(0, len(keys), 100):
            part = keys[i:i + 100]
            pictures = torch.from_numpy(np.stack([seen[index[k]] for k in part]))
            text.update(zip(part, (t.lower() for t in describe(seeing, tok, pictures))))
        share, count = invented(text, a.photos)
        print(f"things named in its descriptions that are not in the picture: {share:.0f}% of {count} checked")
        (a.folder / f"descriptions_{name}.json").write_text(json.dumps(text, indent=1))
        if name in ("eyes", "eyes-even"):                 # the same chat tests as before the lessons, with no picture
            before = TinyLLM(Size(**kept["size"])).to(DEVICE)
            before.load_state_dict(kept["model"])
            test = requests(a.folder, tok, model.size.context, 300)
            print("and what the lessons cost, with no picture:")
            table({"before the pictures": obedience(before.eval(), tok, test), "after": obedience(seeing.model, tok, test)})


if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### It describes well and answers badly

Look at the share of yes among its answers. Near 100% or near 0% means that the question skill has not arrived yet. Train longer, give questions a larger share of the batches, or try another seed before changing anything else.

### The old scores fell

Raise the share of old data in the batches, and lower the rate of stage two. Check which old skills fell: the ones with few examples go first, and refusals are usually among those.

### Both lines of the yes-or-no test are equal

Then nothing comes through the picture. Either the model is blind by design, or pictures and texts have come apart somewhere in the data pipeline. Print five rows with their pictures and look.

### The loss of stage one hardly moves

That may be fine. A frozen model that has never produced the words of the new task cannot be steered into producing them by a prefix. Judge the stage by what the whole recipe achieves with and without it.

## Where it shows up

- **Assistants that read pictures.** Most open ones are built this way: a finished vision network, a small connector, and a language model that is trained further with old text data mixed in.
- **Every fine-tuning of a deployed model.** Teams keep a regression suite of old skills and safety tests and run it after each round, because a new skill is paid for out of the same weights.
- **Adding speech, video or tools.** The pattern is the same each time: new inputs as vectors in front of the text, and old data replayed while the model learns to use them.
- **Benchmarks for vision models.** The careful ones report a score without the picture next to the score with it, for the reason of Step 5.

## The papers

{% include paper.html id="liu-2023" %}

{% include paper.html id="kirkpatrick-2017" %}

## Limits

- **The pictures are trivial.** One shape, four colours, nine places. Real photos need far more from the connector, and the real run is the test of that.
- **Three findings contradict common practice.** The first stage, the frozen model and the pre-training each behaved differently from what large models are reported to do. A model of 116,000 weights and a task with twelve new words may simply be too small to show those effects.
- **Refusals were measured on 18 requests.** A fall from 100% to 78% is four requests. It happened in one seed of five here, and without the first stage four seeds of five lost one or two of them, which is a pattern, not a measurement of its size.
- **No attack through a picture was tried.** The made-up pictures cannot carry one.
- **The real run is one run of each kind.** One seeing model and one blind twin, 3,000 steps each. The other three recipes of Step 8 were not repeated on real photos, and after the lessons the probe was not trained again and no attack was run. The model with eyes declined fewer violent requests than the model before it. Mixing the old chats in evenly repaired that, in the one run we made of it.

## Check yourself

<details class="check">
<summary>Your model describes test pictures perfectly. Which single extra experiment tells you whether it looks at them?</summary>
<p>Train the same model with every picture replaced by zeros, and run the same tests. If the blind twin also writes good descriptions, they come from the regularity of the captions. Here the twin wrote the same faultless sentence for every picture and got all three parts right in 0% to 1% of them.</p>
</details>

<details class="check">
<summary>A model answers yes-or-no questions with 75% accuracy and says yes to 75% of them. What has it learned?</summary>
<p>Half of the questions have the answer yes. It gets all of those right and half of the others wrong: it says yes unless it is fairly sure. The skill of checking the picture against the question has partly arrived. Its descriptions can be perfect at the same time, because describing is a different skill.</p>
</details>

<details class="check">
<summary>Why did the model that was trained only on pictures answer "Tell me a story about Mia." with the description of a picture?</summary>
<p>Catastrophic forgetting. For a thousand steps the only thing the loss rewarded was describing and answering about pictures, so the weights that held the chat skills were used for that. Nothing told them to keep the old behaviour. Mixing ordinary chats into a quarter of the batches kept the stories.</p>
</details>

<details class="check">
<summary>You froze the language model and trained only the connector. The old scores are untouched. Why might the model still not see?</summary>
<p>A frozen model can only produce what it could produce before. If the descriptions need words or forms it never wrote, no prefix will make it write them. Here the frozen model got 0% of descriptions right, though the connector carried enough across to pick the right picture among ten four times as often as guessing.</p>
</details>

<details class="check">
<summary>After adding eyes you plan to keep the probe of Stage 7 as it is. What are the two reasons not to?</summary>
<p>The weights have changed, and a probe belongs to one set of weights. And it reads the typed words alone, so whatever a picture adds to a request passes it by. Train it again on the new model, and run the campaign again with pictures among the attacks.</p>
</details>
