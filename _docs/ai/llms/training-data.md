---
title: "Data for Language Models"
description: "A language model is trained on text, and most of the text you can collect should not be used. Build the funnel that turns raw web pages into training examples, then see how the much smaller sets for instruction tuning and preference training are put together."
level: Intermediate
time: 20 min
prereqs:
  - /ai/ml/preparing-data/
  - /ai/transformers/tokenization/
  - /ai/llms/base-model-to-assistant/
next:
  - /ai/llms/fine-tuning-and-lora/
  - /ai/llms/evaluating-llms/
papers:
  - broder-1997
  - brown-2020
  - lee-2021
---

## The problem

[GPT-1, GPT-2, GPT-3](/ai/llms/gpt-1-2-3/) said GPT-3 was trained on about 300 billion tokens of text. Nobody types that in. A crawl returns HTML full of menus, the same article on forty sites, error pages, spam, tables of symbols, and people's e-mail addresses. Train on that as it is and the model learns to produce menus and spam, memorises what it saw forty times, and can recite personal details. Which text goes in, and in what form, decides much of what the model becomes.

## Building the idea

### Step 1: Where the text comes from

Public web crawls, digitised books, code repositories, reference works and licensed archives. GPT-3's mix, by share of training examples, was about 60% filtered web crawl, 22% a curated set of linked web pages, 16% books and 3% Wikipedia ({% include paper.html id="brown-2020" compact=true %}). The mix is a design decision: more code in, better at code.

### Step 2: Think of it as a funnel

Documents go through a fixed sequence of stages and each stage removes some. The program runs twelve documents through and prints the count after each stage: 12 collected, 11 after exact copies are removed, 10 after near copies, 7 after quality filters, then 6 for training and 1 for validation. In real pipelines most of the raw crawl is discarded.

### Step 3: Extract and normalise

Strip the markup, map look-alike characters to one standard form, and collapse whitespace. Everything later depends on two copies of the same text coming out identical here.

### Step 4: Remove exact copies with a fingerprint

A **hash** is a short, fixed-size fingerprint of a text: identical texts always get identical hashes. Keep a set of fingerprints and drop any document whose fingerprint has been seen. Removing repeats is called **deduplication**.

### Step 5: Remove near copies

A copy with one extra line has a different hash. Break each text into overlapping three-word runs called **shingles**, and measure two texts by the share of shingles they have in common, the **Jaccard similarity**. Comparing every pair is impossible at web scale, so each document's shingle set is compressed to a short signature whose agreement with another signature estimates the overlap. This is **MinHash** ({% include paper.html id="broder-1997" compact=true %}). In the program the true overlap of the near copy is 0.81 and the estimate from 64 numbers is 0.77. Why it matters: a model trained on de-duplicated text recites its training data about ten times less often ({% include paper.html id="lee-2021" compact=true %}), and repeated text wastes training time.

### Step 6: Filter on quality

Cheap rules first: too short, too repetitive, mostly not words. Real pipelines add a language detector, classifiers for harmful content, and often a small model that scores how much a document resembles good text. Every drop is logged with its reason, because the only way to tune a filter is to read what it removed.

### Step 7: Remove personal data, and respect the source

Patterns and classifiers replace e-mail addresses, phone numbers and the like with placeholders before training, because a model can reproduce its training text. Which sources may be used at all (licences, opt-outs, a site's crawling rules) is settled before the funnel starts.

### Step 8: Split by document, and keep test sets out

Whole documents go to training or validation, decided by the document's fingerprint so the split never changes. Published benchmark questions are searched for and removed. Test material that slips into training data is called **contamination**, and it makes a model look better than it is ([Evaluating LLMs](/ai/llms/evaluating-llms/)).

### Step 9: From documents to examples

Train the tokenizer on the cleaned text ([Tokenization](/ai/transformers/tokenization/)), convert every document to token ids, and cut windows: a stretch of tokens as input and the same stretch shifted by one as target ([Build a GPT from Scratch](/ai/transformers/build-a-gpt/)).

### Step 10: The small, expensive sets

Turning a base model into an assistant ([From Base Model to Assistant](/ai/llms/base-model-to-assistant/)) uses far less data of a different kind:

- **Instruction data.** Conversations written out with the chat template. The loss is counted only on the assistant's replies, using a **loss mask**, so the model learns to answer the user and not to imitate them. In the program's example, 24 of 75 characters count.
- **Preference data.** Records of a prompt, two answers, and which one a person preferred. They train the reward model of RLHF, or the model directly with DPO ([From Base Model to Assistant](/ai/llms/base-model-to-assistant/)).
- **Where they come from.** Written and rated by trained people following detailed guidelines, or generated by a stronger model and then filtered, which is **synthetic data**. Tens of thousands of careful examples do the work here, against hundreds of billions of tokens for pre-training. Quality matters far more than quantity, and raters' disagreements are a signal to keep, not noise to average away.

## Try it yourself

{% include viz.html type="data-funnel" %}

This runs the program's pipeline, ported to JavaScript, on the program's twelve documents. Each frame moves the cards one stage to the right; a card that is dropped stops in the column that dropped it, turns rose and says why. The counts above the columns are the program's: 12, 11, 10, 7, then 6 for training and 1 for validation. Near copies mode compares any two texts the way the near-duplicate step does.

1. In the pipeline, decide for each dropped card whether you agree. Would you have kept the "Share this page!" version and dropped the plain one instead?
2. In near copies mode, add a sentence of your own to text B and watch the overlap fall. Find how much must change before the copy survives at threshold 0.7.
3. Compare the exact overlap with the estimate from the 64-number signatures. The estimate is close but not exact; it can be computed for every page on the web without ever comparing two texts directly.

## Build it by hand

**What you will have at the end.** A pipeline that turns twelve raw web pages into clean training windows, reporting how many documents survive each stage, and one correctly masked fine-tuning example.

**Before you start.** [Preparing Data](/ai/ml/preparing-data/) (the general pipeline), [Tokenization](/ai/transformers/tokenization/) (tokens) and [From Base Model to Assistant](/ai/llms/base-model-to-assistant/) (the chat template). Uses only Python's standard library.

### Build 1: Raw material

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

### Build 2: Extract the text

```python
def extract(html: str) -> str:
    """Markup out, one normal form for characters, single spaces."""
    text = re.sub(r"<[^>]+>", " ", html)
    text = unicodedata.normalize("NFKC", text)
    return re.sub(r"\s+", " ", text).strip()
```

Remove the markup, convert characters to one standard form (`NFKC` maps look-alike characters to a single representation), and collapse runs of whitespace. Every later stage depends on two copies of the same text coming out identical here.

### Build 3: Remove exact copies

```python
def fingerprint(text: str) -> str:
    return hashlib.sha256(text.lower().encode()).hexdigest()
```

A **hash** is a short, fixed-size fingerprint of a text: identical texts always get identical hashes and different texts almost never do. Storing fingerprints lets you find copies among billions of documents without comparing every pair.

### Build 4: Remove near copies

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

### Build 5: Filter on quality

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

### Build 6: Remove personal data

```python
def scrub(text: str) -> str:
    return re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "<EMAIL>", text)
```

A pattern replaces e-mail addresses with a placeholder. Models can reproduce their training text, so personal data is removed or masked before training, not after.

### Build 7: Split by document

```python
def which_split(text: str, validation_percent: int = 20) -> str:
    """Decided by the document's own fingerprint, so it never changes between runs."""
    return "validation" if int(fingerprint(text), 16) % 100 < validation_percent else "train"
```

The split is decided by the document's own fingerprint, so a document always lands on the same side however often the pipeline is rerun or the corpus grows. Splitting by document, after removing copies, matters more here than anywhere: if the same text is in both sets, the validation loss measures memory.

### Build 8: Turn documents into training examples

```python
def windows(ids: list[int], context: int) -> list[tuple[list[int], list[int]]]:
    """Training pairs: a stretch of tokens, and the same stretch shifted one to the left."""
    return [(ids[i:i + context], ids[i + 1:i + context + 1]) for i in range(0, len(ids) - context, context)]
```

The same construction as the tiny GPT of [Build a GPT from Scratch](/ai/transformers/build-a-gpt/): a stretch of token ids as input, and the same stretch shifted by one as target.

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

### Build 9: Run the funnel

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

### Check it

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

### Take it further

- Print the documents that were dropped and judge each decision yourself. Looking at what a filter removes is the only way to tune it.
- Lower the near-copy threshold from 0.7 to 0.3 and see what is lost. Then raise it to 0.95.
- Add a filter that removes any document sharing a long run of words with a held-out test set. This is how benchmark **contamination** is prevented ([Evaluating LLMs](/ai/llms/evaluating-llms/)).
- Replace the pairwise loop with MinHash signatures and group documents whose signatures share a band of values (**locality-sensitive hashing**), so that only likely pairs are compared.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
build_corpus(raw_documents):
    for each document:
        text = normalise(strip_markup(document))
        if fingerprint(text) already seen: drop       # exact copy
        if overlap with a kept document > threshold: drop   # near copy
        if too short, repetitive, or not language: drop, log the reason
        text = replace personal data with placeholders
        side = train or validation, chosen from the fingerprint
    tokens = tokenize(all training text)
    return windows of (tokens[i : i+n], tokens[i+1 : i+n+1])

chat_example(messages):
    text = render with the chat template
    mask = 1 for characters in assistant replies, 0 elsewhere
    return text, mask                                 # loss counted where mask is 1
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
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
```

</div>
</div>

Output:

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

Read the output as the funnel. Twelve documents become eleven when the exact copy goes (it differed only in markup and spacing), and ten when the near copy goes: it shares 81% of its 3-word fragments with the first, and the 64-number signatures estimate 77% without comparing the texts directly. Three more fail the quality rules, each for its own reason, and the e-mail address in the café document is replaced by a placeholder. The split is decided by each document's fingerprint, so it never changes between runs. Then the training text becomes 17 windows of 32 characters, each target the input shifted one character left. Finally, the chat example: the loss counts only the 24 characters of the assistant's reply, not the question.

## Where it shows up

- **Every pre-training run.** Public descriptions of web-scale text sets (Common Crawl derivatives, the C4 set used for [Sampling: Choosing the Next Token](/ai/transformers/sampling/), The Pile) all list these stages: extraction, deduplication, quality and language filters.
- **Search engines.** MinHash was invented at AltaVista in the 1990s to stop a search results page filling with copies of one document.
- **Fine-tuning at work.** Preparing a company's own examples for [Fine-tuning and LoRA](/ai/llms/fine-tuning-and-lora/) is this page at small scale: de-duplicate, filter, split by source, mask the loss.
- **Retrieval ([Retrieval-augmented Generation](/ai/llms/retrieval-augmented-generation/)).** The documents a RAG system indexes need the same extraction and deduplication before they are chunked.

## Limits

- Filters encode judgements. A quality rule tuned on standard English drops dialects and other languages; check what each rule removes.
- Deduplication reduces memorisation and does not eliminate it.
- Contamination cannot be ruled out for a model trained on the open web, only reduced, which is why new benchmarks keep being needed ([Evaluating LLMs](/ai/llms/evaluating-llms/)).
- Synthetic data inherits the mistakes and the style of the model that wrote it.

## Check yourself

<details class="check">
<summary>Why normalise text before fingerprinting it?</summary>
<p>Two copies that differ only in spacing or markup would get different fingerprints and both be kept.</p>
</details>

<details class="check">
<summary>What does MinHash buy over computing the Jaccard similarity directly?</summary>
<p>Short signatures can be compared and grouped cheaply, so near copies can be found among billions of documents without comparing every pair in full.</p>
</details>

<details class="check">
<summary>Why split by document and not by window?</summary>
<p>Windows from one document overlap in content. If some go to training and some to validation, the validation loss measures memory.</p>
</details>

<details class="check">
<summary>In a chat fine-tuning example, which part of the text is the loss counted on, and why?</summary>
<p>Only the assistant's replies. The model should learn to answer, not to produce user messages.</p>
</details>
