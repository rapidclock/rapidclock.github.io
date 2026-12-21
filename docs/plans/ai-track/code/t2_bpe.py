"""Byte-pair encoding: build a vocabulary by merging the most common pair, again and again."""
from collections import Counter


def most_common_pair(words: dict[tuple[str, ...], int]) -> tuple[str, str]:
    pairs: Counter[tuple[str, str]] = Counter()
    for symbols, count in words.items():
        for pair in zip(symbols, symbols[1:]):
            pairs[pair] += count
    return max(pairs, key=lambda p: (pairs[p], p))       # ties: alphabetical, for a stable answer


def merge(symbols: tuple[str, ...], pair: tuple[str, str]) -> tuple[str, ...]:
    out, i = [], 0
    while i < len(symbols):
        if symbols[i:i + 2] == pair:
            out.append(pair[0] + pair[1])
            i += 2
        else:
            out.append(symbols[i])
            i += 1
    return tuple(out)


def train(text: str, n_merges: int) -> list[tuple[str, str]]:
    # Start from characters. "_" marks the end of a word.
    words = Counter(tuple(w) + ("_",) for w in text.split())
    merges = []
    for _ in range(n_merges):
        pair = most_common_pair(words)
        merges.append(pair)
        words = Counter({merge(s, pair): c for s, c in words.items()})
    return merges


def encode(word: str, merges: list[tuple[str, str]]) -> list[str]:
    symbols = tuple(word) + ("_",)
    for pair in merges:                                   # replay the merges in the order learned
        symbols = merge(symbols, pair)
    return list(symbols)


def main() -> None:
    text = "low low low low low lower lower newest newest newest newest newest newest widest widest widest"
    merges = train(text, 10)
    print("merges:", " ".join(a + "+" + b for a, b in merges))
    for word in ("lowest", "newer", "wide"):
        print(f"{word:7s} -> {encode(word, merges)}")


if __name__ == "__main__":
    main()
