"""Run beside spoken.py and field_trial.py. No arguments runs the unit checks."""
import copy
import csv
import sys
import wave
from pathlib import Path
from time import perf_counter_ns

import numpy as np
import torch
from torch import nn

from field_trial import report
from spoken import features, fit


def remove_tone(signal, frequency=1000):
    if signal.ndim != 1 or len(signal) < 256 or not torch.isfinite(signal).all():
        raise ValueError("Request another local recording")
    # Estimate the tone in this recording only. Never read its clean partner.
    phase = 2 * torch.pi * frequency * torch.arange(len(signal)) / 8000
    waves = torch.stack([phase.sin(), phase.cos()], dim=1)
    amounts = torch.linalg.solve(waves.T @ waves, waves.T @ signal)
    residual = signal - waves @ amounts
    if residual.abs().max() < 1e-4:
        raise ValueError("No usable signal remains, ask for another recording")
    return residual


def mask(x):
    # Each of the 16 bands has six consecutive time measurements.
    result = x.clone()
    result[:, 18:30] = 0
    return result


def train_candidate(data):
    assert data["guide"].shape == (300, 10)
    assert len(set(data["ids"])) == len(data["x"]) == len(data["y"]) == 300
    assert all(5 <= int(i.split("_")[-1]) < 45 for i in data["ids"])
    # Row i and row i+300 have the same target.
    x = torch.cat([data["x"], mask(data["x"])])
    y = data["y"].repeat(2)
    guide = data["guide"].repeat(2, 1)
    return fit(x, y, 12, 1, guide)


def restore(state):
    net = nn.Sequential(nn.Linear(96, 12), nn.ReLU(), nn.Linear(12, 10))
    net.load_state_dict(state)
    return net.eval().requires_grad_(False)


def edit(net, first_band):
    result = copy.deepcopy(net)
    start = first_band * 6
    result[0].weight[:, start:start + 12].zero_()
    return result


def recordings(folder, final, frequency):
    rows = {}
    for path in sorted(Path(folder).glob("*.wav")):
        digit, speaker, take = path.stem.split("_")
        allowed = range(5) if final else range(45, 50)
        if int(take) not in allowed:
            continue
        with wave.open(str(path), "rb") as f:
            assert (f.getnchannels(), f.getframerate(), f.getsampwidth()) == (1, 8000, 2)
            raw = np.frombuffer(f.readframes(f.getnframes()), dtype="<i2")
        clean = torch.tensor(raw, dtype=torch.float32)
        phase = 2 * torch.pi * frequency * torch.arange(len(clean)) / 8000
        noisy = clean + 0.1 * clean.abs().max() * phase.sin()
        rows[path.stem] = (speaker, int(digit), clean, noisy)
    assert len(rows) == 300
    return rows


def evaluate(folder, data, final, frequency=1000):
    states = torch.load("baselines.pt", map_location="cpu", weights_only=True)
    original = restore(states["student"])
    rows = recordings(folder, final, frequency)
    ids = sorted(rows)
    speakers = [rows[i][0] for i in ids]
    truth = torch.tensor([rows[i][1] for i in ids])
    assert len(set(speakers)) == 6
    assert all(speakers.count(name) == 50 for name in set(speakers))

    def encode(signal, repair):
        if repair:
            signal = remove_tone(signal)
        return (features(signal) - data["mu"]) / data["sigma"]

    def batch(repair):
        clean = torch.stack([encode(rows[i][2], repair) for i in ids])
        noisy = torch.stack([encode(rows[i][3], repair) for i in ids])
        return clean, noisy

    a, b = batch(False)
    baseline = original(a).argmax(1)
    if not final:
        changed = edit(original, 3)
        torch.testing.assert_close(changed(b), original(mask(b)))
        trained = torch.load("masked.pt", map_location="cpu", weights_only=True)
        for name, net in [("labels", restore(states["labels"])), ("edited", changed),
                          ("other bands", edit(original, 10)), ("masked", restore(trained))]:
            print(name)
            report(net, a, b, truth, speakers)
        assert torch.equal(baseline, original(a).argmax(1))

    # Freeze the same input repair for both conditions and all speakers.
    clean, noisy = batch(True)
    print("tone repair", frequency)
    report(original, clean, noisy, truth, speakers)
    # Score in reverse order and join by ID to check the pairing.
    before = dict(zip(ids, baseline.tolist()))
    after = {}
    noisy_answers = {}
    times = {2: [], 3: []}
    measurements = []
    for i in reversed(ids):
        for column in (2, 3):
            signal = rows[i][column]
            start = perf_counter_ns()
            digit = original(encode(signal, True)).argmax().item()
            times[column].append((perf_counter_ns() - start) / 1e6)
            if column == 2:
                after[i] = digit
            else:
                noisy_answers[i] = digit
        measurements.append([i, rows[i][1], before[i], after[i], noisy_answers[i],
                             times[2][-1], times[3][-1]])
    assert torch.equal(torch.tensor([after[i] for i in ids]), original(clean).argmax(1))
    assert torch.equal(torch.tensor([noisy_answers[i] for i in ids]), original(noisy).argmax(1))
    # Local evaluation evidence only. Keep recording IDs out of the inference service.
    split = "final" if final else "dev"
    with open(f"decisions-{split}-{frequency}.csv", "x", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "truth", "original_clean", "clean", "noisy", "clean_ms", "noisy_ms"])
        writer.writerows(measurements)
    for name in sorted(set(speakers)):
        group = [i for i in ids if rows[i][0] == name]
        old = {i for i in group if before[i] == rows[i][1]}
        new = {i for i in group if after[i] == rows[i][1]}
        fixed, lost = len(new - old), len(old - new)
        assert len(old) + fixed - lost == len(new)
        print(name, "fixed", fixed, "lost", lost, "pass", len(new) >= len(old) - 2)
    print("p95 ms, clean then noisy", [sorted(t)[284] for t in times.values()])


if __name__ == "__main__":
    torch.set_num_threads(1)
    example = torch.ones(1, 96)
    assert mask(example).sum() == 84 and example.sum() == 96
    tone = torch.sin(2 * torch.pi * 1000 * torch.arange(800) / 8000)
    speech_proxy = torch.sin(2 * torch.pi * 500 * torch.arange(800) / 8000)
    torch.testing.assert_close(remove_tone(speech_proxy + tone), speech_proxy, atol=1e-4, rtol=0)
    try:
        remove_tone(torch.zeros(800))
    except ValueError:
        pass
    else:
        raise AssertionError("Accepted a silent recording")
    if len(sys.argv) == 1:
        print("Mask and tone checks passed")
    else:
        archive = torch.load("training.pt", map_location="cpu", weights_only=True)
        if sys.argv[1:] == ["--train"]:
            start = perf_counter_ns()
            trained = train_candidate(archive)
            print("training seconds", (perf_counter_ns() - start) / 1e9)
            with Path("masked.pt").open("xb") as out:
                torch.save(trained.state_dict(), out)
        elif len(sys.argv) == 2:
            evaluate(sys.argv[1], archive, False)
            evaluate(sys.argv[1], archive, False, 1250)
        elif sys.argv[2:] == ["--final"]:
            evaluate(sys.argv[1], archive, True)
        else:
            raise ValueError("Use --train or a recordings path optionally followed by --final")
