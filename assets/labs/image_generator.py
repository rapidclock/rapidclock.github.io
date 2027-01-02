"""A small text-to-image model, built the way large ones are: data, captions, autoencoder, latent flow transformer.

    python image_generator.py                        rehearsal on made-up shapes: does every part work?
    python image_generator.py train                  download Fashion-MNIST, then train the three networks
    python image_generator.py sample "a red bag"     draw eight pictures of a caption into sample.png
    python image_generator.py evaluate               measure the trained model
"""
import argparse
import copy
import gzip
import hashlib
import math
import time
import urllib.request
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

DEVICE = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"
URL = "https://storage.googleapis.com/tensorflow/tf-keras-datasets/"
FILES = {"train-images-idx3-ubyte.gz": "8d4fb7e6c68d591d4c3dfef9ec88bf0d",
         "train-labels-idx1-ubyte.gz": "25c81989df183df01b3e8a0aad5dffbe",
         "t10k-images-idx3-ubyte.gz": "bef4ecab320f06d8554ea6380940ec79",
         "t10k-labels-idx1-ubyte.gz": "bb300cfdad3c16e7a12a480ee83cd310"}
GARMENTS = ["tshirt", "trousers", "pullover", "dress", "coat", "sandal", "shirt", "sneaker", "bag", "boot"]
COLOURS = {"red": (.85, .12, .12), "orange": (.95, .50, .05), "yellow": (.95, .85, .10), "green": (.12, .60, .20),
           "blue": (.12, .30, .85), "purple": (.50, .15, .70), "pink": (.98, .55, .75), "grey": (.50, .50, .50)}
GROUNDS = {"white": (.97, .97, .97), "black": (.04, .04, .04), "sand": (.87, .78, .60)}
HELD_OUT = {("purple", "boot"), ("green", "bag"), ("red", "trousers"), ("yellow", "sneaker"), ("blue", "dress")}
WORDS = ["<pad>", "a", "on", "background", *GARMENTS, *COLOURS, *GROUNDS]
WORD_ID = {w: i for i, w in enumerate(WORDS)}
TEXT_LEN, SIDE, LATENT = 7, 8, 8                          # words per caption; the latent is 8 x 8 with 8 channels


# ---- 1. data -----------------------------------------------------------------------------------------------------
def fashion(folder: Path, split: str):
    """Grey 28x28 garments and their labels, downloaded once and checked against the published checksums."""
    folder.mkdir(parents=True, exist_ok=True)
    raw = []
    for name in [f for f in FILES if f.startswith(split)]:
        path = folder / name
        if not path.exists():
            urllib.request.urlretrieve(URL + name, path)
        data = path.read_bytes()
        if hashlib.md5(data).hexdigest() != FILES[name]:
            raise SystemExit(f"{path} is damaged: delete it and run again")
        raw.append(gzip.decompress(data))
    images = np.frombuffer(raw[0], np.uint8, offset=16).reshape(-1, 28, 28)
    return np.pad(images, ((0, 0), (2, 2), (2, 2))), np.frombuffer(raw[1], np.uint8, offset=8).astype(int)


def shapes(n: int, rng):
    """Made-up garments for the rehearsal: ellipses whose width and height depend on the class."""
    labels = rng.integers(0, 10, n)
    y, x = np.mgrid[-1:1:32j, -1:1:32j]
    w, h = .25 + .06 * labels[:, None, None], .85 - .06 * labels[:, None, None]
    return (200 * ((x / w) ** 2 + (y / h) ** 2 < 1)).astype(np.uint8), labels


def paint(grey, labels, rng):
    """Colour every garment, put it on a background, and write the caption. Returns images in -1..1 and facts."""
    names, grounds = list(COLOURS), list(GROUNDS)
    colour, ground = rng.integers(0, len(names), len(grey)), rng.integers(0, len(grounds), len(grey))
    for i, g in enumerate(labels):                         # some pairs are never shown in training
        while (names[colour[i]], GARMENTS[g]) in HELD_OUT:
            colour[i] = rng.integers(0, len(names))
    g = grey[:, None].astype(np.float32) / 255
    cover = np.clip(g * 4, 0, 1)                           # 1 on the garment, 0 on the background
    c = np.array(list(COLOURS.values()), np.float32)[colour][:, :, None, None]
    b = np.array(list(GROUNDS.values()), np.float32)[ground][:, :, None, None]
    return (cover * c * (.45 + .75 * g) + (1 - cover) * b).clip(0, 1) * 2 - 1, colour, ground


def caption(garment, colour=None, ground=None) -> str:
    words = ["a"] + ([colour] if colour else []) + [garment]
    return " ".join(words + (["on", "a", ground, "background"] if ground else []))


def write_captions(labels, colour, ground, rng):
    """People leave things out, so captions do too: a colour is missing in 1 of 10, the background in half."""
    names, grounds, r = list(COLOURS), list(GROUNDS), rng.random((len(labels), 2))
    return [caption(GARMENTS[g], names[c] if a > .1 else None, grounds[b] if d > .5 else None)
            for g, c, b, (a, d) in zip(labels, colour, ground, r)]


def tokenize(captions) -> torch.Tensor:
    ids = [[WORD_ID[w] for w in c.split()] for c in captions]
    return torch.tensor([i + [0] * (TEXT_LEN - len(i)) for i in ids])


# ---- 2. the autoencoder: 32 x 32 x 3 pixels to 8 x 8 x 8 latents and back ------------------------------------------
class Res(nn.Module):
    def __init__(self, ch):
        super().__init__()
        self.net = nn.Sequential(nn.GroupNorm(8, ch), nn.SiLU(), nn.Conv2d(ch, ch, 3, padding=1),
                                 nn.GroupNorm(8, ch), nn.SiLU(), nn.Conv2d(ch, ch, 3, padding=1))

    def forward(self, x):
        return x + self.net(x)


class Autoencoder(nn.Module):
    def __init__(self, ch=32):
        super().__init__()
        self.enc = nn.Sequential(nn.Conv2d(3, ch, 3, padding=1), Res(ch), nn.Conv2d(ch, 2 * ch, 4, 2, 1), Res(2 * ch),
                                 nn.Conv2d(2 * ch, 4 * ch, 4, 2, 1), Res(4 * ch), nn.Conv2d(4 * ch, 2 * LATENT, 1))
        self.dec = nn.Sequential(nn.Conv2d(LATENT, 4 * ch, 3, padding=1), Res(4 * ch),
                                 nn.Upsample(scale_factor=2), nn.Conv2d(4 * ch, 2 * ch, 3, padding=1), Res(2 * ch),
                                 nn.Upsample(scale_factor=2), nn.Conv2d(2 * ch, ch, 3, padding=1), Res(ch),
                                 nn.Conv2d(ch, 3, 3, padding=1))

    def encode(self, x):
        return self.enc(x).chunk(2, dim=1)                 # the mean and the log-variance of each latent number


def autoencoder_loss(ae, x):
    mean, logvar = ae.encode(x)
    z = mean + torch.randn_like(mean) * (.5 * logvar).exp()
    kl = .5 * (mean ** 2 + logvar.exp() - 1 - logvar).mean()
    return F.l1_loss(ae.dec(z).float(), x) + 1e-3 * kl


# ---- 3. the flow transformer: caption + noisy latent in, velocity out ------------------------------------------------
class Block(nn.Module):
    def __init__(self, dim, heads):
        super().__init__()
        self.heads = heads
        self.norm1, self.norm2 = nn.LayerNorm(dim, elementwise_affine=False), nn.LayerNorm(dim, elementwise_affine=False)
        self.qkv, self.out = nn.Linear(dim, 3 * dim), nn.Linear(dim, dim)
        self.mlp = nn.Sequential(nn.Linear(dim, 4 * dim), nn.GELU(), nn.Linear(4 * dim, dim))
        self.own = nn.Parameter(torch.zeros(6, dim))       # this block's correction to the shared time signal

    def forward(self, x, time_signal):
        shift1, scale1, gate1, shift2, scale2, gate2 = (time_signal + self.own).unbind(1)
        h = self.norm1(x) * (1 + scale1[:, None]) + shift1[:, None]
        q, k, v = self.qkv(h).view(len(x), -1, 3, self.heads, x.shape[-1] // self.heads).permute(2, 0, 3, 1, 4)
        h = F.scaled_dot_product_attention(F.normalize(q, dim=-1) * 8, F.normalize(k, dim=-1), v,
                                           scale=1.0)      # unit-length queries and keys keep the scores bounded
        x = x + gate1[:, None] * self.out(h.transpose(1, 2).flatten(2))
        h = self.norm2(x) * (1 + scale2[:, None]) + shift2[:, None]
        return x + gate2[:, None] * self.mlp(h)


class FlowTransformer(nn.Module):
    def __init__(self, dim=160, depth=6, heads=4):
        super().__init__()
        self.words = nn.Embedding(len(WORDS), dim)
        self.patch = nn.Linear(LATENT, dim)
        self.place = nn.Parameter(torch.randn(1, TEXT_LEN + SIDE * SIDE, dim) * .02)
        self.time = nn.Sequential(nn.Linear(64, dim), nn.SiLU(), nn.Linear(dim, 6 * dim))
        self.blocks = nn.ModuleList(Block(dim, heads) for _ in range(depth))
        self.norm, self.head = nn.LayerNorm(dim), nn.Linear(dim, LATENT)
        for layer in (self.time[2], self.head):            # start as "do nothing": every gate and the output are zero
            nn.init.zeros_(layer.weight)
            nn.init.zeros_(layer.bias)

    def forward(self, z, t, text):
        angles = 1000 * t[:, None] * torch.exp(-np.log(10000) * torch.arange(32, device=z.device) / 32)
        signal = self.time(torch.cat([angles.sin(), angles.cos()], 1)).view(len(z), 6, -1)
        x = torch.cat([self.words(text), self.patch(z.flatten(2).transpose(1, 2))], 1) + self.place
        for block in self.blocks:
            x = block(x, signal)
        return self.head(self.norm(x[:, TEXT_LEN:])).transpose(1, 2).view_as(z)


def flow_loss(model, z, text):
    t = torch.sigmoid(torch.randn(len(z), device=z.device))          # mostly middling noise levels
    noise = torch.randn_like(z)
    noisy = (1 - t[:, None, None, None]) * z + t[:, None, None, None] * noise
    text = text * (torch.rand(len(z), 1, device=z.device) > .1)      # one caption in ten is blanked
    return F.mse_loss(model(noisy, t, text).float(), noise - z)


@torch.no_grad()
def sample(model, text, steps=25, guidance=3.0, seed=0):
    """Walk from noise to a latent. At each step ask twice, with and without the caption, and exaggerate."""
    z = torch.randn(len(text), LATENT, SIDE, SIDE, generator=torch.Generator().manual_seed(seed)).to(DEVICE)
    times = torch.linspace(1, 0, steps + 1)
    for t, following in zip(times[:-1], times[1:]):
        both = model(z.repeat(2, 1, 1, 1), t.repeat(2 * len(z)).to(DEVICE), torch.cat([text, text * 0]))
        with_text, without = both.chunk(2)
        z = z + (following - t) * (without + guidance * (with_text - without))
    return z


# ---- 4. the judge: a separate classifier that scores the pictures ----------------------------------------------------
class Judge(nn.Module):
    def __init__(self):
        super().__init__()
        self.body = nn.Sequential(nn.Conv2d(1, 32, 3, 2, 1), nn.ReLU(), nn.Conv2d(32, 64, 3, 2, 1), nn.ReLU(),
                                  nn.Conv2d(64, 96, 3, 2, 1), nn.ReLU(), nn.Flatten(), nn.Linear(96 * 16, 64))
        self.head = nn.Linear(64, len(GARMENTS))

    def features(self, x):
        """Look at the shape only: how far each pixel is from the background colour in the corner."""
        return self.body((x - x[:, :, :1, :1]).abs().mean(1, keepdim=True))

    def forward(self, x):
        return self.head(F.relu(self.features(x)))


def colour_of(x):
    """The palette colour nearest to the garment's average colour, brightness aside."""
    cover = ((x - x[:, :, :1, :1]).abs().mean(1, keepdim=True) > .15).float()
    mean = ((x + 1) / 2 * cover).sum((2, 3)) / cover.sum((2, 3)).clamp(min=1)
    palette = torch.tensor(list(COLOURS.values()), device=x.device)
    return (F.normalize(mean, dim=1) @ F.normalize(palette, dim=1).T).argmax(1)


def frechet(a, b) -> float:
    """The distance between two clouds of feature vectors, each described by its mean and covariance."""
    a, b = a.cpu().double(), b.cpu().double()              # in this order: an Apple chip has no 64-bit numbers
    ca, cb = torch.cov(a.T), torch.cov(b.T)
    cross = torch.linalg.eigvals(ca @ cb).real.clamp(min=0).sqrt().sum()
    return float(((a.mean(0) - b.mean(0)) ** 2).sum() + ca.trace() + cb.trace() - 2 * cross)


# ---- 5. training -----------------------------------------------------------------------------------------------------
def fit(name, model, loss_fn, n, steps, batch, lr, folder=None, half=False, average=None):
    """The same loop trains all three networks: AdamW, a warm-up, a cosine decay, clipped gradients, and save points."""
    params = list(model.parameters())
    opt = torch.optim.AdamW(params, lr=lr, weight_decay=.01, betas=(.9, .99))
    plan = lambda s: lr * min(1, (s + 1) / min(200, steps / 5)) * (.55 + .45 * math.cos(math.pi * s / steps))
    point, first = folder / f"{name}_{steps}.pt" if folder else None, 0
    if point and point.exists():                           # an earlier run was cut off, or finished: carry on from there
        kept = torch.load(point, map_location=DEVICE, weights_only=True)
        model.load_state_dict(kept["model"])
        opt.load_state_dict(kept["opt"])
        if average:
            average.load_state_dict(kept["average"])
        first = kept["step"]
        print(f"  {name}: continuing from step {first}")
    total, seen, start = 0.0, 0, time.time()
    for step in range(first + 1, steps + 1):
        opt.param_groups[0]["lr"] = plan(step - 1)
        with torch.autocast(DEVICE, dtype=torch.bfloat16, enabled=half):   # 16-bit arithmetic, 32-bit weights
            loss = loss_fn(torch.randint(0, n, (batch,)))
        opt.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(params, 1.0)
        opt.step()
        if average:                                        # a slow-moving average of the weights, used for sampling
            with torch.no_grad():
                for slow, fast in zip(average.parameters(), params):
                    slow.lerp_(fast, 1 - min(.999, 1 - 10 / steps))
        total, seen = total + loss.item(), seen + 1
        if step % max(1, steps // 10) == 0:
            print(f"  {name} step {step:6d}: loss {total / seen:.3f}  ({time.time() - start:.0f} s)", flush=True)
            total, seen = 0.0, 0
        if point and (step % 250 == 0 or step == steps):
            torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "step": step,
                        "average": average.state_dict() if average else None}, point.with_suffix(".part"))
            point.with_suffix(".part").replace(point)      # a crash while saving cannot destroy the old save point


def train(grey, labels, steps, batch, size, folder=None, half=False):
    rng = np.random.default_rng(0)
    torch.manual_seed(0)
    painted, colour, ground = paint(grey, labels, rng)
    images, y = torch.tensor(painted, dtype=torch.float32), torch.tensor(labels)
    text = torch.stack([tokenize(write_captions(labels, colour, ground, rng)) for _ in range(4)])  # 4 per picture
    how = {"batch": batch, "folder": folder, "half": half}

    judge, ae = Judge().to(DEVICE), Autoencoder().to(DEVICE)
    fit("judge", judge, lambda i: F.cross_entropy(judge(images[i].to(DEVICE)).float(), y[i].to(DEVICE)),
        len(images), steps[0], lr=2e-3, **how)
    fit("autoencoder", ae, lambda i: autoencoder_loss(ae, images[i].to(DEVICE)), len(images), steps[1], lr=2e-3, **how)
    with torch.no_grad():                                  # encode every picture once, then never touch pixels again
        z = torch.cat([ae.encode(images[i:i + 500].to(DEVICE))[0].cpu() for i in range(0, len(images), 500)])
    centre, spread = z.mean((0, 2, 3), keepdim=True), z.std((0, 2, 3), keepdim=True)
    z = (z - centre) / spread

    model = FlowTransformer(**size).to(DEVICE)
    average = copy.deepcopy(model).requires_grad_(False)
    print(f"  the flow transformer has {sum(p.numel() for p in model.parameters()) / 1e6:.1f} million weights")
    fit("flow", model, lambda i: flow_loss(model, z[i].to(DEVICE), text[torch.randint(0, 4, (len(i),)), i].to(DEVICE)),
        len(z), steps[2], lr=1e-3, average=average, **how)
    return {"judge": judge, "ae": ae, "flow": average, "centre": centre.to(DEVICE), "spread": spread.to(DEVICE)}


def load(path):
    """Rebuild the networks and fill in the weights. With weights_only, loading cannot run anybody's code."""
    kit = torch.load(path, map_location=DEVICE, weights_only=True)
    for name, net in (("judge", Judge()), ("ae", Autoencoder()), ("flow", FlowTransformer())):
        net.load_state_dict(kit[name])
        kit[name] = net.to(DEVICE).eval()
    return kit


@torch.no_grad()
def draw(kit, captions, seed=0, **how):
    """Captions in, pictures out, 50 at a time: tokenize, sample a latent, undo the scaling, decode."""
    out = []
    for i in range(0, len(captions), 50):
        z = sample(kit["flow"], tokenize(captions[i:i + 50]).to(DEVICE), seed=seed + i, **how)
        out.append(kit["ae"].dec(z * kit["spread"] + kit["centre"]).float().clamp(-1, 1))
    return torch.cat(out)


# ---- 6. evaluation -----------------------------------------------------------------------------------------------------
@torch.no_grad()
def obeyed(kit, x, asked):
    """How often is the garment right, the colour right, and both? `asked` holds (colour, garment) for each picture."""
    garment = kit["judge"](x).argmax(1).cpu() == torch.tensor([GARMENTS.index(g) for _, g in asked])
    colour = colour_of(x).cpu() == torch.tensor([list(COLOURS).index(c) for c, _ in asked])
    return [100 * float(v.float().mean()) for v in (garment, colour, garment & colour)]


@torch.no_grad()
def evaluate(kit, grey, labels, n=500):
    real, colour, ground = paint(grey[:2 * n], labels[:2 * n], np.random.default_rng(1))
    real, judge = torch.tensor(real, dtype=torch.float32, device=DEVICE), kit["judge"]
    guessed = judge(real).argmax(1).cpu() == torch.tensor(labels[:2 * n])
    print(f"judge on real test pictures: {100 * float(guessed.float().mean()):.0f}% of garments right")
    rebuilt = kit["ae"].dec(kit["ae"].encode(real[:n])[0]).float()
    print(f"autoencoder: mean error per pixel {float((rebuilt - real[:n]).abs().mean()) * 127.5:.1f} of 255")

    names, grounds = list(COLOURS), list(GROUNDS)
    print("                        garment  colour    both")
    seen = [(names[c], GARMENTS[g]) for c, g in zip(colour[:n], labels)]          # the same mix as the test pictures
    unseen = sorted(HELD_OUT) * (n // 5)
    others = [(c, g) for _, g in sorted(HELD_OUT) for c in names if (c, g) not in HELD_OUT] * (n // 35)
    for name, asked in (("pairs seen in training", seen), ("pairs never seen", unseen), ("same five, other colours", others)):
        x = draw(kit, [caption(g, c, "white") for c, g in asked])
        print(f"{name:24}" + "".join(f"{v:6.0f}% " for v in obeyed(kit, x, asked)))

    prompts = [caption(g, c, grounds[b]) for (c, g), b in zip(seen, ground)]
    f_real, f_other = judge.features(real[:n]), judge.features(real[n:])
    print(f"Frechet distance, real against other real pictures: {frechet(f_real, f_other):.2f}")
    for option, values in (("guidance", (0.0, 1.0, 2.0, 3.0, 5.0, 8.0)), ("steps", (1, 2, 4, 8, 25, 50))):
        print(f"{option:11}both right   Frechet distance")
        for v in values:
            x = draw(kit, prompts, **{option: v})
            print(f"{v:8.0f}   {obeyed(kit, x, seen)[2]:9.0f}%   {frechet(judge.features(x), f_other):10.2f}", flush=True)


def save_png(x, path, columns):
    from PIL import Image
    x = ((x.cpu().permute(0, 2, 3, 1) + 1) * 127.5).byte().numpy()
    rows = [np.concatenate(x[i:i + columns], 1) for i in range(0, len(x) - columns + 1, columns)]
    Image.fromarray(np.concatenate(rows)).resize((32 * 4 * columns, 32 * 4 * len(rows)), 0).save(path)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse", choices=["rehearse", "train", "sample", "evaluate"])
    p.add_argument("caption", nargs="?", default="a red bag on a white background")
    p.add_argument("--folder", type=Path, default=Path("fashion"))
    p.add_argument("--steps", type=int, default=6000)
    p.add_argument("--guidance", type=float, default=3.0)
    p.add_argument("--half", action="store_true", help="16-bit arithmetic: faster on recent NVIDIA cards and server CPUs")
    a = p.parse_args()
    if a.command == "rehearse":
        grey, labels = shapes(1500, np.random.default_rng(0))
        kit = train(grey, labels, (120, 60, 200), 32, {"dim": 96, "depth": 3})
        asked = [("red", "bag"), ("blue", "coat"), ("green", "tshirt")] * 16
        garment, colour, both = obeyed(kit, draw(kit, [caption(g, c, "white") for c, g in asked]), asked)
        print(f"rehearsal finished: garment right {garment:.0f}%, colour right {colour:.0f}%")
        return
    saved = a.folder / "image_generator.pt"
    if a.command == "train":
        kit = train(*fashion(a.folder, "train"), (1500, 2500, a.steps), 128, {}, a.folder, a.half)
        torch.save({k: v if torch.is_tensor(v) else v.state_dict() for k, v in kit.items()}, saved)
        return
    kit = load(saved)
    with torch.autocast(DEVICE, dtype=torch.bfloat16, enabled=a.half):
        if a.command == "sample":
            save_png(draw(kit, [a.caption] * 8, guidance=a.guidance, seed=int(time.time())), "sample.png", 8)
        else:
            evaluate(kit, *fashion(a.folder, "t10k"))


if __name__ == "__main__":
    main()
