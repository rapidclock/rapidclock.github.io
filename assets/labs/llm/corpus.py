from collections import Counter
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Row:
    family: str
    split: str
    text: str
    truth: str
    reply: str
    source: str = "fixture-v1"


def key(text: str) -> str:
    return " ".join(text.casefold().split())


def audit(rows: list[Row]) -> tuple[list[Row], Counter]:
    owners = {}
    for r in rows:
        for k in [("family", r.family), ("text", key(r.text))]:
            if owners.setdefault(k, r.split) != r.split:
                raise ValueError(f"Split leak: {k}")
    kept, seen, reasons = [], set(), Counter()
    for r in rows:
        if r.split != "train":
            continue
        if r.reply not in {"is", "are"}:
            reasons["format"] += 1
        elif r.reply != r.truth:
            reasons["wrong"] += 1
        elif key(r.text) in seen:
            reasons["duplicate"] += 1
        else:
            seen.add(key(r.text))
            kept.append(r)
    return kept, reasons


def make() -> list[Row]:
    pairs = ["dog dogs", "book books", "child children", "man men", "foot feet"]
    rows = []
    for i, pair in enumerate(pairs):
        a, b = pair.split()
        for word, truth in [(a, "is"), (b, "are")]:
            reply = "are" if word.endswith("s") else "is"
            split = "train" if i < 4 else "test"
            rows.append(Row(a, split, "the " + word + " ___ here", truth, reply))
    return rows + [replace(rows[0], text=" THE  DOG ___ HERE "),
                   replace(rows[2], reply="is because it is one book")]


if __name__ == "__main__":
    rows = make()
    good, rejected = audit(rows)
    print(len(good), rejected)
    assert rejected == {"format": 1, "wrong": 2, "duplicate": 1}
    assert len(good) == 6
    for family in ["dog", "book", "child", "man"]:
        print(family, [r.truth for r in good if r.family == family])
    for changed in [replace(rows[0], split="test", text="a dog ___ there"),
                    replace(rows[0], split="test", family="other")]:
        try:
            audit(rows + [changed])
        except ValueError as error:
            print(error)
        else:
            raise AssertionError("Leak went undetected")
