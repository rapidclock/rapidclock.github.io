---
title: "Building Models"
description: "An nn.Module is a filing system for weights with a calculation attached. Write the same network three ways, make layers of your own, stack blocks to any depth, and look inside a model without changing it."
level: Beginner
time: 25 min
kind: guide
requires:
  python: [torch]
prereqs:
  - /ai/pytorch/gradients/
next:
  - /ai/pytorch/data/
---

## Why it matters

The coffee curve on the last page had three numbers, and three variables were enough. A network has hundreds of tensors. All of them have to be updated, saved, loaded and moved to the GPU together. Forget one, and the model is quietly wrong.

`nn.Module` is PyTorch's answer. It is a filing system: you put layers in, and it knows every tensor inside by name. The calculation is an ordinary Python function on top.

What the layers themselves do is explained under [Neural Networks](/ai/neural-networks/). This page is about putting them together.

## The mental model

### Step 1: A module is a tree

A model holds modules, which hold modules, and at the leaves are tensors. Each tensor has a path for a name, such as `blocks.3.change.1.weight`. Everything you do to the tree reaches every leaf: `model.to("cuda")`, `model.eval()`, `model.parameters()`, `model.state_dict()`.

### Step 2: The leaves come in two kinds

| Kind | Trained | Saved and moved with the model | How it gets in |
| --- | --- | --- | --- |
| **parameter** | yes | yes | any layer you assign, or `nn.Parameter(...)` |
| **buffer** | no | yes | `self.register_buffer("name", tensor)` |

A plain tensor in an attribute is neither. The optimiser doesn't see it, the file doesn't contain it, and it stays behind when the model moves to the GPU.

### Step 3: You write the way forward, and nothing else

`__init__` puts the parts in. `forward` says what happens to the input. It runs again for every batch, as ordinary Python, so it may contain loops, ifs and print statements. The way back comes for free.

Call the model as `model(x)`, never as `model.forward(x)`. The first does a little housekeeping around the second, and tools such as the spy further down depend on it.

## The same network three ways

```python
"""The same network written three ways."""
import torch
import torch.nn.functional as F
from torch import nn


class Net(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.hidden = nn.Linear(4, 8)
        self.out = nn.Linear(8, 3)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.out(F.relu(self.hidden(x)))


if __name__ == "__main__":
    torch.manual_seed(0)
    x = torch.randn(5, 4)

    # 1. Four loose tensors. You move, save and update each of them yourself.
    w1, b1, w2, b2 = torch.randn(8, 4), torch.zeros(8), torch.randn(3, 8), torch.zeros(3)
    by_hand = F.relu(x @ w1.T + b1) @ w2.T + b2

    # 2. A list of steps, one after the other.
    steps = nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Linear(8, 3))

    # 3. A class. Unlike the list, it can branch, loop or take two inputs.
    net = Net()

    with torch.no_grad():
        for model in (steps, net):
            for ours, theirs in zip(model.parameters(), (w1, b1, w2, b2)):
                ours.copy_(theirs)
    print("all three agree:", torch.allclose(steps(x), by_hand) and torch.allclose(net(x), by_hand))
    print("names in 2:", list(steps.state_dict()))
    print("names in 3:", list(net.state_dict()))
```

```text
all three agree: True
names in 2: ['0.weight', '0.bias', '2.weight', '2.bias']
names in 3: ['hidden.weight', 'hidden.bias', 'out.weight', 'out.bias']
```

`nn.Linear(4, 8)` is a grid of 32 weights and 8 offsets, and the sum `x @ w.T + b`. Nothing more. Start with `nn.Sequential`. Change to a class on the day your data doesn't run straight through: two inputs, a loop, a shortcut around a layer. Look at the names, too. `hidden.weight` tells you something. `0.weight` doesn't.

## A layer of your own

Every flat has an area and a year of construction. One is around 70, the other around 1990, and a network wants both near zero. So you subtract the mean and divide by the spread. The danger comes later: whoever uses the model must do exactly the same, with the numbers from **your** training data.

Put the preparation **inside** the model, as buffers. Then nobody can forget it.

```python
"""A layer that remembers how to prepare its input, and a number that is learned."""
import torch
from torch import nn


class Standardise(nn.Module):
    """Subtract the training mean, divide by the training spread. Travels with the model."""
    def __init__(self, train: torch.Tensor) -> None:
        super().__init__()
        std = train.std(dim=0)
        self.register_buffer("mean", train.mean(dim=0))
        self.register_buffer("std", torch.where(std > 0, std, 1.0))      # a column that never changes: divide by 1

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return (x - self.mean) / self.std


class Dial(nn.Module):
    """One learned number that says how strong the signal should be."""
    def __init__(self) -> None:
        super().__init__()
        self.strength = nn.Parameter(torch.tensor(1.0))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.strength * x


if __name__ == "__main__":
    torch.manual_seed(0)
    flats = torch.stack([40 + 60 * torch.rand(100), torch.randint(1950, 2026, (100,)).float()], dim=1)
    model = nn.Sequential(Standardise(flats), nn.Linear(2, 1), Dial())

    print("trained:  ", [name for name, _ in model.named_parameters()])
    print("just kept:", [name for name, _ in model.named_buffers()])
    print("saved:    ", list(model.state_dict()))
    print("after to(float64), the mean is", model.to(torch.float64)[0].mean.dtype)
```

```text
trained:   ['1.weight', '1.bias', '2.strength']
just kept: ['0.mean', '0.std']
saved:     ['0.mean', '0.std', '1.weight', '1.bias', '2.strength']
after to(float64), the mean is torch.float64
```

Don't leave out the `torch.where`. A column that never changes has the spread 0, and 0 divided by 0 is `nan`. One such column turns every answer into `nan`, and the digits on the next pages have three: pixels at the edge that are always white.

`Dial` shows the other half. One `nn.Parameter` is all it takes to make a number learnable. Some networks for pictures have layers like it, with a start value near zero. They let each block start quietly and grow louder.

## Blocks, and any depth you like

Deep networks are one block, repeated. Write the block, and make the depth a number:

```python
"""Build a network of any depth from one block, and see where its weights are."""
import torch
from torch import nn


class Residual(nn.Module):
    """Keep what came in, and add a correction to it."""
    def __init__(self, width: int) -> None:
        super().__init__()
        self.change = nn.Sequential(nn.LayerNorm(width), nn.Linear(width, 2 * width), nn.GELU(), nn.Linear(2 * width, width))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return x + self.change(x)


class DeepNet(nn.Module):
    def __init__(self, inputs: int, width: int, depth: int, outputs: int) -> None:
        super().__init__()
        self.enter = nn.Linear(inputs, width)
        self.blocks = nn.ModuleList([Residual(width) for _ in range(depth)])
        self.leave = nn.Linear(width, outputs)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = self.enter(x)
        for block in self.blocks:
            x = block(x)
        return self.leave(x)


def count(module: nn.Module) -> int:
    return sum(p.numel() for p in module.parameters())


if __name__ == "__main__":
    net = DeepNet(inputs=10, width=64, depth=6, outputs=2)
    for name, part in net.named_children():
        print(f"{name:7} {count(part):7,}")
    print(f"total   {count(net):7,}")
    print("answer:", tuple(net(torch.randn(3, 10)).shape))
    print("one weight, by its full name:", net.get_parameter("blocks.3.change.1.weight").shape)
```

```text
enter       704
blocks  100,224
leave       130
total   101,058
answer: (3, 2)
one weight, by its full name: torch.Size([128, 64])
```

Two things to take along. `nn.ModuleList` is a list that the filing system can see into. A plain Python list would hide all six blocks. And `x + self.change(x)` is the shortcut that makes deep networks trainable: a block that has nothing to add can add nothing. [Convolutional Networks](/ai/neural-networks/convolutional-networks/) tells the story behind it.

## Look inside without touching anything

A **hook** is a function that PyTorch calls whenever a layer has finished. With one you can look into any model, even one you didn't write. This spy prints what leaves each layer:

```python
"""Print the shape that leaves each layer, without touching the model."""
import torch
from torch import nn


def spy(model: nn.Module, x: torch.Tensor) -> None:
    def note(layer: nn.Module, inputs: tuple, output: torch.Tensor | tuple) -> None:
        weights = sum(p.numel() for p in layer.parameters())
        first = output[0] if isinstance(output, tuple) else output      # a GRU hands over two things
        print(f"{names[layer]:3} {type(layer).__name__:10} {str(tuple(first.shape)):18} {weights:7,}")

    names = {layer: name for name, layer in model.named_modules() if not list(layer.children())}
    hooks = [layer.register_forward_hook(note) for layer in names]
    try:
        with torch.no_grad():
            model(x)
    finally:                                                # also after an error
        for hook in hooks:
            hook.remove()


if __name__ == "__main__":
    model = nn.Sequential(
        nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
        nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
        nn.Flatten(), nn.LazyLinear(10))
    spy(model, torch.zeros(1, 1, 28, 28))
```

```text
0   Conv2d     (1, 16, 28, 28)        160
1   ReLU       (1, 16, 28, 28)          0
2   MaxPool2d  (1, 16, 14, 14)          0
3   Conv2d     (1, 32, 14, 14)      4,640
4   ReLU       (1, 32, 14, 14)          0
5   MaxPool2d  (1, 32, 7, 7)            0
6   Flatten    (1, 1568)                0
7   Linear     (1, 10)             15,690
```

Keep it. It answers "which shape arrives here?" for good. Three details are worth knowing:

- `nn.LazyLinear(10)` doesn't ask for its input size. It looks at the first batch and works out the 1,568 for itself. Run one batch through before you hand the parameters to an optimiser.
- Hooks stay until you remove them. The last loop does that, and `finally` makes sure of it even if the model stops with an error.
- If the model has batch normalisation, call `spy(model.eval(), x)`. In training mode, that layer would work your trial batch into its averages.

## How big is a model, before you download it?

PyTorch has a device called `meta`. Tensors on it have a shape and a type, but no numbers. You can build a giant on a laptop, and count:

```python
"""How big is a model? Build it with shapes only, and no numbers."""
import torch
from torch import nn

if __name__ == "__main__":
    with torch.device("meta"):
        layer = nn.TransformerEncoderLayer(d_model=4096, nhead=32, dim_feedforward=16384, batch_first=True)
        model = nn.ModuleDict({"words": nn.Embedding(50_000, 4096), "blocks": nn.TransformerEncoder(layer, 32, enable_nested_tensor=False)})
    weights = sum(p.numel() for p in model.parameters())
    print(f"{weights / 1e9:.1f} billion weights")
    for name, size in [("float32", 4), ("bfloat16", 2), ("4 bits", 0.5)]:
        print(f"{name:9} {weights * size / 1e9:5.1f} GB")
    print("where:", model["words"].weight.device)
```

```text
6.6 billion weights
float32    26.6 GB
bfloat16   13.3 GB
4 bits      3.3 GB
where: meta
```

That is the size to compare with your memory: the weights alone. Training needs at least four times the 32-bit figure, for the slopes and the two running averages that Adam keeps for each weight. On top of that come the values between the layers, and they grow with the batch.

## Mistakes that bite

- **No `super().__init__()`.** The filing system doesn't exist yet. The message is `cannot assign module before Module.__init__() call`.
- **Layers in a Python list or a plain dict.** They work, and they never learn. Use `nn.ModuleList` and `nn.ModuleDict`. To check, compare the count of the parameters with what you expect.
- **A tensor made in `forward` on the wrong device.** `torch.arange(n)` is made on the CPU. Write `torch.arange(n, device=x.device)`.
- **A softmax at the end.** `F.cross_entropy` wants raw scores, and does the softmax itself. Return the scores.
- **One layer used twice.** `self.act = nn.ReLU()` may be used again and again, since it has no weights. The same `nn.Linear` used in two places is **one** set of weights that must serve both. That can be what you want. It should not be an accident.
- **Making layers in `forward`.** They get new random weights for each batch, and the optimiser never hears of them.

## Your turn

Write a module `Average` that keeps a running average of the batches it sees: `average = 0.9 * average + 0.1 * batch.mean(dim=0)`. It should do this only while training, return its input unchanged, and the average should be saved with the model. Every module knows whether it is training: `self.training`.

<details class="check" markdown="1">
<summary>The program</summary>

```python
import torch
from torch import nn


class Average(nn.Module):
    def __init__(self, width: int) -> None:
        super().__init__()
        self.register_buffer("average", torch.zeros(width))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if self.training:
            with torch.no_grad():
                self.average.mul_(0.9).add_(0.1 * x.mean(dim=0))
        return x


if __name__ == "__main__":
    watch = Average(2)
    for _ in range(50):
        watch(torch.tensor([[1.0, 10.0], [3.0, 30.0]]))
    watch.eval()
    watch(torch.tensor([[1000.0, 1000.0]]))
    print([round(v, 1) for v in watch.average.tolist()], list(watch.state_dict()))
```

```text
[2.0, 19.9] ['average']
```

The batch with the thousands left no trace, because the module was in `eval` mode. Batch normalisation collects its averages in the same way. It then uses them in `eval` mode, to shift and scale what comes in.

</details>

## Check yourself

<details class="check">
<summary>You add self.scale = torch.ones(10) in <code>__init__</code> and multiply by it in forward. It works on the CPU and fails on the GPU. Why, and what are the two repairs?</summary>
<p>A plain tensor is not part of the tree, so <code>model.to("cuda")</code> leaves it behind. If it should be learned, make it an <code>nn.Parameter</code>. If not, register it as a buffer.</p>
</details>

<details class="check">
<summary>Your model has 12 blocks, but the optimiser reports about as many weights as one input and one output layer. What do you look for?</summary>
<p>A plain Python list. The blocks are used in <code>forward</code>, but they are not registered. <code>nn.ModuleList</code> repairs it.</p>
</details>

<details class="check">
<summary>When is a class better than nn.Sequential?</summary>
<p>As soon as the data doesn't run straight through: two inputs, two outputs, a shortcut, a loop whose length depends on the input, or a value that several layers need.</p>
</details>

<details class="check">
<summary>What does model.eval() do to a model that has only Linear and ReLU layers?</summary>
<p>Nothing that you can measure. It sets a flag that dropout and batch normalisation read. It doesn't switch off recording either; that is what <code>torch.inference_mode()</code> is for.</p>
</details>
