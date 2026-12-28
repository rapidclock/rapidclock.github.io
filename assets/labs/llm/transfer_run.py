import hashlib
import json
import sys
from collections import Counter
from dataclasses import asdict
from pathlib import Path

import torch

from agreement import PAIRS, REV, batch, load
from corpus import Row, audit
from pack_student import pack
from pupil import features, fit
from serve_suffix import serve, unpack


def generate(local):
    words = PAIRS.split()
    source = REV if local else "suffix-rule-v1"
    if local:
        tok, net = load()
    rows = []
    for tail in ("here", "in the room", "on the road"):
        frame = "the {} [MASK] " + tail + " ."
        if local:
            x = batch(tok, frame)[:24]
            z = net(x).logits[:, 3, [tok.vocab["is"], tok.vocab["are"]]]
            replies = [("is", "are")[i] for i in z.argmax(1)]
        else:
            replies = ["are" if w.endswith("s") else "is" for w in words[:24]]
        for i, word in enumerate(words):
            split = "train" if i < 24 else "check"
            rows.append(Row(words[i - i % 2], split, frame.format(word),
                            ("is", "are")[i % 2], replies[i] if i < 24 else "", source))
    return rows + [rows[0]]


def replay(folder):
    content = (folder / "rows.jsonl").read_bytes()
    manifest = json.loads((folder / "manifest.json").read_text())
    assert manifest["schema"] == 1
    assert hashlib.sha256(content).hexdigest() == manifest["archive"]
    rows = [Row(**json.loads(line)) for line in content.splitlines()]
    assert all(r.source == manifest["source"] for r in rows)
    kept, reasons = audit(rows)
    assert dict(reasons) == manifest["rejected"]
    assert Counter(r.text.split()[1] for r in kept) == manifest["counts"]
    assert set(manifest["models"]) == {"raw", "checked", "one", "labels"}
    for name, record in manifest["models"].items():
        data = (folder / (name + ".bin")).read_bytes()
        assert hashlib.sha256(data).hexdigest() == record["digest"]
        gap = unpack(data)
        words = PAIRS.split()[24:]
        answers = [serve(gap, w) for w in words]
        assert answers == record["decisions"]
        assert [w for i, w in enumerate(words) if answers[i] != ("is", "are")[i % 2]] == record["errors"]
    print("Archive and four packed models verified")


def pipeline(rows, output):
    kept, reasons = audit(rows)
    raw = [r for r in rows if r.split == "train"]
    assert len(raw) == len(kept) + sum(reasons.values())
    print("raw", len(raw), "kept", len(kept), dict(reasons))
    words = PAIRS.split()
    if any(r.reply not in {"is", "are"} for r in raw):
        raise ValueError("The raw baseline requires binary answers")
    trusted = {r.text.split()[1]: r for r in raw}
    if set(trusted) != set(words[:24]):
        raise ValueError("Unexpected training vocabulary")
    counts = Counter(r.text.split()[1] for r in kept)
    print("missing", [w for w in words[:24] if not counts[w]])
    balanced = list({r.text.split()[1]: r for r in kept}.values())
    present = {r.truth for r in balanced}
    if present != {"is", "are"}:
        raise ValueError("An entire class is missing")
    reports = {}
    for name, records in [("raw", raw), ("checked", kept), ("one", balanced),
                          ("labels", [trusted[w] for w in words[:24]])]:
        x = features([r.text.split()[1] for r in records])
        y = torch.tensor([int((r.truth if name == "labels" else r.reply) == "are")
                          for r in records])
        net = fit(x, y, None, "labels", 1)
        binary = pack(net, 0)
        gap = unpack(binary)
        decisions = [serve(gap, w) for w in words[24:]]
        errors = [w for i, w in enumerate(words[24:]) if decisions[i] != ("is", "are")[i % 2]]
        print(name, len(y), len(errors), errors)
        reports[name] = dict(errors=errors, decisions=decisions,
                             digest=hashlib.sha256(binary).hexdigest())
        if output:
            (output / (name + ".bin")).write_bytes(binary)
    if output:
        content = "".join(json.dumps(asdict(r), sort_keys=True) + "\n" for r in rows).encode()
        (output / "rows.jsonl").write_bytes(content)
        manifest = dict(schema=1, source=rows[0].source, seed=1, torch=str(torch.__version__),
                        archive=hashlib.sha256(content).hexdigest(), rejected=dict(reasons),
                        counts=dict(counts), models=reports)
        (output / "manifest.json").write_text(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    torch.set_num_threads(1)
    if not __debug__:
        raise RuntimeError("Enable assertions for verification")
    if "--replay" in sys.argv:
        replay(Path(sys.argv[sys.argv.index("--replay") + 1]))
        sys.exit(0)
    out = Path(sys.argv[sys.argv.index("--save") + 1]) if "--save" in sys.argv else None
    if out:
        out.mkdir(exist_ok=False)
    pipeline(generate("--local" in sys.argv), out)
    if out:
        replay(out)
