"""Vectors, dot products and matrices: the three moves behind every model."""
import numpy as np


def cosine(a: np.ndarray, b: np.ndarray) -> float:
    """Dot product of the two directions, ignoring length. 1 = same way."""
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))


def main() -> None:
    # Each film is a vector: [action, romance, comedy], scored 0 to 1.
    films = {
        "Mad Max": np.array([0.9, 0.1, 0.1]),
        "John Wick": np.array([1.0, 0.1, 0.0]),
        "Notting Hill": np.array([0.0, 0.9, 0.7]),
    }
    you = np.array([0.8, 0.0, 0.3])  # what you like

    # 1. Dot product: multiply matching entries, add up. Big = "agrees".
    for name, v in films.items():
        print(f"{name:13s} dot={you @ v:.2f}  cosine={cosine(you, v):.2f}")

    # 2. A matrix is a stack of vectors. Matrix @ vector = all dot products at once.
    M = np.stack(list(films.values()))          # shape (3 films, 3 features)
    print("scores:", np.round(M @ you, 2))      # same three numbers as above

    # 3. A matrix is also a function that moves points: rotate by 90 degrees.
    rotate = np.array([[0.0, -1.0], [1.0, 0.0]])
    print("rotated:", rotate @ np.array([1.0, 0.0]))

    # 4. Shapes must line up: (rows, k) @ (k, cols) -> (rows, cols).
    A, B = np.ones((2, 3)), np.ones((3, 4))
    print("shape:", (A @ B).shape)


if __name__ == "__main__":
    main()
