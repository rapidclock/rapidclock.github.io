---
title: "Multimodal Models"
description: "A transformer does not care what its tokens stand for. See how an image becomes 196 tokens, train two encoders until a picture and its caption land in the same place, recognise something never seen in training, and generate an image by removing noise step by step."
level: Advanced
time: 31 min
prereqs:
  - /ai/transformers/transformer-architecture/
  - /ai/neural-networks/convolutional-networks/
next:
  - /ai/frontier/state-of-the-field/
papers:
  - dosovitskiy-2020
  - ho-2020
  - radford-2021
  - zhai-2023
---

## The problem

A language model reads and writes tokens. A great deal of what people want help with is not text: a screenshot of an error, a chart in a PDF, a voice on a phone call.

The first answer was a pipeline. Convert everything to text, then hand the text to the model. It works until the thing that mattered was lost in conversion. A transcript of "great, thanks a lot" does not say whether the caller was pleased or furious. A caption of a screenshot does not say which button is greyed out.

So let the model read the image itself. The obvious way fails on arithmetic. A small 224×224 colour image has 50,176 pixels. Make each pixel a token and attention must compare 50,176 tokens with each other: 2.5 billion scores per layer, for one thumbnail.

Two questions, then. How does an image become a *short* sequence a transformer can read? And how do those tokens come to mean the same thing as words?

## Building the idea

### Step 1: An image as 196 tokens

Do not use pixels. Cut the image into 16×16 squares, called **patches**. A 224×224 image gives 14 × 14 = 196 of them. Each patch is 16 × 16 pixels × 3 colours = 768 numbers. One learned matrix maps those 768 numbers to the model's width, position information is added, and the result is 196 token vectors.

From here on nothing is special. An ordinary transformer processes the 196 vectors as it would a sentence of 196 words. This is the **Vision Transformer**, or ViT.

Something was given up. A convolutional network ([Convolutional Networks](/ai/neural-networks/convolutional-networks/)) has two assumptions built in: nearby pixels belong together, and a cat is a cat wherever it appears. A ViT assumes neither and must learn both from data. The paper measured the price. Trained on 1.3 million images, ViT lost to convolutional networks. Trained on 300 million, it won. With enough data, learning the structure beats being told it.

### Step 2: A list of labels is a dead end

The ViT gives a vector for an image. The vector means nothing yet.

The traditional way to give it meaning was a classifier: collect a million photos, have people label each with one of 1,000 categories, train. The result recognises those 1,000 things and nothing else. Ask for "a red square" when the list said "square" and it has no answer. Every new category means new labelled data and new training.

Meanwhile the web holds billions of images that already have text next to them. Nobody chose the categories and the text is messy, but it is free and it is language.

### Step 3: Learn to match pictures with captions

**CLIP** uses that text as the label. Build two encoders, one for images and one for text, that each produce a vector of the same size. Train them on one task: given a batch of images and the batch's captions, shuffled, say which caption belongs to which image.

Mechanically: encode all the images, encode all the captions, and compute the similarity of every image with every caption. For 12 pairs that is a 12×12 table. The right answers are on the diagonal. Each row is a multiple-choice question, "which of these 12 captions is mine?", scored with cross-entropy ([Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/)), and so is each column. Training by pulling matching pairs together and pushing the rest apart is called **contrastive learning**.

The program does this with made-up data. Its "photos" are 24 numbers and its "captions" 16 numbers, in unrelated formats, as pixels and words are. After 300 steps:

```text
step   0: contrastive loss 5.40
step 300: contrastive loss 0.02
```

The two encoders now place a photo and its caption at the same point of a shared space ([Embeddings](/ai/neural-networks/embeddings/)). Neither encoder was told what a colour or a shape is. The only signal was which caption goes with which photo.

### Step 4: Why it can recognise what it never saw

The program's photos show one of four colours and one of four shapes, 16 combinations. Training used only 12. A red square never appeared, as a photo or as a caption.

After training, show it a red square and ask which of all 16 captions is closest:

```text
new photos of the 12 trained combinations: 100% matched to the right caption of 16
photos of the 4 combinations never trained:  100%
a red square (never seen in training) is matched to: a red square
```

It had seen red circles and red stars, so it learned where "red" points. It had seen green squares and blue squares, so it learned where "square" points. The caption "a red square" lands where those two meet, and so does the photo. **Language composes, and a space trained against language inherits that.**

That is **zero-shot classification**: to recognise a new category, write its description, encode it, and pick the description nearest the image. CLIP, trained on 400 million pairs, matched a standard ImageNet classifier this way without seeing one ImageNet training image.

The method depends completely on the pairs being right. Shuffle the captions within each batch and the program learns nothing: 3% on the trained combinations.

### Step 5: Giving a language model eyes

A language model already works on a sequence of vectors. Take an image encoder, pass its 196 patch vectors through a small trained layer so they are the size of the model's token embeddings, and place them in the sequence next to the text. Train on images with text. The model attends to patches as it does to words. Every **vision-language model** is a version of this.

Current flagship models go further and are trained from the start on text, images, audio and video in one sequence. Audio is cut into short frames and each frame turned into tokens by a small network called a **codec**. Because the model can also *emit* audio tokens, it can answer in speech directly, with tone and timing, instead of handing text to a separate voice.

The cost is tokens. A 1024×1024 image at patch size 16 is 4,096 tokens, as many as several pages of text. A minute of video is far more. Sending a smaller image is often the cheapest optimisation available.

### Step 6: Generating an image: why one guess is a blur

Now the other direction: text in, picture out. The obvious approach is a network that outputs all the pixels in one pass.

Here is what goes wrong. The program has three tiny 2×2 "training images": `[1, 0, 0, 1]`, `[0, 1, 1, 0]` and `[1, 1, 0, 0]`. Ask for the single best guess at an image, starting from nothing, and you get:

```text
from noise, in one jump: [0.66 0.67 0.34 0.33]
```

That is the average of the three. It is the best single answer, in the sense of being least wrong on average, and it is none of the images. For photographs, the average of every plausible "dog on a beach" is a brown-grey smear. Generation has many right answers, and a model forced to give one answer in one step gives their average.

### Step 7: Diffusion: decide a little at a time

**Diffusion** avoids the average by never deciding everything at once.

Training: take a real image, add random noise drawn from a bell curve ([Averages, Spread and Estimates](/ai/math/spread-and-estimates/)), and train a network to say what the noise was. Do this at every noise level, from barely speckled to pure static.

Generating: start from pure static. Ask the network for its guess, but move only a small way towards it, then add back a little fresh noise, and ask again. Early on the guess is the blurry average, and a small step towards it barely commits to anything. But the random noise tips the image slightly towards one possibility. The next guess is made from that tipped image, so it leans further the same way. Fifty small steps later the image has fallen all the way into one sharp answer:

```text
from noise, in 50 steps: [0. 1. 1. 0.]
300 samples land on the three training images [ 91  98 111] times
```

Each run ends on a real image, not the average, and different starting noise gives different images in equal proportion.

One honest caveat about the program. For three images the perfect noise-guesser can be written down exactly, so the program uses that formula where a real system trains a network. The formula can only ever return its three training images. A real network sees billions of images, cannot store them, and has to learn what images in general look like. That forced generalisation is where new pictures come from.

To make the picture match a prompt, the network is also given the prompt's embedding at every step, from a text encoder like the one in Step 3.

### Step 8: What an engineer should take from this

- **Screenshots are input.** An agent can operate any interface a person can see ([Tools and Agents](/ai/llms/tools-and-agents/)), and PDFs, charts and whiteboards can be read as they are.
- **Images are priced in tokens.** Resolution is a cost setting.
- **Two ways to make pixels now coexist.** Diffusion models, and language models that emit image tokens one at a time. The second kind can edit an image precisely and spell text in it correctly, because the same model understands and draws.
- **Video prediction is a simulator.** A model that predicts the next frames given an action is a **world model**, used to train robots and agents without the real world ([Beyond the Transformer](/ai/frontier/beyond-the-transformer/)).

## What people get wrong

- **"The model sees the image the way I do."** It sees a few hundred patch vectors. Text smaller than a patch, or the exact count of 23 similar objects, can simply fail to survive the cut.
- **"Zero-shot means it was not trained."** CLIP was trained on 400 million pairs. Zero is the number of labelled examples of *your* categories that it needed.
- **"A shared space means it understands the scene."** Contrastive training rewards getting the ingredients right. Such models are known to confuse "a red cube on a blue cube" with the reverse, because both captions contain the same parts.
- **"A diffusion model stores its training images and pastes pieces together."** The network is thousands of times too small to hold them. It learns which way "less noisy" lies. The exception proves the rule: images duplicated many times in the training data can be memorised and reproduced.
- **"Diffusion draws the picture from top to bottom."** Every step changes the whole image. Composition appears first, detail last.
- **"Multimodal means several models glued together."** That was the pipeline this page began with. In current models one transformer reads one mixed sequence.

## Try it yourself

{% include viz.html type="patches-and-clip" %}

Three modes, one idea each. Patches cuts a 12×12 pixel image into squares and lines them up as tokens. Contrastive trains two tiny encoders, one for images and one for captions, with CLIP's loss: each cell of the matrix is how strongly a row's image picks a column's caption, and the circle on the right shows the shared space (its first two of three numbers). Denoise is an illustration of how diffusion runs backwards from noise; it blends noise away on a fixed schedule and is not a trained model.

1. In Patches, change the patch size and count the tokens. Halving the patch size quadruples the sequence, and attention's cost grows with its square.
2. In Contrastive, train with the correct pairs and press "Classify a new image": a cat the encoders never saw is matched to "a cat". Then shuffle the captions and train again. The encoders learn the wrong pairing just as happily.
3. In Denoise, drag the slider from 0 and find the step where the face becomes recognisable.

## Getting the data ready

- **Pairs, at scale.** CLIP was trained on 400 million images with the text found next to them on the web. Such captions are noisy: many describe the page, not the picture.
- **Filter the pairs.** Drop pairs with empty or very short text, remove duplicated images, and score each pair with an existing image-text model to discard those that do not match.
- **Rewrite weak captions.** A captioning model can replace "IMG_0042.jpg" with a real description. This kind of synthetic caption is now a standard step.
- **Prepare the images** as in [Convolutional Networks](/ai/neural-networks/convolutional-networks/) (fixed size, scaled pixel values), then cut into patches.
- **Mind what is in the pictures.** Faces, private documents and copyrighted images need a policy before training, not after.

## Build it by hand

You will cut an image into tokens, train two encoders with CLIP's loss until photos and captions share a space, recognise a combination that training never showed, and generate images by removing noise. About 100 lines of NumPy.

You need [The Transformer](/ai/transformers/transformer-architecture/) and [Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/), and [NumPy for this track](/ai/math/numpy/), builds 4, 5 and 6.

### Build 1: An image as a sequence of tokens

```python
def patchify(image: np.ndarray, size: int) -> np.ndarray:
    """Cut an (H, W, 3) image into size x size squares and flatten each one."""
    h, w, c = image.shape
    grid = image.reshape(h // size, size, w // size, size, c).transpose(0, 2, 1, 3, 4)
    return grid.reshape(-1, size * size * c)
```

The reshape splits the height and the width each into "which square" and "where inside it". The transpose brings the two "which square" axes to the front, and the last reshape flattens each square into one row.

### Build 2: Score every image against every caption

```python
def unit(x: np.ndarray) -> np.ndarray:
    """Scale every row to length 1."""
    return x / np.linalg.norm(x, axis=1, keepdims=True)

def clip_step(images, texts, w_img, w_txt, lr=0.5, temperature=0.1) -> float:
    """One training step on a batch of matching pairs. Returns the contrastive loss before the step."""
    u, v = images @ w_img, texts @ w_txt                  # two encoders, one shared space
    a, b = unit(u), unit(v)
    logits = a @ b.T / temperature                        # every image against every caption
    n = len(a)

    def softmax(z):
        e = np.exp(z - z.max(axis=1, keepdims=True))
        return e / e.sum(axis=1, keepdims=True)
    p_row, p_col = softmax(logits), softmax(logits.T).T
    loss = -(np.log(p_row.diagonal()).mean() + np.log(p_col.diagonal()).mean()) / 2
```

`w_img` and `w_txt` are the two encoders, each a single matrix here. They take inputs of different sizes and produce vectors of the same size. `unit` scales each to length 1, so a dot product measures direction only.

`logits[i, j]` is how similar image `i` is to caption `j`. Dividing by a small `temperature` stretches the differences so the softmax is decisive. `p_row` answers "which caption for this image?" for every row, `p_col` answers "which image for this caption?" for every column, and the loss is the average surprise at the right answers, which sit on the diagonal.

### Build 3: Learn from it

```python
    d = (p_row + p_col - 2 * np.eye(n)) / (2 * n * temperature)   # the right answer is the diagonal
    ga, gb = d @ b, d.T @ a
    gu = (ga - a * (a * ga).sum(axis=1, keepdims=True)) / np.linalg.norm(u, axis=1, keepdims=True)
    gv = (gb - b * (b * gb).sum(axis=1, keepdims=True)) / np.linalg.norm(v, axis=1, keepdims=True)
    w_img -= lr * images.T @ gu
    w_txt -= lr * texts.T @ gv
    return float(loss)
```

`d` is the familiar gradient of cross-entropy, "probabilities minus the right answer", for the rows and the columns together. The next three lines carry it back through the two things done on the way forward: the dot product, then the scaling to length 1. Scaling throws away a vector's length, so the part of the gradient that points along the vector is removed. The last lines update both encoders.

### Build 4: Classify with captions

```python
def classify(image, captions, w_img, w_txt) -> int:
    """Zero-shot: which caption is this image closest to?"""
    return int((unit(captions @ w_txt) @ unit(image[None] @ w_img).T).argmax())
```

No classifier is trained. Encode the candidate captions, encode the image, return the nearest caption. `image[None]` turns one vector into a batch of one.

### Build 5: Remove noise, one step at a time

```python
def denoise(x, t, alpha_bar, data):
    """The best possible guess at the clean image, given a noisy one. Exact for a tiny dataset."""
    d = ((x - np.sqrt(alpha_bar[t]) * data) ** 2).sum(axis=1) / (2 * (1 - alpha_bar[t]))
    w = np.exp(d.min() - d)
    return (w / w.sum()) @ data

def sample(data, beta, rng):
    """Start from pure noise. Repeatedly guess the clean image and step a little towards it."""
    alpha_bar, steps = np.cumprod(1 - beta), len(beta)
    x = rng.normal(0, 1, data.shape[1])
    for t in range(steps - 1, -1, -1):
        x0 = denoise(x, t, alpha_bar, data)
        noise = (x - np.sqrt(alpha_bar[t]) * x0) / np.sqrt(1 - alpha_bar[t])
        x = (x - beta[t] / np.sqrt(1 - alpha_bar[t]) * noise) / np.sqrt(1 - beta[t])
        if t > 0:
            x += np.sqrt(beta[t]) * rng.normal(0, 1, x.shape)
    return x
```

`denoise` is the best possible guess at the clean image behind a noisy `x`: a weighted average of the training images, weighted by how likely each is to have produced `x` at this noise level. With heavy noise the weights are nearly equal and the guess is the average. With light noise one image dominates. `np.cumprod` is a running product, the multiplying counterpart of `np.cumsum`: `alpha_bar[t]` is how much of the original image is left after `t` rounds of noising.

`sample` is the generation loop of Step 7. `beta[t]` is how much noise step `t` added, and `alpha_bar[t]` how much of the original image is left by then. Each pass makes a guess `x0`, works out what noise that guess implies, removes a step's worth of it, and adds a little fresh noise.

### Build 6: Run the experiments

```python
rng = np.random.default_rng(0)
patches = patchify(rng.random((224, 224, 3)), 16)
print(f"a 224x224 image becomes {patches.shape[0]} tokens of {patches.shape[1]} numbers each")

colours, shapes = ["red", "green", "blue", "grey"], ["circle", "square", "star", "arrow"]
pairs = [(c, s) for c in range(4) for s in range(4)]
unseen = [(i, (i + 1) % 4) for i in range(4)]             # four combinations held back
seen = [p for p in pairs if p not in unseen]
img_colour, img_shape = rng.normal(0, 1, (4, 24)), rng.normal(0, 1, (4, 24))
txt_colour, txt_shape = rng.normal(0, 1, (4, 16)), rng.normal(0, 1, (4, 16))

def photo(c, s):
    return img_colour[c] + img_shape[s] + rng.normal(0, 0.3, 24)

captions = np.array([txt_colour[c] + txt_shape[s] for c, s in pairs])
w_img, w_txt = rng.normal(0, 0.1, (24, 16)), rng.normal(0, 0.1, (16, 16))
for step in range(301):
    images = np.array([photo(c, s) for c, s in seen])
    texts = np.array([captions[pairs.index(p)] for p in seen])
    loss = clip_step(images, texts, w_img, w_txt)
    if step in (0, 300):
        print(f"step {step:3d}: contrastive loss {loss:.2f}")

def accuracy(group):
    hits = [classify(photo(c, s), captions, w_img, w_txt) == pairs.index((c, s))
            for c, s in group for _ in range(100)]
    return float(np.mean(hits))
print(f"new photos of the 12 trained combinations: {accuracy(seen):.0%} matched to the right caption of 16")
print(f"photos of the 4 combinations never trained:  {accuracy(unseen):.0%}")
c, s = unseen[0]
guess = pairs[classify(photo(c, s), captions, w_img, w_txt)]
print(f"a {colours[c]} {shapes[s]} (never seen in training) is matched to: a {colours[guess[0]]} {shapes[guess[1]]}")

data = np.array([[1.0, 0, 0, 1], [0, 1.0, 1, 0], [1.0, 1, 0, 0]])   # three 2x2 "images"
beta = np.linspace(1e-4, 0.3, 50)                                   # how much noise each of 50 steps adds
out = np.array([sample(data, beta, rng) for _ in range(300)])
nearest = ((out[:, None] - data) ** 2).sum(axis=2).argmin(axis=1)
print(f"from noise, in 50 steps: {np.round(out[0], 2) + 0}")
print(f"300 samples land on the three training images {np.bincount(nearest, minlength=3)} times")
one_jump = denoise(rng.normal(0, 1, 4), 49, np.cumprod(1 - beta), data)
print(f"from noise, in one jump: {np.round(one_jump, 2)}")
```

A photo is the sum of a colour pattern and a shape pattern plus noise. A caption is built the same way from different, unrelated patterns. `unseen` holds back four combinations from training entirely.

### Check it

Run the complete program (it is under "In code"). It prints:

```text
a 224x224 image becomes 196 tokens of 768 numbers each
step   0: contrastive loss 5.40
step 300: contrastive loss 0.02
new photos of the 12 trained combinations: 100% matched to the right caption of 16
photos of the 4 combinations never trained:  100%
a red square (never seen in training) is matched to: a red square
from noise, in 50 steps: [0. 1. 1. 0.]
300 samples land on the three training images [ 91  98 111] times
from noise, in one jump: [0.66 0.67 0.34 0.33]
```

- The loss falls from 5.40 to 0.02.
- The four held-back combinations are matched as well as the trained ones.
- Fifty denoising steps land on a training image. One jump gives the average of all three.

**Break it on purpose.** Give the model wrong pairs. In `main`, just before `loss = clip_step(...)`, add `texts = texts[rng.permutation(12)]`. The middle lines become:

```text
step   0: contrastive loss 3.97
step 300: contrastive loss 2.55
new photos of the 12 trained combinations: 3% matched to the right caption of 16
photos of the 4 combinations never trained:  10%
a red square (never seen in training) is matched to: a green circle
```

Nothing crashes and the loss still goes down a little. The model just learns nothing. The pairing is the only supervision there is, which is why cleaning web captions matters so much ("Getting the data ready" above).

### Take it further

1. How many tokens does a 1024×1024 image need at patch size 16? At 14? What does halving the image's width and height do to the bill?
2. Hold back a whole colour instead of four combinations, so "red" never appears in training at all. Can any red shape be recognised? Why not?
3. Change `beta` to 5 steps instead of 50 and look at where 300 samples land. Then try 500.
4. Add a fourth training image to `data` that is close to one of the others. Do samples still split evenly?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
image_to_tokens(image, patch_size):
    patches = cut image into patch_size × patch_size squares
    return [linear(flatten(p)) + position(p) for p in patches]

clip_step(images, captions):
    I = normalise(image_encoder(images))
    T = normalise(text_encoder(captions))
    similarity = I · transpose(T) / temperature
    loss = cross_entropy(rows of similarity, diagonal)
         + cross_entropy(columns of similarity, diagonal)
    update both encoders to reduce loss

zero_shot(image, descriptions):
    return the description whose vector is nearest the image's

diffusion_sample(text):
    x = pure noise
    for step from many down to 1:
        predicted_noise = network(x, step, embed(text))
        x = x with a little of predicted_noise removed, plus a little fresh noise
    return x
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Images as tokens, a shared space for images and text, and generating by removing noise."""
import numpy as np

def patchify(image: np.ndarray, size: int) -> np.ndarray:
    """Cut an (H, W, 3) image into size x size squares and flatten each one."""
    h, w, c = image.shape
    grid = image.reshape(h // size, size, w // size, size, c).transpose(0, 2, 1, 3, 4)
    return grid.reshape(-1, size * size * c)

def unit(x: np.ndarray) -> np.ndarray:
    """Scale every row to length 1."""
    return x / np.linalg.norm(x, axis=1, keepdims=True)

def clip_step(images, texts, w_img, w_txt, lr=0.5, temperature=0.1) -> float:
    """One training step on a batch of matching pairs. Returns the contrastive loss before the step."""
    u, v = images @ w_img, texts @ w_txt                  # two encoders, one shared space
    a, b = unit(u), unit(v)
    logits = a @ b.T / temperature                        # every image against every caption
    n = len(a)

    def softmax(z):
        e = np.exp(z - z.max(axis=1, keepdims=True))
        return e / e.sum(axis=1, keepdims=True)
    p_row, p_col = softmax(logits), softmax(logits.T).T
    loss = -(np.log(p_row.diagonal()).mean() + np.log(p_col.diagonal()).mean()) / 2
    d = (p_row + p_col - 2 * np.eye(n)) / (2 * n * temperature)   # the right answer is the diagonal
    ga, gb = d @ b, d.T @ a
    gu = (ga - a * (a * ga).sum(axis=1, keepdims=True)) / np.linalg.norm(u, axis=1, keepdims=True)
    gv = (gb - b * (b * gb).sum(axis=1, keepdims=True)) / np.linalg.norm(v, axis=1, keepdims=True)
    w_img -= lr * images.T @ gu
    w_txt -= lr * texts.T @ gv
    return float(loss)

def classify(image, captions, w_img, w_txt) -> int:
    """Zero-shot: which caption is this image closest to?"""
    return int((unit(captions @ w_txt) @ unit(image[None] @ w_img).T).argmax())

def denoise(x, t, alpha_bar, data):
    """The best possible guess at the clean image, given a noisy one. Exact for a tiny dataset."""
    d = ((x - np.sqrt(alpha_bar[t]) * data) ** 2).sum(axis=1) / (2 * (1 - alpha_bar[t]))
    w = np.exp(d.min() - d)
    return (w / w.sum()) @ data

def sample(data, beta, rng):
    """Start from pure noise. Repeatedly guess the clean image and step a little towards it."""
    alpha_bar, steps = np.cumprod(1 - beta), len(beta)
    x = rng.normal(0, 1, data.shape[1])
    for t in range(steps - 1, -1, -1):
        x0 = denoise(x, t, alpha_bar, data)
        noise = (x - np.sqrt(alpha_bar[t]) * x0) / np.sqrt(1 - alpha_bar[t])
        x = (x - beta[t] / np.sqrt(1 - alpha_bar[t]) * noise) / np.sqrt(1 - beta[t])
        if t > 0:
            x += np.sqrt(beta[t]) * rng.normal(0, 1, x.shape)
    return x

def main() -> None:
    rng = np.random.default_rng(0)
    patches = patchify(rng.random((224, 224, 3)), 16)
    print(f"a 224x224 image becomes {patches.shape[0]} tokens of {patches.shape[1]} numbers each")

    colours, shapes = ["red", "green", "blue", "grey"], ["circle", "square", "star", "arrow"]
    pairs = [(c, s) for c in range(4) for s in range(4)]
    unseen = [(i, (i + 1) % 4) for i in range(4)]             # four combinations held back
    seen = [p for p in pairs if p not in unseen]
    img_colour, img_shape = rng.normal(0, 1, (4, 24)), rng.normal(0, 1, (4, 24))
    txt_colour, txt_shape = rng.normal(0, 1, (4, 16)), rng.normal(0, 1, (4, 16))

    def photo(c, s):
        return img_colour[c] + img_shape[s] + rng.normal(0, 0.3, 24)

    captions = np.array([txt_colour[c] + txt_shape[s] for c, s in pairs])
    w_img, w_txt = rng.normal(0, 0.1, (24, 16)), rng.normal(0, 0.1, (16, 16))
    for step in range(301):
        images = np.array([photo(c, s) for c, s in seen])
        texts = np.array([captions[pairs.index(p)] for p in seen])
        loss = clip_step(images, texts, w_img, w_txt)
        if step in (0, 300):
            print(f"step {step:3d}: contrastive loss {loss:.2f}")

    def accuracy(group):
        hits = [classify(photo(c, s), captions, w_img, w_txt) == pairs.index((c, s))
                for c, s in group for _ in range(100)]
        return float(np.mean(hits))
    print(f"new photos of the 12 trained combinations: {accuracy(seen):.0%} matched to the right caption of 16")
    print(f"photos of the 4 combinations never trained:  {accuracy(unseen):.0%}")
    c, s = unseen[0]
    guess = pairs[classify(photo(c, s), captions, w_img, w_txt)]
    print(f"a {colours[c]} {shapes[s]} (never seen in training) is matched to: a {colours[guess[0]]} {shapes[guess[1]]}")

    data = np.array([[1.0, 0, 0, 1], [0, 1.0, 1, 0], [1.0, 1, 0, 0]])   # three 2x2 "images"
    beta = np.linspace(1e-4, 0.3, 50)                                   # how much noise each of 50 steps adds
    out = np.array([sample(data, beta, rng) for _ in range(300)])
    nearest = ((out[:, None] - data) ** 2).sum(axis=2).argmin(axis=1)
    print(f"from noise, in 50 steps: {np.round(out[0], 2) + 0}")
    print(f"300 samples land on the three training images {np.bincount(nearest, minlength=3)} times")
    one_jump = denoise(rng.normal(0, 1, 4), 49, np.cumprod(1 - beta), data)
    print(f"from noise, in one jump: {np.round(one_jump, 2)}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
a 224x224 image becomes 196 tokens of 768 numbers each
step   0: contrastive loss 5.40
step 300: contrastive loss 0.02
new photos of the 12 trained combinations: 100% matched to the right caption of 16
photos of the 4 combinations never trained:  100%
a red square (never seen in training) is matched to: a red square
from noise, in 50 steps: [0. 1. 1. 0.]
300 samples land on the three training images [ 91  98 111] times
from noise, in one jump: [0.66 0.67 0.34 0.33]
```

## Training it in practice

### The temperature decides what the model learns

`temperature` divides every similarity before softmax. It looks like a detail. Change it in the complete program, and test on photos of the combinations it trained on and on those it never saw:

| Temperature | Final loss | Trained combinations | New combinations |
| --- | --- | --- | --- |
| 0.01 | 0.08 | 86% | 68% |
| 0.03 | 0.03 | 99% | 75% |
| 0.1 | 0.02 | 100% | 100% |
| 0.3 | 0.38 | 100% | 100% |
| 1.0 | 1.59 | 100% | 100% |

Look at the first and the last row. The lowest temperatures reach a near-zero loss and generalise worst. A cold softmax cares only about the single closest wrong caption. Once each photo is a hair closer to its own caption, there is nothing left to learn, and the space is poorly arranged. At 1.0 the loss *cannot* get near zero, because similarities only run from −1 to 1, and yet the matching is perfect.

So a contrastive loss may only be compared between runs with the same temperature and the same batch size. Judge the model by a matching test. In practice the temperature is learned along with the weights, starting near 0.07, with a limit so that it cannot become too cold.

### The batch is the exam

Each photo is compared with the other captions in its batch. With 12 pairs, that is a multiple-choice question with 12 options, and most wrong ones are easy. CLIP used batches of 32,768 to make the question hard. Few people can afford that, and there are two ways round it.

- **Choose harder wrong answers.** Fill each batch with pairs that are easily confused. Beware of captions that are right for more than one photo: "a dog" fits many, and punishing the match teaches nonsense.
- **Change the loss.** {% include paper.html id="zhai-2023" compact=true %} asks a yes-or-no question about each photo and caption separately, with a sigmoid in place of the softmax. Pairs no longer depend on the whole batch, so smaller batches work well. Start the bias strongly negative, since almost all pairs do not match. The paper found that a careless start here cost nine points of accuracy.

### Do not train the encoders yourself

Take published ones and fine-tune. When you connect an image encoder to a language model, freeze both at first and train only the small connector between them, as this page's Step 5 describes. Then unfreeze the language model at a low rate.

If the finished model describes things that are not in the picture, test it with the image *removed*. If the answers barely change, it is answering from the text alone. The usual cause is training questions that can be answered without looking. Add questions whose answer depends on the picture, and some where the honest answer is "that is not visible".

### Diffusion: the noise levels matter

A denoiser trained mostly on lightly noised images draws fine detail and poor composition. One trained mostly on heavy noise does the reverse. So people change how often each level is practised, giving more weight to the middle, where the shape of the image is decided. If samples look washed out or oversaturated, check the noise schedule, and the strength of the prompt guidance, before the network.

## Where it shows up

- **Assistants** that read screenshots, documents, charts and handwriting, and hold spoken conversations.
- **Computer-use agents** ([Tools and Agents](/ai/llms/tools-and-agents/)).
- **Search and moderation** with CLIP-style embeddings: find images by description, with no labels.
- **Image, video and audio generation.**
- **Robotics:** vision-language-action models map camera input and an instruction to motor commands.

<div class="callout callout-dated" markdown="1">
**As of December 2026:** flagship models accept text, images, audio and video, and real-time voice is a standard product at the major labs. On OSWorld-Verified, a benchmark of real desktop tasks, the strongest models report about 85%, above the 72% its authors measured for people.
</div>

## The papers

{% include paper.html id="dosovitskiy-2020" %}

{% include paper.html id="radford-2021" %}

{% include paper.html id="ho-2020" %}

## Limits

- **Fine detail.** Counting, exact spatial relations and dense small text remain weaker than the same model's language ability.
- **Cost.** Visual input is token-hungry, video most of all.
- **A new way in for attacks.** Text hidden in an image is read as text, so images carry prompt injection ([Tools and Agents](/ai/llms/tools-and-agents/)).
- **Provenance and consent.** Generated media raises questions about what is real and whose likeness or work was used, which the technology does not answer.

## Check yourself

<details class="check">
<summary>Why does a Vision Transformer use patches and not pixels as tokens?</summary>
<p>Attention compares every token with every other, so cost grows with the square of the count. A 224×224 image is 50,176 pixels but only 196 patches of 16×16, which is a sequence a transformer handles easily.</p>
</details>

<details class="check">
<summary>CLIP is trained on a batch of 1,000 image-caption pairs. For one image, what is the question being asked and how many wrong answers does it have?</summary>
<p>"Which of these 1,000 captions is mine?" There is one right answer, its own caption, and 999 wrong ones. A larger batch makes a harder question, which is why CLIP used batches in the tens of thousands.</p>
</details>

<details class="check">
<summary>The program recognised a red square without ever training on one. What did it need to have seen, and what would make this fail?</summary>
<p>It needed red with other shapes and squares in other colours, so that both parts had a learned direction and the new combination landed where they meet. It fails if a part was never seen at all, or if the caption's meaning is not the sum of its parts, as with "a cube on top of a sphere" against the reverse.</p>
</details>

<details class="check">
<summary>A network trained to output a whole image in one step produces blurry results. Why, and how does diffusion avoid it?</summary>
<p>Many different images fit the request, and the single output that is least wrong on average is their average, which is a blur. Diffusion takes many small steps with a little randomness, so the image drifts towards one of the possibilities and each later step sharpens that choice.</p>
</details>

<details class="check">
<summary>Your product sends 4K screenshots to a vision model and the bill is high. What is the first thing to try?</summary>
<p>Send smaller images, or crop to the region that matters. Tokens grow with the image's area, so halving width and height cuts the image's tokens to a quarter. Check that the text you need is still legible at the new size.</p>
</details>
