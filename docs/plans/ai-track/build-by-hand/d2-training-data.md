# Build it by hand: D2. Data for language models

Program: `code/d2_text_data.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A pipeline that turns twelve raw web pages into clean training windows, reporting how many documents survive each stage, and one correctly masked fine-tuning example.

**Before you start.** D1 (the general pipeline), T2 (tokens) and G2 (the chat template). Uses only Python's standard library.

## Build 1: Raw material

```python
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
```

A miniature of what a web crawl returns: the same article under two layouts, a copy with a line added, an advertisement, an error page, a page of symbols, a page containing an e-mail address, and five ordinary paragraphs.

## Build 2: Extract the text

```python
def extract(html: str) -> str:
    """Markup out, one normal form for characters, single spaces."""
    text = re.sub(r"<[^>]+>", " ", html)
    text = unicodedata.normalize("NFKC", text)
    return re.sub(r"\s+", " ", text).strip()
```

Remove the markup, convert characters to one standard form (`NFKC` maps look-alike characters to a single representation), and collapse runs of whitespace. Every later stage depends on two copies of the same text coming out identical here.

## Build 3: Remove exact copies

```python
def fingerprint(text: str) -> str:
    return hashlib.sha256(text.lower().encode()).hexdigest()
```

A **hash** is a short, fixed-size fingerprint of a text: identical texts always get identical hashes and different texts almost never do. Storing fingerprints lets you find copies among billions of documents without comparing every pair.

## Build 4: Remove near copies

A copy with one extra sentence has a different hash. Finding near copies needs a measure of overlap.

```python
def shingles(text: str, n: int = 3) -> set[str]:
    """Every run of n consecutive words: the text's overlapping fragments."""
    words = re.findall(r"\w+", text.lower())
    return {" ".join(words[i:i + n]) for i in range(len(words) - n + 1)}

def overlap(a: set[str], b: set[str]) -> float:
    """Jaccard similarity: shared fragments divided by all fragments."""
    return len(a & b) / len(a | b) if a | b else 0.0
```

Break each text into overlapping runs of three words, called **shingles**. Two texts' similarity is the number of shingles they share divided by the number either has: the **Jaccard similarity**, 1 for identical sets and 0 for disjoint ones.

```python
def minhash(fragments: set[str], n_hashes: int = 64) -> list[int]:
    """A short signature. Two texts agree at each position with probability equal to their overlap."""
    return [min(int(hashlib.md5(f"{seed}:{f}".encode()).hexdigest(), 16) for f in fragments)
            for seed in range(n_hashes)]
```

Comparing every pair of documents is impossible at scale. **MinHash** compresses each document's shingle set into a short list of numbers such that two documents agree at any given position with probability equal to their Jaccard similarity. Compare the short lists and you have an estimate of the overlap.

## Build 5: Filter on quality

```python
def quality_problem(text: str) -> str | None:
    words = text.split()
    if len(words) < 8:
        return "too short"
    if len(set(words)) / len(words) < 0.5:
        return "repetitive"
    if sum(c.isalpha() or c.isspace() for c in text) / len(text) < 0.8:
        return "mostly not words"
    return None
```

Three cheap tests: too short to be useful, too repetitive (few distinct words), or mostly not words. Real pipelines add a language detector, a classifier for harmful content and often a small model that scores how much a document resembles good text. The principle is the same: a rule, a threshold, and a logged reason for every drop.

## Build 6: Remove personal data

```python
def scrub(text: str) -> str:
    return re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "<EMAIL>", text)
```

A pattern replaces e-mail addresses with a placeholder. Models can reproduce their training text, so personal data is removed or masked before training, not after.

## Build 7: Split by document

```python
def which_split(text: str, validation_percent: int = 20) -> str:
    """Decided by the document's own fingerprint, so it never changes between runs."""
    return "validation" if int(fingerprint(text), 16) % 100 < validation_percent else "train"
```

The split is decided by the document's own fingerprint, so a document always lands on the same side however often the pipeline is rerun or the corpus grows. Splitting by document, after removing copies, matters more here than anywhere: if the same text is in both sets, the validation loss measures memory.

## Build 8: Turn documents into training examples

```python
def windows(ids: list[int], context: int) -> list[tuple[list[int], list[int]]]:
    """Training pairs: a stretch of tokens, and the same stretch shifted one to the left."""
    return [(ids[i:i + context], ids[i + 1:i + context + 1]) for i in range(0, len(ids) - context, context)]
```

The same construction as the tiny GPT of T6: a stretch of token ids as input, and the same stretch shifted by one as target.

```python
def chat_example(messages: list[tuple[str, str]]) -> tuple[str, list[int]]:
    """One fine-tuning example: the flattened chat and a mask marking the characters to learn from."""
    text, mask = "", []
    for role, content in messages:
        header, body = f"<|{role}|>\n", content + "<|end|>\n"
        text += header + body
        mask += [0] * len(header) + [int(role == "assistant")] * len(body)   # learn only the replies
    return text, mask
```

Fine-tuning data has one more requirement. A chat is flattened into one string with role markers, and a **loss mask** marks which characters count: only the assistant's replies. The model should learn to answer the user, not to imitate them.

## Build 9: Run the funnel

```python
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
```

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
collected:            12 documents
after exact dedup:    11
after near dedup:     10
  overlap of the near copy: exact 0.81, estimated from 64-number signatures 0.77
  dropped (repetitive): 'Buy now!!! Buy now!!! Buy no'
  dropped (too short): '404'
  dropped (mostly not words): '$$$ %%% 0x3f 0x9a 0x11 ### 7'
after quality filter: 7
  scrubbed: A café owner can write to <EMAIL> to book th...
split by document:    6 train, 1 validation
training text: 553 tokens, vocabulary 41, 17 windows of 32
  input : 'Bread rises because yeast eats s'
  target: 'read rises because yeast eats su'
chat example: 75 characters, loss counted on 24 of them (the assistant's reply)
```

Twelve documents become eleven, then ten, then seven, and each drop has a printed reason. The estimated overlap from the signatures should be close to the exact figure.

**Break it on purpose.** Change `return re.sub(r"\s+", " ", text).strip()` to `return text.strip()` and run it again. These lines change:

```text
after exact dedup:    12
```

Without whitespace normalisation the two copies of the tides article differ by a few spaces and a line break, so their fingerprints differ and exact deduplication misses the pair. Normalise before you fingerprint. Here the near-copy stage catches it anyway, which is why pipelines have both.

## Take it further

- Print the documents that were dropped and judge each decision yourself. Looking at what a filter removes is the only way to tune it.
- Lower the near-copy threshold from 0.7 to 0.3 and see what is lost. Then raise it to 0.95.
- Add a filter that removes any document sharing a long run of words with a held-out test set. This is how benchmark **contamination** is prevented (G6).
- Replace the pairwise loop with MinHash signatures and group documents whose signatures share a band of values (**locality-sensitive hashing**), so that only likely pairs are compared.
