import gzip
import hashlib
import struct
import sys
from pathlib import Path
from urllib.request import urlopen

import torch
from torch import nn
from torch.nn import functional as F

DIGESTS = {
    "train-images-idx3-ubyte.gz": "440fcabf73cc546fa21475e81ea370265605f56be210a4024d2ca8f203523609",
    "train-labels-idx1-ubyte.gz": "3552534a0a558bbed6aed32b30c495cca23d567ec52cac8be1a0730e8010255c",
    "t10k-images-idx3-ubyte.gz": "8d422c7b0a1c1c79245a5bcf07fe86e33eeafee792b84584aec276f5a2dbc4e6",
    "t10k-labels-idx1-ubyte.gz": "f7ae60f92e00ec6debd23a6088c31dbd2371eca3ffa0defaefb259924204aec6",
}


def data(part):
    def read(name, header):
        file = Path("mnist") / name
        if "--fetch" in sys.argv and not file.exists():
            file.parent.mkdir(exist_ok=True)
            with urlopen("https://storage.googleapis.com/cvdf-datasets/mnist/" + name, timeout=60) as f:
                raw = f.read()
            if hashlib.sha256(raw).hexdigest() != DIGESTS[name]:
                raise ValueError(name)
            with file.open("xb") as out:
                out.write(raw)
        raw = file.read_bytes()
        if hashlib.sha256(raw).hexdigest() != DIGESTS[name]:
            raise ValueError(name)
        content = gzip.decompress(raw)
        assert content.startswith(struct.pack(">" + "I" * len(header), *header))
        return torch.frombuffer(bytearray(content[4 * len(header):]), dtype=torch.uint8)

    n = 60000 if part == "train" else 10000
    x = read(part + "-images-idx3-ubyte.gz", (2051, n, 28, 28))
    y = read(part + "-labels-idx1-ubyte.gz", (2049, n))
    return x.view(n, 784).float() / 255, y.long()


def train(x, y, width, epochs, target=None):
    torch.manual_seed(7)
    net = nn.Sequential(nn.Linear(784, width), nn.ReLU(), nn.Linear(width, width),
                        nn.ReLU(), nn.Linear(width, 10))
    opt = torch.optim.Adam(net.parameters(), lr=0.002)
    for _ in range(epochs):
        for ids in torch.randperm(len(x)).split(256):
            z = net(x[ids])
            loss = F.cross_entropy(z, y[ids]) if target is None else 16 * F.kl_div(
                (z / 4).log_softmax(1), target[ids], reduction="batchmean")
            opt.zero_grad()
            loss.backward()
            opt.step()
    return net.eval().requires_grad_(False)


def errors(z, y, offset):
    adjusted = z.clone()
    adjusted[:, 3] += offset
    wrong = adjusted.argmax(1) != y
    return int(wrong.sum()), int((wrong & (y == 3)).sum()), int((y == 3).sum())


def study(x, y, epochs, final):
    order = torch.randperm(len(y), generator=torch.Generator().manual_seed(17))
    cut = len(order) // 12
    learn, val = order[cut:], order[:cut]
    teacher = train(x[learn], y[learn], 256, epochs)
    ids = learn[y[learn] != 3]
    assert not (y[ids] == 3).any()
    q = (teacher(x[ids]) / 4).softmax(1)
    if (q[:, 3] >= 1).any():
        raise ValueError("No remaining probability to redistribute")
    shuffled = q.clone()
    mass = q[torch.randperm(len(q), generator=torch.Generator().manual_seed(8)), 3]
    shuffled *= ((1 - mass) / (1 - q[:, 3]))[:, None]
    shuffled[:, 3] = mass
    torch.testing.assert_close(shuffled.sum(1), torch.ones(len(ids)))
    torch.testing.assert_close(shuffled[:, 3].sort().values, q[:, 3].sort().values)
    print("transfer rows", len(ids), "teacher", errors(teacher(x[val]), y[val], 0))
    selected = []
    for name, target in [("labels", None), ("soft", q), ("shuffled", shuffled)]:
        student = train(x[ids], y[ids], 64, epochs, target)
        z = student(x[val])
        _, offset = min((errors(z, y[val], k / 2)[0], k / 2) for k in range(21))
        print(name, errors(z, y[val], 0), offset, errors(z, y[val], offset))
        selected.append((name, student, offset))
    if final:
        test, key = data("t10k")
        for name, student, offset in selected:
            out = student(test)
            print("test", name, errors(out, key, 0), errors(out, key, offset))


if __name__ == "__main__":
    torch.set_num_threads(1)
    if "--local" in sys.argv or "--fetch" in sys.argv:
        study(*data("train"), 8, "--final" in sys.argv)
    else:
        y = torch.arange(600) % 10
        study(F.one_hot(y, 784).float(), y, 1, False)
