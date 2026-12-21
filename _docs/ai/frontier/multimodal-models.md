---
title: "Multimodal Models"
description: "The transformer does not care what its tokens stand for. Cut an image into patches, or audio into frames, and the same architecture reads them. See how images become tokens, how text and images learn a shared space, and how diffusion generates pictures."
level: Advanced
time: 20 min
prereqs:
  - /ai/transformers/transformer-architecture/
  - /ai/neural-networks/convolutional-networks/
next:
  - /ai/frontier/state-of-the-field/
papers:
  - dosovitskiy-2020
  - ho-2020
  - radford-2021
---

## The problem

Language models read and write token sequences. The world also contains screenshots, diagrams, speech and video. Building a separate system for each and bolting them together loses information: transcribe speech and the tone of voice is gone; caption an image and the layout is gone.

## Building the idea

### Step 1: An image as a sequence

Cut a 224×224 image into 16×16 squares. That is 196 **patches**. Flatten each to a vector (768 numbers), apply one linear layer, add position information. You now have 196 token vectors, and an ordinary transformer can process them. This is the **Vision Transformer** (ViT, 2020). No convolutions ([Convolutional Networks](/ai/neural-networks/convolutional-networks/)), no built-in assumptions about locality: with enough data, attention learns them, and overtakes CNNs.

### Step 2: Connecting images to words: CLIP

Take 400 million images with their captions from the web. Train an image encoder and a text encoder so that each image's vector is close to its own caption's vector and far from the other captions in the batch. The loss is cross-entropy over the similarity matrix ([Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/)): the correct pairing sits on the diagonal. In the program the loss is 2.89 for an untrained encoder and 0.00 when pairs are aligned. The result is a shared embedding space ([Embeddings](/ai/neural-networks/embeddings/)) for images and text. You can then classify an image with no training: compare it with the text "a photo of a dog", "a photo of a cat", and pick the closest.

### Step 3: Giving a language model eyes

Take a pretrained image encoder. Pass its patch vectors through a small projection so they have the same size as the language model's token embeddings. Insert them into the token sequence alongside the text. Train on image-and-text data. The language model now attends over image patches as if they were unusual words. Every "vision-language model" is some version of this.

### Step 4: Natively multimodal

Current models go further and are trained from the start on interleaved text, images, audio and video, with every modality mapped to tokens. Audio is tokenised by a neural codec into a few dozen tokens per second. Output can be tokens of any type: the model can answer in speech, with prosody, without a separate text-to-speech stage, and respond while still listening.

### Step 5: Generating images: diffusion

A different idea. Take a training image and add a little random noise; repeat until nothing is left but static. Train a network to *undo one step*: given a noisy image and how noisy it is, predict the noise. To generate, start from pure static and apply the network repeatedly; an image emerges. Conditioning on a text embedding steers what emerges. Diffusion models produce the whole image at once and refine it, where a language model commits to one token at a time. The same principle generates video and audio, and has been applied to text ([Beyond the Transformer](/ai/frontier/beyond-the-transformer/)). Before diffusion, image generation was led by generative adversarial networks ([Generative Adversarial Networks](/ai/neural-networks/gans/)). Their adversarial loss is still used around diffusion models: to train the autoencoder that compresses images for them, and to distil a slow diffusion model into one that needs only a few steps.

### Step 6: Two routes to pixels

Image generation today is done by diffusion models, by autoregressive models emitting image tokens inside a multimodal LLM, or by hybrids. The trend is towards one model that both understands and produces images, so it can edit precisely and keep text in images correct.

### Step 7: From video to worlds

A model that predicts the next frames of video given actions is a learned simulator, a **world model**. Interactive versions generate explorable environments in real time. Their use is training and evaluating robots and agents in imagination ([Beyond the Transformer](/ai/frontier/beyond-the-transformer/) returns to this).

### Step 8: Why it matters to an engineer

Screenshots are input, so agents can operate any user interface ([Tools and Agents](/ai/llms/tools-and-agents/)). PDFs, charts and whiteboards are readable as they are. Voice interfaces are one model, not a pipeline. And image and video inputs are large: an image is hundreds to thousands of tokens, video far more, with the cost that implies.

## The papers

{% include paper.html id="dosovitskiy-2020" %}

**The idea.** Apply a standard transformer directly to a sequence of image patches. With large-scale pretraining it matches or beats the best CNNs.

**What to read.** Section 3.1 and figure 1.

**What it changed.** One architecture for language and vision, which made multimodal models straightforward.

{% include paper.html id="radford-2021" %}

**The problem they had.** Vision models learned a fixed list of labelled categories and transferred poorly.

**The idea.** Learn from 400 million image-caption pairs by contrastive training of two encoders. Language becomes the label space, so any category you can describe can be recognised without new training.

**What to read.** Section 2 and figure 1; figure 3 is the whole method in seven lines of pseudocode.

**What it changed.** Zero-shot vision, the image encoders inside most vision-language models, and the text conditioning of image generators.

{% include paper.html id="ho-2020" %}

**The idea.** Train a network to reverse a gradual noising process; sampling runs it step by step from noise.

**What to read.** Section 2, algorithms 1 and 2 (six lines each), and the samples.

**What it changed.** It began the diffusion era of image, video and audio generation (Stable Diffusion, DALL-E 2 onwards, Sora-class video).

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

**What you will have at the end.** The two ideas behind models that see: cutting an image into tokens, and the loss that pulls an image and its caption together.

**Before you start.** [The Transformer](/ai/transformers/transformer-architecture/) and [Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/). [NumPy for this track](/ai/math/numpy/), builds 4, 5 and 6.

### Build 1: An image as a sequence of tokens

A transformer takes a sequence of vectors. An image is a grid of pixels. The bridge is to cut the image into small squares.

```python
def patchify(image: np.ndarray, size: int) -> np.ndarray:
    """Cut an (H, W, 3) image into size x size squares and flatten each one."""
    h, w, c = image.shape
    grid = image.reshape(h // size, size, w // size, size, c).transpose(0, 2, 1, 3, 4)
    return grid.reshape(-1, size * size * c)
```

Each square is a **patch**. The reshape groups the pixel grid into blocks of `size × size`, the transpose brings the two block axes together, and the final reshape flattens each block into one vector.

### Build 2: Count the tokens

```python
rng = np.random.default_rng(0)
image = rng.random((224, 224, 3))
patches = patchify(image, 16)
print(f"a 224x224 image becomes {patches.shape[0]} tokens of {patches.shape[1]} numbers each")
```

A 224 by 224 colour image cut into 16-pixel squares gives 14 × 14 = 196 patches, each holding 16 × 16 × 3 = 768 numbers. A learned matrix then maps each patch vector to the model's width, and from there an image is handled like a sentence of 196 tokens. That is the **Vision Transformer**.

### Build 3: Match images to captions

To connect vision with language, train an image encoder and a text encoder so that a picture and its caption produce similar vectors. Training by pulling matching pairs together and pushing mismatched pairs apart is called **contrastive learning**.

```python
def clip_loss(image_vecs: np.ndarray, text_vecs: np.ndarray, temperature: float = 0.1) -> float:
    """Each image should be most similar to its own caption, and vice versa."""
    a = image_vecs / np.linalg.norm(image_vecs, axis=1, keepdims=True)
    b = text_vecs / np.linalg.norm(text_vecs, axis=1, keepdims=True)
    logits = a @ b.T / temperature                           # every image against every caption
    idx = np.arange(len(a))

    def cross_entropy(z: np.ndarray) -> float:
        z = z - z.max(axis=1, keepdims=True)
        log_p = z - np.log(np.exp(z).sum(axis=1, keepdims=True))
        return float(-log_p[idx, idx].mean())                # the right answer is on the diagonal
    return (cross_entropy(logits) + cross_entropy(logits.T)) / 2
```

Scale every vector to length 1, then take all dot products: `logits[i, j]` says how similar image `i` is to caption `j`. The matching pairs are on the diagonal. Each row is treated as a classification problem, "which caption belongs to this image?", scored with cross-entropy, and each column as the reverse problem. Dividing by a small `temperature` sharpens the contrast between right and wrong pairs. This is the loss used by **CLIP**.

### Build 4: Compare an untrained encoder with an aligned one

```python
concepts = rng.normal(0, 1, (4, 32))                     # 4 image-caption pairs
images = concepts + rng.normal(0, 0.1, (4, 32))
aligned_text = concepts + rng.normal(0, 0.1, (4, 32))    # an encoder that learned the pairing
random_text = rng.normal(0, 1, (4, 32))                  # an untrained one
print(f"contrastive loss, untrained: {clip_loss(images, random_text):.2f}")
print(f"contrastive loss, aligned:   {clip_loss(images, aligned_text):.2f}")
```

Four made-up concepts stand in for four pictures. `images` and `aligned_text` are both noisy copies of the concepts, as two trained encoders would produce. `random_text` is unrelated, as an untrained text encoder would produce. The loss should tell the two situations apart.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
a 224x224 image becomes 196 tokens of 768 numbers each
contrastive loss, untrained: 2.89
contrastive loss, aligned:   0.00
```

196 tokens of 768 numbers for a 224×224 image with 16-pixel patches. The loss is high for unrelated encoders and near zero for aligned ones.

**Break it on purpose.** Change `return float(-log_p[idx, idx].mean())` to `return float(-log_p[idx, idx[::-1]].mean())` and run it again. These lines change:

```text
contrastive loss, untrained: 1.31
contrastive loss, aligned:   9.03
```

The "correct" caption for each image is now read off the wrong diagonal, as if the batch's captions had been reversed. The aligned encoders score worse than random ones. A contrastive loss depends entirely on the pairing in the batch being right; shuffle one side by accident and the model learns nonsense.

### Take it further

- Write the inverse of `patchify` and check that it rebuilds the image exactly.
- Use the aligned vectors for **zero-shot classification**: given one image vector, pick the nearest of four caption vectors.
- How many tokens does a 1024×1024 image need at patch size 16? At 14? That count is why image inputs are expensive.
- Train two small linear encoders by gradient descent on `clip_loss` so that noisy copies of the same concept align. You will need the gradient of the loss with respect to both sets of vectors.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
image_to_tokens(image, patch_size):
    patches = cut image into patch_size × patch_size squares
    return [linear(flatten(p)) + position(p) for p in patches]

clip_loss(images, captions):
    I = normalise(image_encoder(images))
    T = normalise(text_encoder(captions))
    similarity = I · transpose(T) / temperature
    return cross_entropy(rows of similarity, diagonal)
         + cross_entropy(columns of similarity, diagonal)

diffusion_sample(text):
    x = pure noise
    for step from many down to 1:
        predicted_noise = network(x, step, embed(text))
        x = x with a little of predicted_noise removed
    return x
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Images as tokens (ViT patches) and matching images to text (CLIP's contrastive loss)."""
import numpy as np

def patchify(image: np.ndarray, size: int) -> np.ndarray:
    """Cut an (H, W, 3) image into size x size squares and flatten each one."""
    h, w, c = image.shape
    grid = image.reshape(h // size, size, w // size, size, c).transpose(0, 2, 1, 3, 4)
    return grid.reshape(-1, size * size * c)

def clip_loss(image_vecs: np.ndarray, text_vecs: np.ndarray, temperature: float = 0.1) -> float:
    """Each image should be most similar to its own caption, and vice versa."""
    a = image_vecs / np.linalg.norm(image_vecs, axis=1, keepdims=True)
    b = text_vecs / np.linalg.norm(text_vecs, axis=1, keepdims=True)
    logits = a @ b.T / temperature                           # every image against every caption
    idx = np.arange(len(a))

    def cross_entropy(z: np.ndarray) -> float:
        z = z - z.max(axis=1, keepdims=True)
        log_p = z - np.log(np.exp(z).sum(axis=1, keepdims=True))
        return float(-log_p[idx, idx].mean())                # the right answer is on the diagonal
    return (cross_entropy(logits) + cross_entropy(logits.T)) / 2

def main() -> None:
    rng = np.random.default_rng(0)
    image = rng.random((224, 224, 3))
    patches = patchify(image, 16)
    print(f"a 224x224 image becomes {patches.shape[0]} tokens of {patches.shape[1]} numbers each")

    concepts = rng.normal(0, 1, (4, 32))                     # 4 image-caption pairs
    images = concepts + rng.normal(0, 0.1, (4, 32))
    aligned_text = concepts + rng.normal(0, 0.1, (4, 32))    # an encoder that learned the pairing
    random_text = rng.normal(0, 1, (4, 32))                  # an untrained one
    print(f"contrastive loss, untrained: {clip_loss(images, random_text):.2f}")
    print(f"contrastive loss, aligned:   {clip_loss(images, aligned_text):.2f}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
a 224x224 image becomes 196 tokens of 768 numbers each
contrastive loss, untrained: 2.89
contrastive loss, aligned:   0.00
```

`patchify` does the whole cut with two reshapes. `image.reshape(h // size, size, w // size, size, c)` splits the height and the width each into (which square, where inside it); `.transpose(0, 2, 1, 3, 4)` brings the two "which square" axes to the front; the last `reshape` flattens each square into one row. A 224×224×3 image comes out as 196 rows of 768 numbers.

`clip_loss` follows the pseudocode. Dividing each vector by its length (`np.linalg.norm`) makes the dot product a cosine similarity, `a @ b.T` compares every image with every caption at once, and dividing by the temperature sharpens the softmax. `cross_entropy` scores each row as a four-way choice whose right answer is on the diagonal; the loss averages the image-to-caption and caption-to-image directions. `main` checks the two extremes: captions unrelated to the images give 2.89, close to the 1.39 of guessing (ln 4) plus a penalty for being confidently wrong, and captions built from the same concepts as the images give almost zero.

## Where it shows up

- **Assistants** that read screenshots, documents, charts and handwriting, and hold spoken conversations.
- **Computer-use agents** ([Tools and Agents](/ai/llms/tools-and-agents/)).
- **Search and moderation** with CLIP-style embeddings.
- **Image, video and audio generation.**
- **Robotics:** vision-language-action models map camera input and an instruction to motor commands.

<div class="callout callout-dated" markdown="1">
**As of December 2026.** Flagship models accept text, images, audio and video, and real-time voice models are separate product lines at the major labs. Computer-use accuracy on the OSWorld benchmark is reported near 90% for the strongest model.
</div>

## Limits

- Fine spatial reasoning, counting and reading dense small text remain weaker than language ability.
- Visual input is token-hungry and so costly; video especially.
- Images and audio are another channel for prompt injection (text hidden in a picture).
- Generated media raises provenance and consent problems that the technology does not solve.

## Check yourself

<details class="check">
<summary>How does a Vision Transformer turn an image into transformer input?</summary>
<p>It cuts the image into fixed-size patches, flattens and linearly projects each, and adds position information.</p>
</details>

<details class="check">
<summary>In CLIP's training batch, what is the "label" for an image?</summary>
<p>Its own caption, among all the captions in the batch.</p>
</details>

<details class="check">
<summary>How can CLIP classify into categories it was never trained on?</summary>
<p>Describe each category in text, embed the descriptions, and pick the one closest to the image's embedding.</p>
</details>

<details class="check">
<summary>What does a diffusion model's network predict at each step?</summary>
<p>The noise in the current image (equivalently, a slightly cleaner image).</p>
</details>
