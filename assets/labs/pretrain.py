"""Run with Python 3.10+ and NumPy, with tiny_gpt.py in the same folder."""
import argparse
from copy import deepcopy

import numpy as np

from tiny_gpt import GPT, cross_entropy, scale

WORDS = "north east south west mon tue wed thu river central bank erodes lends .".split()
RIVER, MONEY = 0, 1
VALID, TEST, TRAIN = 0, 1, 2


def reports(domain: int, split: int) -> np.ndarray:
    """Split by station/day combination, keeping both meanings on the same side."""
    return np.array([
        [station, 4 + day, 8 + domain, 10, 11 + domain, 13]
        for station in range(4) for day in range(4)
        if min((day - station) % 4, 2) == split
    ])


def batch(domain: int) -> np.ndarray:
    return reports(domain, TRAIN)


def costs(model: GPT, docs: np.ndarray) -> np.ndarray:
    """One negative log probability for each target, before averaging."""
    z = model(docs[:, :-1]).data
    correct = np.take_along_axis(z, docs[:, 1:, None], axis=-1).squeeze(-1)
    return np.logaddexp.reduce(z, axis=-1) - correct


class Run:
    def __init__(self, seed: int):
        self.model = GPT(len(WORDS), 16, 5, 1, np.random.default_rng(seed))
        self.m = [np.zeros_like(p.data) for p in self.model.params]
        self.v = [np.zeros_like(p.data) for p in self.model.params]
        self.step = 0

    def update(self, docs: np.ndarray, parts: int = 1) -> None:
        for p in self.model.params:
            p.grad.fill(0)
        for chunk in np.array_split(docs, parts):
            loss = cross_entropy(self.model(chunk[:, :-1]), chunk[:, 1:])
            # Every document has five targets. Weight each mean by its token share.
            scale(loss, len(chunk) / len(docs)).backward()
        self.step += 1
        for i, p in enumerate(self.model.params):
            self.m[i] = 0.9 * self.m[i] + 0.1 * p.grad
            self.v[i] = 0.999 * self.v[i] + 0.001 * p.grad ** 2
            direction = self.m[i] / (1 - 0.9 ** self.step)
            variance = self.v[i] / (1 - 0.999 ** self.step)
            p.data -= 0.01 * direction / (np.sqrt(variance) + 1e-8)


def checks(run: Run) -> None:
    docs = batch(RIVER)
    x = docs[:, :-1].copy()
    before = run.model(x).data
    x[:, 4] = WORDS.index("lends")
    np.testing.assert_allclose(run.model(x).data[:, :4], before[:, :4], atol=1e-12)
    whole, pieces = deepcopy(run), deepcopy(run)
    whole.update(docs)
    pieces.update(docs, parts=3)
    for a, b in zip(whole.model.params, pieces.model.params):
        np.testing.assert_allclose(a.grad, b.grad, atol=1e-10, rtol=1e-8)

    # A large derivative is easier to distinguish from rounding noise.
    head = whole.model.unembed
    index = np.unravel_index(np.abs(head.grad).argmax(), head.grad.shape)
    probe = deepcopy(run.model)
    weight = probe.unembed.data
    original = weight[index]
    h = 1e-5
    weight[index] = original + h
    high = costs(probe, docs).mean()
    weight[index] = original - h
    low = costs(probe, docs).mean()
    np.testing.assert_allclose((high - low) / (2 * h), head.grad[index], rtol=1e-5)


def schedule(name: str, steps: int):
    river, money = batch(RIVER), batch(MONEY)
    for step in range(steps):
        if name == "finance":
            yield money
        elif name == "staged":
            yield river if step < steps // 2 else money
        elif name in ("mixed", "blind"):
            start = 4 * (step % 2)
            docs = np.concatenate([rows[start:start + 4] for rows in (river, money)])
            if name == "blind":
                docs[:, 2] = 8  # Same prefix for both answers.
            yield docs
        else:
            raise ValueError(name)


def evaluate(model: GPT, split: int, blind: bool = False,
             prefix: tuple[int, int, int] = (0, 1, 2)) -> list[float]:
    result = []
    for domain in (RIVER, MONEY):
        docs = reports(domain, split)
        if blind:
            docs[:, 2] = 8
        # Reorder only the first three fields. Bank still predicts the verb.
        docs[:, :3] = docs[:, prefix]
        result.append(float(costs(model, docs)[:, 3].mean()))
    return result


def experiment(seed: int, final: str | None, steps: int) -> dict:
    base = Run(seed)
    checks(base)
    for step in range(61):
        if seed == 0 and step in (0, 10, 30, 60):
            row = costs(base.model, reports(RIVER, VALID)).mean(axis=0)
            print(f"{step:2}  {row.mean():.3f}", *(f"{x:.3f}" for x in row))
        if step < 60:
            base.update(batch(RIVER))

    scores = {}
    for name in ([final] if final else ["finance", "staged", "mixed", "blind"]):
        branch = deepcopy(base)
        for docs in schedule(name, steps):
            branch.update(docs)
        scores[name] = evaluate(branch.model, TEST if final else VALID, name == "blind")
        if final:
            scores["swap station/day"] = evaluate(branch.model, TEST, prefix=(1, 0, 2))
            scores["move cue earlier"] = evaluate(branch.model, TEST, prefix=(0, 2, 1))
        elif name == "mixed":
            scores["cue removed at evaluation"] = evaluate(branch.model, VALID, True)
    return scores


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--test", choices=["finance", "staged", "mixed"],
                        help="Evaluate the chosen schedule on reserved pairs in three field orders.")
    parser.add_argument("--steps", type=int, choices=[20, 40, 80], default=40,
                        help="Continuation updates per branch (default 40).")
    args = parser.parse_args()
    final = args.test
    print("    mean  day   cue   bank  verb  stop   (river validation)")
    results = [experiment(seed, final, args.steps) for seed in range(3)]
    print("Verb losses (river, finance) on", "test" if final else "validation")
    for name in results[0]:
        losses = np.array([r[name] for r in results])
        print(name)
        for seed, (river, money) in enumerate(losses):
            print(f"  seed {seed}  {river:.3f}  {money:.3f}")
        print("  mean   ", *(f"{x:.3f}" for x in losses.mean(axis=0)))


if __name__ == "__main__":
    main()
