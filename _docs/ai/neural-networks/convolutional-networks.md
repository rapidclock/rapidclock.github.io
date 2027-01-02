---
title: "Convolutional Networks"
description: "Images have structure a plain network ignores: nearby pixels belong together and a cat is a cat anywhere in the frame. Convolutions build that in, and the 2012 result that used them started the deep-learning era."
level: Intermediate
time: 33 min
prereqs:
  - /ai/neural-networks/backpropagation-in-numpy/
  - /ai/neural-networks/training-in-practice/
next:
  - /ai/images/images-as-data/
papers:
  - he-2015
  - krizhevsky-2012
  - lecun-1998
  - wu-2021
---

## The problem

Give a plain neural network a photograph and count what it costs.

A 224 × 224 colour photo is 150,528 numbers. Connect them all to a first layer of just 64 neurons and that one layer has 9.6 million weights. That is before the network has done anything interesting.

The waste is worse than the size. A fully connected layer treats every pixel as an unrelated input. It does not know that pixels next to each other belong together. It must learn "an edge in the top-left corner" and "an edge in the bottom-right corner" as two separate facts, from separate examples. Shift the photo two pixels to the right and, as far as the network can tell, it is a completely different input.

But you know two things about images before seeing any data. Useful patterns are **local**: an edge, a corner, an eye occupy a small patch. And a pattern means the same thing **wherever** it appears. A convolutional network is what you get by building those two facts into the architecture.

## Building the idea

### Step 1: A filter is a small pattern detector

Take a 3 × 3 grid of weights, called a **filter** or kernel. Lay it over a 3 × 3 patch of the image, multiply each weight by the pixel under it, and add up the nine products. That is a dot product ([Vectors](/ai/math/vectors/)), and it is large when the patch looks like the filter.

Here is a filter with −1 down its left column and +1 down its right, laid over a patch that is dark on the left and bright on the right:

```text
filter          patch           products
-1  0  1        0  0  1          0  0  1
-1  0  1        0  0  1          0  0  1       sum = 3
-1  0  1        0  0  1          0  0  1
```

Over a patch of uniform brightness, the left column's −1s cancel the right column's +1s and the sum is 0. This filter responds to one thing: brightness rising from left to right. It is a vertical edge detector, made of nine numbers.

### Step 2: Slide it everywhere

Compute that sum at every position in the image. The grid of results is a **feature map**: a picture of *where* the pattern occurs. The program's image has a vertical edge down the middle, and one row of the feature map reads:

```text
filter response (one row): [0.0, 3.0, 3.0, 0.0]
```

Silent, edge, edge, silent. This sliding dot product is a **convolution**. (Strictly it is a cross-correlation. A convolution in mathematics turns the filter round by 180° first. For learned weights that makes no difference. It does when you check your code against `np.convolve` or `scipy.signal.convolve2d`: they turn the filter, and this edge gives −3.)

### Step 3: Two things you get for free

**Weight sharing.** The same nine weights are used at every position. Over a colour image a filter is three such grids, one for each colour, and their three sums are added into one number. So a layer of 64 filters has 3 × 3 × 3 × 64 = 1,728 weights, in place of 9.6 million. (A bias for each filter adds 64.) And because every position trains the same filter, every patch of every image is a training example for it.

**The response follows the pattern.** Move the edge in the image and the response moves with it:

```text
edge moved, response moved: [3.0, 3.0, 0.0, 0.0]
```

The network learns a pattern once and finds it anywhere. This property is called **translation equivariance**.

### Step 4: Many filters, then stack them

One filter finds one pattern. A layer learns dozens, each producing its own feature map.

The next layer's filters then look at small patches of *those maps*, and each filter looks at all the maps at once. (Over 64 maps it has 3 × 3 × 64 = 576 weights.) So they detect combinations: two edges meeting make a corner, corners make shapes, shapes make an eye or a wheel. Each layer sees a wider area of the original image and a more abstract pattern.

Nobody designs any of these filters. They start random, and backpropagation shapes them into whatever helps the final answer. In a trained network the first layer reliably turns out to be edge and colour detectors, the same ones vision researchers used to craft by hand.

### Step 5: Shrink as you go

To recognise a cat you do not need to know which exact pixel its ear is at. So the network throws away position detail in stages.

**Pooling** keeps only the largest value in each 2 × 2 block, halving the width and height: "was this pattern anywhere in this neighbourhood?" Sliding the filter two steps at a time, called a stride of 2, does a similar job.

Each halving means the next layer's 3 × 3 filter covers a piece of the original image that is twice as wide and twice as high. By the end, a short vector summarises the whole picture, and an ordinary classifier layer reads the answer from it.

### Step 6: 2012, the turning point

None of this was new in 2012. LeCun's convolutional networks were reading the digits on bank cheques in the 1990s. Then the approach stalled, for lack of data and computing power, and computer vision moved to carefully hand-designed features.

In 2012 a convolutional network called AlexNet, eight layers deep and trained on two gaming graphics cards, entered the ImageNet contest: 1.2 million photos, 1,000 categories, and five guesses for each photo. With all five guesses the best conventional system still missed the right answer on about 26% of the images. AlexNet missed it on 15%.

The ingredients were LeCun's, plus enough labelled data, enough compute, ReLU and dropout. Within two years almost all of computer vision had switched, and the rest of AI followed.

### Step 7: Residual connections

If eight layers beat hand-made features, thirty should be better still. They were not. Past about twenty layers, networks got *worse*, and worse on their own training data, so memorising was not the explanation. Deep stacks had simply become too hard to optimise.

ResNet, in 2015, changed one thing. Add a shortcut around every two or three layers, so the block outputs its input plus whatever the layers compute:

```text
output = x + f(x)
```

Now a block that has nothing useful to add can output `f(x) = 0` and pass its input through untouched. Doing nothing has become easy to learn, so extra layers no longer get in the way of training. (They can still memorise. In the ResNet paper itself, 1,202 layers trained well and did worse on new images than 110.) And on the way back, gradients flow straight through the additions, with no chain of multiplications to fade them. Networks of 152 layers then trained without trouble.

Remember this one. **The transformer is built on the same shortcut** ([The Transformer](/ai/transformers/transformer-architecture/)).

## What people get wrong

- **"Someone designs the filters."** Only their size and number. Their values are learned, like any other weights.
- **"A convolutional network recognises an object wherever and however it appears."** Shifted, its *filters* find it again. The network as a whole does so only in part, because pooling, strides and above all the last layer still care about the place. The network further down is right for 95% of new shapes in the middle and for 42% of shapes placed anywhere. Rotated, scaled or upside down, only if it was trained on such examples.
- **"Pooling is how the network learns."** Pooling has no weights. It only discards position detail.
- **"Deep networks failed before 2015 because they overfitted."** Their *training* error was worse too. The problem was optimisation, and residual connections fixed it.
- **"AlexNet was a new idea."** It was a 1990s idea given a thousand times more data and compute. That turned out to be the lesson.
- **"Transformers made convolutions obsolete."** The first ones overtook the convolutional networks of 2020, once they had seen 300 million images. With the same training recipe and the same computing budget, convolutional networks have drawn level since ([Vision Transformers](/ai/images/vision-transformers/)). With little data, or on a small device, the built-in assumptions of a convolution are still an advantage.

## Try it yourself

{% include viz.html type="convolution" %}

The filter's nine weights slide over the image. A blue pixel is bright (1), an empty one is dark (0). At each position, every weight is multiplied by the pixel under it and the nine products are added; the total fills one cell of the feature map, teal for a positive response and rose for a negative one. Click image pixels to paint them, or type your own nine weights and press Enter.

1. Apply the Vertical edge filter to the Horizontal edge image. There is no response at all.
2. Press Shift image one pixel and watch the feature map shift with it. Then press Then max-pool 2×2 before and after a shift. With the Vertical edge a third of the pooled cells change, just as many as in the map itself.
3. Paint a small pattern of your own and design nine weights that respond to it more strongly than to anything else. (+1 under its lit pixels and −1 under the dark ones will do. Other places still get a weaker response. In a network a bias and a ReLU cut those off.)

## Getting the data ready

- **One size, one scale.** Resize or crop every image to the size the network expects, scale pixel values from 0 to 255 down to 0 to 1, then subtract the mean and divide by the spread of each colour channel, computed on the training images.
- **Invent variation that does not change the label.** Flip the image left to right, crop it slightly off-centre, shift its brightness. A cat is still a cat. Creating extra training examples this way is **data augmentation**, and it is the cheapest accuracy available in vision. Do not flip digits or text.
- **Check the labels.** Large image sets contain a few percent of wrong labels. Looking at the examples the network gets most wrong finds them quickly.
- **Split by source.** Frames from one video, or photos of one patient, go on the same side of the split.

## Build it by hand

**What you will have at the end.** A convolution and a pooling layer written as loops, applied to an image with an edge in it. Then the backward pass of the convolution, and a filter that learns to find edges without being told how.

**Before you start.** [Backpropagation](/ai/neural-networks/backpropagation/), for the last part. [NumPy for this track](/ai/math/numpy/), builds 2 and 5.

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

**Max pooling** keeps the largest value in each 2×2 block. It halves the map. It also hides a shift, as long as the largest value stays inside its block. A value that crosses into the next block shows: pool the shifted map of Build 4, and its rows read `[3, 0]` where they read `[3, 3]` before. The reshape splits the height into *which block* and *where inside it*, and the width likewise. `max` over the two "inside" axes, 1 and 3, leaves one number for each block.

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

### Now learn the filter

So far you typed the nine weights. A network has to find them, so blame must reach the filter. You already have all it takes.

**On paper.** One row of three pixels, `0 1 3`, and a filter of two weights, `1 2`. It fits in two places:

```text
map[0] = 0×1 + 1×2 = 2
map[1] = 1×1 + 3×2 = 7
```

Say the blame arriving on the map is 2 for the first value and −1 for the second. Each weight was used **twice**, so it collects blame twice. Each time that is what it carried, times the blame where it led:

```text
first weight:   0 × 2  +  1 × (−1)  = −1
second weight:  1 × 2  +  3 × (−1)  = −1
```

The middle pixel was used twice as well, once under each weight: 2 × 2 + 1 × (−1) = 3. That is the blame it hands to the layer before.

**In code.** Write the convolution with nothing hidden, down to a single multiplication. Then mirror that one line, once for each number it read:

| Forward line | It read | Backward line |
| --- | --- | --- |
| `out[r, c] += image[r+i, c+j] * kernel[i, j]` | `kernel[i, j]` | `d_kernel[i, j] += image[r+i, c+j] * d_out[r, c]` |
| | `image[r+i, c+j]` | `d_image[r+i, c+j] += kernel[i, j] * d_out[r, c]` |

The four loops around it stay exactly as they are. The `+=` does the collecting: the same `kernel[i, j]` comes by at every position.

**Write it yourself first.** Write `conv2d_back(image, kernel, d_out)`, returning both blames. Check it against the paper example, then with a nudge on a random image. After that, train: start from a random 3 × 3 filter, show it random pictures together with the map you want, and step against the blame.

<details class="check" markdown="1">
<summary>The complete program</summary>

```python
"""Learn a filter: the backward pass of a convolution, checked by nudging, then used."""
import numpy as np

def conv2d(image: np.ndarray, kernel: np.ndarray) -> np.ndarray:
    kh, kw = kernel.shape
    out = np.zeros((image.shape[0] - kh + 1, image.shape[1] - kw + 1))
    for r in range(out.shape[0]):
        for c in range(out.shape[1]):
            for i in range(kh):
                for j in range(kw):
                    out[r, c] += image[r + i, c + j] * kernel[i, j]
    return out

def conv2d_back(image: np.ndarray, kernel: np.ndarray, d_out: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    d_image, d_kernel = np.zeros_like(image), np.zeros_like(kernel)
    for r in range(d_out.shape[0]):
        for c in range(d_out.shape[1]):
            for i in range(kernel.shape[0]):
                for j in range(kernel.shape[1]):
                    d_kernel[i, j] += image[r + i, c + j] * d_out[r, c]
                    d_image[r + i, c + j] += kernel[i, j] * d_out[r, c]
    return d_image, d_kernel

def loss_of(image: np.ndarray, kernel: np.ndarray, truth: np.ndarray) -> float:
    return float(np.mean((conv2d(image, kernel) - truth) ** 2))

def nudge(array: np.ndarray, loss) -> np.ndarray:
    """Measure every slope: move one entry, look at the loss, put it back."""
    slopes, e = np.zeros_like(array), 1e-5
    for where in np.ndindex(array.shape):
        old = array[where]
        array[where] = old + e
        up = loss()
        array[where] = old - e
        down = loss()
        array[where] = old
        slopes[where] = (up - down) / (2 * e)
    return slopes

def main() -> None:
    # The example from the page: one row of pixels, a filter of two weights.
    row, pair = np.array([[0.0, 1.0, 3.0]]), np.array([[1.0, 2.0]])
    d_row, d_pair = conv2d_back(row, pair, np.array([[2.0, -1.0]]))
    print("by hand: map", conv2d(row, pair)[0].tolist(), " filter", d_pair[0].tolist(), " pixels", d_row[0].tolist())

    rng = np.random.default_rng(0)
    image, kernel, truth = rng.normal(0, 1, (6, 6)), rng.normal(0, 1, (3, 3)), rng.normal(0, 1, (4, 4))
    d_out = 2 * (conv2d(image, kernel) - truth) / truth.size
    d_image, d_kernel = conv2d_back(image, kernel, d_out)
    loss = lambda: loss_of(image, kernel, truth)
    gap = max(np.abs(d_kernel - nudge(kernel, loss)).max(), np.abs(d_image - nudge(image, loss)).max())
    print(f"largest gap between the slopes and a nudge: {gap:.0e}")
    patches = np.lib.stride_tricks.sliding_window_view(image, kernel.shape).reshape(-1, kernel.size)
    print("patches as rows give the same map:", np.allclose(patches @ kernel.ravel(), conv2d(image, kernel).ravel()),
          " and slopes:", np.allclose(patches.T @ d_out.ravel(), d_kernel.ravel()))

    # Training: random pictures, and for each the map of where brightness rises.
    # The learner sees pictures and maps. It never sees the filter that made them.
    hidden = np.array([[-1.0, 0, 1], [-1, 0, 1], [-1, 0, 1]])
    kernel = rng.normal(0, 0.1, (3, 3))
    for step in range(1, 301):
        image = rng.random((8, 8))
        truth = conv2d(image, hidden)
        error = conv2d(image, kernel) - truth
        _, d_kernel = conv2d_back(image, kernel, 2 * error / error.size)
        kernel -= 0.2 * d_kernel
        if step in (1, 30, 300):
            print(f"step {step:3d}  loss {np.mean(error ** 2):.4f}")
    print("the filter it found:")
    for line in kernel:
        print("  ".join(f"{w:5.2f}" for w in np.round(line, 2) + 0.0))

if __name__ == "__main__":
    main()
```

</details>

It prints:

```text
by hand: map [2.0, 7.0]  filter [-1.0, -1.0]  pixels [2.0, 3.0, -2.0]
largest gap between the slopes and a nudge: 2e-10
patches as rows give the same map: True  and slopes: True
step   1  loss 1.0926
step  30  loss 0.0385
step 300  loss 0.0000
the filter it found:
-1.00   0.00   1.00
-1.00   0.00   1.00
-1.00   0.00   1.00
```

There it is: minus one, zero, one, in every row. The learner never saw that filter. It saw pictures and the maps it should have made, and it rebuilt the edge detector from its mistakes. A real network isn't even given the maps. Its blame arrives from the layers above, and the filters become whatever those layers need.

**From loops to arrays.** Four loops in Python are far too slow for a photograph. Lay every 3 × 3 patch out as a row of nine numbers, and the filter as a column of nine. The whole convolution is now one matrix product, `patches @ kernel`, and you know its mirror from [Backprop for Whole Layers](/ai/neural-networks/backpropagation-in-numpy/): `patches.T @ d_out`. The program checks that both agree with the loops. So a convolution is an ordinary layer whose examples are patches. The larger program further down trains its filters in just this way.

**Pooling, backward.** The largest value in a block passed through, so it gets all of the block's blame. The other three get nothing. (If two are equally large, as in every block of the edge picture, choose one. A mask `block == block.max()` would hand out the blame twice.) That is the bend of a ReLU again: blame goes only where the signal went.

### Take it further

- Replace the two loops in `conv2d` with one call using `np.lib.stride_tricks.sliding_window_view`.
- Add **padding** (a border of zeros) so the output is the same size as the input, and **stride** (move the kernel two pixels at a time). (Along each side the new size is (size + 2 × border − filter) / stride, rounded down, plus 1. A border of 1 keeps the 6 × 6 image at 6 × 6, and with a stride of 2 on top it becomes 3 × 3. With the border an inner row reads 0 0 3 3 0 −3. The −3 is no mistake: to the filter, the zeros of the border are dark pixels.)
- Stack two convolutions with a ReLU between them and work out how many input pixels one output value can see. That area is its **receptive field**. (5 × 5. With a 2 × 2 pooling between the two it is 8 × 8.)
- Put a ReLU after the learned filter, give the learner only a yes or no per picture ("is there an edge?"), and find out whether it still finds the filter. (Take the largest value of the map as the picture's score. If the pictures without an edge are plain noise, it finds something simpler: pictures with an edge are brighter, so it measures brightness, is right every time, and calls an evenly bright picture an edge. If the others have an edge too, a falling one, the minus on the left and the plus on the right come out. A run that stays at 50% has a dead ReLU. Start it again from other weights.)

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

## Training it in practice

### Do not start from nothing

You have 800 photographs of roof damage. A network trained from random weights on 800 images memorises them. So almost nobody does that. Start from a network trained on millions of general photographs: its early filters already find edges and textures, and those are the same on a roof. This is **transfer learning**.

The usual order: replace the last layer with one for your classes, and train only that for a few epochs. Then unfreeze the rest and continue with a rate about ten times lower. The new layer starts random and sends large, meaningless gradients, which would wreck the good filters if everything trained at once. Prepare your images exactly as the original training did, with the same size and the same scaling of colours. Getting that wrong gives no error, only worse results.

### It works on your photographs and fails on theirs

Training images tend to be tidy and centred. Users' images are not. **Augmentation** alters each image a little at every step, so the network never sees the same one twice. But each kind of alteration is a *claim*: "this change does not alter the answer". The program trains on 80 centred images of four shapes, two of them arrows pointing left and right. It tests with new shapes in the middle, and with shapes placed anywhere:

```text
80 centred training images, 5 runs    in the middle   anywhere   arrows anywhere
no augmentation                                 95%        42%               48%
shifted                                         84%        79%               69%
shifted and mirrored                            70%        69%               49%
```

Look at the first row. The filters slide, and still the network is lost when the shape moves: the last layer has a weight of its own for each part of the picture, and it has only ever seen the middle. Shifting is a true claim here and nearly doubles the accuracy. Mirroring is false for arrows. It turns "left" into "right" and keeps the label, and the arrows drop to a coin flip. Mirroring is fine for cats, wrong for text, and a real question for X-rays, since the heart is on the left. Look at twenty altered images before you train. If you cannot name the class, neither can the network.

### Good in training, broken at prediction time

Suspect **batch normalisation**. In training it scales each image using the average of its *batch*. At prediction time it uses averages stored up along the way. If the two differ, so do the answers. {% include paper.html id="wu-2021" compact=true %} collects the ways this happens. The common ones:

- You forgot to switch the network to evaluation mode, so one image's result depends on its neighbours in the batch.
- The batches were tiny, 2 or 4 because the images were large, so the averages are mostly noise. Use group normalisation, which looks at one image at a time.
- You fine-tuned on new data with old stored averages. Freeze them, or recompute them on the new data.

### Then the ordinary dials

Use a standard network (a ResNet is still a fine default), the largest image size you can afford, and a learning rate that falls smoothly to zero. Longer training with stronger augmentation usually beats a fancier network. [Training in Practice](/ai/neural-networks/training-in-practice/) covers the learning-rate search.

<details class="check" markdown="1">
<summary>The program behind these numbers</summary>

```python
"""Augmentation is a claim about the world. Test a true one and a false one."""
import numpy as np

SHAPES = [[".#...", "..#..", "...#.", "..#..", ".#..."],          # points right
          ["...#.", "..#..", ".#...", "..#..", "...#."],          # points left
          ["..#..", "..#..", "#####", "..#..", "..#.."],          # plus
          ["#...#", ".#.#.", "..#..", ".#.#.", "#...#"]]          # cross
PATTERNS = np.array([[[c == "#" for c in row] for row in s] for s in SHAPES], dtype=float)
SIZE = 10                                                          # images are 10 x 10

def images(n: int, centred: bool, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    X, y = rng.normal(0, 0.3, (n, SIZE, SIZE)), np.arange(n) % 4
    for image, label in zip(X, y):
        r, c = rng.integers(2, 4, 2) if centred else rng.integers(0, SIZE - 4, 2)
        image[r:r + 5, c:c + 5] += PATTERNS[label]
    return X, y

def shift(X: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    return np.array([np.roll(x, rng.integers(-2, 3, 2), axis=(0, 1)) for x in X])

def mirror(X: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    return np.where(rng.random((len(X), 1, 1)) < 0.5, X[:, :, ::-1], X)

class SmallCNN:
    """12 filters of 5 x 5, ReLU, the maximum in each cell of a 2 x 2 grid, then a linear layer."""

    def __init__(self, rng: np.random.Generator) -> None:
        self.p = [rng.normal(0, 0.2, (25, 12)), np.zeros(12), rng.normal(0, 0.1, (48, 4)), np.zeros(4)]

    def forward(self, X: np.ndarray) -> np.ndarray:
        windows = np.lib.stride_tricks.sliding_window_view(X, (5, 5), axis=(1, 2))
        self.patches = windows.reshape(len(X), 36, 25)             # every 5 x 5 patch as a row
        self.maps = np.maximum(0, self.patches @ self.p[0] + self.p[1])
        grid = self.maps.reshape(len(X), 2, 3, 2, 3, 12)
        self.pooled = grid.max(axis=(2, 4)).reshape(len(X), 48)
        self.winner = (grid == grid.max(axis=(2, 4), keepdims=True)) & (grid > 0)
        z = self.pooled @ self.p[2] + self.p[3]
        e = np.exp(z - z.max(axis=1, keepdims=True))
        return e / e.sum(axis=1, keepdims=True)

    def gradients(self, X: np.ndarray, y: np.ndarray) -> list[np.ndarray]:
        blame = (self.forward(X) - np.eye(4)[y]) / len(y)
        back = (blame @ self.p[2].T).reshape(len(y), 2, 1, 2, 1, 12)
        at_maps = (back * self.winner).reshape(len(y), 36, 12)
        return [np.einsum("npi,npf->if", self.patches, at_maps), at_maps.sum(axis=(0, 1)),
                self.pooled.T @ blame, blame.sum(axis=0)]

def train(X: np.ndarray, y: np.ndarray, changes: list, seed: int, steps: int = 600) -> SmallCNN:
    rng = np.random.default_rng(seed)
    net = SmallCNN(rng)
    m, v = [np.zeros_like(p) for p in net.p], [np.zeros_like(p) for p in net.p]
    for t in range(1, steps + 1):
        rows = rng.integers(0, len(X), 32)
        batch = X[rows]
        for change in changes:
            batch = change(batch, rng)                             # new altered copies at every step
        for k, g in enumerate(net.gradients(batch, y[rows])):
            m[k], v[k] = 0.9 * m[k] + 0.1 * g, 0.999 * v[k] + 0.001 * g * g
            net.p[k] -= 0.01 * (m[k] / (1 - 0.9 ** t)) / (np.sqrt(v[k] / (1 - 0.999 ** t)) + 1e-8)
    return net

def main() -> None:
    rng = np.random.default_rng(0)
    X, y = images(80, True, rng)                                   # tidy photographs, shape in the middle
    X_new, y_new = images(2000, False, rng)                        # users put it anywhere
    X_mid, y_mid = images(2000, True, rng)                         # for comparison: in the middle again
    arrows = y_new < 2
    print("80 centred training images, 5 runs    in the middle   anywhere   arrows anywhere")
    for name, changes in (("no augmentation", []), ("shifted", [shift]), ("shifted and mirrored", [shift, mirror])):
        nets = [train(X, y, changes, seed) for seed in range(5)]
        middle = np.mean([net.forward(X_mid).argmax(axis=1) == y_mid for net in nets])
        right = np.array([net.forward(X_new).argmax(axis=1) == y_new for net in nets])
        print(f"{name:36s} {middle:14.0%} {right.mean():10.0%} {right[:, arrows].mean():17.0%}")

if __name__ == "__main__":
    main()
```

</details>

## Where it shows up

- **Vision:** medical imaging, phone cameras, manufacturing inspection, autonomous driving. Efficient CNNs still dominate on small devices.
- **Inside multimodal LLMs:** a convolution with stride equal to its size is how an image is cut into patch tokens ([Vision Transformers](/ai/images/vision-transformers/)).
- **Audio:** speech models use convolutions over spectrograms before a transformer.
- **Image generation:** the U-Net inside many diffusion models is convolutional.

## The papers

{% include paper.html id="lecun-1998" %}

{% include paper.html id="krizhevsky-2012" %}

{% include paper.html id="he-2015" %}

## Limits

- A filter sees only a small neighbourhood; relating distant parts of an image takes many layers. Attention relates any two parts in one step. [Vision Transformers](/ai/images/vision-transformers/) are built on that.
- The built-in assumptions help with little data. With hundreds of millions of images a transformer learns them from the examples, and the head start is gone.
- Not invariant to rotation or scale unless trained to be, and to shifts only in part.

## Check yourself

<details class="check">
<summary>Why does a convolutional layer need so few weights?</summary>
<p>The same small filter is reused at every position. The number of weights depends on the filter size and the number of filters, not on the size of the image.</p>
</details>

<details class="check">
<summary>A filter has +1 across its top row, 0 in the middle and −1 across the bottom. What does it detect, and what does it output on a patch of uniform grey?</summary>
<p>Brightness falling from top to bottom: a horizontal edge, bright above. On uniform grey the top and bottom rows cancel and the output is 0.</p>
</details>

<details class="check">
<summary>What does a feature map show?</summary>
<p>Where in the image one filter's pattern occurs, and how strongly.</p>
</details>

<details class="check">
<summary>An object moves ten pixels to the right. What happens to the first layer's feature maps, and why is that useful?</summary>
<p>They shift by ten pixels too. The network does not have to relearn the pattern for each position.</p>
</details>

<details class="check">
<summary>A 56-layer plain network has higher <em>training</em> error than a 20-layer one. Why does that rule out overfitting, and what fixes it?</summary>
<p>An overfitting network does better on its training data, not worse. The deeper one is failing to optimise. Residual connections fix it: each block adds a correction to its input, so an extra block can easily do nothing, and gradients have a direct path back.</p>
</details>
