---
title: "Convolutional Networks"
description: "Images have structure a plain network ignores: nearby pixels belong together and a cat is a cat anywhere in the frame. Convolutions build that in, and the 2012 result that used them started the deep-learning era."
level: Intermediate
time: 20 min
prereqs:
  - /ai/neural-networks/training-in-practice/
next:
  - /ai/frontier/multimodal-models/
papers:
  - he-2015
  - krizhevsky-2012
  - lecun-1998
---

## The problem

Feed a 224×224 colour photo to a fully connected layer of 64 neurons and you need 9.6 million weights for that one layer, and the network must learn "an edge at the top left" and "an edge at the bottom right" as unrelated facts. Shift the photo by two pixels and, to the network, it is a different input.

## Building the idea

### Step 1: A filter is a small pattern detector

Take a 3×3 grid of weights. Lay it over a 3×3 patch of the image, multiply matching entries, and add: a dot product ([Vectors and Matrices](/ai/math/vectors-and-matrices/)). The result is large when the patch looks like the filter. A filter with −1 down the left column and +1 down the right responds to a dark-to-bright vertical edge.

### Step 2: Slide it everywhere

Compute that dot product at every position. The grid of results is a **feature map**: a picture of where the pattern occurs. This sliding dot product is a **convolution**.

### Step 3: Two things you get for free

**Weight sharing**: the same nine weights are reused at every position, so the layer has 1,728 weights instead of 9.6 million. **Translation equivariance**: move the edge in the image and the response moves with it, as the program shows. The network learns a pattern once and finds it anywhere.

### Step 4: Many filters, then stack

A layer learns dozens of filters, each producing its own feature map. The next layer's filters look at patches of those maps, so they detect combinations: edges into corners, corners into shapes, shapes into parts. Nobody designs the filters; backpropagation finds them.

### Step 5: Shrink as you go

**Pooling** (keep the largest value in each 2×2 block) or striding (slide the filter two steps at a time) halves the map. The network trades position detail for a wider field of view until, at the end, a small vector summarises the whole image for a classifier.

### Step 6: 2012, the turning point

AlexNet, a convolutional network with eight layers trained on two gaming GPUs, entered the ImageNet contest (1.2 million images, 1,000 categories) and cut the error rate from 26% to 15%. The ingredients were not new: LeCun's networks read cheques in the 1990s. What was new was enough labelled data, enough compute, ReLU and dropout. Within two years nearly all of computer vision had switched.

### Step 7: Residual connections

Going deeper should help, yet networks past about 20 layers trained *worse*: gradients faded on the long path back. ResNet (2015) added a shortcut around each pair of layers: the output is `x + f(x)`, so each block only learns a correction to its input, and the gradient has an unobstructed route backwards through the additions. Networks of 152 layers then trained easily. Remember this: **the transformer is built on the same shortcut** ([The Transformer](/ai/transformers/transformer-architecture/)).

## The papers

{% include paper.html id="lecun-1998" %}

**The idea.** LeNet-5: convolution, pooling, convolution, pooling, then dense layers, trained end to end by backpropagation to read handwritten digits. It ran in production reading cheques.

**What to read.** Section II and figure 2. The paper is 46 pages; that figure is the architecture every CNN still follows.

{% include paper.html id="krizhevsky-2012" %}

**The problem they had.** Computer vision relied on hand-engineered features and had plateaued.

**The idea.** The same recipe as LeNet, much bigger, on GPUs, with ReLU and dropout.

**What to read.** Sections 3 and 4 and figure 3, which shows the filters the first layer learned: edges and colour blobs, unprompted.

**What it changed.** It began the deep-learning era. GPUs became the hardware of AI.

{% include paper.html id="he-2015" %}

**The idea.** Let each block learn a residual, `f(x)`, added to its input.

**What to read.** Sections 1 and 3.1 to 3.3, and figure 2.

**What it changed.** Depth stopped being a barrier. Residual connections are in every modern architecture, including all transformers.

## Try it yourself

{% include viz.html type="convolution" %}

The filter's nine weights slide over the image. At each position, every weight is multiplied by the pixel under it and the nine products are added; the total fills one cell of the feature map, teal for a positive response and rose for a negative one. Click image pixels to paint them, or type your own nine weights and press Enter.

1. Apply the Vertical edge filter to the Horizontal edge image. There is no response at all.
2. Press Shift image one pixel and watch the feature map shift with it. Then press Then max-pool 2×2 before and after a shift.
3. Paint a small pattern of your own and design nine weights that respond to it and to nothing else.

## Getting the data ready

- **One size, one scale.** Resize or crop every image to the size the network expects, scale pixel values from 0 to 255 down to 0 to 1, then subtract the mean and divide by the spread of each colour channel, computed on the training images.
- **Invent variation that does not change the label.** Flip the image left to right, crop it slightly off-centre, shift its brightness. A cat is still a cat. Creating extra training examples this way is **data augmentation**, and it is the cheapest accuracy available in vision. Do not flip digits or text.
- **Check the labels.** Large image sets contain a few percent of wrong labels. Looking at the examples the network gets most wrong finds them quickly.
- **Split by source.** Frames from one video, or photos of one patient, go on the same side of the split.

## Build it by hand

**What you will have at the end.** A convolution and a pooling layer written as loops, applied to an image with an edge in it, and the arithmetic that explains why vision models are built this way.

**Before you start.** [From Perceptron to Neural Network](/ai/neural-networks/perceptron-to-mlp/). [NumPy for this track](/ai/math/numpy/), builds 2 and 5.

### Build 1: Slide a small filter across the image

A fully connected layer gives every pixel its own weight to every neuron. That ignores what makes images special: nearby pixels belong together, and an edge is an edge wherever it appears.

```python
def conv2d(image: np.ndarray, kernel: np.ndarray) -> np.ndarray:
    kh, kw = kernel.shape
    out = np.zeros((image.shape[0] - kh + 1, image.shape[1] - kw + 1))
    for r in range(out.shape[0]):
        for c in range(out.shape[1]):
            out[r, c] = np.sum(image[r:r + kh, c:c + kw] * kernel)   # a dot product with one patch
    return out
```

The **kernel** (or filter) is a small grid of weights. At each position, lay it over a patch of the image, multiply matching entries and add them up. The result is one number saying how strongly that patch matches the kernel's pattern. Sliding it over every position is a **convolution**, and the grid of results is a **feature map**. The same few weights are reused at every position.

### Build 2: Shrink the map

```python
def max_pool(x: np.ndarray, size: int = 2) -> np.ndarray:
    h, w = x.shape[0] // size, x.shape[1] // size
    return x[:h * size, :w * size].reshape(h, size, w, size).max(axis=(1, 3))
```

**Max pooling** keeps the largest value in each 2×2 block. It halves the map and makes the output tolerant of small shifts. The reshape groups the array into blocks and `max` over two axes collapses each block.

### Build 3: Detect an edge

```python
image = np.zeros((6, 6))
image[:, 3:] = 1.0                              # dark left half, bright right half
vertical_edge = np.array([[-1.0, 0, 1], [-1, 0, 1], [-1, 0, 1]])
response = conv2d(image, vertical_edge)
print("filter response (one row):", response[0].tolist())
print("after 2x2 max pooling:", max_pool(response).tolist())
```

The image is dark on the left and bright on the right. The kernel has -1s on its left column and +1s on its right, so it responds where brightness rises from left to right and is silent on flat areas.

### Build 4: Move the edge

```python
shifted = np.zeros((6, 6))
shifted[:, 2:] = 1.0                            # the same edge, one pixel to the left
print("edge moved, response moved:", conv2d(shifted, vertical_edge)[0].tolist())
```

Shift the edge one pixel to the left and the response shifts one position with it. Nothing had to be relearned. That property is **translation equivariance**: move the input and the output moves the same way.

### Build 5: Count the weights

```python
# Why this matters: weights needed for a 224x224 colour image, 64 outputs.
dense = 224 * 224 * 3 * 64
conv = 3 * 3 * 3 * 64
print(f"fully connected: {dense:,} weights; 3x3 convolution: {conv:,} weights")
```

A fully connected layer from a 224×224 colour image to 64 outputs needs 9.6 million weights. A convolutional layer producing 64 feature maps needs 1,728. Fewer weights means less data needed to learn them.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
filter response (one row): [0.0, 3.0, 3.0, 0.0]
after 2x2 max pooling: [[3.0, 3.0], [3.0, 3.0]]
edge moved, response moved: [3.0, 3.0, 0.0, 0.0]
fully connected: 9,633,792 weights; 3x3 convolution: 1,728 weights
```

The first response row is `[0, 3, 3, 0]`: silent, edge, edge, silent.

**Break it on purpose.** Change `vertical_edge = np.array([[-1.0, 0, 1], [-1, 0, 1], [-1, 0, 1]])` to `vertical_edge = np.array([[-1.0, -1, -1], [0, 0, 0], [1, 1, 1]])` and run it again. These lines change:

```text
filter response (one row): [0.0, 0.0, 0.0, 0.0]
after 2x2 max pooling: [[0.0, 0.0], [0.0, 0.0]]
edge moved, response moved: [0.0, 0.0, 0.0, 0.0]
```

The kernel now looks for brightness rising from top to bottom. This image has no such edge, so every response is zero. A filter sees only the pattern it is shaped for; a trained network learns dozens of different ones per layer.

### Take it further

- Replace the two loops in `conv2d` with one call using `np.lib.stride_tricks.sliding_window_view`.
- Add **padding** (a border of zeros) so the output is the same size as the input, and **stride** (move the kernel two pixels at a time).
- Stack two convolutions with a ReLU between them and work out how many input pixels one output value can see. That area is its **receptive field**.
- Make the kernel learnable: write the backward pass for `conv2d` (each kernel weight's gradient is a sum over positions) and train it to detect edges from examples.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
convolve(image, filter):
    for each position (r, c) where the filter fits:
        output[r, c] = sum(image patch at (r, c) * filter)
    return output

conv_network(image):
    x = image
    for each stage:
        x = relu(convolve x with each of the stage's filters)
        x = pool(x)
    return classifier(flatten(x))

residual_block(x):
    return x + layers(x)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Convolution: slide one small filter over an image and reuse its weights everywhere."""
import numpy as np

def conv2d(image: np.ndarray, kernel: np.ndarray) -> np.ndarray:
    kh, kw = kernel.shape
    out = np.zeros((image.shape[0] - kh + 1, image.shape[1] - kw + 1))
    for r in range(out.shape[0]):
        for c in range(out.shape[1]):
            out[r, c] = np.sum(image[r:r + kh, c:c + kw] * kernel)   # a dot product with one patch
    return out

def max_pool(x: np.ndarray, size: int = 2) -> np.ndarray:
    h, w = x.shape[0] // size, x.shape[1] // size
    return x[:h * size, :w * size].reshape(h, size, w, size).max(axis=(1, 3))

def main() -> None:
    image = np.zeros((6, 6))
    image[:, 3:] = 1.0                              # dark left half, bright right half
    vertical_edge = np.array([[-1.0, 0, 1], [-1, 0, 1], [-1, 0, 1]])
    response = conv2d(image, vertical_edge)
    print("filter response (one row):", response[0].tolist())
    print("after 2x2 max pooling:", max_pool(response).tolist())

    shifted = np.zeros((6, 6))
    shifted[:, 2:] = 1.0                            # the same edge, one pixel to the left
    print("edge moved, response moved:", conv2d(shifted, vertical_edge)[0].tolist())

    # Why this matters: weights needed for a 224x224 colour image, 64 outputs.
    dense = 224 * 224 * 3 * 64
    conv = 3 * 3 * 3 * 64
    print(f"fully connected: {dense:,} weights; 3x3 convolution: {conv:,} weights")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
filter response (one row): [0.0, 3.0, 3.0, 0.0]
after 2x2 max pooling: [[3.0, 3.0], [3.0, 3.0]]
edge moved, response moved: [3.0, 3.0, 0.0, 0.0]
fully connected: 9,633,792 weights; 3x3 convolution: 1,728 weights
```

The vertical-edge filter responds with 3 exactly where the dark-to-light edge sits and 0 on the flat regions either side: it has found the edge. Max pooling keeps the 3s and halves each side of the map. Move the edge one pixel and the 3s move one place with it, because the same filter is applied at every position. The last line is the case for convolution: connecting a 224 × 224 colour image to just 64 neurons takes 9.6 million weights, while 64 filters of size 3 × 3 (across the three colour channels) take 1,728, and those weights work wherever the pattern appears.

## Where it shows up

- **Vision:** medical imaging, phone cameras, manufacturing inspection, autonomous driving. Efficient CNNs still dominate on small devices.
- **Inside multimodal LLMs:** a convolution with stride equal to its size is how an image is cut into patch tokens ([Multimodal Models](/ai/frontier/multimodal-models/)).
- **Audio:** speech models use convolutions over spectrograms before a transformer.
- **Image generation:** the U-Net inside many diffusion models is convolutional.

## Limits

- A filter sees only a small neighbourhood; relating distant parts of an image takes many layers. Attention relates any two parts in one step, and Vision Transformers ([Multimodal Models](/ai/frontier/multimodal-models/)) overtook CNNs at large scale.
- The built-in assumptions help with little data and cap performance with lots of it.
- Not invariant to rotation or scale unless trained to be.

## Check yourself

<details class="check">
<summary>Why does a convolutional layer need so few weights?</summary>
<p>The same small filter is reused at every position instead of having separate weights for each pixel.</p>
</details>

<details class="check">
<summary>What does a feature map show?</summary>
<p>Where in the image the filter's pattern appears, and how strongly.</p>
</details>

<details class="check">
<summary>What problem do residual connections solve, and how?</summary>
<p>Very deep networks could not be trained because gradients faded. The shortcut gives gradients a direct additive path back, and lets each block learn a small correction.</p>
</details>
