---
title: "Shipping a Model"
description: "Get a model out of your training script: one file that runs without your class, the same file for programs that don't know PyTorch, a quarter of the size, and a small web service around it."
level: Intermediate
time: 30 min
kind: guide
requires:
  python: [torch, fastapi, httpx]
prereqs:
  - /ai/pytorch/saving/
  - /ai/pytorch/faster/
---

## Why it matters

A model in a notebook helps one person. To help others, it has to run in a web service, on a phone or in somebody else's program, where nobody has your training code. New things matter there. The file shouldn't depend on your classes, an answer has to come in milliseconds, and strange input must not bring it down.

## The mental model

### Step 1: Three ways out

| Way | What you hand over | Good for |
| --- | --- | --- |
| **Weights plus code** | a `state_dict` and your Python package | your own service in Python. The simplest way, so start with it |
| **An exported program** | one file with weights **and** calculation | when the class should no longer be needed |
| **ONNX** | the same in a format that many programs can read | C#, Java, the browser, small computers without Python |

### Step 2: Export writes down one walk through the model

`torch.export` sends an example through your model and writes down every operation. The result is a list of steps, without Python. So all decisions have to be made **before**. A Python `if` that depends on the numbers can't be on the list.

### Step 3: The preparation belongs to the model

The most common fault in production isn't in the network. The service scales the input differently from the training. The fix is simple: put the scaling **into** `forward`, with the mean as a buffer. Then nobody can forget it.

## One file that needs no class

```python
"""Pack a model into one file that runs without its Python class."""
import tempfile
from pathlib import Path

import torch
from torch import nn
from torch.export import Dim


class Shop(nn.Module):
    """Predicts tomorrow's sales. The preparation of the input lives inside."""
    def __init__(self) -> None:
        super().__init__()
        self.register_buffer("mean", torch.tensor([20.0, 3.0]))
        self.layers = nn.Sequential(nn.Linear(2, 16), nn.ReLU(), nn.Dropout(0.5), nn.Linear(16, 1))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.layers(x - self.mean).squeeze(1)


if __name__ == "__main__":
    torch.manual_seed(0)
    model = Shop().eval()                                   # eval first: it is packed as it is now
    program = torch.export.export(model, (torch.randn(2, 2),), dynamic_shapes=({0: Dim("batch")},))

    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "shop.pt2"
        torch.export.save(program, path)
        del Shop                                            # the class is gone; the file is enough
        again = torch.export.load(path).module()
    x = torch.randn(7, 2)                                   # a batch of another size than the example
    with torch.inference_mode():
        print("same answers:", torch.allclose(again(x), model(x)))
    for step in program.graph.nodes:
        if step.op == "call_function":
            print("  ", step.target)
```

```text
same answers: True
   aten.sub.Tensor
   aten.linear.default
   aten.relu.default
   aten.dropout.default
   aten.linear.default
   aten.squeeze.dim
```

The class was deleted before the file was opened, and the answers are the same. `Dim("batch")` says that the first size may vary. The example needs at least two rows for that. From a single row, the export takes the 1 as fixed and stops with "Constraints violated". Without it, the file accepts only the size of the example, here batches of 2.

Keep the weights and the code as well. PyTorch doesn't promise that a newer version can open this file. And `torch.export.load` is built on `pickle`, so open only files from people you trust ([why](/ai/pytorch/saving/)).

The dropout is on the list in any case. Because the model was exported in `eval` mode, the step does nothing. If you forget `eval()`, the list looks the same, and you ship a model that throws dice.

You will find guides that use `torch.jit.script` or `torch.jit.trace` for this. That is the older way, and PyTorch 2.16 has removed it. Both calls end in an `AttributeError`, and `torch.load` refuses files that were made with them.

## What can't be packed

```python
"""What export can't pack: a decision that depends on the numbers."""
import torch
from torch import nn


class Moody(nn.Module):
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if x.sum() > 0:
            return x * 2
        return x


class Calm(nn.Module):
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return torch.where(x.sum() > 0, x * 2, x)           # both are worked out, one is taken


if __name__ == "__main__":
    for model in (Moody(), Calm()):
        try:
            torch.export.export(model, (torch.randn(3),))
            print(type(model).__name__, "is packed")
        except Exception as err:
            print(type(model).__name__, "fails:", type(err).__name__, "-", str(err).strip().splitlines()[0][:90])
```

```text
Moody fails: GuardOnDataDependentSymNode - Could not guard on data-dependent expression Eq(u0, 1) (unhinted: Eq(u0, 1)).
Calm is packed
```

`torch.where` calculates both sides and picks one. If a side is expensive, use `torch.cond`: it takes two functions, and only the one that is needed runs. Loops over a fixed number of layers are no problem, and neither is an `if` on a setting such as `self.use_norm`. Decisions that depend on the **values** of the input are, and so is an `if` on a size that you left free with `Dim`.

## A file for everybody else

ONNX is a format that belongs to nobody in particular. `onnxruntime` runs such files, often faster on a CPU than PyTorch does, and it takes up a fraction of the space on disk.

```text
pip install onnx onnxscript onnxruntime
```

```python
"""The same model for programs that have never heard of PyTorch."""
import numpy as np
import onnxruntime
import torch
from torch import nn
from torch.export import Dim

torch.manual_seed(0)
model = nn.Sequential(nn.Linear(64, 128), nn.ReLU(), nn.Linear(128, 10)).eval()
torch.onnx.export(model, (torch.randn(2, 64),), "digits.onnx", input_names=["pixels"], output_names=["scores"],
                  dynamic_shapes=({0: Dim("batch")},), external_data=False, verbose=False)

session = onnxruntime.InferenceSession("digits.onnx")
x = np.random.default_rng(0).random((5, 64), dtype=np.float32)
theirs = session.run(["scores"], {"pixels": x})[0]
with torch.inference_mode():
    ours = model(torch.from_numpy(x)).numpy()
print("shape", theirs.shape, "  largest difference below 0.00001:", bool(abs(theirs - ours).max() < 1e-5))
```

```text
shape (5, 10)   largest difference below 0.00001: True
```

The last lines are the important ones. **Always compare** the answers of both, with real inputs. Small differences in the sixth digit are normal. For phones and tiny devices there is a relative, [ExecuTorch](https://docs.pytorch.org/executorch/), which starts from the same `torch.export`.

## A quarter of the size

The weights have 32 bits because training needs them. For using the model, 8 are usually enough. The library for this is `torchao` (`pip install torchao`). It may print a few warnings when it is imported. They don't matter here:

```python
"""Store the weights in 8 bits. A quarter of the size, nearly the same answers."""
import io

import torch
import torch.nn.functional as F
from sklearn.datasets import load_digits
from torch import nn
from torchao.quantization import Int8WeightOnlyConfig, quantize_


def kilobytes(model: nn.Module) -> float:
    file = io.BytesIO()
    torch.save(model.state_dict(), file)
    return file.getbuffer().nbytes / 1000


digits = load_digits()
x, y = torch.tensor(digits.data, dtype=torch.float32) / 16, torch.tensor(digits.target)
torch.manual_seed(0)
model = nn.Sequential(nn.Linear(64, 512), nn.ReLU(), nn.Linear(512, 512), nn.ReLU(), nn.Linear(512, 10))
optimiser = torch.optim.AdamW(model.parameters(), lr=2e-3)
for _ in range(10):
    for rows in torch.randperm(1200).split(64):
        loss = F.cross_entropy(model(x[rows]), y[rows])
        optimiser.zero_grad()
        loss.backward()
        optimiser.step()
model.eval()
for name in ("32-bit", "8-bit"):
    if name == "8-bit":
        quantize_(model, Int8WeightOnlyConfig())
    with torch.no_grad():
        right = (model(x[1200:]).argmax(dim=1) == y[1200:]).float().mean()
    print(f"{name}: {kilobytes(model):6.0f} KB, {right:.1%} right")
```

```text
32-bit:   1207 KB, 93.0% right
8-bit:    314 KB, 93.0% right
```

A quarter of the size, and in this case not one percent lost. This variant saves memory, not necessarily time. It pays for large language models, where memory is what holds you up. With 4 bits, they lose a little more, and the cost doesn't show in the average: measure your **rare and difficult** cases separately. [Efficient Inference](/ai/frontier/efficient-inference/) explains what gets lost.

## Behind a web address

```python
"""A model behind a web address: load once, check the input, answer in batches."""
from typing import Annotated

import torch
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field
from torch import nn

NAMES = ["cat", "dog", "bird"]
torch.set_num_threads(2)                                # several requests at once share the cores
torch.manual_seed(0)
model = nn.Sequential(nn.Linear(4, 16), nn.ReLU(), nn.Linear(16, 3)).eval()     # in real life: load_state_dict, once, at the start
app = FastAPI()
Animal = Annotated[list[float], Field(min_length=4, max_length=4)]             # the model wants exactly four numbers


class Request(BaseModel):
    animals: list[Animal] = Field(min_length=1, max_length=64)


@app.post("/predict")
def predict(request: Request) -> list[dict]:            # "def" and not "async def": the calculation must not block the others
    x = torch.tensor(request.animals)
    if not x.isfinite().all():                          # 1e999 is legal JSON, and Python reads it as infinity
        raise HTTPException(422, "every number must be finite")
    with torch.inference_mode():
        chances = model(x).softmax(dim=1)
    best = chances.max(dim=1)
    return [{"name": NAMES[i], "chance": round(p, 2)} for p, i in zip(best.values.tolist(), best.indices.tolist())]


if __name__ == "__main__":
    browser = TestClient(app)                           # asks the program directly, without a network
    print(browser.post("/predict", json={"animals": [[1, 0, 2, 1], [0, 3, 0, 1]]}).json())
    print(browser.post("/predict", json={"animals": []}).status_code, "for an empty list")
    print(browser.post("/predict", json={"animals": [[1, 0, 2, 1], [5]]}).status_code, "for a row with one number")
    print(browser.post("/predict", content='{"animals": [[1e999, 0, 2, 1]]}').status_code, "for a number that is too large")
```

```text
[{'name': 'cat', 'chance': 0.42}, {'name': 'dog', 'chance': 0.51}]
422 for an empty list
422 for a row with one number
422 for a number that is too large
```

There are five decisions in these few lines, and each of them avoids a known problem:

1. The model is loaded **once**, at the start, and not for each request.
2. `def` and not `async def`. FastAPI then runs the calculation in a thread of its own, and the service can take other requests in the meantime.
3. The input is checked: between 1 and 64 rows, with four finite numbers in each. Anything else gets a clear answer and never reaches the model. Without the check, a short row would crash in `torch.tensor` or inside `nn.Linear`, and the caller would only see "internal server error". Infinity is worse, because nothing crashes: the answer would be "cat", with an empty chance.
4. Several rows per request. Here ten rows at once take no longer than one, because the request costs far more than this small calculation. With a large network on a CPU the calculation counts: ten photos through a ResNet-18 took about eight times as long as one.
5. `set_num_threads`. Otherwise each request takes all the cores, and ten of them get in each other's way.

Once the service runs, write down the inputs and answers of a small sample. The world changes, and the model doesn't. The first sign is usually that the **inputs** start to look different. [FastAPI](/languages/frameworks/python/fastapi/) has the rest about the service. For large language models, use a server built for them, such as vLLM or llama.cpp.

## Mistakes that bite

- **No `eval()` before the export.** Dropout and batch normalisation get frozen in the wrong mood.
- **Preparation in two places.** In training with one library, in the service with another. Resizing a picture differs from library to library, and a few percent are gone.
- **Only the example tried.** The exported file runs with the batch it was made with. Try 1 row, 7 rows and the longest text that is allowed.
- **Measured on your laptop.** Take the time on the machine where it will run, with as many requests at once as you expect. And look at the slowest 1%, not at the average.
- **No version number.** Put the date and the training run into the file or the answer. When somebody asks in three months why the model said that, you'll need it.

## Your turn

Write down what has to be in the file or next to it, so that a colleague can use your model in a year without asking you anything. Then compare.

<details class="check">
<summary>A list</summary>
<p>The calculation with its weights. The preparation of the input, best inside the model. The names of the classes in the right order. What input is allowed: sizes, types, units. A few examples with the right answers, so that anybody can check whether it still works. What it was trained on and when, how good it was on which test, and what it is <strong>not</strong> good at. And the versions of the libraries.</p>
</details>

## Check yourself

<details class="check">
<summary>What does Dim("batch") do, and what happens without it?</summary>
<p>It marks the first size as one that may vary. Without it, the file is made for exactly the size of the example, and a batch of another size is refused.</p>
</details>

<details class="check">
<summary>Your exported model gives slightly different answers from the original. How do you find out whether that is a problem?</summary>
<p>Send a few hundred real inputs through both and look at the largest difference. If it is around the sixth digit, it comes from rounding. If it is much larger, it is usually <code>eval()</code>, or a preparation that differs. Then count how often the <strong>decision</strong> changes, not only the scores.</p>
</details>

<details class="check">
<summary>The service has eight cores and gets one request at a time. Would you set the number of threads to 1?</summary>
<p>No. A single request can use all of them and is done sooner. Few threads are right when many requests come in at once. Then it is better for each to use a few cores than for all of them to fight over eight.</p>
</details>
