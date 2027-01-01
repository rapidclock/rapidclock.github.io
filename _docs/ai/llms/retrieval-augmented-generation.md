---
title: "Retrieval-Augmented Generation"
description: "A model knows only what was in its training data. Retrieval-augmented generation hands it the right documents at question time, like an open-book exam. Build keyword search, watch it miss a reworded question, fix it with embeddings, and learn where the pipeline really breaks."
level: Intermediate
time: 24 min
prereqs:
  - /ai/llms/gpt-1-2-3/
  - /ai/neural-networks/embeddings/
next:
  - /ai/llms/tools-and-agents/
papers:
  - lewis-2020
---

## The problem

Ask a model about your company's refund policy, last night's outage, or anything that happened after its training ended. It has never seen the answer. It either says so or, worse, produces something plausible and wrong.

Retraining the model whenever a document changes is absurd. But notice what the model *can* do. It can read. If the paragraph containing the answer were sitting in the prompt, it would answer correctly and could point to where the answer came from.

So the problem is not the model's knowledge. It is getting the right paragraph, out of thousands, into the prompt.

## Building the idea

### Step 1: Open book, not closed book

Before asking the model, **search** your documents for passages relevant to the question. Paste the best few into the prompt. Tell the model to answer from them and cite them. Retrieve, augment, generate: **RAG**.

The model's job shrinks from "know the answer" to "read these and answer", which it is far more reliable at. Tying an answer to sources it can be checked against is called **grounding**. Everything now depends on the search.

### Step 2: Prepare the library

This happens once, ahead of time. Split each document into **chunks**, passages of a few sentences to a few paragraphs. A whole document is too much to paste and mostly irrelevant. A chunk is the unit that gets searched and retrieved.

The program's library is five chunks from a shop's help pages: refunds, shipping, passwords, support hours, gift cards.

### Step 3: The obvious search: matching words

Score each chunk by the words it shares with the question. Not all words are equal. "The" is in every chunk and says nothing, while "refunds" is in one and says a lot. So weight each word by how rare it is across the library. That scheme is called **TF-IDF**.

Ask "How long do refunds take for gift cards?":

```text
  keyword  : 0.58 Gift cards cannot be refunded or excha...; 0.08 Refunds are issued within 14 days of a...
```

Both useful chunks come back, the gift-card one first. Keyword search is fast, simple and good. Many production systems are built on it.

### Step 4: Where matching words fails

Now ask the same thing the way a customer would: "When do I get my money back?"

```text
  keyword  : nothing found
```

The answer is in the library: "Refunds are issued within 14 days". But the question says "money back" and the chunk says "refunds". They share no words, so they score zero. Keyword search matches strings. People ask about meaning, in their own words.

### Step 5: Search by meaning

[Embeddings](/ai/neural-networks/embeddings/) showed how to turn a word into a vector so that words used in similar ways land near each other. Do that for whole passages and "money back" lands near "refunds", although the strings differ.

Where does that knowledge come from? Not from your five chunks. It comes from other text in which those words keep the same company. The program learns its word vectors from the library plus nine ordinary sentences, such as "Refunds mean you get your money back." None of them answers the question. They only show how the words are used. Then:

```text
  embedding: 0.79 Refunds are issued within 14 days of a...
```

A real system uses an **embedding model**: a network, usually a BERT-style encoder ([GPT-1, GPT-2, GPT-3](/ai/llms/gpt-1-2-3/)), trained on hundreds of millions of question-and-passage pairs so that a question lands next to the passages that answer it. You embed every chunk once and store the vectors. At question time you embed the question with the same model and take the chunks whose vectors are closest.

### Step 6: Why the best systems use both

Embeddings have the opposite blind spot. Ask about error code `E-4012` or product `XJ-200` and an embedding model has nothing to go on. A rare identifier has no "meaning" it learned, and its vector lands somewhere vague. Keyword search finds it instantly.

So production systems are **hybrid**: run both searches and merge the results. Many add a **reranker**, a model that reads the question and one candidate passage *together* and scores the pair. That is more accurate than comparing two vectors that were computed without sight of each other, and far slower, so it is used only to reorder the top few dozen candidates.

### Step 7: Searching millions of vectors

Comparing the question with every chunk is fine for five chunks and too slow for fifty million. **Approximate nearest-neighbour** indexes give up a little accuracy for a very large speed-up.

- **IVF** sorts the library onto shelves. Chunks are clustered with k-means ([Clustering and PCA](/ai/ml/clustering-and-pca/)), and a search looks only at the few clusters nearest the question.
- **HNSW** links every chunk to its neighbours, with a few long-range links on top, like motorways above local roads. A search starts on the motorways, keeps moving to whichever neighbour is closer to the question, and changes to the smaller roads when it gets no closer.

### Step 8: Assemble the prompt

Instructions, then the retrieved passages with labels, then the question:

```text
Answer using only the sources below. Cite them like [1]. If they do not contain the answer, say so.

[1] Refunds are issued within 14 days of a return request, to the original payment method.

Question: When do I get my money back?
Answer:
```

Two phrases do a lot of work. "Cite them" lets a reader check the answer. "If they do not contain the answer, say so" gives the model a way out other than inventing something.

### Step 9: Where it goes wrong

Often in the search, before the model has read a word. How often depends on the library. [One study](https://arxiv.org/abs/2510.13975) ran the same system on two collections. In one, two thirds of the wrong answers came from cutting, searching and ranking. In the other it was only a quarter: the right passage was there and the model made a mistake with it. There are three distinct failures.

1. **The right passage never came back.** The vocabulary did not match, the chunk was cut in the wrong place, or the answer needs two documents combined.
2. **It came back among distractions.** An outdated policy was retrieved beside the current one, and the model has to guess which to believe.
3. **It came back and was ignored.** The model answered from what it "remembers" instead.

Evaluate the two halves separately. First: for a set of test questions, did the right passage come back? Then: given the right passage, was the answer right? Without that split you will spend a week rewording a prompt to fix a search problem.

### Step 10: Retrieval as a tool

A million-token context window tempts you to skip all this and paste everything. For one book that works. For a library it is slow and costly on every request, accuracy falls as irrelevant text piles up, and it does nothing for documents that changed this morning.

The current pattern goes the other way. Give the model a *search tool* and let it decide what to look up, read the results, and search again if they were not enough. That is an agent whose tools happen to be retrieval, and it is the subject of the next page.

## What people get wrong

- **"RAG stops the model making things up."** It gives the model something true to read. The model can still misread it, and if the retrieved text is stale or wrong you get a confident, cited, wrong answer.
- **"The model learns from the documents it retrieves."** Nothing is learned. The passages are in one prompt and gone after it.
- **"Embedding search understands meaning, so keyword search is obsolete."** Embeddings miss exact names, codes and rare terms, which are often what users search for. Use both.
- **"The answer was wrong, so the prompt needs work."** Check retrieval first. If the right passage was not in the prompt, no wording will help.
- **"A vector database is a RAG system."** The index is the easy part. Chunking, freshness, access control and a test set of real questions are the system.
- **"Long context windows make retrieval unnecessary."** They make it cheaper to be sloppy for small collections. Cost, speed, accuracy and freshness still favour sending only what matters.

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

You will build a tiny help-centre library, search it by keywords, see a reworded question find nothing, learn word vectors from a little extra text so that the same question finds the right passage, and assemble the prompt. About 80 lines, with NumPy for one step.

You need [Embeddings](/ai/neural-networks/embeddings/) and [Vectors](/ai/math/vectors/).

### Build 1: The library, and some other text

```python
DOCS = [
    "Refunds are issued within 14 days of a return request, to the original payment method.",
    "Standard shipping takes 3 to 5 business days. Express shipping takes 1 business day.",
    "To reset your password, open Settings, choose Security, then select Reset password.",
    "Our support team is available Monday to Friday, 9:00 to 17:00 CET.",
    "Gift cards cannot be refunded or exchanged for cash.",
]
BACKGROUND = [                      # other text, as an embedding model would have read: no answers, just usage
    "Refunds mean you get your money back.",
    "She asked when she would get her money back, and was told refunds take two weeks.",
    "Money is paid back to your card when refunds are approved.",
    "Your order will arrive after shipping. Delivery takes a few days.",
    "When will my parcel arrive? Delivery and shipping times vary.",
    "I forgot my password and cannot log in to my account.",
    "Log in again after you reset the password.",
    "Is anyone there to help? Call the support team.",
    "The support team can help you on weekdays.",
]
STOP = set("a an the to of or and is are be was do i my me you your she her we our it for in on at after then "
           "when will would can cannot how long get take takes there".split())   # too common to mean anything

def tokens(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP]
```

`DOCS` is what will be searched. `BACKGROUND` is never searched and never shown to the model. It stands for the text an embedding model was trained on: it is there only so the program can learn which words go together. `tokens` lower-cases, splits into words and drops a few that are too common to help.

### Build 2: Keyword vectors

```python
def idf_weights(texts: list[str]) -> dict[str, float]:
    """A word counts for more if few texts contain it."""
    doc_freq = Counter(word for t in texts for word in set(tokens(t)))
    return {w: math.log(len(texts) / n) + 1 for w, n in doc_freq.items()}

def keyword_vector(text: str, idf: dict[str, float]) -> dict[str, float]:
    """TF-IDF: one number per word that appears in the text."""
    vec = {w: c * idf.get(w, 0.0) for w, c in Counter(tokens(text)).items()}
    norm = math.sqrt(sum(v * v for v in vec.values())) or 1.0
    return {w: v / norm for w, v in vec.items()}

def keyword_score(a: dict[str, float], b: dict[str, float]) -> float:
    return sum(v * b.get(w, 0.0) for w, v in a.items())
```

`idf_weights` gives each word a weight that is large if few texts contain it. `keyword_vector` turns a text into a sparse vector, one number per word it contains, scaled to length 1. `keyword_score` is the dot product: it is non-zero only when the two texts share a word.

### Build 3: Vectors that carry meaning

```python
def learn_word_vectors(texts: list[str], idf: dict[str, float], size: int = 5) -> dict[str, np.ndarray]:
    """Words used in the same texts get similar vectors (a small stand-in for an embedding model)."""
    words = sorted(idf)
    table = np.array([[keyword_vector(t, idf).get(w, 0.0) for t in texts] for w in words])
    u, s, _ = np.linalg.svd(table, full_matrices=False)
    return {w: u[i, :size] * s[:size] for i, w in enumerate(words)}

def embed(text: str, vectors: dict[str, np.ndarray], idf: dict[str, float]) -> np.ndarray:
    """A text's embedding: the weighted sum of its words' vectors, scaled to length 1."""
    zero = np.zeros_like(next(iter(vectors.values())))   # all that is left of a text without a known word
    total = sum((idf[w] * vectors[w] for w in tokens(text) if w in vectors), zero)
    return total / max(np.linalg.norm(total), 1e-9)      # 1e-9: never blow up a vector that is only rounding error
```

`table` has one row per word and one column per text, saying how much each word matters in each text. Two words that appear in the same texts have similar rows. The singular value decomposition ([Clustering and PCA](/ai/ml/clustering-and-pca/)) squeezes each row down to 5 numbers while keeping that similarity, so "money", "back" and "refunds" get nearby vectors.

`embed` adds up the vectors of a text's words, weighted by rarity, and scales to length 1. Now two texts can be close without sharing a single word. A question without one known word keeps the zero vector. It is close to nothing, so nothing is found.

### Build 4: Retrieve

```python
def retrieve(question: str, method: str, k: int = 2) -> list[tuple[float, str]]:
    idf = idf_weights(DOCS + BACKGROUND)
    if method == "keyword":
        q = keyword_vector(question, idf)
        scores = [keyword_score(q, keyword_vector(d, idf)) for d in DOCS]
    else:
        vectors = learn_word_vectors(DOCS + BACKGROUND, idf)
        q = embed(question, vectors, idf)
        scores = [float(q @ embed(d, vectors, idf)) for d in DOCS]
    ranked = sorted(zip(scores, DOCS), reverse=True)
    return [(score, text) for score, text in ranked[:k] if score > 0.05]
```

Score every chunk against the question, by either method, sort, and keep the best `k` that score above a small threshold.

### Build 5: Build the prompt

```python
def build_prompt(question: str, hits: list[tuple[float, str]]) -> str:
    context = "\n".join(f"[{i + 1}] {text}" for i, (_, text) in enumerate(hits))
    return (f"Answer using only the sources below. Cite them like [1]. "
            f"If they do not contain the answer, say so.\n\n{context}\n\nQuestion: {question}\nAnswer:")
```

### Build 6: Ask two questions, two ways

```python
for question in ("How long do refunds take for gift cards?", "When do I get my money back?"):
    print(question)
    for method in ("keyword", "embedding"):
        hits = retrieve(question, method)
        print(f"  {method:9s}:", "; ".join(f"{s:.2f} {t[:38]}..." for s, t in hits) or "nothing found")
print("---")
question = "When do I get my money back?"
print(build_prompt(question, retrieve(question, "embedding")))
```

### Check it

Run the complete program (it is under "In code"). It prints:

```text
How long do refunds take for gift cards?
  keyword  : 0.58 Gift cards cannot be refunded or excha...; 0.08 Refunds are issued within 14 days of a...
  embedding: 0.93 Gift cards cannot be refunded or excha...; 0.31 Refunds are issued within 14 days of a...
When do I get my money back?
  keyword  : nothing found
  embedding: 0.79 Refunds are issued within 14 days of a...
---
Answer using only the sources below. Cite them like [1]. If they do not contain the answer, say so.

[1] Refunds are issued within 14 days of a return request, to the original payment method.

Question: When do I get my money back?
Answer:
```

- For the first question both methods find the two relevant chunks.
- For the second, keyword search finds nothing and embedding search finds the refunds chunk.
- The prompt contains that chunk, labelled `[1]`.

**Break it on purpose, twice.**

Take away what the embeddings learned from. In `retrieve`, change `learn_word_vectors(DOCS + BACKGROUND, idf)` to `learn_word_vectors(DOCS, idf)`:

```text
When do I get my money back?
  keyword  : nothing found
  embedding: nothing found
```

Without the extra text, nothing ever showed "money back" in the company of "refunds", and the embedding is as blind as the keywords. An embedding model knows only the associations in what it was trained on. Jargon peculiar to your company may not be among them.

Then retrieve too little. Restore that line and change `k: int = 2` to `k: int = 1`:

```text
How long do refunds take for gift cards?
  keyword  : 0.58 Gift cards cannot be refunded or excha...
  embedding: 0.93 Gift cards cannot be refunded or excha...
```

The question needs two facts: gift cards cannot be refunded, and how long refunds take. Only the first now reaches the prompt. How many passages to retrieve is a real design choice. Too few and part of the answer is missing. Too many and the prompt fills with distractions.

### Take it further

1. Add two chunks that differ in a code: "Error E-4012 means the card was declined." and "Error E-4013 means the card has expired." Ask "What is E-4012?" with both methods. Which one can tell the codes apart, and why? (Keywords: 0.61 against 0.22. The embedding gives both chunks 1.00 and puts the wrong one first.)
2. Write a hybrid: add the keyword score and the embedding score for each chunk. Find a question that only the hybrid gets right.
3. Add an outdated chunk that contradicts a current one, such as "Refunds are issued within 30 days." Retrieve with `k = 3` and read the prompt as the model would. What should the instructions say?
4. Make a test set of five questions with the chunk that answers each, and measure how often each method ranks that chunk first.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
index (once):
    for each document: split into chunks
    for each chunk: store its text, its source, and its vector

retrieve(question, k):
    q = embed(question)
    return the k chunks whose vectors are closest to q
    # hybrid: also take keyword matches, merge, and rerank

answer(question):
    passages = retrieve(question, k)
    prompt = instructions + labelled passages + question
    return model(prompt)                 # asked to cite, and to say when the passages lack the answer
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Retrieval-augmented generation without the model: index, retrieve two ways, build the prompt."""
import math
import re
from collections import Counter

import numpy as np

DOCS = [
    "Refunds are issued within 14 days of a return request, to the original payment method.",
    "Standard shipping takes 3 to 5 business days. Express shipping takes 1 business day.",
    "To reset your password, open Settings, choose Security, then select Reset password.",
    "Our support team is available Monday to Friday, 9:00 to 17:00 CET.",
    "Gift cards cannot be refunded or exchanged for cash.",
]
BACKGROUND = [                      # other text, as an embedding model would have read: no answers, just usage
    "Refunds mean you get your money back.",
    "She asked when she would get her money back, and was told refunds take two weeks.",
    "Money is paid back to your card when refunds are approved.",
    "Your order will arrive after shipping. Delivery takes a few days.",
    "When will my parcel arrive? Delivery and shipping times vary.",
    "I forgot my password and cannot log in to my account.",
    "Log in again after you reset the password.",
    "Is anyone there to help? Call the support team.",
    "The support team can help you on weekdays.",
]
STOP = set("a an the to of or and is are be was do i my me you your she her we our it for in on at after then "
           "when will would can cannot how long get take takes there".split())   # too common to mean anything

def tokens(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP]

def idf_weights(texts: list[str]) -> dict[str, float]:
    """A word counts for more if few texts contain it."""
    doc_freq = Counter(word for t in texts for word in set(tokens(t)))
    return {w: math.log(len(texts) / n) + 1 for w, n in doc_freq.items()}

def keyword_vector(text: str, idf: dict[str, float]) -> dict[str, float]:
    """TF-IDF: one number per word that appears in the text."""
    vec = {w: c * idf.get(w, 0.0) for w, c in Counter(tokens(text)).items()}
    norm = math.sqrt(sum(v * v for v in vec.values())) or 1.0
    return {w: v / norm for w, v in vec.items()}

def keyword_score(a: dict[str, float], b: dict[str, float]) -> float:
    return sum(v * b.get(w, 0.0) for w, v in a.items())

def learn_word_vectors(texts: list[str], idf: dict[str, float], size: int = 5) -> dict[str, np.ndarray]:
    """Words used in the same texts get similar vectors (a small stand-in for an embedding model)."""
    words = sorted(idf)
    table = np.array([[keyword_vector(t, idf).get(w, 0.0) for t in texts] for w in words])
    u, s, _ = np.linalg.svd(table, full_matrices=False)
    return {w: u[i, :size] * s[:size] for i, w in enumerate(words)}

def embed(text: str, vectors: dict[str, np.ndarray], idf: dict[str, float]) -> np.ndarray:
    """A text's embedding: the weighted sum of its words' vectors, scaled to length 1."""
    zero = np.zeros_like(next(iter(vectors.values())))   # all that is left of a text without a known word
    total = sum((idf[w] * vectors[w] for w in tokens(text) if w in vectors), zero)
    return total / max(np.linalg.norm(total), 1e-9)      # 1e-9: never blow up a vector that is only rounding error

def retrieve(question: str, method: str, k: int = 2) -> list[tuple[float, str]]:
    idf = idf_weights(DOCS + BACKGROUND)
    if method == "keyword":
        q = keyword_vector(question, idf)
        scores = [keyword_score(q, keyword_vector(d, idf)) for d in DOCS]
    else:
        vectors = learn_word_vectors(DOCS + BACKGROUND, idf)
        q = embed(question, vectors, idf)
        scores = [float(q @ embed(d, vectors, idf)) for d in DOCS]
    ranked = sorted(zip(scores, DOCS), reverse=True)
    return [(score, text) for score, text in ranked[:k] if score > 0.05]

def build_prompt(question: str, hits: list[tuple[float, str]]) -> str:
    context = "\n".join(f"[{i + 1}] {text}" for i, (_, text) in enumerate(hits))
    return (f"Answer using only the sources below. Cite them like [1]. "
            f"If they do not contain the answer, say so.\n\n{context}\n\nQuestion: {question}\nAnswer:")

def main() -> None:
    for question in ("How long do refunds take for gift cards?", "When do I get my money back?"):
        print(question)
        for method in ("keyword", "embedding"):
            hits = retrieve(question, method)
            print(f"  {method:9s}:", "; ".join(f"{s:.2f} {t[:38]}..." for s, t in hits) or "nothing found")
    print("---")
    question = "When do I get my money back?"
    print(build_prompt(question, retrieve(question, "embedding")))

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
How long do refunds take for gift cards?
  keyword  : 0.58 Gift cards cannot be refunded or excha...; 0.08 Refunds are issued within 14 days of a...
  embedding: 0.93 Gift cards cannot be refunded or excha...; 0.31 Refunds are issued within 14 days of a...
When do I get my money back?
  keyword  : nothing found
  embedding: 0.79 Refunds are issued within 14 days of a...
---
Answer using only the sources below. Cite them like [1]. If they do not contain the answer, say so.

[1] Refunds are issued within 14 days of a return request, to the original payment method.

Question: When do I get my money back?
Answer:
```

## Where it shows up

- **Enterprise assistants** over wikis, tickets and contracts; **customer support bots**; **code assistants** retrieving from the repository.
- **Search products** that answer with citations ([Perplexity](https://www.perplexity.ai/), Google's AI answers, ChatGPT search).
- **Vector stores:** pgvector, FAISS, Qdrant, Pinecone, Elasticsearch and OpenSearch (hybrid).

## The paper

{% include paper.html id="lewis-2020" %}

## Limits

- **Garbage in.** Stale, duplicated or contradictory documents produce confident, cited, wrong answers.
- **Not every question is a look-up.** "What are the main themes across all our tickets?" needs the whole collection, and multi-step questions need several searches. Retrieve-once does not fit either.
- **Retrieved text is untrusted input.** A document can contain instructions, which makes retrieval a route for prompt injection ([Prompt Injection](/ai/safety/prompt-injection/)).
- **Access control** must be enforced at retrieval time, per user. The model will happily quote a document the user was never allowed to see.

## Check yourself

<details class="check">
<summary>Why does keyword search fail on "When do I get my money back?", and what did the embedding need in order to succeed?</summary>
<p>The question shares no words with "Refunds are issued within 14 days", and keyword methods match strings. The embedding succeeded because it had been trained on other text in which "money back" and "refunds" appear together, so their vectors are close.</p>
</details>

<details class="check">
<summary>A user searches for part number "KX-7741" and embedding search returns unrelated passages. Why, and what fixes it?</summary>
<p>A rare identifier has no learned meaning, so its vector is not near anything in particular. Keyword search matches the exact string. A hybrid of the two handles both kinds of query.</p>
</details>

<details class="check">
<summary>An answer is wrong. What two things do you check, and in what order?</summary>
<p>First, whether the passage containing the answer was retrieved at all. Only if it was, whether the model used it correctly. No prompt change can fix a failure of the first kind.</p>
</details>

<details class="check">
<summary>What does a reranker do that the embedding search did not, and why is it not used for the whole library?</summary>
<p>It reads the question and a candidate passage together, so it can judge whether this passage answers this question. That is more accurate than comparing two independently computed vectors and much slower, so it is applied only to the top few dozen candidates.</p>
</details>

<details class="check">
<summary>Why not put the entire knowledge base in a million-token context?</summary>
<p>Most knowledge bases are far larger than any window. For those that fit, every request pays for every token, answers get less accurate as irrelevant text grows, and the pasted copy goes stale when documents change.</p>
</details>
