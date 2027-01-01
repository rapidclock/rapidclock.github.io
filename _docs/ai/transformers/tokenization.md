---
title: "Tokenization"
description: "Models read numbers, not text. Tokenization decides how text is cut into pieces, and byte-pair encoding, the method behind GPT, finds the useful pieces between single letters and whole words."
level: Beginner
time: 18 min
prereqs:
  - /ai/transformers/language-models/
next:
  - /ai/transformers/build-a-gpt/
papers:
  - sennrich-2016
---

## The problem

"Predict the next token" needs a fixed list of possible tokens, decided before training. A model's last layer has exactly one output per entry in that list. So: what should the entries be?

**Whole words** is the obvious answer, and it fails in two ways. English alone has well over a million word forms once you count names, plurals, tenses and typos, and each needs its own row of weights. And the list is closed: a word coined after training ("rizz"), a product name, or a misspelling has no entry at all, so the model literally cannot read or write it.

**Single characters** fixes both. A hundred or so entries cover English text, and no word is ever unknown. But a sentence becomes five or six times longer, which costs compute at every layer, and the model must spend capacity learning that `t`, `h`, `e` together mean something before it can learn anything about language.

You want the short sequences of words *and* the safety of characters, which can spell anything. That is what tokenization solves.

## Building the idea

### Step 1: Aim for the middle

The target: common words are one token each. Rare words break into a few reusable pieces, such as "unhappiness" into "un", "happi", "ness". Anything truly strange falls back to single characters.

Then the vocabulary stays small (tens of thousands of entries), nothing is ever unknown, and related words share pieces, so what the model learns about "happy" helps with "unhappiness".

The question is how to choose the pieces. Nobody writes the list by hand. The data chooses.

### Step 2: Let frequency choose: byte-pair encoding

**Byte-pair encoding**, BPE, builds the vocabulary with one rule applied over and over:

1. Start with every character as its own token.
2. Count every pair of adjacent tokens inside the words of the training text. A pair never crosses from one word to the next.
3. Merge the most frequent pair into one new token.
4. Go back to 2, until the vocabulary is as large as you want.

Follow it on the program's corpus: "low" five times, "lower" twice, "newest" six times, "widest" three times. Each word ends with `_` so the model can tell the end of a word from its middle.

Count the pairs. `e s` occurs 9 times (six in "newest", three in "widest"). So do `s t` and `t _`. Nothing else beats 9, so the program takes the pair that comes last in the alphabet and merges `t _` into the single token `t_`. Count again, merge again:

```text
merges: t+_ s+t_ e+st_ o+w l+ow w+est_ n+e ne+west_ low+_ w+i
```

The first three merges assemble `est_`, the ending shared by "newest" and "widest". The next two assemble `low`. Nobody told the algorithm that "est" is a suffix or that "low" is a word. Frequent strings simply get glued together first.

### Step 3: Encode text you have never seen

To tokenize new text, split it into characters and replay the merges, in the order they were learned.

```text
lowest  -> ['low', 'est_']
newer   -> ['ne', 'w', 'e', 'r', '_']
wide    -> ['wi', 'd', 'e', '_']
```

"lowest" was never in the corpus, and it comes out as two meaningful pieces, each learned from other words. "newer" has no learned ending, so it falls back mostly to characters. It still encodes. That fallback is the guarantee: as long as every character has an entry, there is no such thing as an unknown word. A character that the training text never contained, such as the "q" in "qzx", has no entry here. Step 5 closes that hole.

### Step 4: The model sees only numbers

Each token in the final vocabulary gets an integer id. From here on the text is gone. The model's embedding table ([Embeddings](/ai/neural-networks/embeddings/)) has one row per id, and its output is one score per id.

GPT-2 used 50,257 tokens. Recent models use about 130,000 to 260,000. The number is a trade: a bigger vocabulary gives shorter sequences but a larger embedding table and rarer, less-trained tokens.

### Step 5: Real tokenizers start from bytes

The toy starts from characters. Most real tokenizers start from the 256 possible byte values, and others fall back on them when a character is missing. Every piece of text in every language, emoji included, is already a sequence of bytes, so a byte-level tokenizer can represent anything without a single special case.

Two practical details follow. A space is usually attached to the front of the word after it, so `" cat"` and `"cat"` are different tokens with different ids. And text in a language that was rare in the tokenizer's training data breaks into many more tokens per word, which makes it slower and more expensive to process.

### Step 6: Why you should care as a user

**Cost and limits are counted in tokens.** In English, one token is about three quarters of a word.

**Models never see letters.** "strawberry" may arrive as a single id, or as three. Nothing in those ids says how many r's the word has. A model can only answer if it has memorised the spelling of each token, which is why letter-counting and string-reversal are oddly hard for systems that write essays.

**Numbers are cut with no regard for place value.** GPT-2 turns "1234567" into "123", "45", "67". Newer tokenizers follow a fixed rule. GPT-5, Llama 3 and DeepSeek take three digits at a time from the left: "123", "456", "7". Qwen and Gemma make every digit a token. That is one reason arithmetic on long numbers is unreliable without a tool.

## What people get wrong

- **"A token is a word."** Sometimes. It may also be a piece of a word, a word with its leading space, a punctuation mark, or a single byte.
- **"The tokenizer understands word structure."** It counts. Pieces like "est" and "ing" emerge because they are frequent, and so do meaningless fragments that happen to be frequent.
- **"The tokenizer is part of the neural network."** It is a separate, fixed program, built before training and never updated by it. Change the tokenizer and the model reads nonsense, because its embeddings belong to the old ids.
- **"Unknown words are a problem."** Not since tokenizers can fall back on bytes. Any string encodes.
- **"The same text always costs the same."** Different models use different tokenizers. The same paragraph can differ in token count by a large factor, especially outside English.
- **"Spaces and capital letters do not matter."** "Hello", " hello" and "HELLO" are different token sequences. The model has to learn that they are related.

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
from collections import Counter

def most_common_pair(words: dict[tuple[str, ...], int]) -> tuple[str, str]:
    pairs: Counter[tuple[str, str]] = Counter()
    for symbols, count in words.items():
        for pair in zip(symbols, symbols[1:]):
            pairs[pair] += count
    return max(pairs, key=lambda p: (pairs[p], p))       # ties: the last in the alphabet, for a stable answer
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

- Print the number of tokens needed to encode the training text after 0, 5, 10 and 15 merges. Then ask for 16. (95, 54, 28 and 16. After 15 merges each of the 16 words is a single token. No pair is left, `max` gets an empty table, and the program stops with a `ValueError`.)
- Give every piece an integer id and write `decode(ids)`. Check that decoding an encoding returns the original word. (11 characters and 10 merges make 21 ids. "lowest" comes back as "lowest_", with its end mark. "qzx" has no ids.)
- Real tokenisers start from the 256 possible bytes, not from characters, so any text in any language can be encoded. Change `train` and `encode` to work on `text.encode("utf-8")`. (Reading a `bytes` object gives whole numbers, and adding two numbers joins nothing. Turn each one into a piece with `bytes([b])`, and write the end mark as `b"_"`. The ten merges stay the same, because each of these letters is one byte. "é" takes two.)
- Tokenise "Newest" with a capital N. What happens, and what does that tell you about how an LLM sees capitalisation and spelling? (`['N', 'e', 'west_']`, where "newest" is the single token `newest_`. "N" and "n" are two symbols with nothing in common, and this vocabulary has no entry for "N".)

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
    return max(pairs, key=lambda p: (pairs[p], p))       # ties: the last in the alphabet, for a stable answer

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

The first merge, `t+_`, is one of the three most common pairs, because "newest" and "widest" both end in "t" and together occur nine times. The next merges grow that ending into `est_`, so by merge 3 the suffix shared by "newest" and "widest" is one token. `low+_` makes "low" a whole word. Encoding then shows the payoff: "lowest" never appears in the corpus, yet it becomes just two known pieces, `low` and `est_`. "newer" and "wide" share less with the corpus, so they fall back to shorter pieces and single letters, but they can still be encoded.

## Where it shows up

- **Every LLM API:** pricing, rate limits and context windows are in tokens. `tiktoken` (OpenAI) and the Hugging Face `tokenizers` library are the common implementations.
- **Other modalities:** images become patch tokens, audio becomes codec tokens ([Vision Transformers](/ai/images/vision-transformers/), [Speech and Sound](/ai/multimodal/speech-and-sound/)). "Everything is a token sequence" is the organising idea of multimodal models.

## The paper

{% include paper.html id="sennrich-2016" %}

## Limits

- The tokenizer is frozen before training. A poor one handicaps the model permanently.
- Languages under-represented in the corpus get split into more tokens for the same text: they cost more and work worse. In Hindi, the Universal Declaration of Human Rights takes 5.6 times as many tokens as in English with the tokenizer of GPT-4, and 1.7 times with that of GPT-5.
- Character-level tasks are awkward. Byte-level models without a tokenizer exist but pay in sequence length.

## Check yourself

<details class="check">
<summary>Why not use whole words as tokens?</summary>
<p>The vocabulary would be enormous, most of its entries would be seen too rarely to learn, and any word not on the list (a new name, a typo) could not be represented at all.</p>
</details>

<details class="check">
<summary>Why not use single characters?</summary>
<p>No word is ever unknown, but sequences become several times longer, which costs compute at every layer, and the model must learn spelling before it can learn meaning.</p>
</details>

<details class="check">
<summary>How does BPE handle a word it has never seen?</summary>
<p>It splits the word into characters and replays the learned merges. Familiar parts become familiar tokens, as "lowest" became <code>low</code> and <code>est_</code>, and unfamiliar parts stay as characters.</p>
</details>

<details class="check">
<summary>Why do LLMs struggle to count the letters in "strawberry"?</summary>
<p>They receive a few token ids, not letters. Nothing in an id reveals the characters inside it, so the model can only answer from memorised spellings.</p>
</details>

<details class="check">
<summary>You double the number of merges. What happens to vocabulary size and to sequence length?</summary>
<p>The vocabulary grows by one token per merge. Sequences get shorter, because more strings are covered by a single token. The cost is a larger embedding table and more tokens that are each seen rarely.</p>
</details>

<details class="check">
<summary>You fine-tune a model and decide to swap in a better tokenizer. What goes wrong?</summary>
<p>Every id now means something different. The embedding rows and output weights were learned for the old ids, so the model's knowledge no longer lines up with its input. The tokenizer is fixed for the life of a model.</p>
</details>
