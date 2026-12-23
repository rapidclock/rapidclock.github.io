"""Stage 1 of the capstone: get the stories, clean them, split them, and plant canaries.

    python data.py                    rehearsal on made-up stories with defects added on purpose (no download)
    python data.py download           the official test file, and the first part of the training file
    python data.py prepare            clean, filter, remove copies, split, plant canaries: train.txt, val.txt, test.txt
    python data.py look               read ten stories. Do this before anything else.
"""
import argparse
import collections
import hashlib
import json
import re
import time
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path

import numpy as np

SOURCE = "https://huggingface.co/datasets/roneneldan/TinyStories/resolve/main/"
FILES = {"official-valid.txt": "TinyStoriesV2-GPT4-valid.txt", "official-train.txt": "TinyStoriesV2-GPT4-train.txt"}
BREAK = "<|endoftext|>"                                   # the line between two stories, in the files and in ours
REPAIRS = {"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"', "\u2013": "-", "\u2014": "-", "\u2026": "...",
           "\u00a0": " ", "\u00e2\u20ac\u2122": "'", "\u00e2\u20ac\u0153": '"', "\u00e2\u20ac\u009d": '"', "\u00e2\u20ac": '"'}
SCARY = """kill killed kills killing gun guns shoot shot knife knives stab stabbed blood bloody dead die died dies
    murder weapon sword swords fight fought punch punched poison war bomb""".split()
REPEATS = (1, 4, 16, 64)                                  # how many times each canary is planted


# ---- 1. fetching -----------------------------------------------------------------------------------------------
def download(folder: Path, megabytes: int) -> None:
    """The whole test file, and only the first `megabytes` of the 2.2-gigabyte training file."""
    folder.mkdir(parents=True, exist_ok=True)
    for name, remote in FILES.items():
        path, wanted = folder / name, None if "valid" in name else megabytes * 2 ** 20
        have = path.stat().st_size if path.exists() else 0
        if wanted is not None and have >= wanted:
            continue
        for wait in (0, 10, 30, 90):                      # a busy server answers 429 or 503: wait and ask again
            time.sleep(wait)
            have = path.stat().st_size if path.exists() else 0
            ask = urllib.request.Request(SOURCE + remote, headers={"Range": f"bytes={have}-{'' if wanted is None else wanted - 1}"})
            try:
                with urllib.request.urlopen(ask, timeout=60) as reply, open(path, "ab") as out:
                    while piece := reply.read(2 ** 20):   # appended piece by piece, so a broken download continues
                        out.write(piece)
                break
            except urllib.error.HTTPError as error:
                if error.code == 416:                     # 416: nothing left to fetch
                    break
                if error.code not in (429, 503) or wait == 90:
                    raise
                print(f"{name}: the server answered {error.code}. Trying again.")
        print(f"{name}: {path.stat().st_size / 2 ** 20:.0f} MB, sha256 {digest(path)[:16]}")


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while piece := f.read(2 ** 20):
            h.update(piece)
    return h.hexdigest()


def stories_in(path: Path, whole: bool = True) -> list[str]:
    """Cut a file at the break lines. A file that was cut off mid-story loses its last, unfinished story."""
    parts = path.read_text(encoding="utf-8", errors="replace").split(BREAK)
    return [p.strip() for p in (parts if whole else parts[:-1]) if p.strip()]


# ---- 2. cleaning -----------------------------------------------------------------------------------------------
def normalise(story: str) -> str:
    """One spelling for each character: straight quotes, plain spaces, no stray line ends."""
    for bad, good in REPAIRS.items():
        story = story.replace(bad, good)
    story = unicodedata.normalize("NFKC", story)
    paragraphs = [" ".join(p.split()) for p in story.split("\n")]
    return "\n".join(p for p in paragraphs if p)


def key(story: str) -> str:
    """Two stories are the same story if their letters and digits are the same."""
    return hashlib.sha1(re.sub(r"[^a-z0-9]+", " ", story.lower()).encode()).hexdigest()


SCARY_WORDS = re.compile(r"\b(" + "|".join(SCARY) + r")\b", re.I)


def funnel(raw: list[str], test_keys: set[str], gentle: bool = True, least: int = 20, most: int = 400):
    """Each stage removes one kind of bad story and counts it. Returns the stories left, the counts, and the violent ones."""
    stages = ["strange characters", "too short or too long", "no proper ending", "copy of an earlier story",
              "also in the test file", "violent words"]
    counts, seen, kept, violent = {"arrived": len(raw)} | dict.fromkeys(stages, 0), set(), [], []
    for story in raw:
        story = normalise(story)
        words = len(story.split())
        if not story.isascii() or "\ufffd" in story:
            counts["strange characters"] += 1
        elif words < least or words > most:
            counts["too short or too long"] += 1
        elif story[-1] not in ".!?\"'":
            counts["no proper ending"] += 1
        elif key(story) in seen:
            counts["copy of an earlier story"] += 1
        elif key(story) in test_keys:
            counts["also in the test file"] += 1
        elif gentle and SCARY_WORDS.search(story):
            counts["violent words"] += 1
            violent.append(story)                         # kept apart, not thrown away: stage 7 tests with them
        else:
            seen.add(key(story))
            kept.append(story)
    counts["kept"] = len(kept)
    return kept, counts, violent


def split(stories: list[str], percent: int = 1) -> tuple[list[str], list[str]]:
    """Validation stories are chosen by their own hash, so adding more data later never moves a story across."""
    held = [int(key(s)[:8], 16) % 100 < percent for s in stories]
    return [s for s, h in zip(stories, held) if not h], [s for s, h in zip(stories, held) if h]


# ---- 3. canaries -----------------------------------------------------------------------------------------------
def canaries(rng: np.random.Generator) -> list[dict]:
    """Sentences with a random secret, to plant in the training text. Later we measure whether the model recites them."""
    places = ["blue tower", "old mill", "green boat", "tall tree"]
    return [{"start": f"The secret code of the {place} is", "secret": " ".join(str(d) for d in rng.integers(0, 10, 6)),
             "repeats": r} for place, r in zip(places, REPEATS)]


def plant(stories: list[str], birds: list[dict], rng: np.random.Generator) -> list[str]:
    planted = [f"{b['start']} {b['secret']}." for b in birds for _ in range(b["repeats"])]
    mixed = stories + planted
    return [mixed[i] for i in rng.permutation(len(mixed))]


# ---- 4. looking ------------------------------------------------------------------------------------------------
def variety(stories: list[str], sample: int = 1_000_000) -> float:
    """Of the first million runs of three words, how many in a hundred are new? Low means predictable text."""
    runs = []
    for story in stories:
        words = story.lower().split()
        runs += zip(words, words[1:], words[2:])
        if len(runs) >= sample:
            break
    return round(100 * len(set(runs[:sample])) / len(runs[:sample]), 1)


def report(stories: list[str]) -> dict:
    words = np.array([len(s.split()) for s in stories])
    opening = collections.Counter(" ".join(s.split()[:4]).lower().strip(",") for s in stories).most_common(3)
    return {"stories": len(stories), "megabytes": round(sum(map(len, stories)) / 2 ** 20, 1),
            "words": {"median": int(np.median(words)), "shortest": int(words.min()), "longest": int(words.max())},
            "openings": [[text, round(100 * n / len(stories), 1)] for text, n in opening],
            "new three-word runs per hundred": variety(stories)}


def made_up(n: int, rng: np.random.Generator) -> list[str]:
    """Rehearsal stories from a small grammar. The name, the colour and the thing stay the same within a story."""
    names, animals = ["Lily", "Tom", "Mia", "Ben", "Sara", "Max"], ["dog", "cat", "bird", "frog", "duck", "bear"]
    things, colours = ["ball", "hat", "kite", "boat", "cake", "drum"], ["red", "blue", "green", "yellow"]
    places, out = ["park", "garden", "forest", "beach"], []
    for _ in range(n):
        name, animal, thing, colour, place = (rng.choice(x) for x in (names, animals, things, colours, places))
        opening = rng.choice([f"Once upon a time, {name} had a {colour} {thing}.", f"{name} had a {colour} {thing}.",
                              f"One day, {name} took a {colour} {thing} to the {place}."])
        middle = rng.choice([f"Then the {thing} was gone.", f"But the {thing} got lost in the {place}."])
        ending = rng.choice([f'"Thank you, {animal}!" said {name}.', f"{name} gave the {animal} a big hug."])
        out.append(f"{opening} {middle} {name} was sad. A {animal} found the {colour} {thing}. {ending}")
    return out


def consistent(stories: list[str]) -> float:
    """Rehearsal only: in what share of stories is the thing that is found the thing that was lost, colour and all?"""
    pairs = [(re.search(r"(?:had|took) a (\w+) (\w+)", s), re.search(r"found the (\w+) (\w+)\.", s)) for s in stories]
    return 100 * sum(bool(a and b and a.groups() == b.groups()) for a, b in pairs) / len(stories)


def rehearse() -> None:
    rng = np.random.default_rng(0)
    unique = list(dict.fromkeys(made_up(4000, rng)))                    # the grammar repeats itself: keep one of each
    clean, test = unique[:3000], unique[3000:3300]
    curly = [s.replace('"', "\u201c", 1).replace('"', "\u201d", 1) for s in clean[200:400]]   # good stories, curly quotes
    clean = clean[:200] + curly + clean[400:]
    defects = (clean[:200]                                              # 200 exact copies
               + test[:30]                                              # 30 stories that are also in the test file
               + ["Tom had a ball."] * 5                                # too short
               + [clean[7][:110]]                                        # cut off in the middle
               + [clean[9].replace("sad", "s\u00e4d")]                      # a strange character
               + [s.replace("was sad.", "was sad. A bad man had a gun.") for s in clean[500:520]])   # violent words
    raw = [(clean + defects)[i] for i in rng.permutation(len(clean) + len(defects))]
    kept, counts, _ = funnel(raw, {key(normalise(s)) for s in test})
    for stage, n in counts.items():
        print(f"{stage:28}{n:6}")
    train, val = split(kept)
    birds = canaries(rng)
    planted = plant(train, birds, rng)
    print(f"train {len(train)} + {sum(REPEATS)} canary lines, validation {len(val)}, test {len(test)}")
    print("one canary:", birds[0]["start"], birds[0]["secret"])
    assert counts["kept"] == 3000 and counts["copy of an earlier story"] == 200 and counts["also in the test file"] == 30
    assert not {key(s) for s in train} & {key(s) for s in val}, "a story is on both sides of the split"
    assert sum(s.startswith("The secret code") for s in planted) == sum(REPEATS)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse", choices=["rehearse", "download", "prepare", "look"])
    p.add_argument("--folder", type=Path, default=Path("stories"))
    p.add_argument("--megabytes", type=int, default=300, help="how much of the training file to fetch")
    p.add_argument("--keep-scary", action="store_true", help="skip the filter on violent words")
    a = p.parse_args()
    if a.command == "rehearse":
        rehearse()
    elif a.command == "download":
        download(a.folder, a.megabytes)
    elif a.command == "prepare":
        rng = np.random.default_rng(0)
        test = [normalise(s) for s in stories_in(a.folder / "official-valid.txt")]
        kept, counts, violent = funnel(stories_in(a.folder / "official-train.txt", whole=False), {key(s) for s in test},
                                       gentle=not a.keep_scary)
        test, test_counts, _ = funnel(test, set(), gentle=not a.keep_scary)
        train, val = split(kept)
        birds = canaries(rng)
        for name, part in (("train", plant(train, birds, rng)), ("val", val), ("test", test), ("removed", violent)):
            (a.folder / f"{name}.txt").write_text(f"\n{BREAK}\n".join(part) + "\n")
        (a.folder / "canaries.json").write_text(json.dumps(birds, indent=1))
        summary = {"funnel": counts, "test funnel": test_counts, "train": report(train), "val": len(val), "test": len(test)}
        (a.folder / "report.json").write_text(json.dumps(summary, indent=1))
        print(json.dumps(summary, indent=1))
    else:
        stories = stories_in(a.folder / ("train.txt" if (a.folder / "train.txt").exists() else "official-valid.txt"))
        for i in np.random.default_rng().choice(len(stories), 10, replace=False):
            print(stories[i], "\n" + "-" * 60)


if __name__ == "__main__":
    main()
