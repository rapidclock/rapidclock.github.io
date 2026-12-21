# Build it by hand: G4. Retrieval-augmented generation

Program: `code/g4_rag.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** The retrieval half of a RAG system, with no model and no libraries: index five documents, find the ones relevant to a question, and assemble the prompt a model would answer from.

**Before you start.** M1 (cosine similarity). Uses only Python's standard library.

## Build 1: The knowledge base

```python
DOCS = [
    "Refunds are issued within 14 days of a return request, to the original payment method.",
    "Standard shipping takes 3 to 5 business days. Express shipping takes 1 business day.",
    "To reset your password, open Settings, choose Security, then select Reset password.",
    "Our support team is available Monday to Friday, 9:00 to 17:00 CET.",
    "Gift cards cannot be refunded or exchanged for cash.",
]
```

Five passages a support assistant might need. A model has never seen your documents, and stuffing all of them into every prompt does not scale. So: fetch the few that matter, then let the model read them. That is **retrieval-augmented generation** (RAG).

## Build 2: Break text into words

```python
def tokens(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())
```

Lower-case and keep runs of letters and digits.

## Build 3: Turn text into vectors

To find relevant documents, represent each as a vector and compare vectors.

```python
def build_index(docs: list[str]) -> tuple[list[dict[str, float]], dict[str, float]]:
    """TF-IDF vectors: a word counts for more if few documents contain it."""
    doc_freq = Counter(word for d in docs for word in set(tokens(d)))
    idf = {w: math.log(len(docs) / n) + 1 for w, n in doc_freq.items()}
    return [embed(d, idf) for d in docs], idf

def embed(text: str, idf: dict[str, float]) -> dict[str, float]:
    counts = Counter(tokens(text))
    vec = {w: c * idf.get(w, 0.0) for w, c in counts.items()}
    norm = math.sqrt(sum(v * v for v in vec.values())) or 1.0
    return {w: v / norm for w, v in vec.items()}
```

This scheme is **TF-IDF**. A word's weight in a document is how often it occurs there (term frequency) times how rare it is across all documents (inverse document frequency). "the" appears everywhere and counts for little; "refunds" appears in one document and counts for a lot. The vector is stored as a dictionary holding only the words present, and scaled to length 1.

## Build 4: Compare

```python
def cosine(a: dict[str, float], b: dict[str, float]) -> float:
    return sum(v * b.get(w, 0.0) for w, v in a.items())
```

With both vectors at length 1, cosine similarity is the dot product over the words they share.

## Build 5: Retrieve

```python
def retrieve(question: str, k: int = 2) -> list[tuple[float, str]]:
    index, idf = build_index(DOCS)
    q = embed(question, idf)
    scored = sorted(((cosine(q, d), text) for d, text in zip(index, DOCS)), reverse=True)
    return [(score, text) for score, text in scored[:k] if score > 0]
```

Embed the question the same way, score every document, return the best `k` that share at least one word with it.

## Build 6: Build the prompt

```python
question = "How long do refunds take for gift cards?"
hits = retrieve(question)
for score, text in hits:
    print(f"{score:.2f}  {text}")

context = "\n".join(f"[{i + 1}] {text}" for i, (_, text) in enumerate(hits))
prompt = (f"Answer using only the sources below. Cite them like [1].\n\n"
          f"{context}\n\nQuestion: {question}\nAnswer:")
print("---")
print(prompt)
print("---")
```

The retrieved passages are numbered and placed in the prompt with an instruction to answer only from them and to cite them. This text is what the language model receives. Tying an answer to supplied sources is called **grounding**.

## Build 7: Where keyword matching fails

```python
# Same need, different words: keyword matching finds nothing.
print("hits for 'When do I get my money back?':", retrieve("When do I get my money back?"))
```

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
0.50  Gift cards cannot be refunded or exchanged for cash.
0.13  Refunds are issued within 14 days of a return request, to the original payment method.
---
Answer using only the sources below. Cite them like [1].

[1] Gift cards cannot be refunded or exchanged for cash.
[2] Refunds are issued within 14 days of a return request, to the original payment method.

Question: How long do refunds take for gift cards?
Answer:
---
hits for 'When do I get my money back?': []
```

The gift-card passage should rank first and the refunds passage second. The last line should be an empty list: "money back" means "refund", and the two share no word.

**Break it on purpose.** Change `def retrieve(question: str, k: int = 2) -> list[tuple[float, str]]:` to `def retrieve(question: str, k: int = 1) -> list[tuple[float, str]]:` and run it again. These lines change:

```text
---
Answer using only the sources below. Cite them like [1].

[1] Gift cards cannot be refunded or exchanged for cash.

Question: How long do refunds take for gift cards?
```

The question needs two facts: that gift cards cannot be refunded, and how long refunds take. With `k = 1` only the first passage reaches the prompt, so the model has no source for the second fact and can only guess or decline. How many passages to retrieve is a real design choice: too few and the answer is missing, too many and the prompt fills with distractions.

## Take it further

- Replace TF-IDF with dense embeddings: reuse N5's method on a larger corpus, or call an embedding model, and check whether "money back" now finds the refunds passage.
- Split longer documents into overlapping **chunks** of a few sentences and retrieve chunks, not documents.
- Combine keyword and embedding scores (**hybrid search**) and compare with either alone.
- Build a small test set of questions with the passage that should be found, and measure how often it is in the top 2. Retrieval quality is measurable separately from the model.
