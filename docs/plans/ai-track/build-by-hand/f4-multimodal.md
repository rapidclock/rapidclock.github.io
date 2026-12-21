# Build it by hand: F4. Multimodal models

Program: `code/f4_multimodal.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** The two ideas behind models that see: cutting an image into tokens, and the loss that pulls an image and its caption together.

**Before you start.** T4 and M4. [NumPy for this track](m0-numpy.md), builds 4, 5 and 6.

## Build 1: An image as a sequence of tokens

A transformer takes a sequence of vectors. An image is a grid of pixels. The bridge is to cut the image into small squares.

```python
def patchify(image: np.ndarray, size: int) -> np.ndarray:
    """Cut an (H, W, 3) image into size x size squares and flatten each one."""
    h, w, c = image.shape
    grid = image.reshape(h // size, size, w // size, size, c).transpose(0, 2, 1, 3, 4)
    return grid.reshape(-1, size * size * c)
```

Each square is a **patch**. The reshape groups the pixel grid into blocks of `size × size`, the transpose brings the two block axes together, and the final reshape flattens each block into one vector.

## Build 2: Count the tokens

```python
rng = np.random.default_rng(0)
image = rng.random((224, 224, 3))
patches = patchify(image, 16)
print(f"a 224x224 image becomes {patches.shape[0]} tokens of {patches.shape[1]} numbers each")
```

A 224 by 224 colour image cut into 16-pixel squares gives 14 × 14 = 196 patches, each holding 16 × 16 × 3 = 768 numbers. A learned matrix then maps each patch vector to the model's width, and from there an image is handled like a sentence of 196 tokens. That is the **Vision Transformer**.

## Build 3: Match images to captions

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

## Build 4: Compare an untrained encoder with an aligned one

```python
concepts = rng.normal(0, 1, (4, 32))                     # 4 image-caption pairs
images = concepts + rng.normal(0, 0.1, (4, 32))
aligned_text = concepts + rng.normal(0, 0.1, (4, 32))    # an encoder that learned the pairing
random_text = rng.normal(0, 1, (4, 32))                  # an untrained one
print(f"contrastive loss, untrained: {clip_loss(images, random_text):.2f}")
print(f"contrastive loss, aligned:   {clip_loss(images, aligned_text):.2f}")
```

Four made-up concepts stand in for four pictures. `images` and `aligned_text` are both noisy copies of the concepts, as two trained encoders would produce. `random_text` is unrelated, as an untrained text encoder would produce. The loss should tell the two situations apart.

## Check it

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

## Take it further

- Write the inverse of `patchify` and check that it rebuilds the image exactly.
- Use the aligned vectors for **zero-shot classification**: given one image vector, pick the nearest of four caption vectors.
- How many tokens does a 1024×1024 image need at patch size 16? At 14? That count is why image inputs are expensive.
- Train two small linear encoders by gradient descent on `clip_loss` so that noisy copies of the same concept align. You will need the gradient of the loss with respect to both sets of vectors.
