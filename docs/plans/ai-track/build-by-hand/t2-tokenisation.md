# Build it by hand: T2. Tokenisation

Program: `code/t2_bpe.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A byte-pair encoding tokeniser: it learns a vocabulary of word pieces from text and uses it to split words it has never seen.

## Build 1: Find the most common pair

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

## Build 2: Merge a pair everywhere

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

## Build 3: Train: repeat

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

## Build 4: Encode new words

```python
def encode(word: str, merges: list[tuple[str, str]]) -> list[str]:
    symbols = tuple(word) + ("_",)
    for pair in merges:                                   # replay the merges in the order learned
        symbols = merge(symbols, pair)
    return list(symbols)
```

To tokenise any word, split it into characters and replay the merges in the order they were learned. The pieces that result are called **subwords**.

## Build 5: Run it

```python
def main() -> None:
    text = "low low low low low lower lower newest newest newest newest newest newest widest widest widest"
    merges = train(text, 10)
    print("merges:", " ".join(a + "+" + b for a, b in merges))
    for word in ("lowest", "newer", "wide"):
        print(f"{word:7s} -> {encode(word, merges)}")
```

## Check it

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

## Take it further

- Print the number of tokens needed to encode the training text after 0, 5, 10 and 20 merges.
- Give every piece an integer id and write `decode(ids)`. Check that decoding an encoding returns the original word.
- Real tokenisers start from the 256 possible bytes, not from characters, so any text in any language can be encoded. Change `train` to work on `text.encode("utf-8")`.
- Tokenise "Newest" with a capital N. What happens, and what does that tell you about how an LLM sees capitalisation and spelling?
