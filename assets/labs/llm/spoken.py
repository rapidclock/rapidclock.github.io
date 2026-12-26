import sys
import wave
from pathlib import Path

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F


def features(samples):
    signal = torch.as_tensor(samples, dtype=torch.float32)
    if signal.ndim != 1 or len(signal) < 256 or not signal.abs().max():
        raise ValueError("Expected at least 256 non-silent mono samples")
    signal = signal / signal.abs().max()
    z = torch.stft(signal, 256, 80, window=torch.hann_window(256),
                   center=False, return_complex=True)
    bands = z[1:].abs().square().reshape(16, 8, -1).mean(1).log1p()
    return F.adaptive_avg_pool1d(bands, 6).flatten()


def read_audio(folder):
    rows = []
    for path in sorted(Path(folder).glob("*.wav")):
        digit, speaker, take = path.stem.split("_")
        if int(take) < 5:
            continue
        with wave.open(str(path), "rb") as f:
            assert (f.getnchannels(), f.getframerate(), f.getsampwidth()) == (1, 8000, 2)
            data = np.frombuffer(f.readframes(f.getnframes()), dtype="<i2").copy()
        rows.append((speaker, features(data), int(digit)))

    def group(held):
        chosen = [(v, d) for s, v, d in rows if (s == "theo") == held]
        x, y = zip(*chosen)
        return torch.stack(x), torch.tensor(y)

    a, y = group(False)
    b, truth = group(True)
    assert len(y) == 2250 and len(truth) == 450
    mu, scale = a.mean(0), a.std(0).clamp_min(1e-4)
    return (a - mu) / scale, y, (b - mu) / scale, truth


def fit(x, y, width, seed, guide=None):
    torch.manual_seed(seed)
    model = nn.Sequential(nn.Linear(x.size(1), width), nn.ReLU(), nn.Linear(width, 10))
    opt = torch.optim.AdamW(model.parameters(), lr=0.01)
    for _ in range(80):
        z = model(x)
        loss = F.cross_entropy(z, y)
        if guide is not None:
            loss = 0.5 * loss + 2 * F.kl_div((z / 2).log_softmax(1),
                                             (guide / 2).softmax(1), reduction="batchmean")
        opt.zero_grad()
        loss.backward()
        opt.step()
    return model.eval().requires_grad_(False)


if __name__ == "__main__":
    torch.set_num_threads(1)
    t = torch.arange(8000) / 8000
    sample = torch.sin(2 * torch.pi * 1000 * t)
    x = features(sample).view(16, 6)
    assert int(x.mean(1).argmax()) == 3
    torch.testing.assert_close(features(sample / 2), x.flatten())
    if len(sys.argv) == 2:
        a, y, b, truth = read_audio(sys.argv[1])
        model = fit(a, y, 64, 1)
        right = model(b).argmax(1) == truth
        print(a.shape, b.shape, int(right.sum()))
        print(torch.bincount(truth[right], minlength=10).tolist())
    else:
        print("Tone and gain checks passed. Supply the recordings directory.")
