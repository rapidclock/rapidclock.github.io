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
