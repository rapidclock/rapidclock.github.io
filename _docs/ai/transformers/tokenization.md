---
title: "Tokenization"
description: "Models read numbers, not text. Tokenization decides how text is cut into pieces, and byte-pair encoding, the method behind GPT, finds pieces that are neither whole words nor single letters."
level: Beginner
time: 15 min
prereqs:
  - /ai/transformers/language-models/
next:
  - /ai/transformers/build-a-gpt/
papers:
  - sennrich-2016
---

## The problem

"Predict the next token" needs a fixed list of possible tokens. Use whole words and you need millions of entries, and any new word ("rizz", a product name, a typo) is unknown. Use single characters and nothing is ever unknown, but sequences become five times longer and the model must learn to spell before it can learn anything else.

## Building the idea

### Step 1: Aim for the middle

Common words should be one token. Rare words should break into a few meaningful pieces: "unhappiness" as "un", "happi", "ness". Then the vocabulary stays small (tens of thousands), nothing is ever unknown, and related words share pieces.

### Step 2: Byte-pair encoding, training

Start with every character as its own token. Count every adjacent pair of tokens in the corpus. Merge the most frequent pair into a new token. Repeat until the vocabulary reaches the size you want. In the program, the first merges on a toy corpus are `t+_`, `s+t_`, `e+st_` (building the suffix "est"), then `o+w`, `l+ow` (building "low").

### Step 3: Encoding new text

Split it into characters and replay the merges in the order they were learned. "lowest" was never in the corpus, yet it encodes as `low` + `est_`: two meaningful pieces. A word with no learned pieces falls back to characters and still encodes.

### Step 4: The numbers

Each token has an integer id. The model sees only ids: its embedding table ([Embeddings](/ai/neural-networks/embeddings/)) has one row per id, and its output is one score per id. GPT-2's vocabulary has 50,257 tokens; recent models use 100,000 to 200,000.

### Step 5: Bytes, not characters

Real tokenizers start from the 256 possible bytes, not from characters, so any text in any language, emoji included, can be represented. Spaces are usually attached to the front of the following word, so " cat" and "cat" are different tokens.

### Step 6: Why you should care as a user

Costs and context limits are counted in tokens; in English a token is about three quarters of a word. Models are bad at tasks that cut across token boundaries, such as counting the letters in a word or reversing a string, because they never see letters. Numbers are split unpredictably ("1234567" may become "123", "45", "67"), which is one reason arithmetic is hard for them.

## The paper

{% include paper.html id="sennrich-2016" %}

**The problem they had.** Translation models had fixed word vocabularies and replaced every rare word with "unknown", which ruined names and compounds.

**The idea.** Borrow a 1994 compression algorithm, byte-pair encoding, to learn a vocabulary of subword units from the data. Rare words become sequences of known pieces.

**What to read.** Section 3 and the 20-line Python listing (algorithm 1), which this page's program follows.

**What it changed.** Open-vocabulary modelling became standard. GPT-2's byte-level variant and its successors are used by nearly every LLM.

## Try it yourself

{% include viz.html type="bpe" %}

This runs the program's algorithm on the program's corpus. Each word is a row of symbol chips, and ×n is how often it occurs. Each merge takes two frames: first the most common adjacent pair lights up everywhere it occurs, with the top five candidates counted below; then it fuses into one new symbol and joins the merge list on the right. Encode a word replays the learned merges on a word you type.

1. Slide the number of merges from 0 to 30 and watch tokens per word fall from about 6 towards 1. The vocabulary grows by one with every merge: that is the trade a tokeniser makes, a bigger vocabulary for shorter sequences.
2. Encode "lowest" (both pieces were learned from the corpus), "newer" (it shares only a beginning) and some nonsense such as "qzx". The nonsense has letters the corpus never contained; real tokenisers start from the 256 byte values so that this can never happen.
3. Step through the merges and find the first one that creates a whole word. In the paragraph corpus, "the" becomes a single token early, because it is the most common word.

## Getting the data ready

- **Train the tokenizer on the kind of text the model will see.** A vocabulary built from English news spends many tokens on code or on Hindi. The tokenizer is learned from the cleaned training corpus ([Data for Language Models](/ai/llms/training-data/)), before the model is trained, and never changed afterwards.
- **Normalise first.** The same character can be stored in more than one way. Map text to one standard form before learning merges, and apply the identical step when the tokenizer is used.
- **Reserve special tokens** for things that are not text: end of document, and the role markers of a chat ([From Base Model to Assistant](/ai/llms/base-model-to-assistant/)). They must never be produced by merging ordinary characters.
- **Start from bytes, not words**, so that any input at all can be encoded. The program starts from characters to stay readable.

## Build it by hand

**What you will have at the end.** A byte-pair encoding tokeniser: it learns a vocabulary of word pieces from text and uses it to split words it has never seen.

### Build 1: Find the most common pair

Whole words make a poor vocabulary: there are too many, and a new word is unknown. Single characters make sequences very long. **Byte-pair encoding** (BPE) starts from characters and grows a vocabulary of useful pieces by merging.

```python
def most_common_pair(words: dict[tuple[str, ...], int]) -> tuple[str, str]:
    pairs: Counter[tuple[str, str]] = Counter()
    for symbols, count in words.items():
        for pair in zip(symbols, symbols[1:]):
            pairs[pair] += count
    return max(pairs, key=lambda p: (pairs[p], p))       # ties: alphabetical, for a stable answer
```

`words` maps each word, written as a tuple of symbols, to how often it occurs. The function counts every adjacent pair of symbols across all words, weighted by word frequency, and returns the commonest. The tie-break makes the result the same on every run.

### Build 2: Merge a pair everywhere

```python
def merge(symbols: tuple[str, ...], pair: tuple[str, str]) -> tuple[str, ...]:
    out, i = [], 0
    while i < len(symbols):
        if symbols[i:i + 2] == pair:
            out.append(pair[0] + pair[1])
            i += 2
        else:
            out.append(symbols[i])
            i += 1
    return tuple(out)
```

Walk along the symbols; wherever the chosen pair appears, replace the two with one joined symbol.

### Build 3: Train: repeat

```python
def train(text: str, n_merges: int) -> list[tuple[str, str]]:
    # Start from characters. "_" marks the end of a word.
    words = Counter(tuple(w) + ("_",) for w in text.split())
    merges = []
    for _ in range(n_merges):
        pair = most_common_pair(words)
        merges.append(pair)
        words = Counter({merge(s, pair): c for s, c in words.items()})
    return merges
```

Start with every word split into characters plus `_`, which marks the end of a word so that "est" at the end of "newest" differs from "est" inside "estate". Then repeat: find the commonest pair, record it, merge it everywhere. The ordered list of merges is the trained tokeniser.

### Build 4: Encode new words

```python
def encode(word: str, merges: list[tuple[str, str]]) -> list[str]:
    symbols = tuple(word) + ("_",)
    for pair in merges:                                   # replay the merges in the order learned
        symbols = merge(symbols, pair)
    return list(symbols)
```

To tokenise any word, split it into characters and replay the merges in the order they were learned. The pieces that result are called **subwords**.

### Build 5: Run it

```python
def main() -> None:
    text = "low low low low low lower lower newest newest newest newest newest newest widest widest widest"
    merges = train(text, 10)
    print("merges:", " ".join(a + "+" + b for a, b in merges))
    for word in ("lowest", "newer", "wide"):
        print(f"{word:7s} -> {encode(word, merges)}")
```

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
merges: t+_ s+t_ e+st_ o+w l+ow w+est_ n+e ne+west_ low+_ w+i
lowest  -> ['low', 'est_']
newer   -> ['ne', 'w', 'e', 'r', '_']
wide    -> ['wi', 'd', 'e', '_']
```

"lowest" never appeared in the training text, yet it splits into `low` and `est_`, both learned from other words. That is the point of subwords: unseen words are built from seen parts.

**Break it on purpose.** Change `return max(pairs, key=lambda p: (pairs[p], p))` to `return min(pairs, key=lambda p: (pairs[p], p))` and run it again. These lines change:

```text
merges: e+r er+_ w+er_ o+wer_ l+ower_ d+e de+s des+t dest+_ i+dest_
lowest  -> ['l', 'o', 'w', 'e', 's', 't', '_']
newer   -> ['n', 'e', 'wer_']
wide    -> ['w', 'i', 'de', '_']
```

Merging the rarest pair first spends the vocabulary on pieces that almost never occur. Common words stay as long strings of characters. The frequency rule is what makes the vocabulary an efficient code for the text.

### Take it further

- Print the number of tokens needed to encode the training text after 0, 5, 10 and 20 merges.
- Give every piece an integer id and write `decode(ids)`. Check that decoding an encoding returns the original word.
- Real tokenisers start from the 256 possible bytes, not from characters, so any text in any language can be encoded. Change `train` to work on `text.encode("utf-8")`.
- Tokenise "Newest" with a capital N. What happens, and what does that tell you about how an LLM sees capitalisation and spelling?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
train(corpus, n_merges):
    words = each word split into characters
    repeat n_merges times:
        pair = the most frequent adjacent pair of symbols in words
        replace every occurrence of pair with one merged symbol
        record pair in the merge list

encode(text, merges):
    symbols = text split into characters
    for each pair in merges, in order:
        merge every adjacent occurrence of pair in symbols
    return symbols
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Byte-pair encoding: build a vocabulary by merging the most common pair, again and again."""
from collections import Counter

def most_common_pair(words: dict[tuple[str, ...], int]) -> tuple[str, str]:
    pairs: Counter[tuple[str, str]] = Counter()
    for symbols, count in words.items():
        for pair in zip(symbols, symbols[1:]):
            pairs[pair] += count
    return max(pairs, key=lambda p: (pairs[p], p))       # ties: alphabetical, for a stable answer

def merge(symbols: tuple[str, ...], pair: tuple[str, str]) -> tuple[str, ...]:
    out, i = [], 0
    while i < len(symbols):
        if symbols[i:i + 2] == pair:
            out.append(pair[0] + pair[1])
            i += 2
        else:
            out.append(symbols[i])
            i += 1
    return tuple(out)

def train(text: str, n_merges: int) -> list[tuple[str, str]]:
    # Start from characters. "_" marks the end of a word.
    words = Counter(tuple(w) + ("_",) for w in text.split())
    merges = []
    for _ in range(n_merges):
        pair = most_common_pair(words)
        merges.append(pair)
        words = Counter({merge(s, pair): c for s, c in words.items()})
    return merges

def encode(word: str, merges: list[tuple[str, str]]) -> list[str]:
    symbols = tuple(word) + ("_",)
    for pair in merges:                                   # replay the merges in the order learned
        symbols = merge(symbols, pair)
    return list(symbols)

def main() -> None:
    text = "low low low low low lower lower newest newest newest newest newest newest widest widest widest"
    merges = train(text, 10)
    print("merges:", " ".join(a + "+" + b for a, b in merges))
    for word in ("lowest", "newer", "wide"):
        print(f"{word:7s} -> {encode(word, merges)}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
merges: t+_ s+t_ e+st_ o+w l+ow w+est_ n+e ne+west_ low+_ w+i
lowest  -> ['low', 'est_']
newer   -> ['ne', 'w', 'e', 'r', '_']
wide    -> ['wi', 'd', 'e', '_']
```

The first merge, `t+_`, is the most common pair because "newest" and "widest" both end in "t" and together occur nine times. The next merges grow that ending into `est_`, so by merge 3 the suffix shared by "newest" and "widest" is one token. `low+_` makes "low" a whole word. Encoding then shows the payoff: "lowest" never appears in the corpus, yet it becomes just two known pieces, `low` and `est_`. "newer" and "wide" share less with the corpus, so they fall back to shorter pieces and single letters, but they can still be encoded.

## Where it shows up

- **Every LLM API:** pricing, rate limits and context windows are in tokens. `tiktoken` (OpenAI) and the Hugging Face `tokenizers` library are the common implementations.
- **Other modalities:** images become patch tokens, audio becomes codec tokens ([Multimodal Models](/ai/frontier/multimodal-models/)). "Everything is a token sequence" is the organising idea of multimodal models.

## Limits

- The tokenizer is frozen before training. A poor one handicaps the model permanently.
- Languages without spaces, and languages under-represented in the corpus, get split into more tokens per word: they cost more and work worse.
- Character-level tasks are awkward. Byte-level models without a tokenizer exist but pay in sequence length.

## Check yourself

<details class="check">
<summary>Why not use whole words as tokens?</summary>
<p>The vocabulary would be enormous and still miss new words, names and typos.</p>
</details>

<details class="check">
<summary>How does BPE handle a word it has never seen?</summary>
<p>It splits it into known subword pieces, down to single bytes if necessary.</p>
</details>

<details class="check">
<summary>Why do LLMs struggle to count the letters in "strawberry"?</summary>
<p>They see two or three tokens, not ten letters. The spelling is not directly visible.</p>
</details>

<details class="check">
<summary>You double the number of merges. What happens to vocabulary size and to sequence length?</summary>
<p>Vocabulary grows; sequences get shorter.</p>
</details>
