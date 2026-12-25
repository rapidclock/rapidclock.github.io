"""A two-word decision inside a pretrained masked language model."""
import sys
from pathlib import Path
from urllib.request import urlretrieve

import torch

REV = "30b0a37ccaaa32f332884b96992754e246e48c5f"
URL = "https://huggingface.co/google/bert_uncased_L-2_H-128_A-2/resolve/"
PAIRS = "dog dogs cat cats bird birds book books car cars tree trees " \
        "child children man men woman women boy boys girl girls horse horses " \
        "flower flowers house houses door doors student students teacher teachers " \
        "worker workers doctor doctors king kings river rivers ship ships " \
        "friend friends player players"


def load():
    from transformers import BertForMaskedLM, BertTokenizer

    folder = Path("tiny")
    if "--fetch" in sys.argv:
        folder.mkdir(exist_ok=True)
        for name in ("config.json", "vocab.txt", "model.safetensors"):
            urlretrieve(URL + REV + "/" + name, folder / name)
    vocab = BertTokenizer.from_pretrained(folder, local_files_only=True)
    net = BertForMaskedLM.from_pretrained(folder, local_files_only=True,
                                         use_safetensors=True, attn_implementation="eager")
    return vocab, net.eval().requires_grad_(False)


def batch(vocab, frame: str) -> torch.Tensor:
    words = PAIRS.split()
    assert all(len(vocab.tokenize(w)) == 1 and w in vocab.vocab for w in words)
    x = vocab([frame.format(w) for w in words], return_tensors="pt").input_ids
    assert (x[:, 2] == torch.tensor(vocab.convert_tokens_to_ids(words))).all()
    assert (x[:, 3] == vocab.mask_token_id).all()
    assert torch.equal(x[::2, 3:], x[1::2, 3:])
    return x


def report(scores: torch.Tensor) -> tuple[int, int, int]:
    gap = scores[:, 0] - scores[:, 1]
    a, b = gap[::2], gap[1::2]
    return int((a > b).sum()), int(((a > 0) & (b < 0)).sum()), len(a)


if __name__ == "__main__":
    torch.set_num_threads(1)
    assert report(torch.tensor([[3, 1], [2, 1], [3, 2], [1, 3]])) == (2, 1, 2)
    if len(sys.argv) == 1:
        print("Scorer passed. Use --fetch to download or --local to reuse tiny/.")
    else:
        tok, model = load()
        print(model.num_parameters())
        for tail in ["here", "in the room", "on the road"]:
            ids = batch(tok, "the {} [MASK] " + tail + " .")
            z = model(ids).logits[:, 3]
            pair = z[:, [tok.vocab["is"], tok.vocab["are"]]]
            print(tail, report(pair), (pair[:4, 0] - pair[:4, 1]).tolist())
            print(tok.convert_ids_to_tokens(z[:4].argmax(1).tolist()))
