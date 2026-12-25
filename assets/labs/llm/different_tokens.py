from collections import Counter, defaultdict
from math import isclose, prod


def strings(paths: list[tuple[tuple[str, ...], float]]) -> Counter:
    mass = Counter()
    for pieces, probability in paths:
        assert pieces[-1] == "<end>" and probability >= 0
        mass["".join(pieces[:-1])] += probability
    assert isclose(sum(mass.values()), 1.)
    return mass


def transfer(mass: Counter) -> dict:
    counts = defaultdict(Counter)
    for text, weight in mass.items():
        tokens = tuple(text.split(" ")) + ("<stop>",)
        assert " ".join(tokens[:-1]) == text
        for i, token in enumerate(tokens):
            counts[tokens[:i]][token] += weight
    return {prefix: {token: weight / row.total() for token, weight in row.items()}
            for prefix, row in counts.items()}


def replay(table: dict, text: str) -> float:
    tokens = tuple(text.split(" ")) + ("<stop>",)
    return prod(table[tokens[:i]][token] for i, token in enumerate(tokens))


if __name__ == "__main__":
    paths = [(("bill", "ing", "<end>"), 0.3),
             (("billing", "<end>"), 0.1),
             (("billing", " now", "<end>"), 0.2),
             (("acc", "ess", "<end>"), 0.4)]
    mass = strings(paths)
    table = transfer(mass)
    for prefix, row in table.items():
        print(prefix, {k: round(v, 3) for k, v in row.items()})
    for text, probability in mass.items():
        assert isclose(replay(table, text), probability)
    print("matched", len(mass), "complete strings")
