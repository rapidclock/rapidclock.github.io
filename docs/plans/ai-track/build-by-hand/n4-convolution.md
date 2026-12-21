# Build it by hand: N4. Convolutional networks

Program: `code/n4_cnn.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A convolution and a pooling layer written as loops, applied to an image with an edge in it, and the arithmetic that explains why vision models are built this way.

**Before you start.** N1. [NumPy for this track](m0-numpy.md), builds 2 and 5.

## Build 1: Slide a small filter across the image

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

## Build 2: Shrink the map

```python
def max_pool(x: np.ndarray, size: int = 2) -> np.ndarray:
    h, w = x.shape[0] // size, x.shape[1] // size
    return x[:h * size, :w * size].reshape(h, size, w, size).max(axis=(1, 3))
```

**Max pooling** keeps the largest value in each 2×2 block. It halves the map and makes the output tolerant of small shifts. The reshape groups the array into blocks and `max` over two axes collapses each block.

## Build 3: Detect an edge

```python
image = np.zeros((6, 6))
image[:, 3:] = 1.0                              # dark left half, bright right half
vertical_edge = np.array([[-1.0, 0, 1], [-1, 0, 1], [-1, 0, 1]])
response = conv2d(image, vertical_edge)
print("filter response (one row):", response[0].tolist())
print("after 2x2 max pooling:", max_pool(response).tolist())
```

The image is dark on the left and bright on the right. The kernel has -1s on its left column and +1s on its right, so it responds where brightness rises from left to right and is silent on flat areas.

## Build 4: Move the edge

```python
shifted = np.zeros((6, 6))
shifted[:, 2:] = 1.0                            # the same edge, one pixel to the left
print("edge moved, response moved:", conv2d(shifted, vertical_edge)[0].tolist())
```

Shift the edge one pixel to the left and the response shifts one position with it. Nothing had to be relearned. That property is **translation equivariance**: move the input and the output moves the same way.

## Build 5: Count the weights

```python
# Why this matters: weights needed for a 224x224 colour image, 64 outputs.
dense = 224 * 224 * 3 * 64
conv = 3 * 3 * 3 * 64
print(f"fully connected: {dense:,} weights; 3x3 convolution: {conv:,} weights")
```

A fully connected layer from a 224×224 colour image to 64 outputs needs 9.6 million weights. A convolutional layer producing 64 feature maps needs 1,728. Fewer weights means less data needed to learn them.

## Check it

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

## Take it further

- Replace the two loops in `conv2d` with one call using `np.lib.stride_tricks.sliding_window_view`.
- Add **padding** (a border of zeros) so the output is the same size as the input, and **stride** (move the kernel two pixels at a time).
- Stack two convolutions with a ReLU between them and work out how many input pixels one output value can see. That area is its **receptive field**.
- Make the kernel learnable: write the backward pass for `conv2d` (each kernel weight's gradient is a sum over positions) and train it to detect edges from examples.
