import hashlib
import json
import random
import sys
from pathlib import Path

import torch

from story_model import REV, distances, divergence, edit, load, prompts
from retune import adapt, scores


def fingerprint(net):
    h = hashlib.sha256()
    for name, value in sorted(net.state_dict().items()):
        h.update(str((name, value.shape, value.dtype)).encode())
        h.update(value.detach().cpu().contiguous().numpy().tobytes())
    return h.hexdigest()


def assess(rows):
    if not rows or len(set(r["noun"] for r in rows)) != len(rows):
        raise ValueError("Need unique noun pairs")
    delta = [r["after"] - r["before"] for r in rows]
    rng = random.Random(32)
    n = len(rows)
    means = sorted(sum(rng.choices(delta, k=n)) / n for _ in range(2000))
    flips = sum(r["flips"] for r in rows)
    drift = sum(r["drift"] for r in rows) / n
    return {"mean": sum(delta) / n, "interval": [means[49], means[1949]],
            "flips": flips, "drift": drift,
            "passes": means[1949] < 0 and flips <= 1 and drift <= 0.02}


@torch.no_grad()
def audit(net, candidate, x, control, names):
    before, after = [distances(scores(m, x)) for m in (net, candidate)]
    a, b = [scores(m, control) for m in (net, candidate)]
    drift = divergence(a, b).reshape(-1, 2).mean(1)
    flips = (a.argmax(1) != b.argmax(1)).reshape(-1, 2).sum(1)
    rows = [dict(noun=name, before=float(u), after=float(v), drift=float(w), flips=int(k))
            for name, u, v, w, k in zip(names, before, after, drift, flips, strict=True)]
    return {"weights": fingerprint(candidate), "rows": rows, "result": assess(rows)}


if __name__ == "__main__":
    case = dict(noun="a", before=1., after=0., flips=0, drift=0.)
    assert assess([case])["passes"]
    assert not assess([{**case, "flips": 2}])["passes"]
    if "--local" in sys.argv:
        from story_model import NOUNS

        torch.set_num_threads(1)
        tok, net = load()
        x = prompts(tok)
        changed = edit(net, x[:12], 2)
        w = lambda m: m.model.layers[2].mlp.down_proj.weight
        d = torch.linalg.svd(w(net) - w(changed), full_matrices=False).U[:, 0]
        y = torch.tensor(tok.convert_tokens_to_ids(["small", "large"]) * 6)
        tuned, _ = adapt(changed, d, x[:12], y, True, 2)
        control = prompts(tok, ("red", "blue"))[12:]
        record = dict(revision=REV, torch=str(torch.__version__), prompts=x.tolist(),
                      controls=control.tolist(), labels=y.tolist(), seed=2, runs={})
        for name, m in [("identity", net), ("edit", changed), ("locked", tuned)]:
            result = audit(net, m, x[12:], control, NOUNS[6:])
            print(name, result["result"])
            record["runs"][name] = result
        with Path("audit.json").open("x") as file:
            json.dump(record, file, indent=2, allow_nan=False)
    else:
        print("Gate tests passed. Use --local to write audit.json.")
