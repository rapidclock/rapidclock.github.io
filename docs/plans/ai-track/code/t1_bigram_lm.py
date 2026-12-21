"""The smallest language model: count which word follows which, then predict and generate."""
import math
import random
from collections import Counter, defaultdict

TEXT = """
the cat sat on the mat . the dog sat on the rug . the cat chased the dog .
the dog chased the cat . the cat sat on the rug . the dog sat on the mat .
"""


def train(tokens: list[str]) -> dict[str, dict[str, float]]:
    counts: dict[str, Counter[str]] = defaultdict(Counter)
    for prev, nxt in zip(tokens, tokens[1:]):
        counts[prev][nxt] += 1
    return {prev: {w: c / sum(nxts.values()) for w, c in nxts.items()} for prev, nxts in counts.items()}


def loss(model: dict[str, dict[str, float]], tokens: list[str]) -> float:
    """Average cross-entropy: mean of -log P(the word that actually came next)."""
    total = 0.0
    for prev, nxt in zip(tokens, tokens[1:]):
        total += -math.log(model[prev].get(nxt, 1e-9))
    return total / (len(tokens) - 1)


def generate(model: dict[str, dict[str, float]], start: str, n: int, rng: random.Random) -> str:
    out = [start]
    for _ in range(n):
        options = model[out[-1]]
        out.append(rng.choices(list(options), weights=list(options.values()))[0])   # sample the next word
    return " ".join(out)


def main() -> None:
    tokens = TEXT.split()
    model = train(tokens)
    print("P(next | 'the'):", {w: round(p, 2) for w, p in sorted(model["the"].items())})
    print("P(next | 'sat'):", model["sat"])

    nll = loss(model, tokens)
    print(f"loss={nll:.3f} nats, perplexity={math.exp(nll):.2f} (like choosing between ~2 words each step)")
    uniform = math.log(len(set(tokens)))
    print(f"a model that guesses uniformly: loss={uniform:.3f}, perplexity={len(set(tokens))}")

    print("sample:", generate(model, "the", 12, random.Random(0)))


if __name__ == "__main__":
    main()
