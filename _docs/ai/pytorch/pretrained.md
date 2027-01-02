---
title: "Using Pretrained Models"
description: "Load a network that somebody else trained for weeks and use it in ten lines: name what is in a photo, find similar pictures, search by meaning, and run a small language model on your own machine."
level: Intermediate
time: 30 min
kind: guide
requires:
  python: [torch, torchvision, transformers]
prereqs:
  - /ai/pytorch/saving/
  - /ai/pytorch/sequences/
next:
  - /ai/pytorch/fine-tuning/
---

## Why it matters

Hardly anybody trains a large network from nothing. It takes weeks, a room full of GPUs, and data that you don't have. But the result is a file, and many people give that file away. A network that has looked at a million photos already knows edges, fur, wheels and leaves. Most of your job is to find a good one, feed it properly, and take out what you need.

Everything on this page runs on a CPU. The models are downloaded the first time, between 45 and 270 MB each, and stay on your disk. Hugging Face prints a warning about a missing token (`HF_TOKEN`). You don't need one for the models here.

```text
pip install torchvision transformers
```

## The mental model

### Step 1: Three things belong together

- **The code**, which says how the layers are connected.
- **The weights**, a file with numbers.
- **The preparation**, exactly as in the original training: the size of the picture, the mean and spread, or the list that turns words into numbers.

People forget the third. The network then gets input that it has never seen the like of, and it gives an answer all the same. Nothing tells you that it is wrong.

### Step 2: It is an ordinary module

A downloaded model is an `nn.Module` like the ones you wrote. You can print it, count its weights, put it on the GPU, hang a hook on it, or replace a layer.

### Step 3: You can leave at any floor

The last layer answers the question of the **original** training, such as which of 1000 kinds of thing is in the photo. The layer before that holds a description of the picture in a few hundred numbers, and this description is useful for many other questions. Take off the last layer, and you have a machine that turns pictures into vectors.

## What is in this photo?

`torchvision` has the well-known image networks. The weights come with their own preparation, so you can't get it wrong if you use it:

```python
"""Ask a network that has seen a million photos what is in yours."""
import sys

import torch
from torchvision.io import decode_image
from torchvision.models import ResNet18_Weights, resnet18

weights = ResNet18_Weights.DEFAULT
model = resnet18(weights=weights).eval()                # downloads 45 MB the first time
prepare = weights.transforms()                          # what this network expects: size, scale, colour means
names = weights.meta["categories"]

photo = decode_image(sys.argv[1], mode="RGB")           # (3, height, width), whole numbers from 0 to 255
print("photo ", tuple(photo.shape), photo.dtype)
print("input ", tuple(prepare(photo).shape), prepare(photo).dtype)

with torch.inference_mode():
    for how, picture in [("prepared", prepare(photo)), ("only scaled", photo / 255)]:
        chance = model(picture.unsqueeze(0))[0].softmax(dim=0)
        best = chance.topk(3)
        print(f"{how:12}", ", ".join(f"{names[i]} {p:.0%}" for p, i in zip(best.values, best.indices)))
```

With a picture of a corgi ([this one](https://github.com/pytorch/vision/blob/main/gallery/assets/dog1.jpg)):

```text
photo  (3, 500, 500) torch.uint8
input  (3, 224, 224) torch.float32
prepared     Pembroke 61%, dingo 23%, Cardigan 12%
only scaled  Pembroke 4%, dingo 3%, Eskimo dog 3%
```

A Pembroke is a corgi. The last line is the same network and the same photo without the right preparation: only divided by 255, not made smaller, not shifted. The right answer went from 61% to 4%. If a pretrained model "isn't very good", check this first.

## Pictures that look alike

Now without the last layer. 600 satellite pictures of ten kinds of land, and for each the question: which of the others is most like it?

```python
"""Use a network without its last layer: which pictures are alike?"""
import torch
from torch import nn
from torchvision.datasets import EuroSAT
from torchvision.models import ResNet18_Weights, resnet18

weights = ResNet18_Weights.DEFAULT
model = resnet18(weights=weights).eval()
model.fc = nn.Identity()                                # drop the last layer: 512 numbers for each picture come out
prepare = weights.transforms(crop_size=128, resize_size=128)

data = EuroSAT("data", download=True)                   # 94 MB of satellite pictures: forest, river, motorway ...
torch.manual_seed(0)
rows = torch.randperm(len(data))[:600].tolist()
kinds = torch.tensor([data.targets[i] for i in rows])
pictures = torch.stack([prepare(data[i][0]) for i in rows])

with torch.inference_mode():
    ways = {"raw pixels": pictures.flatten(1), "512 features": torch.cat([model(part) for part in pictures.split(100)])}
for name, numbers in ways.items():
    numbers = nn.functional.normalize(numbers, dim=1)   # every row gets length 1, so a product compares directions
    alike = numbers @ numbers.T
    alike.fill_diagonal_(-1)                            # a picture may not pick itself
    nearest = alike.argmax(dim=1)
    print(f"{name:12} {numbers.shape[1]:6,} numbers   the nearest picture shows the same kind of land: {(kinds[nearest] == kinds).float().mean():.0%}")
```

```text
raw pixels   49,152 numbers   the nearest picture shows the same kind of land: 29%
512 features    512 numbers   the nearest picture shows the same kind of land: 81%
```

A guess would be right about 10% of the time. Comparing the pixels gives 29%. The network gives 81%, and it was never trained on a single satellite picture. It learnt to describe dogs, cars and mushrooms, and the description works for forests too.

That is enough for many tasks without any training: finding duplicates, sorting a photo collection, "show me more like this".

## Search by meaning

The same idea for sentences. A shop has six help pages, and people don't use the words that are in the titles:

```python
"""Search by meaning: turn each sentence into 384 numbers, and compare directions."""
import torch
import torch.nn.functional as F
from transformers import AutoModel, AutoTokenizer

NAME = "sentence-transformers/all-MiniLM-L6-v2"         # 90 MB, Apache 2.0
tokenizer = AutoTokenizer.from_pretrained(NAME)
model = AutoModel.from_pretrained(NAME).eval()


@torch.inference_mode()
def embed(sentences: list[str]) -> torch.Tensor:
    batch = tokenizer(sentences, padding=True, truncation=True, return_tensors="pt")
    words = model(**batch).last_hidden_state                       # (sentences, words, 384)
    real = batch["attention_mask"].unsqueeze(-1)                   # 1 for a word, 0 for padding
    return F.normalize((words * real).sum(dim=1) / real.sum(dim=1), dim=1)


help_pages = ["How to reset your password", "Track a parcel that has not arrived", "Return an item and get your money back",
              "Change the delivery address", "Delete your account and your data", "Pay with a gift card"]
pages = embed(help_pages)

for question in ["I can't log in any more", "my package is lost", "these shoes don't fit", "I'm moving house next week", "forget everything about me"]:
    alike = pages @ embed([question])[0]
    best = alike.topk(2)
    print(f"{question:27} -> {help_pages[best.indices[0]]:39} {best.values[0]:.2f}   (next: {best.values[1]:.2f})")
```

```text
I can't log in any more     -> How to reset your password              0.45   (next: 0.34)
my package is lost          -> Track a parcel that has not arrived     0.36   (next: 0.31)
these shoes don't fit       -> How to reset your password              0.12   (next: 0.08)
I'm moving house next week  -> Change the delivery address             0.21   (next: 0.12)
forget everything about me  -> Delete your account and your data       0.31   (next: 0.28)
```

"My package is lost" finds the parcel page, although the two have no word in common. Look at the line about the shoes too. It is wrong, and the score says so: 0.12, far lower than the others. **The nearest page is always some page.** Pick a limit from real questions, and below it say "I didn't find anything". [Retrieval](/ai/llms/retrieval-augmented-generation/) builds on this.

`embed` averages the vectors of all the words, and the mask leaves out the padding. The [page about data](/ai/pytorch/data/) showed what happens without it. This way of averaging is what this model was trained with. Others use the first word instead. The model's page tells you which.

## A language model on your own machine

`transformers` from Hugging Face has the same three parts: `AutoTokenizer` is the preparation, `AutoModel...` holds code and weights.

```python
"""A small language model: what comes next, and next, and next?"""
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

NAME = "HuggingFaceTB/SmolLM2-135M-Instruct"            # 270 MB, may be used for anything (Apache 2.0)
tokenizer = AutoTokenizer.from_pretrained(NAME)
model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
print(f"{sum(p.numel() for p in model.parameters()):,} weights, an nn.Module: {isinstance(model, torch.nn.Module)}")

ids = tokenizer("The opposite of hot is", return_tensors="pt")["input_ids"]
with torch.inference_mode():
    scores = model(ids).logits
print("numbers in", tuple(ids.shape), "  scores out", tuple(scores.shape))
chance = scores[0, -1].softmax(dim=0)                   # the last place predicts what follows
for p, i in zip(*chance.topk(4)):
    print(f"  {p:5.1%}  {tokenizer.decode(i)!r}")

chat = [{"role": "user", "content": "Name three things to pack for a rainy walk. Be brief."}]
prompt = tokenizer.apply_chat_template(chat, add_generation_prompt=True, return_tensors="pt", return_dict=True)
with torch.inference_mode():
    out = model.generate(**prompt, max_new_tokens=60, do_sample=False)
print(tokenizer.decode(out[0, prompt["input_ids"].shape[1]:], skip_special_tokens=True))
```

```text
134,515,008 weights, an nn.Module: True
numbers in (1, 5)   scores out (1, 5, 49152)
  87.4%  ' cold'
   3.9%  ' cool'
   0.8%  ' dry'
   0.5%  ' warm'
Here are three things to pack for a rainy walk:

1. Rainproof walking shoes or sandals
2. Rain jacket or rain pants
3. Rain gear (rain boots, rain pants, etc.)

Remember, it's always a good idea to check the weather forecast before heading
```

The first half shows what such a model really does. Five numbers go in, and for each place 49,152 scores come out, one for each piece of text it knows. The last place holds the guess for what comes next. `generate` does this again and again, and adds a word each time.

The second half shows the preparation again. A chat model has seen conversations in one fixed format, with special marks for who is speaking. `apply_chat_template` writes them. Without it, the model often continues your question instead of answering it.

As you can see, a model with 135 million weights has manners but not much sense. (Sandals?) The same ten lines run a model fifty times larger, if you have the memory. [How big is a model](/ai/pytorch/models/) shows how to work that out before you download it.

## Where to find models

| Where | What | How |
| --- | --- | --- |
| `torchvision.models` | well-known networks for pictures, detection, video | `resnet18(weights=ResNet18_Weights.DEFAULT)` |
| [timm](https://huggingface.co/docs/timm) | over a thousand image networks, one way to call them | `timm.create_model("...", pretrained=True, num_classes=0)` |
| [Hugging Face](https://huggingface.co/models) | text, sound, pictures, everything else | `AutoModel.from_pretrained("...")` |

Before you use one, read its page. Three questions are enough: What was it trained on? What does the **licence** allow, also for paid work? How large is it? Of two models that are nearly as good, take the smaller one.

## Mistakes that bite

- **Your own preparation.** Use the one that comes with the weights.
- **`eval()` forgotten.** Models from `torchvision` start in training mode. `from_pretrained` calls `eval()` for you, but the next `train()` undoes it.
- **`pretrained=True` in old guides.** `torchvision` now wants `weights=...`. And `resnet18()` without it gives you an empty network with random weights, and no warning.
- **Blue faces.** OpenCV loads colours as blue, green, red. The networks expect red, green, blue. There is no error, and how much it hurts depends on the picture. Our satellite pictures were sorted as well as before. The corgi became an Eskimo dog.
- **`trust_remote_code=True`.** That runs Python code from the model's author on your computer. `torch.hub.load` does as well. Look at the code, or take a model that doesn't need it.
- **Trusting the percentage.** Show the first network a photo of your breakfast, and it will be 40% sure of something. It can only choose from its 1000 names, and "none of them" isn't one.

## Your turn

Your shop has 5,000 photos of furniture. You want a button that says "more like this". You have no labels and no GPU. What do you do once, what do you do on each click, and roughly how much memory does it need?

<details class="check">
<summary>An answer</summary>
<p>Once: send all the photos through a pretrained network without its last layer, in batches, in <code>eval</code> and <code>inference_mode</code>. Bring each row to length 1 and save the block. With 512 numbers per photo that is 5,000 × 512 × 4 bytes, about 10 MB. On each click: take the row of this photo, multiply it with the whole block, and take the five highest. That is one matrix product and takes less than a millisecond. The network isn't needed for the click at all, only for new photos.</p>
</details>

## Check yourself

<details class="check">
<summary>Why does a network that has never seen a satellite picture sort them so well?</summary>
<p>To tell a thousand kinds of things apart, it had to learn edges, textures, patterns and colours. Those are useful for forests and motorways too. Only the last layer is really about dogs and mushrooms.</p>
</details>

<details class="check">
<summary>The output of a language model has the shape (1, 5, 49152). What do the scores at place 2 mean?</summary>
<p>They are the guess for the word at place 3, made from the words 0 to 2. While it writes, only the last place matters. In training, all of them count at once.</p>
</details>

<details class="check">
<summary>You search by meaning, and the best page has a score of 0.09. What do you show?</summary>
<p>Better nothing, or "no page found". Some page always has the highest score. Collect real questions, look at the scores of the right and the wrong answers, and put the limit in between.</p>
</details>
