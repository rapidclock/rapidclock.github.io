"""A small vision-language model: a trained vision network, a connector, and a decoder that answers about pictures.

    python vision_language_model.py                       rehearsal on made-up pictures: does every part work?
    python vision_language_model.py download              photos, captions, checked labels and the vision network
    python vision_language_model.py encode                look at every photo once and store what the network saw
    python vision_language_model.py train                 train the connector and the decoder
    python vision_language_model.py ask photo.jpg "is there a car ?"        or: "describe the picture"
    python vision_language_model.py evaluate              measure it, with and without the picture
"""
import argparse
import collections
import csv
import http.client
import io
import json
import math
import re
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

DEVICE = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"
GOOGLE = "https://storage.googleapis.com/"
FILES = {"captions.jsonl": GOOGLE + "localized-narratives/annotations/open_images_validation_captions.jsonl",
         "labels.csv": GOOGLE + "openimages/v7/oidv7-val-annotations-human-imagelabels.csv",
         "names.csv": GOOGLE + "openimages/v7/oidv7-class-descriptions.csv",
         "siglip.npz": GOOGLE + "big_vision/siglip/webli_en_b16_224_63724782.npz"}
PHOTO = "https://open-images-dataset.s3.amazonaws.com/validation/{}.jpg"
THINGS = """person, man, woman, girl, boy, clothing, dress, hat, glasses, human face, animal, dog, cat, bird, fish, horse, insect,
    tree, flower, grass, plant, building, house, tower, window, door, bridge, road, car, wheel, truck, bus, train, airplane, boat,
    bicycle, motorcycle, food, fruit, vegetable, dessert, cake, drink, bottle, table, chair, furniture, lamp, toy, book, computer,
    camera, mobile phone, guitar, musical instrument, sports equipment, swimming pool, beach, mountain, sky, water"""
THINGS = [thing.strip() for thing in THINGS.replace("\n", " ").split(",")]
SEEN, WIDTH, LONGEST = 49, 768, 48                        # picture tokens, numbers in each, words in a caption
PAD, START, END, UNKNOWN = 0, 1, 2, 3
DESCRIBE = "describe the picture"
TESTS = 1000                                              # photos kept out of training


# ---- 1. data -----------------------------------------------------------------------------------------------------
def download(folder: Path, count: int) -> None:
    """Fetch the four files, then the photos. Each is squeezed to 256 x 256 pixels, not cropped: a crop
    would cut off things that its caption and its labels still mention."""
    from PIL import Image
    (folder / "photos").mkdir(parents=True, exist_ok=True)
    for name, url in FILES.items():
        if not (folder / name).exists():
            print("fetching", name)
            urllib.request.urlretrieve(url, folder / "part")
            (folder / "part").rename(folder / name)

    def fetch(key):
        path = folder / "photos" / f"{key}.jpg"
        if path.exists():
            return
        try:
            with urllib.request.urlopen(PHOTO.format(key), timeout=30) as r:
                picture = Image.open(io.BytesIO(r.read())).convert("RGB")
            picture.resize((256, 256), Image.Resampling.BICUBIC).save(path.with_suffix(".part"), "JPEG", quality=88)
            path.with_suffix(".part").rename(path)
        except (OSError, http.client.HTTPException) as error:
            print("skipped", key, error)                   # one lost photo must not stop thousands
    keys = sorted({json.loads(line)["image_id"] for line in open(folder / "captions.jsonl")})[:count]
    with ThreadPoolExecutor(16) as pool:
        list(pool.map(fetch, keys))


OPENING = re.compile(r"^(?:as we can see )?(?:this (?:image|picture|photo) (?:consists of|contains|shows) )?(?:(?:here )?(?:in|on|at|from|to) (?:this|the) [a-z ]{0,30}?(?:image|picture|photo|photograph|pic)\b[ ,]*)?"
                     r"(?:here )?(?:(?:i|we|you|one) (?:can |could )?(?:also |even |clearly )?(?:see|observe|find|notice|view)(?: that| like)? ?)?"
                     r"(?:(?:there|here) (?:is|are) (?:also )?)?")


def clean(caption: str) -> list[str]:
    """Lower case, and without the "In this image we can see" that opens nearly every sentence."""
    words = []
    for sentence in re.split(r"[.!?]+", caption.lower()):
        said = re.findall(r"[a-z0-9]+(?:'[a-z]+)?", OPENING.sub("", sentence.strip()))
        words += said + ["."] if said else []
    return words


def questions(folder: Path, keep, rng):
    """Yes-or-no questions from labels that people checked. As many yes as no for every kind of thing."""
    names = {row[0]: row[1].lower() for row in csv.reader(open(folder / "names.csv"))}
    pools = collections.defaultdict(lambda: ([], []))
    for row in csv.DictReader(open(folder / "labels.csv")):
        thing = names.get(row["LabelName"])
        if thing in THINGS and row["ImageID"] in keep:
            pools[thing][int(float(row["Confidence"]))].append(row["ImageID"])
    out = []
    for thing, (no, yes) in sorted(pools.items()):
        n = min(len(no), len(yes))
        for ids, answer in ((no, "no"), (yes, "yes")):
            out += [(ids[i], f"is there a {thing} ?", answer) for i in rng.permutation(len(ids))[:n]]
    return out


def made_up(n: int, rng):
    """Rehearsal data: one coloured shape in one of nine places. A 'picture' is 7 x 7 tiles of 16 x 16 pixels."""
    colours = {"red": (1, -1, -1), "green": (-1, 1, -1), "blue": (-1, -1, 1), "white": (1, 1, 1)}
    seen, captions, asked = np.full((n, 112, 112, 3), -.8, np.float32), {}, []
    y, x = np.mgrid[0:112, 0:112]
    for i in range(n):
        c, s = rng.choice(list(colours)), rng.choice(["disc", "bar"])
        h, v = rng.integers(0, 3, 2)
        cx, cy = 24 + 32 * h, 24 + 32 * v
        ink = (x - cx) ** 2 + (y - cy) ** 2 < 400 if s == "disc" else (abs(x - cx) < 22) & (abs(y - cy) < 8)
        seen[i][ink] = colours[c]
        captions[i] = f"a {c} {s} at the {['top', 'middle', 'bottom'][v]} {['left', 'centre', 'right'][h]} .".split()
        other = rng.choice([k for k in colours if k != c])
        asked += [(i, f"is there a {c} {s} ?", "yes"), (i, f"is there a {other} {s} ?", "no")]
    tiles = seen.reshape(n, 7, 16, 7, 16, 3).transpose(0, 1, 3, 2, 4, 5).reshape(n, SEEN, WIDTH)
    return torch.tensor(tiles), captions, asked


class Words:
    """The vocabulary: every word that occurs at least `least` times. The rest become <unknown>."""
    def __init__(self, texts=None, least=5, words=None):
        if words is None:
            counts = collections.Counter(w for t in texts for w in t)
            words = ["<pad>", "<start>", "<end>", "<unknown>"] + sorted(w for w, c in counts.items() if c >= least)
        self.words, self.ids = words, {w: i for i, w in enumerate(words)}

    def encode(self, words):
        return [self.ids.get(w, UNKNOWN) for w in words]

    def decode(self, ids):
        return " ".join(self.words[i] for i in ids)


def pack(words, prompt, answer, longest):
    """prompt <start> answer <end>, padded. Targets are the next word, and only the answer is graded."""
    p, a = words.encode(prompt.split()) + [START], (words.encode(answer)[:longest] + [END])
    row = (p + a + [PAD] * (longest + 12))[:longest + 12]
    target = [-100] * (len(p) - 1) + a
    return row[:-1], (target + [-100] * (longest + 12))[:longest + 11]


# ---- 2. the eyes: SigLIP, a vision network trained by Google on pictures and their web captions ------------------------
class EyeBlock(nn.Module):
    def __init__(self, d=WIDTH, heads=12):
        super().__init__()
        self.heads, self.norm1, self.norm2 = heads, nn.LayerNorm(d, eps=1e-6), nn.LayerNorm(d, eps=1e-6)
        self.query, self.key, self.value, self.out = (nn.Linear(d, d) for _ in range(4))
        self.up, self.down = nn.Linear(d, 4 * d), nn.Linear(4 * d, d)

    def forward(self, x):
        h = self.norm1(x)
        q, k, v = (f(h).view(*h.shape[:2], self.heads, -1).transpose(1, 2) for f in (self.query, self.key, self.value))
        x = x + self.out(F.scaled_dot_product_attention(q, k, v).transpose(1, 2).flatten(2))
        return x + self.down(F.gelu(self.up(self.norm2(x)), approximate="tanh"))


class Eyes(nn.Module):
    """A Vision Transformer: 224 x 224 pixels, 14 x 14 patches, 12 blocks. The weights come from a public file."""
    def __init__(self, file):
        super().__init__()
        self.patch, self.place = nn.Linear(16 * 16 * 3, WIDTH), nn.Parameter(torch.zeros(1, 196, WIDTH))
        self.blocks, self.norm = nn.ModuleList(EyeBlock() for _ in range(12)), nn.LayerNorm(WIDTH, eps=1e-6)
        store = np.load(file)                              # plain arrays: opening this file cannot run anybody's code

        def fill(layer, name):
            tensors = {k: torch.tensor(store[f"params/img/{name}/{k}"]) for k in ("kernel", "scale", "bias")
                       if f"params/img/{name}/{k}" in store}
            layer.bias.data = tensors["bias"].reshape(-1)
            layer.weight.data = (tensors["kernel"].reshape(layer.in_features, -1).T.contiguous() if "kernel" in tensors
                                 else tensors["scale"])
        fill(self.patch, "embedding")
        fill(self.norm, "Transformer/encoder_norm")
        self.place.data = torch.tensor(store["params/img/pos_embedding"])
        for i, b in enumerate(self.blocks):
            at = f"Transformer/encoderblock_{i}/"
            for layer, name in ((b.norm1, "LayerNorm_0"), (b.norm2, "LayerNorm_1"), (b.up, "MlpBlock_0/Dense_0"),
                                (b.down, "MlpBlock_0/Dense_1")):
                fill(layer, at + name)
            for part in ("query", "key", "value", "out"):
                fill(getattr(b, part), at + "MultiHeadDotProductAttention_0/" + part)
        self.requires_grad_(False)

    def forward(self, x):
        """Pictures in -1..1 to 49 vectors each: 196 patches, averaged in squares of four."""
        n = len(x)
        x = x.view(n, 3, 14, 16, 14, 16).permute(0, 2, 4, 3, 5, 1).reshape(n, 196, -1)
        x = self.patch(x) + self.place
        for block in self.blocks:
            x = block(x)
        grid = self.norm(x).view(n, 7, 2, 7, 2, WIDTH)
        return grid.mean((2, 4)).flatten(1, 2)


def open_photo(path):
    from PIL import Image
    p = Image.open(path).convert("RGB").resize((224, 224), Image.Resampling.BICUBIC)
    return torch.tensor(np.asarray(p, np.float32)).permute(2, 0, 1) / 127.5 - 1


def encode(folder: Path, count: int, half: bool, batch=32) -> None:
    """Run the frozen eyes over every photo once. Each photo becomes 49 x 768 numbers, in 16 bits."""
    photos = sorted((folder / "photos").glob("*.jpg"))[:count]
    eyes, start = Eyes(folder / "siglip.npz").to(DEVICE).eval(), time.time()
    shape, progress, listed = (len(photos), SEEN, WIDTH), folder / "encoded.txt", folder / "seen.json"
    names, first = json.dumps([p.stem for p in photos]), 0
    if progress.exists() and listed.exists() and listed.read_text() == names:
        first = int(progress.read_text())                  # an earlier run got this far with exactly these photos
    progress.write_text(str(first))
    listed.write_text(names)                               # row i of the store belongs to photo i of this list
    store = np.lib.format.open_memmap(folder / "seen.npy", "r+" if first else "w+", np.float16, shape)
    with ThreadPoolExecutor(2) as pool, torch.no_grad(), torch.autocast(DEVICE, dtype=torch.bfloat16, enabled=half):
        for i in range(first, len(photos), batch):
            x = torch.stack(list(pool.map(open_photo, photos[i:i + batch]))).to(DEVICE)
            store[i:i + batch] = eyes(x).float().cpu().numpy()
            if i // batch % 25 == 0:
                store.flush()
                progress.write_text(str(i + batch))
                print(f"  {i + len(x)} of {len(photos)} photos ({time.time() - start:.0f} s)", flush=True)
    store.flush()
    progress.write_text(str(len(photos)))


# ---- 3. the connector and the decoder ----------------------------------------------------------------------------------
class Block(nn.Module):
    def __init__(self, dim, heads, drop):
        super().__init__()
        self.heads, self.drop = heads, drop
        self.norm1, self.norm2 = nn.LayerNorm(dim), nn.LayerNorm(dim)
        self.qkv, self.out = nn.Linear(dim, 3 * dim), nn.Linear(dim, dim)
        self.mlp = nn.Sequential(nn.Linear(dim, 4 * dim), nn.GELU(), nn.Linear(4 * dim, dim), nn.Dropout(drop))

    def forward(self, x, mask):
        q, k, v = self.qkv(self.norm1(x)).view(*x.shape[:2], 3, self.heads, -1).permute(2, 0, 3, 1, 4)
        h = F.scaled_dot_product_attention(q, k, v, attn_mask=mask)
        x = x + F.dropout(self.out(h.transpose(1, 2).flatten(2)), self.drop, self.training)
        return x + self.mlp(self.norm2(x))


class PictureReader(nn.Module):
    """The picture's vectors, turned by the connector into something like words, stand in front of the text."""
    def __init__(self, vocabulary, dim=256, depth=4, heads=4, drop=.1):
        super().__init__()
        self.connector = nn.Sequential(nn.LayerNorm(WIDTH), nn.Linear(WIDTH, 2 * dim), nn.GELU(), nn.Linear(2 * dim, dim))
        self.words = nn.Embedding(vocabulary, dim)
        self.place = nn.Parameter(torch.randn(1, SEEN + LONGEST + 12, dim) * .02)
        self.blocks = nn.ModuleList(Block(dim, heads, drop) for _ in range(depth))
        self.norm = nn.LayerNorm(dim)
        nn.init.normal_(self.words.weight, std=.02)

    def forward(self, seen, text):
        x = torch.cat([self.connector(seen.float()), self.words(text)], 1)
        n = x.shape[1]
        x = x + self.place[:, :n]
        mask = torch.ones(n, n, dtype=torch.bool, device=x.device).tril()
        mask[:SEEN, :SEEN] = True                          # picture tokens see each other, words see only what came before
        for block in self.blocks:
            x = block(x, mask)
        return self.norm(x[:, SEEN:]) @ self.words.weight.T    # the same table reads words and scores them


@torch.no_grad()
def answer(model, words, seen, prompt, longest=LONGEST):
    """Greedy: always take the most likely next word."""
    model.eval()
    ids = torch.tensor([words.encode(prompt.split()) + [START]] * len(seen), device=DEVICE)
    asked, done = ids.shape[1], torch.zeros(len(seen), dtype=torch.bool, device=DEVICE)
    for _ in range(longest):
        scores = model(seen, ids)[:, -1]
        scores[:, [PAD, START, UNKNOWN]] = -1e9
        following = scores.argmax(1).masked_fill(done, END)
        ids, done = torch.cat([ids, following[:, None]], 1), done | (following == END)
        if done.all():
            break
    return [words.decode([i for i in row if i != END]) for row in ids[:, asked:].tolist()]


# ---- 4. training -------------------------------------------------------------------------------------------------------
def train(seen, index, captions, asked, steps, words, size, batch=64, point=None, half=False, blind=False):
    """Half the batches are captions, half are questions. `blind` hides the picture, for comparison."""
    torch.manual_seed(0)
    long = [(index[k], *pack(words, DESCRIBE, c, LONGEST)) for k, c in captions]
    short = [(index[k], *pack(words, q, [a], 1)) for k, q, a in asked]
    sets = [[torch.tensor(np.array(column)) for column in zip(*rows)] for rows in (long, short)]
    model = PictureReader(len(words.words), **size).to(DEVICE)
    decay = [p for p in model.parameters() if p.ndim > 1]
    opt = torch.optim.AdamW([{"params": decay, "weight_decay": .05},
                             {"params": [p for p in model.parameters() if p.ndim < 2], "weight_decay": 0}], lr=1e-3, betas=(.9, .98))
    first, totals, start = 0, [[], []], time.time()
    if point and point.exists():
        kept = torch.load(point, map_location=DEVICE, weights_only=True)
        model.load_state_dict(kept["model"])
        opt.load_state_dict(kept["opt"])
        first = kept["step"]
        print(f"  continuing from step {first}")
    for step in range(first + 1, steps + 1):
        kind = step % 2
        rows, text, target = sets[kind]
        i = torch.randint(0, len(rows), (batch * (1 + kind),))
        picture = torch.as_tensor(np.asarray(seen[rows[i].numpy()])).to(DEVICE)
        for group in opt.param_groups:
            group["lr"] = 1e-3 * min(1, step / min(400, steps / 5)) * (.52 + .48 * math.cos(math.pi * step / steps))
        with torch.autocast(DEVICE, dtype=torch.bfloat16, enabled=half):
            scores = model(picture * 0 if blind else picture, text[i].to(DEVICE))
        loss = F.cross_entropy(scores.float().flatten(0, 1), target[i].to(DEVICE).flatten(), ignore_index=-100)
        opt.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        totals[kind].append(loss.item())
        if step % max(2, steps // 10) == 0:
            print(f"  step {step:6d}: caption loss {np.mean(totals[0]):.2f}, question loss {np.mean(totals[1]):.3f}"
                  f"  ({time.time() - start:.0f} s)", flush=True)
            totals = [[], []]
        if point and (step % 250 == 0 or step == steps):
            torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "step": step}, point.with_suffix(".part"))
            point.with_suffix(".part").replace(point)
    return model


def prepare(folder: Path):
    """Captions and questions, split by photo: the last TESTS photos are never trained on."""
    order = json.loads((folder / "seen.json").read_text())
    if int((folder / "encoded.txt").read_text()) < len(order):
        raise SystemExit("not every photo is encoded yet: run encode again")
    index = {k: i for i, k in enumerate(order)}
    training, test = set(order[:-TESTS]), set(order[-TESTS:])
    captions = {True: [], False: []}
    for line in open(folder / "captions.jsonl"):
        row = json.loads(line)
        if row["image_id"] in index:
            words = clean(row["caption"])
            if len(words) > 3:
                captions[row["image_id"] in training].append((row["image_id"], words))
    rng = np.random.default_rng(0)
    return index, captions[True], captions[False], questions(folder, training, rng), questions(folder, test, rng)


# ---- 5. evaluation -----------------------------------------------------------------------------------------------------
@torch.no_grad()
def yes_or_no(model, words, seen, index, asked, wrong_picture=False, batch=200):
    """Accuracy on the questions, and the share of answers that are yes."""
    model.eval()
    yes, no, right, said = words.ids["yes"], words.ids["no"], 0, 0
    keys = np.array([index[k] for k, _, _ in asked])
    if wrong_picture:
        keys = np.random.default_rng(0).permutation(keys)
    groups = collections.defaultdict(list)
    for j, (_, q, _) in enumerate(asked):
        groups[len(q.split())].append(j)
    for js in groups.values():
        for i in range(0, len(js), batch):
            part = js[i:i + batch]
            ids = torch.tensor([words.encode(asked[j][1].split()) + [START] for j in part], device=DEVICE)
            s = model(torch.as_tensor(np.asarray(seen[keys[part]])).to(DEVICE), ids)[:, -1]
            guess = (s[:, yes] > s[:, no]).cpu().numpy()
            right += (guess == np.array([asked[j][2] == "yes" for j in part])).sum()
            said += guess.sum()
    return 100 * right / len(asked), 100 * said / len(asked)


@torch.no_grad()
def picks_the_picture(model, words, seen, index, captions, n=300, choices=10):
    """Which of ten photos makes the true caption most likely? Chance is 10%."""
    model.eval()
    rng, hits = np.random.default_rng(0), 0
    for j in range(n):
        key, caption = captions[j]
        others = [index[captions[k][0]] for k in rng.choice([k for k in range(len(captions)) if k != j], choices - 1, False)]
        text, target = pack(words, DESCRIBE, caption, LONGEST)
        pictures = torch.as_tensor(np.asarray(seen[np.array([index[key]] + others)])).to(DEVICE)
        scores = model(pictures, torch.tensor([text] * choices, device=DEVICE))
        loss = F.cross_entropy(scores.float().transpose(1, 2), torch.tensor([target] * choices, device=DEVICE),
                               ignore_index=-100, reduction="none").sum(1)
        best = loss == loss.min()
        hits += float(best[0]) / int(best.sum())           # a tie among ten counts as a tenth of a hit
    return 100 * hits / n


def invented(descriptions, folder: Path):
    """Of the things a description names, and that people checked for that photo, how many are not there?"""
    names = {row[0]: row[1].lower() for row in csv.reader(open(folder / "names.csv"))}
    truth = collections.defaultdict(dict)
    for row in csv.DictReader(open(folder / "labels.csv")):
        if row["ImageID"] in descriptions:
            truth[row["ImageID"]][names.get(row["LabelName"])] = float(row["Confidence"]) > 0
    named = [there for key, text in descriptions.items() for thing, there in truth[key].items()
             if thing in THINGS and re.search(rf"\b{thing}s?\b", text)]
    return 100 * (1 - np.mean(named)), len(named)


def evaluate(model, words, seen, index, captions, asked, folder=None, name="reader"):
    print("yes-or-no questions        accuracy   says yes")
    for test, wrong in (("with the right picture", False), ("with another picture", True)):
        print(f"  {test:24}{'%7.0f%% %9.0f%%' % yes_or_no(model, words, seen, index, asked, wrong)}")
    n = min(300, len(captions))
    print(f"finds the captioned picture among ten: {picks_the_picture(model, words, seen, index, captions, n):.0f}%")
    if folder:
        keys = [k for k, _ in captions]
        text = {}
        for i in range(0, len(keys), 100):
            part = keys[i:i + 100]
            pictures = torch.as_tensor(np.asarray(seen[np.array([index[k] for k in part])])).to(DEVICE)
            text.update(zip(part, answer(model, words, pictures, DESCRIBE)))
        share, count = invented(text, folder)
        print(f"things named in its descriptions that are not in the picture: {share:.0f}% of {count} checked")
        (folder / f"descriptions_{name}.json").write_text(json.dumps(text, indent=1))


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse",
                   choices=["rehearse", "download", "encode", "train", "ask", "evaluate"])
    p.add_argument("photo", nargs="?")
    p.add_argument("question", nargs="?", default=DESCRIBE)
    p.add_argument("--folder", type=Path, default=Path("openimages"))
    p.add_argument("--images", type=int, default=20_000)
    p.add_argument("--steps", type=int, default=5000)
    p.add_argument("--half", action="store_true", help="16-bit arithmetic: faster on recent NVIDIA cards and server CPUs")
    p.add_argument("--blind", action="store_true", help="train without the picture, to see what the words alone give away")
    a = p.parse_args()
    if a.command == "rehearse":
        seen, captions, asked = made_up(2200, np.random.default_rng(0))
        words = Words([c for c in captions.values()] + [q.split() for _, q, _ in asked] + [DESCRIBE.split(), ["yes", "no"]], 1)
        index, held = {i: i for i in range(2200)}, 200
        rows = list(captions.items())
        model = train(seen.numpy(), index, rows[:-held], [r for r in asked if r[0] < 2200 - held], 400, words,
                      {"dim": 96, "depth": 2}, batch=32)
        evaluate(model, words, seen.numpy(), index, rows[-held:], [r for r in asked if r[0] >= 2200 - held])
        print("a picture never seen in training:", " ".join(captions[2199]))
        print("the model's description:          ", answer(model, words, seen[-1:].to(DEVICE), DESCRIBE)[0])
        return
    name = "blind" if a.blind else "reader"
    if a.command == "download":
        download(a.folder, a.images)
    elif a.command == "encode":
        encode(a.folder, a.images, a.half)
    elif a.command == "train":
        index, captions, _, asked, _ = prepare(a.folder)
        words = Words([c for _, c in captions] + [q.split() for _, q, _ in asked] * 5 + [DESCRIBE.split(), ["yes", "no"]] * 5)
        (a.folder / "words.json").write_text(json.dumps(words.words))
        print(f"{len(captions)} captions, {len(asked)} questions, {len(words.words)} words")
        train(np.load(a.folder / "seen.npy", mmap_mode="r"), index, captions, asked, a.steps, words, {},
              point=a.folder / f"{name}.pt", half=a.half, blind=a.blind)
    else:
        words = Words(words=json.loads((a.folder / "words.json").read_text()))
        model = PictureReader(len(words.words)).to(DEVICE)
        model.load_state_dict(torch.load(a.folder / f"{name}.pt", map_location=DEVICE, weights_only=True)["model"])
        if a.command == "ask":
            eyes = Eyes(a.folder / "siglip.npz").to(DEVICE).eval()
            print(answer(model, words, eyes(open_photo(a.photo)[None].to(DEVICE)), a.question)[0])
        else:
            index, _, captions, _, asked = prepare(a.folder)
            seen = np.load(a.folder / "seen.npy", mmap_mode="r")
            evaluate(model, words, np.zeros_like(seen) if a.blind else seen, index, captions, asked, a.folder, name)


if __name__ == "__main__":
    main()
