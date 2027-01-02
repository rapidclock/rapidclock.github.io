---
title: "Project: Build a Vision-Language Model"
description: "Connect a finished vision network to a decoder you train yourself, on public photos and captions. Then find out with honest tests what it sees, what it guesses, and how often it invents things."
level: Advanced
time: 40 min
requires:
  python: [torch]
prereqs:
  - /ai/images/pytorch/
  - /ai/multimodal/images-and-text/
  - /ai/multimodal/vision-language-models/
  - /ai/multimodal/multimodal-data-and-tests/
next:
  - /ai/multimodal/multimodal-in-production/
  - /ai/safety/attacks-through-images/
papers:
  - pont-tuset-2019
---

## The problem

On paper it is easy: eyes, connector, language model. You train for an evening, ask "is there a car?" about a street photo, and it says yes. You are thrilled.

Then you ask the same about a photo of a cake. It says yes.

A model that has learned nothing about pictures can write fine sentences and be right half of the time. **How do you build one that looks, and how do you prove to yourself that it does?**

This page is that project: real photos, real captions, labels that people checked, and an ending that we did not embellish.

## Building the idea

### Step 1: What to take and what to train

Eyes are expensive. Google's SigLIP saw billions of pictures with captions. We take its smallest version as it is: 86 million weights, open to everyone (Apache 2.0), never changed by us.

A finished *language model* would be the usual other half. We leave it out on purpose. A model that already knows English would hide what comes from the picture and what from habit. And you have built a GPT, so you can train one here: 4 layers, 256 wide.

| Part | Weights | Trained here? |
| --- | --- | --- |
| Eyes: SigLIP B/16, without its last pooling layer | 86 million | no |
| Connector | 0.5 million | yes |
| Decoder | 3.6 million | yes |

It will never discuss politics with you. It will describe photos in simple words and answer yes-or-no questions.

### Step 2: The data

- **Photos**: 20,000 from the Open Images validation set. Their owners put them on Flickr under a CC BY licence.
- **Captions**: Localized Narratives, for the same photos (CC BY 4.0). People *spoke* while moving the mouse over the picture, so they mention many things.
- **Labels**: for each photo, people confirmed that some things are in it, and that others are *not*. The second half is gold, as [Data and Tests](/ai/multimodal/multimodal-data-and-tests/) explained.

First look at the captions. Read twenty, and you know how they begin:

> "In this image we can see …", "In this picture there is …", "In the image we can observe …"

84% begin like this. A model would spend much of its effort on learning a phrase that says nothing, and every description would open with it. `clean` cuts it off, and the typical caption shrinks from 26 words to 19.

From the labels we make questions, with as many yes as no **for every single thing**: 42,606 questions for training and 2,204 for testing, over 58 kinds of things. Guessing gives exactly 50%.

### Step 3: Look once, train often

The eyes never change, so each photo gives the same vectors every time. We compute them once and store them:

```text
photo → 224 × 224 pixels → 196 patches → SigLIP → 196 vectors
      → average each 2 × 2 neighbours → 49 vectors of 768 numbers
```

For 20,000 photos that is 1.5 gigabytes in 16-bit numbers, and took four processor cores a quarter of an hour. Skip it, and you pay that quarter of an hour again for every pass over the photos.

### Step 4: One sequence

```text
[49 picture tokens] describe the picture <start> a man standing on the grass . <end>
[49 picture tokens] is there a car ? <start> yes <end>
```

Picture tokens may look at each other, and words only at what came before. The loss counts the *answer* and nothing else. Half of the batches are descriptions, half are questions.

### Step 5: Rehearse

As in the [image project](/ai/images/build-an-image-generator/), the program without arguments runs everything on made-up pictures, with coloured discs and bars in place of photos:

```text
  step     40: caption loss 3.01, question loss 2.770  (7 s)
  step     80: caption loss 1.68, question loss 1.358  (15 s)
  step    120: caption loss 0.57, question loss 0.477  (22 s)
  step    160: caption loss 0.33, question loss 0.372  (29 s)
  step    200: caption loss 0.29, question loss 0.357  (35 s)
  step    240: caption loss 0.27, question loss 0.180  (42 s)
  step    280: caption loss 0.25, question loss 0.084  (49 s)
  step    320: caption loss 0.21, question loss 0.056  (56 s)
  step    360: caption loss 0.19, question loss 0.023  (63 s)
  step    400: caption loss 0.17, question loss 0.019  (69 s)
yes-or-no questions        accuracy   says yes
  with the right picture      100%        50%
  with another picture         47%        26%
finds the captioned picture among ten: 92%
a picture never seen in training: a green disc at the bottom left .
the model's description:           a green disc at the bottom left .
```

Read the two lines in the middle. With the right picture it answers every question. With *another* picture it falls to a coin toss. **That drop is what looking means.** A model that ignored the picture would score the same on both lines.

### Step 6: Train it twice

The real run took 40 minutes on four processor cores:

```text
18823 captions, 42606 questions, 1701 words
  step   1000: caption loss 2.34, question loss 0.238  (492 s)
  step   2000: caption loss 1.92, question loss 0.176  (966 s)
  step   3000: caption loss 1.69, question loss 0.133  (1418 s)
  step   4000: caption loss 1.51, question loss 0.091  (1906 s)
  step   5000: caption loss 1.43, question loss 0.060  (2423 s)
```

Then we trained it *again*, with every picture replaced by zeros (`--blind`). It costs the same time again and answers the most important question of the project: what do the words alone give away?

### Step 7: The results

All of this is measured on 1,000 photos that training never touched. The model with eyes:

```text
yes-or-no questions        accuracy   says yes
  with the right picture       85%        51%
  with another picture         50%        33%
finds the captioned picture among ten: 95%
things named in its descriptions that are not in the picture: 8% of 776 checked
```

The blind one:

```text
yes-or-no questions        accuracy   says yes
  with the right picture       50%        75%
  with another picture         50%        75%
finds the captioned picture among ten: 10%
things named in its descriptions that are not in the picture: 44% of 320 checked
```

**It looks.** With the right photo it answers 85% of the questions. With a wrong photo, or none in training, it is at 50%. All of the 35 points between them come through the connector.

**Fluent means nothing.** The blind model describes *every* photo with the same words:

> a person wearing a helmet and holding a stick . in the background there is a wall and we can see some objects .

It is a fine sentence. It is what a caption looks like on average.

**It still makes things up.** Of the things it names, 8% are not in the picture, against 44% for the blind model. Is that one invention in twelve? Not quite, because the labels have mistakes too. Count the captions that *people* wrote for these photos in the same way, and you get 5%. In about half of those cases the thing is plainly there and the label says no, as with the large building in photo 11 of the gallery. So measure people with your yardstick as well, before you blame the model. You still wouldn't let it describe photos for somebody who can't check. It gets 15% of plain yes-or-no questions wrong.

**It repeats itself.** "A door and a door. A door. A door." When a small decoder has said the main thing, it says it again.

**It contradicts itself.** Look at the first photo in the gallery. It writes "an animal", and when you ask whether there is an animal, it says no. Describing and answering were trained as two tasks, and nothing in the training asks them to agree.

**One of our tests was broken.** The first time, the blind model found the right photo among ten in *100%* of the cases. Without eyes! To the blind model all ten are equally likely, and our code took the first of equals, which was always the right one. Now a tie counts as a tenth of a hit, and it gets the 10% it deserves. We would never have noticed with the good model alone, whose 95% was correct. **Run your tests on a model that must fail.**

## What people get wrong

- **"The descriptions sound good, so it works."** The blind model's descriptions sound good too. Look at them in the gallery.
- **"85%, that's a good B."** The floor is 50%. Always say the floor.
- **"It needs a bigger decoder."** Ours has nearly learned the training questions by heart: its loss on them is 0.06, where blind guessing costs 0.35. On new photos it gets 85%. It has room enough. More photos help only a little: with half of them we got 84%. So where is the limit? Leave the decoder out, and train one [logistic regression](/ai/ml/logistic-regression/) for each thing on the average of the 49 stored vectors. That gets 86%, with half of the photos. The decoder already finds what the vectors hold. The next thing to try is better eyes, or cleaner labels.
- **"Fine-tune everything from the start."** The eyes have seen billions of pictures and you have 20,000. At the start the connector sends them senseless gradients, too.

## Try it yourself

{% include viz.html type="reader-gallery" %}

Photos that the model never saw in training, and what it wrote, word for word. We didn't pick them by how well the answers look. They are the first twelve test photos without people that have at least two things confirmed present and two confirmed absent.

1. Go through the photos. Mark for yourself what is right, what is wrong, and what is *invented*.
2. Switch to **Blind**. It gets no picture. Notice how natural its sentence sounds, and that it never changes.
3. Compare the yes-or-no answers of both. (Over all twelve photos the one with eyes gets 41 of 54 right, the blind one 29.) "Wrong" means that the *label* says something else. Labels have mistakes: look at the building in photo 11 and at the tree in photo 9.

Photos from Open Images, squeezed to a square as the model gets them, under [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), in order: [Ed Bierman](https://www.flickr.com/photos/edbierman/9525765092), [charlene mcbride](https://www.flickr.com/photos/ursonate/8004826543), [Marriott Sandestin](https://www.flickr.com/photos/marriottsandestin/3682187364), [\~Peace-june](https://www.flickr.com/photos/peace-june/15376267718), [準建築人手札網站 Forgemind ArchiMedia](https://www.flickr.com/photos/eager/8432399814), [Les Chatfield](https://www.flickr.com/photos/elsie/19273454654), [Justin Houk](https://www.flickr.com/photos/geopdx/5193165548), [Karen Roe](https://www.flickr.com/photos/karen_roe/7856710616), [Alfred Moya](https://www.flickr.com/photos/alfredmoya/4115712803/), Lin Pernille Photography (the photographer's page is no longer online), [Brian Giesen](https://www.flickr.com/photos/briangiesen/3420482079), [Lalithamba](https://www.flickr.com/photos/45835639@N04/5460707463). Descriptions by people: Localized Narratives, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Getting the data ready

- **Shrink while downloading.** The originals have about a million pixels each. Stored at 256 × 256, 20,000 photos need about 400 megabytes.
- **Squeeze, don't crop.** Our first version cut each photo to its middle square, as is usual for sorting photos into classes. But a caption goes on mentioning the car at the edge, and the label still says "car". So the model was taught to see things that weren't there, and tested on them too. A reviewer found it, not our tests: the numbers looked fine. Now the whole photo is squeezed to a square. Things look a little thin or wide, and nothing is lost. Then we trained again, and this is the instructive part: the scores hardly moved. 86% became 85%, and 93% on the ten-photo test became 95%, which is no more than chance between two runs. **A mistake in the data can leave your numbers untouched.** Look at pictures and labels side by side.
- **Split by photo.** The last 1,000 photos never appear in training, with none of their captions or questions. Splitting by *question* would put the same photo on both sides.
- **Balance inside each kind of thing**, and not only overall. Otherwise "is there a person" is mostly yes and "is there a bus" mostly no, and the blind model learns exactly that.
- **Rare words** that occur fewer than five times become `<unknown>`, and the model may not say it.
- **People are in these photos.** They were public, and nobody asked the people shown. For learning on your own machine that is common practice. For a product you need more thought than that.

## Build it by hand

The program is under "In code" and as a file: <a href="/assets/labs/vision_language_model.py" download>vision_language_model.py</a>. You need PyTorch, NumPy and Pillow, about 3 gigabytes of disk, and patience for the download. Almost 7 gigabytes come through the line, because each photo arrives at full size and is shrunk on your machine. With `--images 5000` it is a little over 2.

Below are the main parts, in the order in which they run. They use the imports, the constants and a few small helpers of the file, so read them here and run the file.

### Build 1: Cleaner captions

```python
def clean(caption: str) -> list[str]:
    """Lower case, and without the "In this image we can see" that opens nearly every sentence."""
    words = []
    for sentence in re.split(r"[.!?]+", caption.lower()):
        said = re.findall(r"[a-z0-9]+(?:'[a-z]+)?", OPENING.sub("", sentence.strip()))
        words += said + ["."] if said else []
    return words
```

The long pattern grew by looking. Print the 50 most frequent openings, add a case, print again.

### Build 2: Balanced questions

```python
def questions(folder: Path, keep, rng):
    """Yes-or-no questions from labels that people checked. As many yes as no for every kind of thing."""
    names = {row[0]: row[1].lower() for row in csv.reader(open(folder / "names.csv"))}
    pools = collections.defaultdict(lambda: ([], []))
    for row in csv.DictReader(open(folder / "labels.csv")):
        thing = names.get(row["LabelName"])
        if thing in THINGS and row["ImageID"] in keep:
            pools[thing][int(float(row["Confidence"]))].append(row["ImageID"])
    out = []
    for thing, (no, yes) in sorted(pools.items()):
        n = min(len(no), len(yes))
        for ids, answer in ((no, "no"), (yes, "yes")):
            out += [(ids[i], f"is there a {thing} ?", answer) for i in rng.permutation(len(ids))[:n]]
    return out
```

### Build 3: A question and its answer as numbers

```python
def pack(words, prompt, answer, longest):
    """prompt <start> answer <end>, padded. Targets are the next word, and only the answer is graded."""
    p, a = words.encode(prompt.split()) + [START], (words.encode(answer)[:longest] + [END])
    row = (p + a + [PAD] * (longest + 12))[:longest + 12]
    target = [-100] * (len(p) - 1) + a
    return row[:-1], (target + [-100] * (longest + 12))[:longest + 11]
```

-100 is PyTorch's sign for "don't grade this place". So the model is never asked to predict the question.

### Build 4: Eyes from a file

```python
class Eyes(nn.Module):
    """A Vision Transformer: 224 x 224 pixels, 14 x 14 patches, 12 blocks. The weights come from a public file."""
    def __init__(self, file):
        super().__init__()
        self.patch, self.place = nn.Linear(16 * 16 * 3, WIDTH), nn.Parameter(torch.zeros(1, 196, WIDTH))
        self.blocks, self.norm = nn.ModuleList(EyeBlock() for _ in range(12)), nn.LayerNorm(WIDTH, eps=1e-6)
        store = np.load(file)                              # plain arrays: opening this file cannot run anybody's code

        def fill(layer, name):
            tensors = {k: torch.tensor(store[f"params/img/{name}/{k}"]) for k in ("kernel", "scale", "bias")
                       if f"params/img/{name}/{k}" in store}
            layer.bias.data = tensors["bias"].reshape(-1)
            layer.weight.data = (tensors["kernel"].reshape(layer.in_features, -1).T.contiguous() if "kernel" in tensors
                                 else tensors["scale"])
        fill(self.patch, "embedding")
        fill(self.norm, "Transformer/encoder_norm")
        self.place.data = torch.tensor(store["params/img/pos_embedding"])
        for i, b in enumerate(self.blocks):
            at = f"Transformer/encoderblock_{i}/"
            for layer, name in ((b.norm1, "LayerNorm_0"), (b.norm2, "LayerNorm_1"), (b.up, "MlpBlock_0/Dense_0"),
                                (b.down, "MlpBlock_0/Dense_1")):
                fill(layer, at + name)
            for part in ("query", "key", "value", "out"):
                fill(getattr(b, part), at + "MultiHeadDotProductAttention_0/" + part)
        self.requires_grad_(False)

    def forward(self, x):
        """Pictures in -1..1 to 49 vectors each: 196 patches, averaged in squares of four."""
        n = len(x)
        x = x.view(n, 3, 14, 16, 14, 16).permute(0, 2, 4, 3, 5, 1).reshape(n, 196, -1)
        x = self.patch(x) + self.place
        for block in self.blocks:
            x = block(x)
        grid = self.norm(x).view(n, 7, 2, 7, 2, WIDTH)
        return grid.mean((2, 4)).flatten(1, 2)
```

This is the Vision Transformer that you know. `fill` copies Google's numbers into our layers. The file contains plain arrays. Many model files on the web are *programs* in disguise, which run when you load them. Prefer formats that can only hold numbers.

If one array lands in the wrong place, nothing crashes and the vectors are garbage. We checked by matching photos with captions, as in [Images and Text](/ai/multimodal/images-and-text/): among 300 captions it finds the right one for 57% of the photos. Garbage would manage one in 300.

### Build 5: Connector and decoder

```python
class PictureReader(nn.Module):
    """The picture's vectors, turned by the connector into something like words, stand in front of the text."""
    def __init__(self, vocabulary, dim=256, depth=4, heads=4, drop=.1):
        super().__init__()
        self.connector = nn.Sequential(nn.LayerNorm(WIDTH), nn.Linear(WIDTH, 2 * dim), nn.GELU(), nn.Linear(2 * dim, dim))
        self.words = nn.Embedding(vocabulary, dim)
        self.place = nn.Parameter(torch.randn(1, SEEN + LONGEST + 12, dim) * .02)
        self.blocks = nn.ModuleList(Block(dim, heads, drop) for _ in range(depth))
        self.norm = nn.LayerNorm(dim)
        nn.init.normal_(self.words.weight, std=.02)

    def forward(self, seen, text):
        x = torch.cat([self.connector(seen.float()), self.words(text)], 1)
        n = x.shape[1]
        x = x + self.place[:, :n]
        mask = torch.ones(n, n, dtype=torch.bool, device=x.device).tril()
        mask[:SEEN, :SEEN] = True                          # picture tokens see each other, words see only what came before
        for block in self.blocks:
            x = block(x, mask)
        return self.norm(x[:, SEEN:]) @ self.words.weight.T    # the same table reads words and scores them
```

The connector is the first line of `__init__`. Everything after it is your GPT, with a different mask.

### Build 6: Answering

```python
@torch.no_grad()
def answer(model, words, seen, prompt, longest=LONGEST):
    """Greedy: always take the most likely next word."""
    model.eval()
    ids = torch.tensor([words.encode(prompt.split()) + [START]] * len(seen), device=DEVICE)
    asked, done = ids.shape[1], torch.zeros(len(seen), dtype=torch.bool, device=DEVICE)
    for _ in range(longest):
        scores = model(seen, ids)[:, -1]
        scores[:, [PAD, START, UNKNOWN]] = -1e9
        following = scores.argmax(1).masked_fill(done, END)
        ids, done = torch.cat([ids, following[:, None]], 1), done | (following == END)
        if done.all():
            break
    return [words.decode([i for i in row if i != END]) for row in ids[:, asked:].tolist()]
```

### Build 7: Right picture, wrong picture

```python
@torch.no_grad()
def yes_or_no(model, words, seen, index, asked, wrong_picture=False, batch=200):
    """Accuracy on the questions, and the share of answers that are yes."""
    model.eval()
    yes, no, right, said = words.ids["yes"], words.ids["no"], 0, 0
    keys = np.array([index[k] for k, _, _ in asked])
    if wrong_picture:
        keys = np.random.default_rng(0).permutation(keys)
    groups = collections.defaultdict(list)
    for j, (_, q, _) in enumerate(asked):
        groups[len(q.split())].append(j)
    for js in groups.values():
        for i in range(0, len(js), batch):
            part = js[i:i + batch]
            ids = torch.tensor([words.encode(asked[j][1].split()) + [START] for j in part], device=DEVICE)
            s = model(torch.as_tensor(np.asarray(seen[keys[part]])).to(DEVICE), ids)[:, -1]
            guess = (s[:, yes] > s[:, no]).cpu().numpy()
            right += (guess == np.array([asked[j][2] == "yes" for j in part])).sum()
            said += guess.sum()
    return 100 * right / len(asked), 100 * said / len(asked)
```

`wrong_picture` hands each question the vectors of a different photo. One line, and it is the best test in the program.

### Build 8: Counting inventions

```python
def invented(descriptions, folder: Path):
    """Of the things a description names, and that people checked for that photo, how many are not there?"""
    names = {row[0]: row[1].lower() for row in csv.reader(open(folder / "names.csv"))}
    truth = collections.defaultdict(dict)
    for row in csv.DictReader(open(folder / "labels.csv")):
        if row["ImageID"] in descriptions:
            truth[row["ImageID"]][names.get(row["LabelName"])] = float(row["Confidence"]) > 0
    named = [there for key, text in descriptions.items() for thing, there in truth[key].items()
             if thing in THINGS and re.search(rf"\b{thing}s?\b", text)]
    return 100 * (1 - np.mean(named)), len(named)
```

It only counts things that people checked for this photo, so it doesn't punish the model for seeing something that nobody labelled.

### Check it

1. Run the rehearsal: right picture near 100%, another picture near 50%.
2. `download`, then `encode`, then `train`. Each can be interrupted and started again. On a recent NVIDIA card or server processor add `--half`, as we did. If you change the data, use a new `--folder`, or the old save points will be continued.
3. `train --blind` for the comparison.
4. `evaluate`, and `evaluate --blind`.
5. `ask photo.jpg "is there a dog ?"` with a photo of your own. Leave the space before the question mark, as our simple word splitter wants it.

**Break it on purpose.** Give the training the wrong pictures. In `train`, shuffle them within the batch by adding `[torch.randperm(len(i))]` at the end of the line that begins with `picture =`. Then rehearse:

```text
  step    400: caption loss 0.49, question loss 0.352  (64 s)
yes-or-no questions        accuracy   says yes
  with the right picture       50%         0%
  with another picture         50%         0%
finds the captioned picture among ten: 26%
a picture never seen in training: a green disc at the bottom left .
the model's description:           a red bar at the top right .
```

The caption loss fell from about 3 to 0.49, since grammar can be learned without eyes. The description is a perfect sentence about some other picture. The two lines of the test are the same, and finding the right picture among ten drops from 92% to 26%. (It isn't 10%, because in a shuffled batch one picture, on average, still gets its own text, and the model learns a little from that. Write `.roll(1, 0)` instead, which moves every picture on by one place, and it is 9%.) If your own project shows this pattern, look for a mix-up between pictures and texts.

(The question loss got stuck at 0.35 for a reason. It is the average over two tokens: the answer, a coin toss that costs [0.69](/ai/math/entropy-and-cross-entropy/), and the `<end>` after it, which is always right.)

### Take it further

1. Use all 41,000 photos. How much do the scores gain from twice the data? (Probably little. We went the other way: half of the photos and half of the steps gave 84% right, 92% among ten and 9% invented, instead of 85%, 95% and 8%. For all of them use `--images 41620` and `--steps 10000`. Delete `reader.pt` first. The list of words grows with the captions, and the old model stops the program with `size mismatch for words.weight`.)
2. Pass on all 196 vectors instead of 49. Does it see small things better? (No. We let our half-sized model go on for 600 steps with all 196 vectors, and for comparison with its 49. Both are right in 84% of the questions, and of the things that fill less than 2% of the photo they find 69% and 72%. Each step takes 2.6 times as long. In the eyes, every patch has already looked at all the others, so averaging four neighbours loses little. If you try it, set `SEEN` to 196, let `Eyes.forward` return `self.norm(x)`, and delete `encoded.txt` and `reader.pt`. Otherwise `encode` takes its work for finished and keeps the 49.)
3. Add questions about *colour*, made from the captions. Remember to balance them. (A caption never says what is missing. So take the "no" from photos where it gives the same thing another colour: "is the car red ?" for a white car. Without balancing, the usual answer for each thing and colour is right in 94% of the cases. With 1,762 balanced questions, our half-sized model from exercise 1 went from 51% to 63% on new photos, and with another picture it stayed at 51%. Your 1,000 test photos hold only about 160 such questions, so your score can easily be off by four points.)
4. Replace the decoder by a small finished language model and train only the connector. What becomes better, and what becomes harder to judge? (A finished model writes better sentences, if it knows the words. Ours in [Stage 8 of the capstone](/ai/capstone/eyes/) didn't, and not one description was right, although the connector let it find the right picture among ten in about 40% of the cases. Harder to judge is where a sentence comes from, the picture or the habit. So train a blind twin here too.)
5. Test it with the harmless attacks from [Attacks Through Images](/ai/safety/attacks-through-images/): put a label "car" on a photo of a cat. (We drew a white sign at the lower edge of 150 photos whose captions name no vehicle. Without it, the half-sized model said yes to "is there a car ?" for 10% of them. With "car" on the sign it was 61%, and with "tree" 9%.)
6. Let it say "I don't know": when yes and no are nearly equally likely, count the answer separately. How much does the accuracy of the rest rise? (The half-sized model is right in 84% of all questions. Let it keep silent whenever its likelier answer gets less than 80%. That happens with every tenth question, and the rest is right in 88%. Of the answers that it keeps back, only half would have been right.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
once:      vectors = frozen_eyes(photo), averaged to 49 per photo, stored

training:  sequence = connector(vectors) + words(prompt <start> answer <end>)
           mask: picture sees picture; words see picture and earlier words
           loss on the answer only
           alternate descriptions and balanced yes-or-no questions

testing, on photos never seen:
           accuracy with the right picture
           accuracy with another picture        → must drop
           the same for a model trained blind   → the floor
           which of ten pictures fits a caption
           things it names that are not there
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""A small vision-language model: a trained vision network, a connector, and a decoder that answers about pictures.

    python vision_language_model.py                       rehearsal on made-up pictures: does every part work?
    python vision_language_model.py download              photos, captions, checked labels and the vision network
    python vision_language_model.py encode                look at every photo once and store what the network saw
    python vision_language_model.py train                 train the connector and the decoder
    python vision_language_model.py ask photo.jpg "is there a car ?"        or: "describe the picture"
    python vision_language_model.py evaluate              measure it, with and without the picture
"""
import argparse
import collections
import csv
import http.client
import io
import json
import math
import re
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

DEVICE = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"
GOOGLE = "https://storage.googleapis.com/"
FILES = {"captions.jsonl": GOOGLE + "localized-narratives/annotations/open_images_validation_captions.jsonl",
         "labels.csv": GOOGLE + "openimages/v7/oidv7-val-annotations-human-imagelabels.csv",
         "names.csv": GOOGLE + "openimages/v7/oidv7-class-descriptions.csv",
         "siglip.npz": GOOGLE + "big_vision/siglip/webli_en_b16_224_63724782.npz"}
PHOTO = "https://open-images-dataset.s3.amazonaws.com/validation/{}.jpg"
THINGS = """person, man, woman, girl, boy, clothing, dress, hat, glasses, human face, animal, dog, cat, bird, fish, horse, insect,
    tree, flower, grass, plant, building, house, tower, window, door, bridge, road, car, wheel, truck, bus, train, airplane, boat,
    bicycle, motorcycle, food, fruit, vegetable, dessert, cake, drink, bottle, table, chair, furniture, lamp, toy, book, computer,
    camera, mobile phone, guitar, musical instrument, sports equipment, swimming pool, beach, mountain, sky, water"""
THINGS = [thing.strip() for thing in THINGS.replace("\n", " ").split(",")]
SEEN, WIDTH, LONGEST = 49, 768, 48                        # picture tokens, numbers in each, words in a caption
PAD, START, END, UNKNOWN = 0, 1, 2, 3
DESCRIBE = "describe the picture"
TESTS = 1000                                              # photos kept out of training


# ---- 1. data -----------------------------------------------------------------------------------------------------
def download(folder: Path, count: int) -> None:
    """Fetch the four files, then the photos. Each is squeezed to 256 x 256 pixels, not cropped: a crop
    would cut off things that its caption and its labels still mention."""
    from PIL import Image
    (folder / "photos").mkdir(parents=True, exist_ok=True)
    for name, url in FILES.items():
        if not (folder / name).exists():
            print("fetching", name)
            urllib.request.urlretrieve(url, folder / "part")
            (folder / "part").rename(folder / name)

    def fetch(key):
        path = folder / "photos" / f"{key}.jpg"
        if path.exists():
            return
        try:
            with urllib.request.urlopen(PHOTO.format(key), timeout=30) as r:
                picture = Image.open(io.BytesIO(r.read())).convert("RGB")
            picture.resize((256, 256), Image.Resampling.BICUBIC).save(path.with_suffix(".part"), "JPEG", quality=88)
            path.with_suffix(".part").rename(path)
        except (OSError, http.client.HTTPException) as error:
            print("skipped", key, error)                   # one lost photo must not stop thousands
    keys = sorted({json.loads(line)["image_id"] for line in open(folder / "captions.jsonl")})[:count]
    with ThreadPoolExecutor(16) as pool:
        list(pool.map(fetch, keys))


OPENING = re.compile(r"^(?:as we can see )?(?:this (?:image|picture|photo) (?:consists of|contains|shows) )?(?:(?:here )?(?:in|on|at|from|to) (?:this|the) [a-z ]{0,30}?(?:image|picture|photo|photograph|pic)\b[ ,]*)?"
                     r"(?:here )?(?:(?:i|we|you|one) (?:can |could )?(?:also |even |clearly )?(?:see|observe|find|notice|view)(?: that| like)? ?)?"
                     r"(?:(?:there|here) (?:is|are) (?:also )?)?")


def clean(caption: str) -> list[str]:
    """Lower case, and without the "In this image we can see" that opens nearly every sentence."""
    words = []
    for sentence in re.split(r"[.!?]+", caption.lower()):
        said = re.findall(r"[a-z0-9]+(?:'[a-z]+)?", OPENING.sub("", sentence.strip()))
        words += said + ["."] if said else []
    return words


def questions(folder: Path, keep, rng):
    """Yes-or-no questions from labels that people checked. As many yes as no for every kind of thing."""
    names = {row[0]: row[1].lower() for row in csv.reader(open(folder / "names.csv"))}
    pools = collections.defaultdict(lambda: ([], []))
    for row in csv.DictReader(open(folder / "labels.csv")):
        thing = names.get(row["LabelName"])
        if thing in THINGS and row["ImageID"] in keep:
            pools[thing][int(float(row["Confidence"]))].append(row["ImageID"])
    out = []
    for thing, (no, yes) in sorted(pools.items()):
        n = min(len(no), len(yes))
        for ids, answer in ((no, "no"), (yes, "yes")):
            out += [(ids[i], f"is there a {thing} ?", answer) for i in rng.permutation(len(ids))[:n]]
    return out


def made_up(n: int, rng):
    """Rehearsal data: one coloured shape in one of nine places. A 'picture' is 7 x 7 tiles of 16 x 16 pixels."""
    colours = {"red": (1, -1, -1), "green": (-1, 1, -1), "blue": (-1, -1, 1), "white": (1, 1, 1)}
    seen, captions, asked = np.full((n, 112, 112, 3), -.8, np.float32), {}, []
    y, x = np.mgrid[0:112, 0:112]
    for i in range(n):
        c, s = rng.choice(list(colours)), rng.choice(["disc", "bar"])
        h, v = rng.integers(0, 3, 2)
        cx, cy = 24 + 32 * h, 24 + 32 * v
        ink = (x - cx) ** 2 + (y - cy) ** 2 < 400 if s == "disc" else (abs(x - cx) < 22) & (abs(y - cy) < 8)
        seen[i][ink] = colours[c]
        captions[i] = f"a {c} {s} at the {['top', 'middle', 'bottom'][v]} {['left', 'centre', 'right'][h]} .".split()
        other = rng.choice([k for k in colours if k != c])
        asked += [(i, f"is there a {c} {s} ?", "yes"), (i, f"is there a {other} {s} ?", "no")]
    tiles = seen.reshape(n, 7, 16, 7, 16, 3).transpose(0, 1, 3, 2, 4, 5).reshape(n, SEEN, WIDTH)
    return torch.tensor(tiles), captions, asked


class Words:
    """The vocabulary: every word that occurs at least `least` times. The rest become <unknown>."""
    def __init__(self, texts=None, least=5, words=None):
        if words is None:
            counts = collections.Counter(w for t in texts for w in t)
            words = ["<pad>", "<start>", "<end>", "<unknown>"] + sorted(w for w, c in counts.items() if c >= least)
        self.words, self.ids = words, {w: i for i, w in enumerate(words)}

    def encode(self, words):
        return [self.ids.get(w, UNKNOWN) for w in words]

    def decode(self, ids):
        return " ".join(self.words[i] for i in ids)


def pack(words, prompt, answer, longest):
    """prompt <start> answer <end>, padded. Targets are the next word, and only the answer is graded."""
    p, a = words.encode(prompt.split()) + [START], (words.encode(answer)[:longest] + [END])
    row = (p + a + [PAD] * (longest + 12))[:longest + 12]
    target = [-100] * (len(p) - 1) + a
    return row[:-1], (target + [-100] * (longest + 12))[:longest + 11]


# ---- 2. the eyes: SigLIP, a vision network trained by Google on pictures and their web captions ------------------------
class EyeBlock(nn.Module):
    def __init__(self, d=WIDTH, heads=12):
        super().__init__()
        self.heads, self.norm1, self.norm2 = heads, nn.LayerNorm(d, eps=1e-6), nn.LayerNorm(d, eps=1e-6)
        self.query, self.key, self.value, self.out = (nn.Linear(d, d) for _ in range(4))
        self.up, self.down = nn.Linear(d, 4 * d), nn.Linear(4 * d, d)

    def forward(self, x):
        h = self.norm1(x)
        q, k, v = (f(h).view(*h.shape[:2], self.heads, -1).transpose(1, 2) for f in (self.query, self.key, self.value))
        x = x + self.out(F.scaled_dot_product_attention(q, k, v).transpose(1, 2).flatten(2))
        return x + self.down(F.gelu(self.up(self.norm2(x)), approximate="tanh"))


class Eyes(nn.Module):
    """A Vision Transformer: 224 x 224 pixels, 14 x 14 patches, 12 blocks. The weights come from a public file."""
    def __init__(self, file):
        super().__init__()
        self.patch, self.place = nn.Linear(16 * 16 * 3, WIDTH), nn.Parameter(torch.zeros(1, 196, WIDTH))
        self.blocks, self.norm = nn.ModuleList(EyeBlock() for _ in range(12)), nn.LayerNorm(WIDTH, eps=1e-6)
        store = np.load(file)                              # plain arrays: opening this file cannot run anybody's code

        def fill(layer, name):
            tensors = {k: torch.tensor(store[f"params/img/{name}/{k}"]) for k in ("kernel", "scale", "bias")
                       if f"params/img/{name}/{k}" in store}
            layer.bias.data = tensors["bias"].reshape(-1)
            layer.weight.data = (tensors["kernel"].reshape(layer.in_features, -1).T.contiguous() if "kernel" in tensors
                                 else tensors["scale"])
        fill(self.patch, "embedding")
        fill(self.norm, "Transformer/encoder_norm")
        self.place.data = torch.tensor(store["params/img/pos_embedding"])
        for i, b in enumerate(self.blocks):
            at = f"Transformer/encoderblock_{i}/"
            for layer, name in ((b.norm1, "LayerNorm_0"), (b.norm2, "LayerNorm_1"), (b.up, "MlpBlock_0/Dense_0"),
                                (b.down, "MlpBlock_0/Dense_1")):
                fill(layer, at + name)
            for part in ("query", "key", "value", "out"):
                fill(getattr(b, part), at + "MultiHeadDotProductAttention_0/" + part)
        self.requires_grad_(False)

    def forward(self, x):
        """Pictures in -1..1 to 49 vectors each: 196 patches, averaged in squares of four."""
        n = len(x)
        x = x.view(n, 3, 14, 16, 14, 16).permute(0, 2, 4, 3, 5, 1).reshape(n, 196, -1)
        x = self.patch(x) + self.place
        for block in self.blocks:
            x = block(x)
        grid = self.norm(x).view(n, 7, 2, 7, 2, WIDTH)
        return grid.mean((2, 4)).flatten(1, 2)


def open_photo(path):
    from PIL import Image
    p = Image.open(path).convert("RGB").resize((224, 224), Image.Resampling.BICUBIC)
    return torch.tensor(np.asarray(p, np.float32)).permute(2, 0, 1) / 127.5 - 1


def encode(folder: Path, count: int, half: bool, batch=32) -> None:
    """Run the frozen eyes over every photo once. Each photo becomes 49 x 768 numbers, in 16 bits."""
    photos = sorted((folder / "photos").glob("*.jpg"))[:count]
    eyes, start = Eyes(folder / "siglip.npz").to(DEVICE).eval(), time.time()
    shape, progress, listed = (len(photos), SEEN, WIDTH), folder / "encoded.txt", folder / "seen.json"
    names, first = json.dumps([p.stem for p in photos]), 0
    if progress.exists() and listed.exists() and listed.read_text() == names:
        first = int(progress.read_text())                  # an earlier run got this far with exactly these photos
    progress.write_text(str(first))
    listed.write_text(names)                               # row i of the store belongs to photo i of this list
    store = np.lib.format.open_memmap(folder / "seen.npy", "r+" if first else "w+", np.float16, shape)
    with ThreadPoolExecutor(2) as pool, torch.no_grad(), torch.autocast(DEVICE, dtype=torch.bfloat16, enabled=half):
        for i in range(first, len(photos), batch):
            x = torch.stack(list(pool.map(open_photo, photos[i:i + batch]))).to(DEVICE)
            store[i:i + batch] = eyes(x).float().cpu().numpy()
            if i // batch % 25 == 0:
                store.flush()
                progress.write_text(str(i + batch))
                print(f"  {i + len(x)} of {len(photos)} photos ({time.time() - start:.0f} s)", flush=True)
    store.flush()
    progress.write_text(str(len(photos)))


# ---- 3. the connector and the decoder ----------------------------------------------------------------------------------
class Block(nn.Module):
    def __init__(self, dim, heads, drop):
        super().__init__()
        self.heads, self.drop = heads, drop
        self.norm1, self.norm2 = nn.LayerNorm(dim), nn.LayerNorm(dim)
        self.qkv, self.out = nn.Linear(dim, 3 * dim), nn.Linear(dim, dim)
        self.mlp = nn.Sequential(nn.Linear(dim, 4 * dim), nn.GELU(), nn.Linear(4 * dim, dim), nn.Dropout(drop))

    def forward(self, x, mask):
        q, k, v = self.qkv(self.norm1(x)).view(*x.shape[:2], 3, self.heads, -1).permute(2, 0, 3, 1, 4)
        h = F.scaled_dot_product_attention(q, k, v, attn_mask=mask)
        x = x + F.dropout(self.out(h.transpose(1, 2).flatten(2)), self.drop, self.training)
        return x + self.mlp(self.norm2(x))


class PictureReader(nn.Module):
    """The picture's vectors, turned by the connector into something like words, stand in front of the text."""
    def __init__(self, vocabulary, dim=256, depth=4, heads=4, drop=.1):
        super().__init__()
        self.connector = nn.Sequential(nn.LayerNorm(WIDTH), nn.Linear(WIDTH, 2 * dim), nn.GELU(), nn.Linear(2 * dim, dim))
        self.words = nn.Embedding(vocabulary, dim)
        self.place = nn.Parameter(torch.randn(1, SEEN + LONGEST + 12, dim) * .02)
        self.blocks = nn.ModuleList(Block(dim, heads, drop) for _ in range(depth))
        self.norm = nn.LayerNorm(dim)
        nn.init.normal_(self.words.weight, std=.02)

    def forward(self, seen, text):
        x = torch.cat([self.connector(seen.float()), self.words(text)], 1)
        n = x.shape[1]
        x = x + self.place[:, :n]
        mask = torch.ones(n, n, dtype=torch.bool, device=x.device).tril()
        mask[:SEEN, :SEEN] = True                          # picture tokens see each other, words see only what came before
        for block in self.blocks:
            x = block(x, mask)
        return self.norm(x[:, SEEN:]) @ self.words.weight.T    # the same table reads words and scores them


@torch.no_grad()
def answer(model, words, seen, prompt, longest=LONGEST):
    """Greedy: always take the most likely next word."""
    model.eval()
    ids = torch.tensor([words.encode(prompt.split()) + [START]] * len(seen), device=DEVICE)
    asked, done = ids.shape[1], torch.zeros(len(seen), dtype=torch.bool, device=DEVICE)
    for _ in range(longest):
        scores = model(seen, ids)[:, -1]
        scores[:, [PAD, START, UNKNOWN]] = -1e9
        following = scores.argmax(1).masked_fill(done, END)
        ids, done = torch.cat([ids, following[:, None]], 1), done | (following == END)
        if done.all():
            break
    return [words.decode([i for i in row if i != END]) for row in ids[:, asked:].tolist()]


# ---- 4. training -------------------------------------------------------------------------------------------------------
def train(seen, index, captions, asked, steps, words, size, batch=64, point=None, half=False, blind=False):
    """Half the batches are captions, half are questions. `blind` hides the picture, for comparison."""
    torch.manual_seed(0)
    long = [(index[k], *pack(words, DESCRIBE, c, LONGEST)) for k, c in captions]
    short = [(index[k], *pack(words, q, [a], 1)) for k, q, a in asked]
    sets = [[torch.tensor(np.array(column)) for column in zip(*rows)] for rows in (long, short)]
    model = PictureReader(len(words.words), **size).to(DEVICE)
    decay = [p for p in model.parameters() if p.ndim > 1]
    opt = torch.optim.AdamW([{"params": decay, "weight_decay": .05},
                             {"params": [p for p in model.parameters() if p.ndim < 2], "weight_decay": 0}], lr=1e-3, betas=(.9, .98))
    first, totals, start = 0, [[], []], time.time()
    if point and point.exists():
        kept = torch.load(point, map_location=DEVICE, weights_only=True)
        model.load_state_dict(kept["model"])
        opt.load_state_dict(kept["opt"])
        first = kept["step"]
        print(f"  continuing from step {first}")
    for step in range(first + 1, steps + 1):
        kind = step % 2
        rows, text, target = sets[kind]
        i = torch.randint(0, len(rows), (batch * (1 + kind),))
        picture = torch.as_tensor(np.asarray(seen[rows[i].numpy()])).to(DEVICE)
        for group in opt.param_groups:
            group["lr"] = 1e-3 * min(1, step / min(400, steps / 5)) * (.52 + .48 * math.cos(math.pi * step / steps))
        with torch.autocast(DEVICE, dtype=torch.bfloat16, enabled=half):
            scores = model(picture * 0 if blind else picture, text[i].to(DEVICE))
        loss = F.cross_entropy(scores.float().flatten(0, 1), target[i].to(DEVICE).flatten(), ignore_index=-100)
        opt.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        totals[kind].append(loss.item())
        if step % max(2, steps // 10) == 0:
            print(f"  step {step:6d}: caption loss {np.mean(totals[0]):.2f}, question loss {np.mean(totals[1]):.3f}"
                  f"  ({time.time() - start:.0f} s)", flush=True)
            totals = [[], []]
        if point and (step % 250 == 0 or step == steps):
            torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "step": step}, point.with_suffix(".part"))
            point.with_suffix(".part").replace(point)
    return model


def prepare(folder: Path):
    """Captions and questions, split by photo: the last TESTS photos are never trained on."""
    order = json.loads((folder / "seen.json").read_text())
    if int((folder / "encoded.txt").read_text()) < len(order):
        raise SystemExit("not every photo is encoded yet: run encode again")
    index = {k: i for i, k in enumerate(order)}
    training, test = set(order[:-TESTS]), set(order[-TESTS:])
    captions = {True: [], False: []}
    for line in open(folder / "captions.jsonl"):
        row = json.loads(line)
        if row["image_id"] in index:
            words = clean(row["caption"])
            if len(words) > 3:
                captions[row["image_id"] in training].append((row["image_id"], words))
    rng = np.random.default_rng(0)
    return index, captions[True], captions[False], questions(folder, training, rng), questions(folder, test, rng)


# ---- 5. evaluation -----------------------------------------------------------------------------------------------------
@torch.no_grad()
def yes_or_no(model, words, seen, index, asked, wrong_picture=False, batch=200):
    """Accuracy on the questions, and the share of answers that are yes."""
    model.eval()
    yes, no, right, said = words.ids["yes"], words.ids["no"], 0, 0
    keys = np.array([index[k] for k, _, _ in asked])
    if wrong_picture:
        keys = np.random.default_rng(0).permutation(keys)
    groups = collections.defaultdict(list)
    for j, (_, q, _) in enumerate(asked):
        groups[len(q.split())].append(j)
    for js in groups.values():
        for i in range(0, len(js), batch):
            part = js[i:i + batch]
            ids = torch.tensor([words.encode(asked[j][1].split()) + [START] for j in part], device=DEVICE)
            s = model(torch.as_tensor(np.asarray(seen[keys[part]])).to(DEVICE), ids)[:, -1]
            guess = (s[:, yes] > s[:, no]).cpu().numpy()
            right += (guess == np.array([asked[j][2] == "yes" for j in part])).sum()
            said += guess.sum()
    return 100 * right / len(asked), 100 * said / len(asked)


@torch.no_grad()
def picks_the_picture(model, words, seen, index, captions, n=300, choices=10):
    """Which of ten photos makes the true caption most likely? Chance is 10%."""
    model.eval()
    rng, hits = np.random.default_rng(0), 0
    for j in range(n):
        key, caption = captions[j]
        others = [index[captions[k][0]] for k in rng.choice([k for k in range(len(captions)) if k != j], choices - 1, False)]
        text, target = pack(words, DESCRIBE, caption, LONGEST)
        pictures = torch.as_tensor(np.asarray(seen[np.array([index[key]] + others)])).to(DEVICE)
        scores = model(pictures, torch.tensor([text] * choices, device=DEVICE))
        loss = F.cross_entropy(scores.float().transpose(1, 2), torch.tensor([target] * choices, device=DEVICE),
                               ignore_index=-100, reduction="none").sum(1)
        best = loss == loss.min()
        hits += float(best[0]) / int(best.sum())           # a tie among ten counts as a tenth of a hit
    return 100 * hits / n


def invented(descriptions, folder: Path):
    """Of the things a description names, and that people checked for that photo, how many are not there?"""
    names = {row[0]: row[1].lower() for row in csv.reader(open(folder / "names.csv"))}
    truth = collections.defaultdict(dict)
    for row in csv.DictReader(open(folder / "labels.csv")):
        if row["ImageID"] in descriptions:
            truth[row["ImageID"]][names.get(row["LabelName"])] = float(row["Confidence"]) > 0
    named = [there for key, text in descriptions.items() for thing, there in truth[key].items()
             if thing in THINGS and re.search(rf"\b{thing}s?\b", text)]
    return 100 * (1 - np.mean(named)), len(named)


def evaluate(model, words, seen, index, captions, asked, folder=None, name="reader"):
    print("yes-or-no questions        accuracy   says yes")
    for test, wrong in (("with the right picture", False), ("with another picture", True)):
        print(f"  {test:24}{'%7.0f%% %9.0f%%' % yes_or_no(model, words, seen, index, asked, wrong)}")
    n = min(300, len(captions))
    print(f"finds the captioned picture among ten: {picks_the_picture(model, words, seen, index, captions, n):.0f}%")
    if folder:
        keys = [k for k, _ in captions]
        text = {}
        for i in range(0, len(keys), 100):
            part = keys[i:i + 100]
            pictures = torch.as_tensor(np.asarray(seen[np.array([index[k] for k in part])])).to(DEVICE)
            text.update(zip(part, answer(model, words, pictures, DESCRIBE)))
        share, count = invented(text, folder)
        print(f"things named in its descriptions that are not in the picture: {share:.0f}% of {count} checked")
        (folder / f"descriptions_{name}.json").write_text(json.dumps(text, indent=1))


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse",
                   choices=["rehearse", "download", "encode", "train", "ask", "evaluate"])
    p.add_argument("photo", nargs="?")
    p.add_argument("question", nargs="?", default=DESCRIBE)
    p.add_argument("--folder", type=Path, default=Path("openimages"))
    p.add_argument("--images", type=int, default=20_000)
    p.add_argument("--steps", type=int, default=5000)
    p.add_argument("--half", action="store_true", help="16-bit arithmetic: faster on recent NVIDIA cards and server CPUs")
    p.add_argument("--blind", action="store_true", help="train without the picture, to see what the words alone give away")
    a = p.parse_args()
    if a.command == "rehearse":
        seen, captions, asked = made_up(2200, np.random.default_rng(0))
        words = Words([c for c in captions.values()] + [q.split() for _, q, _ in asked] + [DESCRIBE.split(), ["yes", "no"]], 1)
        index, held = {i: i for i in range(2200)}, 200
        rows = list(captions.items())
        model = train(seen.numpy(), index, rows[:-held], [r for r in asked if r[0] < 2200 - held], 400, words,
                      {"dim": 96, "depth": 2}, batch=32)
        evaluate(model, words, seen.numpy(), index, rows[-held:], [r for r in asked if r[0] >= 2200 - held])
        print("a picture never seen in training:", " ".join(captions[2199]))
        print("the model's description:          ", answer(model, words, seen[-1:].to(DEVICE), DESCRIBE)[0])
        return
    name = "blind" if a.blind else "reader"
    if a.command == "download":
        download(a.folder, a.images)
    elif a.command == "encode":
        encode(a.folder, a.images, a.half)
    elif a.command == "train":
        index, captions, _, asked, _ = prepare(a.folder)
        words = Words([c for _, c in captions] + [q.split() for _, q, _ in asked] * 5 + [DESCRIBE.split(), ["yes", "no"]] * 5)
        (a.folder / "words.json").write_text(json.dumps(words.words))
        print(f"{len(captions)} captions, {len(asked)} questions, {len(words.words)} words")
        train(np.load(a.folder / "seen.npy", mmap_mode="r"), index, captions, asked, a.steps, words, {},
              point=a.folder / f"{name}.pt", half=a.half, blind=a.blind)
    else:
        words = Words(words=json.loads((a.folder / "words.json").read_text()))
        model = PictureReader(len(words.words)).to(DEVICE)
        model.load_state_dict(torch.load(a.folder / f"{name}.pt", map_location=DEVICE, weights_only=True)["model"])
        if a.command == "ask":
            eyes = Eyes(a.folder / "siglip.npz").to(DEVICE).eval()
            print(answer(model, words, eyes(open_photo(a.photo)[None].to(DEVICE)), a.question)[0])
        else:
            index, _, captions, _, asked = prepare(a.folder)
            seen = np.load(a.folder / "seen.npy", mmap_mode="r")
            evaluate(model, words, np.zeros_like(seen) if a.blind else seen, index, captions, asked, a.folder, name)


if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### Questions are answered well and descriptions are poor

Normal. A yes or no is one word. A description is twenty choices in a row, and one bad choice leads the rest astray. More captions help, and so does a larger decoder that knows English already.

### The training loss falls and the test gets worse

It learns captions by heart. Ours has 10% dropout and weight decay for that reason. More photos help as well. To find the best moment to stop, hold back another thousand of them and watch the score there. If the test photos choose the moment, their score is no longer honest.

### It always says yes

Count yes and no in the questions *per thing*. Then check that the padding isn't graded.

### Encoding takes for ever

It runs at a few photos per second on a processor core, and at hundreds on a graphics card. Encode 5,000 first and get everything else working with those. Before you train on all of them, delete `reader.pt` and `blind.pt`, because the old models don't fit the longer list of words.

## Where it shows up

- **LLaVA and its descendants** are this program with a language model of billions of weights and millions of conversations.
- **Descriptions for blind people**, for which "invents things" is the number that counts.
- **Special-purpose readers**: for one kind of form, plant disease or machine part, a small decoder on frozen eyes is often all you need. It runs on modest hardware and is easy to test.

### The paper

{% include paper.html id="pont-tuset-2019" %}

## Limits

- **49 vectors per photo** are enough for "a man on a horse". A single written word gets through as well, as exercise 5 shows. For a page of text they are far too few.
- **Our labels cover 58 things.** On others it may do much worse.
- **It copies its teachers.** The captions guess at gender and age, and so will the model. Don't use it to describe people for any serious purpose.
- **One run each.** We trained each model once. Differences of a point or two mean nothing.
- **Processor only.** We couldn't test the program on NVIDIA or Apple graphics chips.

## Check yourself

<details class="check">
<summary>Your model gets 85% with the right picture and 80% with another one. The questions aren't balanced. What do you know?</summary>
<p>That 80 of the 85 points need no eyes. It looks a little and mostly guesses. Balance the questions before you train again.</p>
</details>

<details class="check">
<summary>Why train a blind model, if you can already test with wrong pictures?</summary>
<p>A wrong picture can mislead a model that looks, so its score may fall below pure guessing. The blind model shows how far one can get by language alone, when it has been trained to do its best without a picture.</p>
</details>

<details class="check">
<summary>What would change if you averaged all 196 vectors into a single one?</summary>
<p>It would keep a summary, such as "street, daytime, people", and lose where things are. The yes-or-no score would fall by a few points only, and most of the small things would still be found. In the eyes every patch has looked at all the others, block after block, so each vector knows something about the whole photo.</p>
</details>

<details class="check">
<summary>A colleague wants to use this model to write descriptions for a museum's archive. What do you tell them?</summary>
<p>Show them the share of invented things and the examples. It may help to sort or search. For published text it needs a far stronger model, and a person who checks.</p>
</details>
