"""Word vectors from co-occurrence: words that keep the same company end up close."""
import numpy as np

SENTENCES = """
the king rules the kingdom . the queen rules the kingdom .
the king wears a crown . the queen wears a crown .
the man walks to work . the woman walks to work .
the man eats bread . the woman eats bread .
the dog chases the cat . the cat chases the mouse .
the dog eats meat . the cat eats fish .
the king is a man . the queen is a woman .
the dog sleeps . the cat sleeps .
the prince is a boy . the princess is a girl .
the boy plays . the girl plays .
the king has a prince . the queen has a princess .
""".split(" .")
FILLER = {"the", "a", "to", "is"}


def main() -> None:
    sentences = [[w for w in s.split() if w not in FILLER] for s in SENTENCES if s.strip()]
    vocab = sorted({w for s in sentences for w in s})
    index = {w: i for i, w in enumerate(vocab)}

    # 1. Count how often each pair of words shares a sentence, within 2 words.
    counts = np.zeros((len(vocab), len(vocab)))
    for s in sentences:
        for i, word in enumerate(s):
            for j in range(max(0, i - 2), min(len(s), i + 3)):
                if i != j:
                    counts[index[word], index[s[j]]] += 1

    # 2. Keep only pairs that co-occur more than chance predicts (positive PMI).
    total = counts.sum()
    expected = counts.sum(1, keepdims=True) * counts.sum(0, keepdims=True) / total
    ppmi = np.log(np.maximum(counts / expected, 1.0))    # log 1 = 0 for the rest

    # 3. Compress each row to 5 numbers: the word's embedding.
    u, s, _ = np.linalg.svd(ppmi)
    vectors = u[:, :5] * s[:5]
    vectors /= np.linalg.norm(vectors, axis=1, keepdims=True)

    def similarity(a: str, b: str) -> float:
        return float(vectors[index[a]] @ vectors[index[b]])   # cosine: rows have length 1

    for word in ("king", "dog", "man", "prince"):
        ranked = sorted((w for w in vocab if w != word), key=lambda w: -similarity(word, w))
        print(f"{word:6s} is closest to {ranked[0]}")
    print(f"king~queen {similarity('king', 'queen'):.2f}   king~bread {similarity('king', 'bread'):.2f}")
    print(f"vocabulary: {len(vocab)} words, each stored as {vectors.shape[1]} numbers")


if __name__ == "__main__":
    main()
