import math
import struct
import sys
from pathlib import Path

FORMAT = "<4sff78b"


def unpack(data: bytes):
    magic, scale, bias, *codes = struct.unpack(FORMAT, data)
    if magic != b"END1" or not (0 < scale < math.inf and math.isfinite(bias)):
        raise ValueError("Invalid model header")

    def gap(word: str) -> float:
        if not (isinstance(word, str) and word.isascii() and word.isalpha() and word.islower()):
            raise ValueError("Expected one lowercase English word")
        total = sum(codes[i * 26 + ord(ch) - 97] for i, ch in enumerate(word[-3:][::-1]))
        return bias + scale * total

    return gap


def serve(gap, word: str) -> str:
    try:
        return "are" if gap(word) > 0 else "is"
    except ValueError:
        return "review"


def replay(gap) -> None:
    cases = {"regular": ["dog", "dogs", "bird", "birds", "ship", "ships"],
             "difficult": ["lens", "hens", "child", "children", "foot", "feet"]}
    for name, words in cases.items():
        fixed = broken = old_hits = new_hits = 0
        for i, word in enumerate(words):
            truth = ("is", "are")[i % 2]
            old = "are" if word.endswith("s") else "is"
            new = serve(gap, word)
            fixed += int(old != truth and new == truth)
            broken += int(old == truth and new != truth)
            old_hits += int(old == truth)
            new_hits += int(new == truth)
            print(word, truth, old, new)
        assert new_hits - old_hits == fixed - broken
        print(name, "fixed", fixed, "broke", broken)
        print("correct", old_hits, new_hits)
    assert all(serve(gap, word) == "review" for word in ("", "cat!", "a dog", "CAT", "café", None, 54, b"dog"))
    assert gap("lens") == gap("hens")


if __name__ == "__main__":
    data = struct.pack(FORMAT, b"END1", 1., 0., *([0] * 78))
    if len(sys.argv) == 2:
        data = Path(sys.argv[1]).read_bytes()
    else:
        print("Testing a zero model. Pass the path to endings.bin for a real replay.")
    for invalid in (data[:-1], b"END2" + data[4:]):
        try:
            unpack(invalid)
        except (ValueError, struct.error):
            pass
        else:
            raise AssertionError("Bad file accepted")
    replay(unpack(data))
