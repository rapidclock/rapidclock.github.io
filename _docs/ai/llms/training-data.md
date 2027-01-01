---
title: "Data for Language Models"
description: "Most of the text you can collect should not be used. Build the funnel that turns raw web pages into training examples, see why each stage exists by what goes wrong without it, and learn how near-copies are found among billions of pages without comparing any two."
level: Intermediate
time: 25 min
prereqs:
  - /ai/ml/preparing-data/
  - /ai/transformers/tokenization/
  - /ai/llms/base-model-to-assistant/
next:
  - /ai/llms/model-pre-training/
  - /ai/llms/fine-tuning-and-lora/
  - /ai/llms/evaluating-llms/
papers:
  - broder-1997
  - brown-2020
  - lee-2021
---

## The problem

[GPT-1, GPT-2, GPT-3](/ai/llms/gpt-1-2-3/) said GPT-3 was trained on about 300 billion tokens. Nobody typed that. It came from crawling the web, and a crawl returns this:

- HTML that is mostly menus, cookie banners and footers.
- The same news article on forty sites.
- Error pages, spam, and tables of symbols.
- People's e-mail addresses and phone numbers.

Train on that as it is and the model learns to write menus and spam. It memorises the article it saw forty times and can recite it. It can recite the phone numbers too.

A model becomes what it reads. Which text goes in, and in what form, decides as much as the architecture does. This page builds the pipeline that decides.

## Building the idea

### Step 1: Choose the sources

Public web crawls, digitised books, code repositories, reference works, licensed archives. The mix is a design decision with direct effects: more code in, better at code. GPT-3's mix, by share of training examples, was about 60% filtered web crawl, 22% a curated set of linked web pages, 16% books and 3% Wikipedia ({% include paper.html id="brown-2020" compact=true %}).

Which sources may be used at all, given licences, opt-outs and a site's crawling rules, is settled here, before any processing.

### Step 2: Think of it as a funnel

Documents pass through a fixed sequence of stages and each stage removes some. The program runs twelve small documents through:

```text
collected:            12 documents
after exact dedup:    11
after near dedup:     10
after quality filter: 7
split by document:    6 train, 1 validation
```

Twelve in, six used for training. Real pipelines discard a larger share than that. Each stage below exists because of a specific thing that goes wrong without it.

### Step 3: Extract and normalise

Strip the markup, give variants of a character one standard form, collapse runs of spaces.

*Without it:* the model learns HTML tags as language, and every later stage misfires. Two copies of an article that differ by a line break look like two different documents.

### Step 4: Remove exact copies with a fingerprint

A **hash** turns a text of any length into a short fixed-size fingerprint. Identical texts always get identical fingerprints, and different texts almost never do. Keep a set of the fingerprints seen so far and drop any document whose fingerprint is already in it. Removing repeats is **deduplication**.

*Without it:* text seen many times is text memorised. And the model spends training time re-reading what it already knows.

### Step 5: Remove near copies

The same article with "Share this page!" added at the end has a completely different fingerprint. Exact matching misses it, and the web is full of such near copies.

So measure how *similar* two texts are. Break each into overlapping three-word runs called **shingles**. "tides are caused by the pull" gives "tides are caused", "are caused by", "caused by the", "by the pull". Then compare the two sets:

`similarity = shingles in both ÷ shingles in either`

This is the **Jaccard similarity**. For the article and its near copy the program gets 0.81. Above a threshold, here 0.7, the second is dropped.

*The catch:* this compares two texts. With a billion documents there are half a billion billion pairs.

### Step 6: MinHash: similarity without comparing

Here is a trick that looks like magic the first time.

Give every possible shingle a random number. For one document, find the shingle with the *smallest* number and write that number down. Do the same for a second document. When do the two documents write down the same number?

Pool the shingles of both documents and look at the one with the smallest number overall. If it is a shingle they share, both documents have it and both will pick it: same number. If it belongs to only one of them, the other must pick something else: different numbers. Every shingle in the pool is equally likely to be the smallest, so

`chance they agree = shared shingles ÷ all shingles = the Jaccard similarity`

One number per document, and the chance that two documents' numbers match *is* their similarity. Repeat with 64 different random numberings and each document has a signature of 64 numbers. The share of positions where two signatures agree estimates the similarity:

```text
  overlap of the near copy: exact 0.81, estimated from 64-number signatures 0.77
```

This is **MinHash**. Each document is processed once, on its own. Documents with matching signature entries can be grouped by sorting, so near copies are found without ever comparing two full texts.

### Step 7: Filter on quality

Cheap rules first: too short, too repetitive, mostly not words. The program drops three documents this way and says why for each. Real pipelines add a language detector, classifiers for harmful content, and often a small model that scores how much a document looks like good text.

*Without it:* the model's idea of "typical text" includes spam and error pages.

Log every drop with its reason. The only way to tune a filter is to read what it removed, and every filter removes things it should not.

### Step 8: Remove personal data

Patterns and classifiers replace e-mail addresses, phone numbers and similar details with placeholders:

```text
  scrubbed: A café owner can write to <EMAIL> to book th...
```

*Without it:* a model can reproduce its training text word for word, including someone's address.

### Step 9: Split by document, and keep test sets out

Whole documents go to training or to validation, decided by the document's own fingerprint so that the assignment never changes between runs. Published benchmark questions are searched for and removed.

*Without it:* pieces of one document land on both sides of the split, and the validation score measures memory. Test material that leaks into training is called **contamination**. It makes a model look better than it is ([Evaluating LLMs](/ai/llms/evaluating-llms/)).

### Step 10: From documents to examples

Fit the [tokenizer](/ai/transformers/tokenization/) on the **training documents only**. Freeze the mapping and use it on every split. If you chose which word fragments to merge by counting all the documents, the validation text already influenced a design choice. A fixed byte alphabet needs no fitting.

Cut a window with one extra token. The input leaves off the last token. The target leaves off the first. Here each character is one token.

```text
  input : 'Bread rises because yeast eats s'
  target: 'read rises because yeast eats su'
```

[Model Pre-training](/ai/llms/model-pre-training/) follows one of these windows through a weight update.

Try this on the training document `rain falls` with whole words as tokens. Adding a dedicated end marker gives three IDs and two predictions. The next lesson uses exactly this example. Its five-token vocabulary is specified by hand and the first word is supplied. The later byte model adds a start marker so that predicting the first byte becomes part of the job too.

**Check the split before you train.** A fingerprint keeps identical text together. A corrected edition can have a different fingerprint. Give the original, correction and any generated variants a common family ID and split by that ID. For forecasting, choose a date boundary and inspect families spanning it. A later correction cannot be used as evidence available at an earlier date.

### Step 11: The small, expensive sets

Turning a base model into an assistant ([From Base Model to Assistant](/ai/llms/base-model-to-assistant/)) uses far less data, of a different kind.

- **Instruction data.** Conversations in the chat template. The loss is counted only on the assistant's replies, using a **loss mask**, so the model learns to answer the user and not to imitate one. In the program's example 24 of 75 characters count.
- **Preference data.** A prompt, two answers, and which one a person preferred.
- **Where they come from.** Trained people following detailed guidelines, or a stronger model whose output is then filtered, which is **synthetic data**. You can also generate whole pre-training documents. [Test a generator and its verifier](/ai/llms/synthetic-data/) to see how a filter can remove every example of a rare skill.

The scale is different by a factor of tens of thousands: tens of thousands of careful examples of a few hundred tokens each, against hundreds of billions of tokens. Here quality is everything. And when two raters disagree, that is information about the question, not noise to be averaged away.

## What people get wrong

- **"More data is always better."** More *good* data is. Forty copies of one article make the model worse than one copy, and a crawl is mostly things you do not want.
- **"Data cleaning is the boring part before the real work."** It decides what the model knows, what it can recite, how it writes and whether its test scores mean anything.
- **"Deduplication is just removing identical files."** Identical files are the easy 10%. The copies that matter differ by a banner, a date or a signature, and need similarity, not equality.
- **"MinHash is an approximation, so it is unreliable."** Its error is known and shrinks with signature length. With 64 numbers the estimate was 0.77 against a true 0.81, which is plenty for a threshold decision.
- **"A random split is a fair split."** Only if the things being split are independent. Windows from one document are not.
- **"Filters are neutral."** A rule tuned on standard English prose drops dialects, poetry, code and other languages. Somebody's text is always in the rejected pile.

## Try it yourself

{% include viz.html type="data-funnel" %}

This runs the program's pipeline, ported to JavaScript, on the program's twelve documents. Each frame moves the cards one stage to the right; a card that is dropped stops in the column that dropped it, turns rose and says why. The counts above the columns are the program's: 12, 11, 10, 7, then 6 for training and 1 for validation. Near copies mode compares any two texts the way the near-duplicate step does.

1. In the pipeline, decide for each dropped card whether you agree. Would you have kept the "Share this page!" version and dropped the plain one instead?
2. In near copies mode, add a sentence of your own to text B and watch the overlap fall. Find how much must change before the copy survives at threshold 0.7.
3. Compare the exact overlap with the estimate from the 64-number signatures. The estimate is close but not exact; it can be computed for every page on the web without ever comparing two texts directly. For the first pair the visual says 0.86 and the program 0.77, because they use different hash functions. With 64 numbers an error of about 0.05 is normal.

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

Remove the markup, convert characters to one standard form (`NFKC` turns the ligature `ﬁ` into `fi` and a full-width `Ａ` into `A`, but it leaves curly quotes and dashes alone, so many pipelines replace those as well), and collapse runs of whitespace. Every later stage depends on two copies of the same text coming out identical here.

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
- **Search engines.** MinHash was invented in the 1990s in a research lab of Digital, the company behind the AltaVista search engine. AltaVista used it to stop a results page filling with copies of one document.
- **Fine-tuning at work.** Preparing a company's own examples for [Fine-tuning and LoRA](/ai/llms/fine-tuning-and-lora/) is this page at small scale: de-duplicate, filter, split by source, mask the loss.
- **Retrieval ([Retrieval-augmented Generation](/ai/llms/retrieval-augmented-generation/)).** The documents a RAG system indexes need the same extraction and deduplication before they are chunked.

## The papers

{% include paper.html id="broder-1997" %}

{% include paper.html id="lee-2021" %}

## Limits

- **Filters encode judgements.** A quality rule tuned on one kind of text removes other kinds. Read what each rule drops.
- **Deduplication reduces memorisation.** It does not eliminate it.
- **Contamination can be reduced, not ruled out,** for a model trained on the open web. That is why new benchmarks keep being needed ([Evaluating LLMs](/ai/llms/evaluating-llms/)).
- **Synthetic data inherits** the mistakes and the style of the model that wrote it.

## Check yourself

<details class="check">
<summary>Two copies of an article differ only in spacing. Which stage should make them identical, and what happens downstream if it does not?</summary>
<p>Extraction and normalisation. If the copies still differ by a space, their fingerprints differ, exact deduplication keeps both, and the model sees the article twice. The near-copy stage may still catch it, which is one reason pipelines have both.</p>
</details>

<details class="check">
<summary>Two documents share 30 shingles, and together they have 100 distinct shingles. With one random numbering, what is the chance their MinHash values agree, and why?</summary>
<p>30%. The shingle with the smallest number among all 100 is equally likely to be any of them. The two documents pick the same shingle exactly when that smallest one is among the 30 they share.</p>
</details>

<details class="check">
<summary>What does MinHash buy over computing the Jaccard similarity of every pair directly?</summary>
<p>Each document is reduced to a short signature on its own, in one pass. Documents with matching signature entries can then be grouped by sorting or bucketing, so near copies are found among billions of documents without comparing every pair of full texts.</p>
</details>

<details class="check">
<summary>You cut every document into windows, shuffle all the windows, and take 10% as validation. Your validation loss looks excellent. Why should you distrust it?</summary>
<p>Windows from the same document share content and style, so validation windows have close relatives in training. The score partly measures memory of those documents. Split by whole document instead.</p>
</details>

<details class="check">
<summary>In a chat fine-tuning example, which part of the text is the loss counted on, and what would the model learn if it were counted everywhere?</summary>
<p>Only the assistant's replies. Counted everywhere, the model would also be trained to predict the user's messages, and would learn to write both sides of the conversation instead of answering.</p>
</details>
