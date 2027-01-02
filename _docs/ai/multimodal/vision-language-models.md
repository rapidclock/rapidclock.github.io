---
title: "Vision-Language Models"
description: "Give a finished language model eyes. Build the small connector that turns picture vectors into something like words, watch the model answer questions no picture ever taught it, and learn to count tokens, because that is what seeing costs."
level: Advanced
time: 28 min
requires:
  python: [torch]
prereqs:
  - /ai/multimodal/images-and-text/
  - /ai/transformers/transformer-architecture/
  - /ai/llms/base-model-to-assistant/
next:
  - /ai/multimodal/multimodal-data-and-tests/
papers:
  - liu-2023
  - alayrac-2022
  - li-2023
  - bai-2025
  - tong-2024
---

## The problem

You paste a screenshot of an error into a chat and ask what went wrong. A photo search can tell you that the picture shows "a screenshot of an error". You need someone who *reads* it, connects it with what they know about databases, and answers in sentences.

You already own the two halves. A vision network that sees, and a language model that knows about databases, reasons and talks. Training a new giant from nothing, on pictures and text together, would cost millions.

**How little do you have to train to join the two?**

## Building the idea

### Step 1: A language model doesn't read words

Look at what happens inside. Words become tokens, and each token becomes a vector from the [embedding](/ai/neural-networks/embeddings/) table. From there on the transformer sees only vectors. It has no way to tell where they came from.

So hand it vectors that came from a picture.

A [Vision Transformer](/ai/images/vision-transformers/) gives one vector per patch. They have the wrong length and speak the wrong language: its direction for "yellow" is not the language model's direction for "yellow". In between goes a translator, the **connector**: one or two small layers that turn each picture vector into a vector the language model can work with.

```text
[picture tokens …] [Why] [does] [this] [fail] [?]   →   [The] [password] [is] …
```

That is the whole design. A **vision-language model** (VLM) is a vision encoder, a connector and a language model.

### Step 2: What comes for free

Here is a small experiment that shows why this works so well. Our tiny language model has read facts about eight things: a lemon tastes sour and grows on a tree, salt tastes salty and comes from the sea. It has only ever seen words.

Our tiny eyes give a vector per photo. Freeze both. Train the connector on photos with **names only**: this is a lemon, this is salt. Taste is never mentioned.

Then show it a new photo and ask "taste?":

```text
photos the connector learned from:  only names, never tastes
connector          name?   taste?   place?    home?
untrained            14%      28%      36%      45%
trained             100%     100%     100%     100%
```

It says "sour". No picture ever came with a taste. The connector learned one thing: to put the photo of a lemon where the *word* lemon lives. Everything the language model knows about lemons was waiting there.

(The untrained row isn't zero. One name in eight is right by luck, and the other answers are shared by several things, so a guess hits more often.)

**The knowledge comes from text. The pictures only have to find the right door.** That is why a VLM can read a thermometer photo and tell you that it is a fever.

### Step 3: And what does not

Now train the connector on six of the eight things. It has never been shown a grapefruit, although the language model has read all about it:

```text
connector that saw six of the eight things
six it saw          100%     100%     100%     100%
two it didn't         0%      14%      49%      49%
```

It *names* the unseen things 0% of the time. A connector trained on too few kinds of picture learns those kinds, and sends everything else to one of them. (Here most grapefruits become lemons, and most of the seaweed becomes chili.) So real connectors are trained on hundreds of thousands to millions of varied pictures.

### Step 4: Two stages of training

**LLaVA** showed in 2023 how cheap this can be. Its recipe is still the skeleton of most open models:

1. **Align.** Freeze eyes and language model. Train only the connector, on about 600,000 pictures with captions. Hours, not weeks.
2. **Instruct.** Unfreeze the language model too, and train on conversations about pictures: questions, descriptions, reasoning. LLaVA used 158,000. Its authors had no such conversations, so they gave a *text-only* model the captions and box positions of pictures, and had it write them.

Why not start with stage 2? Because the untrained connector sends noise. The language model would learn to ignore the picture tokens, or be damaged by them.

A later version swapped the single layer for two layers with a bend between them, and finished training in about a day on eight GPUs. Bigger teams add a stage before and after: web pages with text and pictures mixed, so that it learns to follow several pictures, and [preference tuning or reinforcement learning](/ai/llms/base-model-to-assistant/) at the end.

### Step 5: Other ways to connect

| Way | Idea | Trade |
| --- | --- | --- |
| Project every patch (LLaVA, most current models) | each patch vector becomes a token | sharp sight, many tokens |
| Ask with fixed questions (BLIP-2) | 32 learned queries look at the picture, only their answers go on | cheap, small things get lost |
| Look sideways (Flamingo) | new attention layers inside the language model look at the picture | text sequence stays short, more parts to train |

The first won on simplicity and on reading small print. A middle way is common: join each square of 2 × 2 neighbouring patches into one token, a quarter of the tokens with little loss.

One more trick, from Qwen3-VL. The last layer of the eyes knows *what* is there, and earlier layers know *where the edges are*. It feeds vectors from several depths into the first layers of the language model, which helps with fine print.

### Step 6: Seeing costs tokens

Every token costs time and money, and takes up room in the context. Count:

```text
picture        tokens at 16-pixel patches    after joining 2 x 2
 224 x  224               196                         49
 640 x  480             1,200                        300
1024 x 1024             4,096                      1,024
1920 x 1080             8,040                      2,010
2480 x 3508            33,945                      8,486
```

(Real programs round both sides to multiples of 32 first. Qwen3-VL, for one, takes 2,040 tokens for the screen in the fourth row.)

One scanned page at good quality takes 8,486 tokens. The *text* on that page is about 700. Ten such pages take as much room as 64,000 words, which is a short novel.

Small pictures lose detail and large ones cost, so the model needs a choice:

- **Fixed size.** Squash everything to one square. Early models did, and could not read.
- **Tiles.** Cut a large picture into squares, encode each, add a small overview. Simple. Things that lie across a cut can get lost.
- **Any size.** Let the encoder take the picture at its own size and shape, with position numbers for row and column. Current models do this, with a lower and an upper limit on the pixels.

For you as a user of such models: **resolution is a dial you should set.** A photo of a dog needs 200 tokens. An invoice needs thousands. If the model misreads a number, first check how large the picture was when it arrived.

### Step 7: Does it look, or does it guess?

Ask what colour the banana in the picture is, and a model that ignores the picture answers "yellow" and is usually right. Language models are superb guessers. The danger in every VLM is that the language half answers from habit.

And sometimes the eyes are at fault. A team looked for pairs of pictures that CLIP finds nearly identical and people find clearly different: a dog facing left and one facing right, a door open and shut. On questions about such pairs, strong models of the time did badly, often below chance. **The language model can't tell you what the eyes didn't pass on.**

How to measure this is the subject of the [next page](/ai/multimodal/multimodal-data-and-tests/).

### Step 8: From the start, together

Connecting two finished models is the cheap way. The largest labs now train one model on text, pictures, video and sound early on, so that there is no seam to glue. You will see that in [One Model for Everything](/ai/multimodal/unified-models/). For anyone without a giant budget, the way of this page remains the way to build one, and our [project](/ai/multimodal/build-a-vision-language-model/) does exactly that.

## What people get wrong

- **"The picture is turned into a caption, and the model reads that."** No words in between. It attends to patch vectors directly.
- **"It has seen the picture at full size."** Probably not. Services shrink pictures without telling you.
- **"A better language model fixes bad eyes."** It makes the wrong answer more eloquent.
- **"The connector needs to be clever."** Two plain layers rival elaborate designs. Data matters more.
- **"More picture tokens are always better."** Above what the detail needs, they add cost and bury the text.
- **"It read the chart, so the number is right."** It gives a plausible number. For figures that matter, let it point to the place, and check.

## Try it yourself

{% include viz.html type="token-budget" %}

One document page, and what the model receives. Each square is one picture token.

1. Set **Longest side** to 336 and try to read the small print yourself. That is the picture the model gets. (It is grey streaks. And is the total 1840 or 1040?)
2. Raise it until you can read the total. Note the tokens. (At 480 pixels there is no doubt left: 690 tokens. The small print needs about 576 pixels and 1,008 tokens.)
3. Stay at 576 and turn **Join 2 × 2** on. The tokens drop to a quarter, 252, and the picture is the same. Now each token has to carry four patches.
4. Switch to **Photo of a dog**. How few tokens would do? (Turn joining off again and go down to the smallest size. 63 tokens, and it is still a dog.)

## Getting the data ready

- **Stage 1: pictures with descriptions**, as varied as possible. Variety of *kinds* matters more than count (Step 3).
- **Stage 2: conversations** that need the picture. Include documents, charts, screens, counting, and "you can't tell from this picture".
- **Say what form the answer should have.** LLaVA-1.5 added "Answer the question using a single word or phrase." to short-answer data. Without it, the model learned to be curt everywhere.
- **Mix in plain text conversations**, or the language model gets worse at everything else.
- Each picture takes as many tokens as it takes: group examples of similar length into batches.

## Build it by hand

You will build a tiny language model that has read facts, eyes that have never read anything, and a connector between them. Then you ask about tastes. About 90 lines of PyTorch, ten seconds.

### Build 1: What the language model knows

```python
import torch
import torch.nn as nn
import torch.nn.functional as F

FACTS = {"lemon":    {"taste": "sour",   "place": "tree",    "home": "bowl"},
         "chili":    {"taste": "hot",    "place": "bush",    "home": "jar"},
         "honey":    {"taste": "sweet",  "place": "hive",    "home": "jar"},
         "salt":     {"taste": "salty",  "place": "sea",     "home": "shaker"},
         "coffee":   {"taste": "bitter", "place": "bush",    "home": "tin"},
         "cherry":   {"taste": "sweet",  "place": "tree",    "home": "bowl"},
         "grapefruit": {"taste": "bitter", "place": "tree",  "home": "bowl"},
         "seaweed":  {"taste": "salty",  "place": "sea",     "home": "tin"}}
QUESTIONS = ["name", "taste", "place", "home"]
WORDS = sorted({w for t, f in FACTS.items() for w in (t, *f.values())} | set(QUESTIONS))
ID = {w: i for i, w in enumerate(WORDS)}

def answer_to(thing, question):
    return thing if question == "name" else FACTS[thing][question]
```

### Build 2: The reader

```python
class Reader(nn.Module):
    """A tiny language model: reads [thing] [question], says the answer. It has only ever seen words."""
    def __init__(self, dim=32):
        super().__init__()
        self.words = nn.Embedding(len(WORDS), dim)
        self.body = nn.Sequential(nn.Linear(2 * dim, 128), nn.GELU(), nn.Linear(128, len(WORDS)))

    def forward(self, first, question):
        return self.body(torch.cat([first, self.words(question)], 1))

def fit(params, loss_fn, steps=600, lr=3e-3):
    opt = torch.optim.Adam(params, lr=lr)
    for _ in range(steps):
        loss = loss_fn()
        opt.zero_grad()
        loss.backward()
        opt.step()

def learn_facts(reader, gen):
    things = list(FACTS)
    def loss():
        t, q = torch.randint(0, 8, (64,), generator=gen), torch.randint(0, 4, (64,), generator=gen)
        text = torch.tensor([ID[things[i]] for i in t])
        right = torch.tensor([ID[answer_to(things[i], QUESTIONS[j])] for i, j in zip(t, q)])
        first = reader.words(text)
        first = first + 0.2 * torch.randn(first.shape, generator=gen)
        return F.cross_entropy(reader(first, torch.tensor([ID[QUESTIONS[j]] for j in q])), right)
    fit(reader.parameters(), loss)
```

`first` is a *vector*, not a word number. That is the point: the reader doesn't care who made it. The small noise added in `learn_facts` teaches it to accept vectors *near* a word as that word. Real language models are robust in this way on their own.

### Build 3: The eyes

```python
class Eyes:
    """Stands in for a trained vision network: each kind of thing gives a similar vector, whatever the photo."""
    def __init__(self, gen, size=48):
        self.typical, self.gen = torch.randn(8, size, generator=gen), gen

    def look(self, kinds):
        return self.typical[kinds] + 0.5 * torch.randn(len(kinds), 48, generator=self.gen)
```

### Build 4: The connector

```python
def connect(reader, eyes, gen, shown=8):
    """Photos with their names, nothing else. The reader is frozen, the eyes are frozen, only the connector learns."""
    connector = nn.Sequential(nn.Linear(48, 64), nn.GELU(), nn.Linear(64, 32))
    things = list(FACTS)
    names = torch.tensor([ID[t] for t in things])
    def loss():
        kinds = torch.randint(0, shown, (64,), generator=gen)
        ask = torch.full((64,), ID["name"])
        return F.cross_entropy(reader(connector(eyes.look(kinds)), ask), names[kinds])
    fit(connector.parameters(), loss)
    return connector
```

The gradient flows *through* the frozen reader into the connector. Frozen means that its weights don't change, not that it is out of the way: it tells the connector which vectors would have led to the right name.

### Build 5: The exam

```python
@torch.no_grad()
def exam(reader, eyes, connector, kinds):
    """Share of right answers to each question about new photos."""
    things, result = list(FACTS), []
    for q in QUESTIONS:
        photos = torch.tensor(kinds).repeat_interleave(100)
        said = reader(connector(eyes.look(photos)), torch.full((len(photos),), ID[q])).argmax(1)
        right = torch.tensor([ID[answer_to(things[k], q)] for k in photos])
        result.append(100 * (said == right).float().mean().item())
    return result
```

### Build 6: Read first, then look

```python
torch.manual_seed(0)
gen = torch.Generator().manual_seed(1)
reader, eyes = Reader(), Eyes(gen)
learn_facts(reader, gen)
reader.requires_grad_(False)
untrained = nn.Sequential(nn.Linear(48, 64), nn.GELU(), nn.Linear(64, 32))
print("photos the connector learned from:  only names, never tastes")
print("connector      " + "".join(f"{q + '?':>9}" for q in QUESTIONS))
trained = connect(reader, eyes, gen)
for name, c in (("untrained", untrained), ("trained", trained)):
    print(f"{name:15}" + "".join(f"{v:8.0f}%" for v in exam(reader, eyes, c, list(range(8)))))
partly = connect(reader, eyes, gen, shown=6)          # no photo of grapefruit or seaweed, which it has read about
print("\nconnector that saw six of the eight things")
for name, kinds in (("six it saw", list(range(6))), ("two it didn't", [6, 7])):
    print(f"{name:15}" + "".join(f"{v:8.0f}%" for v in exam(reader, eyes, partly, kinds)))
```

### Build 7: Count the tokens

```python
print("\npicture        tokens at 16-pixel patches    after joining 2 x 2")
for w, h in ((224, 224), (640, 480), (1024, 1024), (1920, 1080), (2480, 3508)):
    n = (w // 16) * (h // 16)
    print(f"{w:4d} x {h:4d}{n:18,d}{n // 4:27,d}")
```

### Check it

```text
photos the connector learned from:  only names, never tastes
connector          name?   taste?   place?    home?
untrained            14%      28%      36%      45%
trained             100%     100%     100%     100%

connector that saw six of the eight things
six it saw          100%     100%     100%     100%
two it didn't         0%      14%      49%      49%

picture        tokens at 16-pixel patches    after joining 2 x 2
 224 x  224               196                         49
 640 x  480             1,200                        300
1024 x 1024             4,096                      1,024
1920 x 1080             8,040                      2,010
2480 x 3508            33,945                      8,486
```

- "Trained" must be near 100% for *all* questions, although `connect` only ever asks for names.
- "Two it didn't" must fail at the name.

**Break it on purpose.** Skip the reading: take out the line `learn_facts(reader, gen)`, so that the language model is frozen before it has learned its facts.

```text
untrained             0%       0%       0%       0%
trained             100%       0%       0%       0%
six it saw          100%       0%       0%       0%
two it didn't         0%       0%       0%       0%
```

The connector alone still manages the names: it is strong enough to steer even an ignorant reader through one question. Everything else is gone. The taste never was in the pictures.

### Take it further

1. Let the connector see 6 things and name them, and then learn the last two from **one** photo each. How far does that get? (All the way. After 30 steps on the two photos it answers all four questions about new photos of them, and forgets almost nothing of the old six. One photo is enough because the photos of one kind hardly differ here.)
2. Unfreeze the reader in `connect`: call `reader.requires_grad_(True)` and hand its parameters to `fit` as well. Do the tastes survive 600 steps of names only? 6,000? (38% are left after 600 steps, with other seeds 80% to 98%. After 6,000 steps it is 0% to 8%.) This is why stage 2 mixes in text.
3. Give half the training photos the wrong name. What happens to tastes? (The names stay at 100%, because the right one is still the most frequent. Tastes, places and homes fall to between 40% and 90%. To be only half sure of a name, the connector has to put the photo *between* the words, and from there the other answers go wrong.)
4. Replace the eyes' vectors by those of the real SigLIP from the project, for eight things in your kitchen.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
see(picture):
    patches = vision_encoder(picture)            # one vector per patch, frozen at first
    patches = join each 2 × 2 neighbours         # a quarter of the tokens
    return connector(patches)                    # now as wide as word vectors

answer(picture, question):
    sequence = see(picture) + embed(question)
    repeat: append the language model's next token

stage 1: train the connector only, on descriptions
stage 2: train connector + language model, on conversations
         loss only on the answers, never on the picture tokens
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Give a finished language model eyes: train only a connector, and ask about things that no picture taught it."""
import torch
import torch.nn as nn
import torch.nn.functional as F

FACTS = {"lemon":    {"taste": "sour",   "place": "tree",    "home": "bowl"},
         "chili":    {"taste": "hot",    "place": "bush",    "home": "jar"},
         "honey":    {"taste": "sweet",  "place": "hive",    "home": "jar"},
         "salt":     {"taste": "salty",  "place": "sea",     "home": "shaker"},
         "coffee":   {"taste": "bitter", "place": "bush",    "home": "tin"},
         "cherry":   {"taste": "sweet",  "place": "tree",    "home": "bowl"},
         "grapefruit": {"taste": "bitter", "place": "tree",  "home": "bowl"},
         "seaweed":  {"taste": "salty",  "place": "sea",     "home": "tin"}}
QUESTIONS = ["name", "taste", "place", "home"]
WORDS = sorted({w for t, f in FACTS.items() for w in (t, *f.values())} | set(QUESTIONS))
ID = {w: i for i, w in enumerate(WORDS)}

def answer_to(thing, question):
    return thing if question == "name" else FACTS[thing][question]

class Reader(nn.Module):
    """A tiny language model: reads [thing] [question], says the answer. It has only ever seen words."""
    def __init__(self, dim=32):
        super().__init__()
        self.words = nn.Embedding(len(WORDS), dim)
        self.body = nn.Sequential(nn.Linear(2 * dim, 128), nn.GELU(), nn.Linear(128, len(WORDS)))

    def forward(self, first, question):
        return self.body(torch.cat([first, self.words(question)], 1))

def fit(params, loss_fn, steps=600, lr=3e-3):
    opt = torch.optim.Adam(params, lr=lr)
    for _ in range(steps):
        loss = loss_fn()
        opt.zero_grad()
        loss.backward()
        opt.step()

def learn_facts(reader, gen):
    things = list(FACTS)
    def loss():
        t, q = torch.randint(0, 8, (64,), generator=gen), torch.randint(0, 4, (64,), generator=gen)
        text = torch.tensor([ID[things[i]] for i in t])
        right = torch.tensor([ID[answer_to(things[i], QUESTIONS[j])] for i, j in zip(t, q)])
        first = reader.words(text)
        first = first + 0.2 * torch.randn(first.shape, generator=gen)
        return F.cross_entropy(reader(first, torch.tensor([ID[QUESTIONS[j]] for j in q])), right)
    fit(reader.parameters(), loss)

class Eyes:
    """Stands in for a trained vision network: each kind of thing gives a similar vector, whatever the photo."""
    def __init__(self, gen, size=48):
        self.typical, self.gen = torch.randn(8, size, generator=gen), gen

    def look(self, kinds):
        return self.typical[kinds] + 0.5 * torch.randn(len(kinds), 48, generator=self.gen)

def connect(reader, eyes, gen, shown=8):
    """Photos with their names, nothing else. The reader is frozen, the eyes are frozen, only the connector learns."""
    connector = nn.Sequential(nn.Linear(48, 64), nn.GELU(), nn.Linear(64, 32))
    things = list(FACTS)
    names = torch.tensor([ID[t] for t in things])
    def loss():
        kinds = torch.randint(0, shown, (64,), generator=gen)
        ask = torch.full((64,), ID["name"])
        return F.cross_entropy(reader(connector(eyes.look(kinds)), ask), names[kinds])
    fit(connector.parameters(), loss)
    return connector

@torch.no_grad()
def exam(reader, eyes, connector, kinds):
    """Share of right answers to each question about new photos."""
    things, result = list(FACTS), []
    for q in QUESTIONS:
        photos = torch.tensor(kinds).repeat_interleave(100)
        said = reader(connector(eyes.look(photos)), torch.full((len(photos),), ID[q])).argmax(1)
        right = torch.tensor([ID[answer_to(things[k], q)] for k in photos])
        result.append(100 * (said == right).float().mean().item())
    return result

def main() -> None:
    torch.manual_seed(0)
    gen = torch.Generator().manual_seed(1)
    reader, eyes = Reader(), Eyes(gen)
    learn_facts(reader, gen)
    reader.requires_grad_(False)
    untrained = nn.Sequential(nn.Linear(48, 64), nn.GELU(), nn.Linear(64, 32))
    print("photos the connector learned from:  only names, never tastes")
    print("connector      " + "".join(f"{q + '?':>9}" for q in QUESTIONS))
    trained = connect(reader, eyes, gen)
    for name, c in (("untrained", untrained), ("trained", trained)):
        print(f"{name:15}" + "".join(f"{v:8.0f}%" for v in exam(reader, eyes, c, list(range(8)))))
    partly = connect(reader, eyes, gen, shown=6)          # no photo of grapefruit or seaweed, which it has read about
    print("\nconnector that saw six of the eight things")
    for name, kinds in (("six it saw", list(range(6))), ("two it didn't", [6, 7])):
        print(f"{name:15}" + "".join(f"{v:8.0f}%" for v in exam(reader, eyes, partly, kinds)))
    print("\npicture        tokens at 16-pixel patches    after joining 2 x 2")
    for w, h in ((224, 224), (640, 480), (1024, 1024), (1920, 1080), (2480, 3508)):
        n = (w // 16) * (h // 16)
        print(f"{w:4d} x {h:4d}{n:18,d}{n // 4:27,d}")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### The loss falls and it ignores the picture

Swap the pictures in a test batch for others. If the loss hardly changes, the model isn't looking. Usual causes: the connector's output is much larger or smaller than word vectors (compare their lengths), the picture tokens fall outside the attention mask, or the questions can be answered without looking.

### It describes well and reads badly

Resolution. Print the picture as the encoder receives it, and try to read it yourself.

### After training on pictures it writes worse text

You trained the language model on short, dull answers. Lower its learning rate, mix in text conversations, or train it with [LoRA](/ai/llms/fine-tuning-and-lora/).

### Freeze the eyes or not?

Start frozen. With millions of examples, unfreezing at a low learning rate helps, above all for documents, which CLIP-style training hardly covers. The PaliGemma team trains everything, eyes included, from the first stage on.

## Where it shows up

- **Assistants** that take photos and screenshots. **Agents** that operate a computer by looking at it ([Tools and Agents](/ai/llms/tools-and-agents/)).
- **Documents**: invoices, forms, tables, handwriting.
- **Descriptions for blind users**, and captions for training image generators.
- **Robots**, where one more output is added: movements.

> As of December 2026, open families to start from include Qwen3-VL (2 to 235 billion weights), the newer Qwen3.8-27B and Qwen4-35B-A3B, Gemma 4 (from 2 billion weights up), and Molmo. Molmo 3 (December 2026, 4 and 8 billion weights) is strong at places and distances, and for Molmo 2 the training data is open as well. The 12-billion version of Gemma 4 has no vision encoder at all: patches go into the language model through one small layer. The connector has swallowed the eyes.
{: .note}

### The papers

{% include paper.html id="alayrac-2022" %}

{% include paper.html id="li-2023" %}

{% include paper.html id="liu-2023" %}

{% include paper.html id="tong-2024" %}

{% include paper.html id="bai-2025" %}

## Limits

- **It sees through patches.** Counting many small things, exact positions and thin lines stay hard.
- **It fills gaps with habit**, in fluent sentences.
- **A picture is also a way in.** Text inside a picture can carry instructions ([Attacks Through Images](/ai/safety/attacks-through-images/)).
- **Our toy skips attention.** One vector per picture, one question word. The real sequence has hundreds of picture tokens, and the model must find the one that matters.

## Check yourself

<details class="check">
<summary>The connector was trained only on names. Where did "sour" come from?</summary>
<p>From the frozen language model, which had read it. The connector put the photo where the word "lemon" lives, and the rest followed as if the word had been typed.</p>
</details>

<details class="check">
<summary>A VLM misreads "$1,980" as "$1,960" on a receipt. Name two things to check, in order.</summary>
<p>First the size of the picture the encoder really received. Then crop the area with the total and send only that. If it still fails, it is the model's eyes, and a dedicated text recogniser should do the reading.</p>
</details>

<details class="check">
<summary>Why is the loss not computed on the picture tokens?</summary>
<p>They are input, not something to predict. There is no "right next word" at those places. Only the answer is graded.</p>
</details>

<details class="check">
<summary>You process 10,000 scanned pages a day at 8,000 tokens each. What do you try before switching models?</summary>
<p>A lower resolution for pages with large print, tested against a labelled sample. Cropping margins. Extracting text directly when the PDF contains it. And joining patches, if the model offers it.</p>
</details>
