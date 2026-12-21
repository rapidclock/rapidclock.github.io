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
