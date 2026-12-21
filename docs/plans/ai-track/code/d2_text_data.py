"""From raw web pages to training examples for a language model, by hand."""
import hashlib
import re
import unicodedata

RAW = [
    "<html><body><p>Tides are caused by the pull of the moon and the sun on the oceans.</p></body></html>",
    "<div>Tides are caused by the   pull of the moon\nand the sun on the oceans.</div>",               # same text, other markup
    "<div>Tides are caused by the pull of the moon and the sun on the oceans. Share this page!</div>",  # near copy
    "<p>Bread rises because yeast eats sugar and releases carbon dioxide, which stretches the dough.</p>",
    "<p>Buy now!!! Buy now!!! Buy now!!! Buy now!!! Buy now!!! Buy now!!! Buy now!!! Buy now!!!</p>",
    "<p>404</p>",
    "<p>$$$ %%% 0x3f 0x9a 0x11 ### 77 91 03 @@@ 0xff 0x00 12 13 14 15 16 17 18 19 20 21 22</p>",
    "<p>A caf\u00e9 owner can write to ana.silva@example.com to book the room for a private dinner.</p>",
    "<p>Honey never spoils because it holds very little water and is acidic enough to stop microbes.</p>",
    "<p>The heart of a blue whale is about the size of a small car and beats only a few times a minute.</p>",
    "<p>Glass is made by melting sand with soda ash and limestone, then cooling it before crystals can form.</p>",
    "<p>A leap year adds one day to February so that the calendar keeps pace with the orbit of the earth.</p>",
]


def extract(html: str) -> str:
    """Markup out, one normal form for characters, single spaces."""
    text = re.sub(r"<[^>]+>", " ", html)
    text = unicodedata.normalize("NFKC", text)
    return re.sub(r"\s+", " ", text).strip()


def fingerprint(text: str) -> str:
    return hashlib.sha256(text.lower().encode()).hexdigest()


def shingles(text: str, n: int = 3) -> set[str]:
    """Every run of n consecutive words: the text's overlapping fragments."""
    words = re.findall(r"\w+", text.lower())
    return {" ".join(words[i:i + n]) for i in range(len(words) - n + 1)}


def overlap(a: set[str], b: set[str]) -> float:
    """Jaccard similarity: shared fragments divided by all fragments."""
    return len(a & b) / len(a | b) if a | b else 0.0


def minhash(fragments: set[str], n_hashes: int = 64) -> list[int]:
    """A short signature. Two texts agree at each position with probability equal to their overlap."""
    return [min(int(hashlib.md5(f"{seed}:{f}".encode()).hexdigest(), 16) for f in fragments)
            for seed in range(n_hashes)]


def quality_problem(text: str) -> str | None:
    words = text.split()
    if len(words) < 8:
        return "too short"
    if len(set(words)) / len(words) < 0.5:
        return "repetitive"
    if sum(c.isalpha() or c.isspace() for c in text) / len(text) < 0.8:
        return "mostly not words"
    return None


def scrub(text: str) -> str:
    return re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "<EMAIL>", text)


def which_split(text: str, validation_percent: int = 20) -> str:
    """Decided by the document's own fingerprint, so it never changes between runs."""
    return "validation" if int(fingerprint(text), 16) % 100 < validation_percent else "train"


def windows(ids: list[int], context: int) -> list[tuple[list[int], list[int]]]:
    """Training pairs: a stretch of tokens, and the same stretch shifted one to the left."""
    return [(ids[i:i + context], ids[i + 1:i + context + 1]) for i in range(0, len(ids) - context, context)]


def chat_example(messages: list[tuple[str, str]]) -> tuple[str, list[int]]:
    """One fine-tuning example: the flattened chat and a mask marking the characters to learn from."""
    text, mask = "", []
    for role, content in messages:
        header, body = f"<|{role}|>\n", content + "<|end|>\n"
        text += header + body
        mask += [0] * len(header) + [int(role == "assistant")] * len(body)   # learn only the replies
    return text, mask


def main() -> None:
    docs = [extract(d) for d in RAW]
    print(f"collected:            {len(docs)} documents")

    unique = list({fingerprint(d): d for d in docs}.values())            # exact copies share a fingerprint
    print(f"after exact dedup:    {len(unique)}")

    kept: list[str] = []
    for d in unique:                                                     # near copies: compare fragments
        if all(overlap(shingles(d), shingles(k)) < 0.7 for k in kept):
            kept.append(d)
    print(f"after near dedup:     {len(kept)}")
    a, b = shingles(docs[0]), shingles(docs[2])
    agree = sum(x == y for x, y in zip(minhash(a), minhash(b))) / 64
    print(f"  overlap of the near copy: exact {overlap(a, b):.2f}, estimated from 64-number signatures {agree:.2f}")

    good = []
    for d in kept:
        problem = quality_problem(d)
        if problem:
            print(f"  dropped ({problem}): {d[:28]!r}")
        else:
            good.append(scrub(d))
    print(f"after quality filter: {len(good)}")
    print("  scrubbed:", next(d for d in good if "<EMAIL>" in d)[:44] + "...")

    parts = {"train": [], "validation": []}
    for d in good:
        parts[which_split(d)].append(d)
    print(f"split by document:    {len(parts['train'])} train, {len(parts['validation'])} validation")

    text = "\n".join(parts["train"])
    vocab = sorted(set(text))
    ids = [vocab.index(c) for c in text]                                  # character tokens, as in the tiny GPT
    pairs = windows(ids, context=32)
    print(f"training text: {len(ids)} tokens, vocabulary {len(vocab)}, {len(pairs)} windows of 32")
    x, y = pairs[0]
    print("  input :", repr("".join(vocab[i] for i in x)))
    print("  target:", repr("".join(vocab[i] for i in y)))

    chat, mask = chat_example([("user", "Why do tides happen?"), ("assistant", "The moon's pull.")])
    print(f"chat example: {len(chat)} characters, loss counted on {sum(mask)} of them (the assistant's reply)")


if __name__ == "__main__":
    main()
