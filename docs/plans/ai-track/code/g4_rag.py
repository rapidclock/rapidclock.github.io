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
