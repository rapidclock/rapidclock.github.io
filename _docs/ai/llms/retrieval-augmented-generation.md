---
title: "Retrieval-Augmented Generation"
description: "A model knows only what was in its training data. Retrieval-augmented generation hands it the relevant documents at question time, like an open-book exam. Build the pipeline and learn where it breaks."
level: Intermediate
time: 20 min
prereqs:
  - /ai/llms/gpt-1-2-3/
  - /ai/neural-networks/embeddings/
next:
  - /ai/llms/tools-and-agents/
papers:
  - lewis-2020
---

## The problem

Ask a model about your company's refund policy, last night's incident, or anything after its training cut-off. It either says it does not know or, worse, invents a plausible answer. Retraining for every new document is absurd. The model can read, though: if the right paragraph were in the prompt, it would answer correctly.

## Building the idea

### Step 1: Open-book, not closed-book

Before asking the model, *search* your documents for passages relevant to the question, paste the best few into the prompt, and instruct the model to answer from them and cite them. Three steps: retrieve, augment, generate.

### Step 2: Prepare the library (once)

Split documents into **chunks** of a few hundred tokens. Compute an **embedding** for each chunk ([Embeddings](/ai/neural-networks/embeddings/); here from a dedicated embedding model, usually a BERT-style encoder trained so that questions land near the passages that answer them). Store the vectors in an index.

### Step 3: Retrieve (per question)

Embed the question with the same model. Find the chunks whose vectors have the highest cosine similarity ([Vectors and Matrices](/ai/math/vectors-and-matrices/)) to it.

### Step 4: Why embeddings and not keywords

The program uses keyword matching (TF-IDF) because it fits in thirty lines, and it shows the weakness at once: "How long do refunds take for gift cards?" finds the right passages, but "When do I get my money back?" finds nothing, because it shares no words with "refunds are issued". A learned embedding places the two near each other. In practice the best systems are **hybrid**: keyword search (exact names, codes, rare terms) combined with embedding search (meaning), followed by a **reranker**, a model that reads each candidate together with the question and reorders them.

### Step 5: Searching millions of vectors

Comparing the query with every chunk is too slow at scale. **Approximate nearest-neighbour** indexes trade a little accuracy for large speed-ups: HNSW builds a graph you can walk towards the query (it is a skip list, generalised to many dimensions), and IVF clusters the vectors with k-means ([Clustering and PCA](/ai/ml/clustering-and-pca/)) and searches only the nearest clusters.

### Step 6: Assemble the prompt

Instructions, then the retrieved passages with labels, then the question. Ask for citations by label, and tell the model what to do when the passages do not contain the answer. The program prints such a prompt.

### Step 7: Where it goes wrong

Usually in retrieval, not generation. The right passage was never retrieved (bad chunking, vocabulary mismatch, the answer needs two documents combined). Or it was retrieved along with distracting ones. Or it was retrieved and the model ignored it in favour of what it "remembers". Evaluate the two halves separately: did the right passage come back, and given the right passage, was the answer right?

### Step 8: Retrieval as a tool

Context windows of a million tokens tempt you to paste everything. It works for a book; it is slow, costly and less accurate for a library, and it does nothing for freshness. The current pattern is to give the model a *search tool* and let it decide what to look up, read the results, and search again if needed. That is an agent (next page) whose tools happen to be retrieval.

## The paper

{% include paper.html id="lewis-2020" %}

**The problem they had.** Knowledge inside a model's weights cannot be inspected, updated or attributed.

**The idea.** Pair a generator with a retriever over a dense index of Wikipedia, and train them together so the generator conditions on retrieved passages. They named the pattern.

**What to read.** Sections 1 and 2, and figure 1.

**What it changed.** "RAG" became the standard architecture for question-answering over private or changing data. Modern systems rarely train the two parts jointly; they connect a retriever and an LLM through the prompt.

## Try it yourself

{% include viz.html type="rag-pipeline" %}

Twenty chunks of a small help centre sit on a map where chunks about the same thing are close together; in a real system each would be a vector from an embedding model, and this hand-made map stands in for one. Each frame is one step: score the chunks against the question, take the top k, build the prompt, and answer from it. Keyword retrieval is the program's TF-IDF. The answers are written in advance for whatever was retrieved; no model is called.

1. Ask "When do I get my money back?" with each retrieval method. Keyword search finds nothing, because no chunk uses the words "money" or "back"; embedding and hybrid retrieval find the refunds chunk by meaning.
2. Ask whether the shop is open on Saturday, with keyword retrieval, and raise k from 2 to 4. An outdated policy enters the prompt and the answer has to report a contradiction. More context is not free.
3. Ask the two-part returns question with small chunks and k = 2: the answer covers only half of it. Switch to large chunks: each retrieved passage now carries two sentences, and both halves arrive.

## Getting the data ready

In a RAG system the data preparation is most of the system.

- **Extract clean text** from each source (PDF, web page, wiki) and remove copies, as in [Data for Language Models](/ai/llms/training-data/).
- **Cut documents into passages.** A passage of a few sentences to a few paragraphs is called a **chunk**. Too large and the passage is mostly irrelevant; too small and it loses the context that makes it mean something. Overlap neighbouring chunks a little so that no sentence is cut off from its neighbours.
- **Keep where each chunk came from.** Store the source, the section title and the date beside it, so answers can cite and so stale material can be filtered out.
- **Embed and index** the chunks with the same embedding model that will embed the questions.
- **Keep it fresh.** When a document changes, its chunks are re-embedded. Decide how that is triggered before launch.
- **Write a test set** of real questions with the passage that answers each. Retrieval can then be measured by itself.

## Build it by hand

**What you will have at the end.** The retrieval half of a RAG system, with no model and no libraries: index five documents, find the ones relevant to a question, and assemble the prompt a model would answer from.

**Before you start.** [Vectors and Matrices](/ai/math/vectors-and-matrices/) (cosine similarity). Uses only Python's standard library.

### Build 1: The knowledge base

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

### Build 2: Break text into words

```python
def tokens(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())
```

Lower-case and keep runs of letters and digits.

### Build 3: Turn text into vectors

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

### Build 4: Compare

```python
def cosine(a: dict[str, float], b: dict[str, float]) -> float:
    return sum(v * b.get(w, 0.0) for w, v in a.items())
```

With both vectors at length 1, cosine similarity is the dot product over the words they share.

### Build 5: Retrieve

```python
def retrieve(question: str, k: int = 2) -> list[tuple[float, str]]:
    index, idf = build_index(DOCS)
    q = embed(question, idf)
    scored = sorted(((cosine(q, d), text) for d, text in zip(index, DOCS)), reverse=True)
    return [(score, text) for score, text in scored[:k] if score > 0]
```

Embed the question the same way, score every document, return the best `k` that share at least one word with it.

### Build 6: Build the prompt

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

### Build 7: Where keyword matching fails

```python
# Same need, different words: keyword matching finds nothing.
print("hits for 'When do I get my money back?':", retrieve("When do I get my money back?"))
```

### Check it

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

### Take it further

- Replace TF-IDF with dense embeddings: reuse [Embeddings](/ai/neural-networks/embeddings/)'s method on a larger corpus, or call an embedding model, and check whether "money back" now finds the refunds passage.
- Split longer documents into overlapping **chunks** of a few sentences and retrieve chunks, not documents.
- Combine keyword and embedding scores (**hybrid search**) and compare with either alone.
- Build a small test set of questions with the passage that should be found, and measure how often it is in the top 2. Retrieval quality is measurable separately from the model.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
# once
for each document:
    for each chunk of the document:
        index.add(embed(chunk), chunk)

# per question
answer(question):
    candidates = index.nearest(embed(question), k = 20)
    best = rerank(question, candidates)[:5]
    prompt = instructions + labelled(best) + question
    return llm(prompt)                     # with citations to the labels
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Retrieval-augmented generation without the model: embed, retrieve, build the prompt."""
import math
import re
from collections import Counter

DOCS = [
    "Refunds are issued within 14 days of a return request, to the original payment method.",
    "Standard shipping takes 3 to 5 business days. Express shipping takes 1 business day.",
    "To reset your password, open Settings, choose Security, then select Reset password.",
    "Our support team is available Monday to Friday, 9:00 to 17:00 CET.",
    "Gift cards cannot be refunded or exchanged for cash.",
]

def tokens(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())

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

def cosine(a: dict[str, float], b: dict[str, float]) -> float:
    return sum(v * b.get(w, 0.0) for w, v in a.items())

def retrieve(question: str, k: int = 2) -> list[tuple[float, str]]:
    index, idf = build_index(DOCS)
    q = embed(question, idf)
    scored = sorted(((cosine(q, d), text) for d, text in zip(index, DOCS)), reverse=True)
    return [(score, text) for score, text in scored[:k] if score > 0]

def main() -> None:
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

    # Same need, different words: keyword matching finds nothing.
    print("hits for 'When do I get my money back?':", retrieve("When do I get my money back?"))

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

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

The question shares "refunds" with the refunds document and "gift cards" with the gift-card document. "Gift" and "cards" are rarer in the collection than "refunds", so TF-IDF ranks the gift-card document first (0.50) and the refunds one second (0.13). The prompt is just those two passages, numbered so the answer can cite them, plus the question. The last line is the classic failure: "When do I get my money back?" shares no word with any document, so keyword retrieval returns nothing at all, even though the refunds document is exactly the answer.

## Where it shows up

- **Enterprise assistants** over wikis, tickets and contracts; **customer support bots**; **code assistants** retrieving from the repository.
- **Search products** that answer with citations (Perplexity, Google's AI answers, ChatGPT search).
- **Vector stores:** pgvector, FAISS, Qdrant, Pinecone, Elasticsearch and OpenSearch (hybrid).

## Limits

- Garbage in: stale, duplicated or contradictory documents produce confident, cited, wrong answers.
- Questions that need the whole corpus ("what are the main themes?") or multi-step lookups do not fit retrieve-once.
- Retrieved text is untrusted input and a vector for prompt injection ([Tools and Agents](/ai/llms/tools-and-agents/)).
- Access control must be enforced at retrieval time, per user.

## Check yourself

<details class="check">
<summary>Why does keyword search fail on "When do I get my money back?"</summary>
<p>It shares no words with the passage about refunds; keyword methods match strings, not meaning.</p>
</details>

<details class="check">
<summary>An answer is wrong. What two things do you check, in what order?</summary>
<p>First whether the passage containing the answer was retrieved; then, if it was, whether the model used it correctly.</p>
</details>

<details class="check">
<summary>What does a reranker do that the embedding search did not?</summary>
<p>It reads the question and each candidate passage together, which is slower and more accurate than comparing two independently computed vectors.</p>
</details>

<details class="check">
<summary>Why not put the entire knowledge base in a million-token context?</summary>
<p>Cost and latency scale with context length, accuracy drops as irrelevant text grows, and most knowledge bases are far larger than any context window.</p>
</details>
