"""Finding a concept as a direction in activation space, then steering with it."""
import numpy as np


def main() -> None:
    rng = np.random.default_rng(0)
    d = 64
    # Pretend these are a model's internal activations for 200 prompts.
    # Hidden in them is one direction that encodes "the text is in French".
    french_direction = rng.normal(0, 1, d)
    french_direction /= np.linalg.norm(french_direction)
    is_french = rng.random(200) < 0.5
    activations = rng.normal(0, 1, (200, d)) + np.outer(np.where(is_french, 2.0, -2.0), french_direction)

    # 1. Probe: the difference between the two groups' average activation.
    found = activations[is_french].mean(axis=0) - activations[~is_french].mean(axis=0)
    found /= np.linalg.norm(found)
    print(f"recovered direction matches the hidden one: cosine = {found @ french_direction:.2f}")

    # 2. Read: project any activation onto the direction to classify it.
    accuracy = np.mean((activations @ found > 0) == is_french)
    print(f"reading the concept off one direction: {accuracy:.0%} accurate")

    # 3. Steer: add the direction to an English activation and re-read it.
    english = activations[~is_french][0]
    print(f"before steering: {english @ found:+.2f}   after adding 4x the direction: {(english + 4 * found) @ found:+.2f}")

    # Why it is hard in real models: more concepts than dimensions (superposition).
    many = rng.normal(0, 1, (1000, d))
    many /= np.linalg.norm(many, axis=1, keepdims=True)
    overlaps = np.abs(many @ many.T)[np.triu_indices(1000, 1)]
    print(f"1000 random directions in {d} dimensions: mean overlap {overlaps.mean():.2f}, never exactly 0")


if __name__ == "__main__":
    main()
