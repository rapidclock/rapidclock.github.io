---
title: "Feeding It Data"
description: "A Dataset answers two questions, a DataLoader does the rest. Read a CSV with gaps, pad sentences of different lengths, show rare cases more often, change pictures on the fly, and stream a file that is too big for memory."
level: Beginner
time: 25 min
kind: guide
requires:
  python: [torch, sklearn]
prereqs:
  - /ai/pytorch/tensors/
next:
  - /ai/pytorch/training/
---

## Why it matters

Real data comes as a folder of files, a table with gaps, or sentences of every length. A network wants neat blocks of numbers, in random order, one after the other, and quickly. Between the two stands the data loader. It is the least exciting part of a project, and the part where most of the silent mistakes are made.

## The mental model

### Step 1: The dataset answers two questions

How many examples are there? What is number `i`? A class with `__len__` and `__getitem__` answers them. So does a plain Python list. That is all a **Dataset** is. It handles one example at a time and knows nothing about batches.

### Step 2: The loader does four things

```text
sampler           picks the numbers         17, 4, 203, 88
dataset[i]        fetches each one          four separate examples
collate_fn        joins them                one block with 4 rows
workers           do this in the background, so the next batch is ready when you ask
```

You can replace each of these. The rest of this page replaces them one by one, each time because something real demands it.

### Step 3: Whatever you learn from the data, learn it from the training part

The mean you subtract, the word list, the value that fills a gap: all of it comes from the **training** rows only. If the test rows had a say, your test score is a little too good, and you won't find out before your users do. So split first, and look at the numbers second.

## From a CSV file to batches

A year of bike hires, with gaps in the temperature column:

```python
"""From a CSV file to batches, with the test rows kept out of every decision."""
import csv
import random
import tempfile
from pathlib import Path

import torch
from torch.utils.data import DataLoader, Dataset, random_split


def write_example(path: Path) -> None:
    """A year of bike hires: the kind of file a colleague sends you."""
    draw = random.Random(0)
    with path.open("w", newline="") as f:
        rows = csv.writer(f)
        rows.writerow(["weather", "degrees", "hires"])
        for _ in range(365):
            weather, degrees = draw.choice(["sun", "cloud", "rain"]), round(draw.uniform(-2, 31), 1)
            hires = int(40 + 9 * degrees + {"sun": 80, "cloud": 30, "rain": -20}[weather] + draw.gauss(0, 15))
            rows.writerow([weather, degrees if draw.random() > 0.03 else "", max(0, hires)])


class BikeHires(Dataset):
    """Answers two questions: how many days are there, and what is day number i?"""
    kinds = ["sun", "cloud", "rain"]

    def __init__(self, path: Path) -> None:
        with path.open() as f:
            self.rows = list(csv.DictReader(f))

    def __len__(self) -> int:
        return len(self.rows)

    def __getitem__(self, i: int) -> dict[str, torch.Tensor]:
        row = self.rows[i]
        return {"weather": torch.tensor(self.kinds.index(row["weather"])),
                "degrees": torch.tensor(float(row["degrees"] or "nan")),
                "hires": torch.tensor(float(row["hires"]))}


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        write_example(Path(folder) / "hires.csv")
        days = BikeHires(Path(folder) / "hires.csv")
    print(len(days), "days, the first one:", {k: v.item() for k, v in days[0].items()})

    train, test = random_split(days, [0.8, 0.2], generator=torch.Generator().manual_seed(0))
    known = torch.stack([day["degrees"] for day in train])
    mean = known.nanmean()                       # from the training days only
    print("missing in training:", known.isnan().sum().item(), "  mean:", round(mean.item(), 1))

    loader = DataLoader(train, batch_size=32, shuffle=True, generator=torch.Generator().manual_seed(0))
    batch = next(iter(loader))
    degrees = torch.where(batch["degrees"].isnan(), mean, batch["degrees"])
    print("one batch:", {k: tuple(v.shape) for k, v in batch.items()}, "  gaps left:", degrees.isnan().sum().item())
    print(len(train), "days make", len(loader), "batches; the last one has", len(train) % 32)
```

```text
365 days, the first one: {'weather': 1, 'degrees': 23.0, 'hires': 266.0}
missing in training: 11   mean: 14.7
one batch: {'weather': (32,), 'degrees': (32,), 'hires': (32,)}   gaps left: 0
292 days make 10 batches; the last one has 4
```

Look at what each example returned: a dictionary. The loader kept the names and joined each entry on its own. With names, nobody has to remember that the temperature was the second item.

The categories became numbers, 0 for sun and so on. Those numbers are names and not amounts: rain is not twice as much as cloud. The page on [networks for tables](/ai/pytorch/tables-and-images/) shows what to do with them.

## Sentences of different lengths

Four reviews, with 3, 2, 9 and 1 words. A block of numbers has to be a rectangle. The function that joins examples is called `collate_fn`, and here it needs to be yours. It pads the short rows with zeros, and it returns a second block that says which entries are real:

```python
"""Rows of different lengths: pad them, and remember which entries are real."""
import torch
from torch.nn.utils.rnn import pad_sequence
from torch.utils.data import DataLoader

REVIEWS = [("lovely quiet room", 1), ("never again", 0), ("the bed was too short and the tap dripped", 0), ("fine", 1)]
WORDS = {word: n for n, word in enumerate(sorted({w for text, _ in REVIEWS for w in text.split()}), start=1)}


def encode(review: tuple[str, int]) -> tuple[torch.Tensor, int]:
    text, liked = review
    return torch.tensor([WORDS[w] for w in text.split()]), liked


def collate(samples: list[tuple[torch.Tensor, int]]) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
    """Called with a list of what the dataset returned. Returns one batch."""
    texts, liked = zip(*samples)
    ids = pad_sequence(texts, batch_first=True, padding_value=0)
    return ids, ids != 0, torch.tensor(liked)


if __name__ == "__main__":
    dataset = [encode(r) for r in REVIEWS]       # a plain list has a length and an index: enough
    try:
        next(iter(DataLoader(dataset, batch_size=4)))
    except RuntimeError as err:
        print("without collate:", str(err).split(",")[0])
    ids, real, liked = next(iter(DataLoader(dataset, batch_size=4, collate_fn=collate)))
    print(ids)
    print("real words in each row:", real.sum(dim=1).tolist())

    numbers = ids.float()
    print("mean with the padding:   ", [round(v, 1) for v in numbers.mean(dim=1).tolist()])
    print("mean of real words only: ", [round(v, 1) for v in ((numbers * real).sum(dim=1) / real.sum(dim=1)).tolist()])
```

```text
without collate: stack expects each tensor to be equal size
tensor([[ 6,  8,  9,  0,  0,  0,  0,  0,  0],
        [ 7,  1,  0,  0,  0,  0,  0,  0,  0],
        [12,  3, 14, 13, 10,  2, 12, 11,  4],
        [ 5,  0,  0,  0,  0,  0,  0,  0,  0]])
real words in each row: [3, 2, 9, 1]
mean with the padding:    [2.6, 0.9, 9.0, 0.6]
mean of real words only:  [7.7, 4.0, 9.0, 5.0]
```

The last two lines are the reason for the mask. (The averages of word numbers mean nothing. They stand in for the word vectors that a model would average.) Without the mask, the zeros count, and the result depends on how long **somebody else's** review was. Keep the mask next to the data all the way into the model.

## When the interesting cases are rare

One payment in fifty is fraud. In a batch of 100 there are two, and sometimes none. A network that always says "fine" is right 98% of the time. So at the usual limit of 50% even a good network hardly ever says "fraud". A sampler with weights draws the rare class more often:

```python
"""One in fifty payments is fraud. Show the network more of them."""
import torch
from torch.utils.data import DataLoader, TensorDataset, WeightedRandomSampler

if __name__ == "__main__":
    torch.manual_seed(0)
    fraud = (torch.rand(10_000) < 0.02).long()
    payments = TensorDataset(torch.randn(10_000, 5), fraud)

    weight_of_class = 1 / fraud.bincount()       # the rarer, the heavier
    sampler = WeightedRandomSampler(weight_of_class[fraud], num_samples=len(fraud))

    for name, loader in [("shuffled", DataLoader(payments, batch_size=100, shuffle=True)),
                         ("weighted", DataLoader(payments, batch_size=100, sampler=sampler))]:
        share = torch.tensor([y.float().mean() for _, y in loader])
        print(f"{name}: {share.mean():4.0%} fraud on average, batches with none: {(share == 0).sum().item()}")
```

```text
shuffled:   2% fraud on average, batches with none: 11
weighted:  51% fraud on average, batches with none: 0
```

There is a price. The model now believes that half of all payments are fraud, so its percentages are wrong. Its **order**, from most to least suspicious, is still good. Use it for ranking, or correct the percentages afterwards. Before you do any of this, try the free way: train on the data as they are, and lower the limit, from 50% to 5% for example. Often that finds the same cases, and the percentages stay right. And never weight the data you test with.

## A different picture every time

`__getitem__` is ordinary code, so it may return something slightly different on each call. A digit moved by one pixel is still the same digit, and the network sees more variety than you collected:

```python
"""A Dataset can return a slightly different picture every time it is asked."""
import torch
import torch.nn.functional as F
from sklearn.datasets import load_digits
from torch.utils.data import Dataset


class ShiftedDigits(Dataset):
    def __init__(self, train: bool) -> None:
        digits = load_digits()
        self.x = torch.tensor(digits.images, dtype=torch.float32) / 16
        self.y = torch.tensor(digits.target)
        self.train = train

    def __len__(self) -> int:
        return len(self.y)

    def __getitem__(self, i: int) -> tuple[torch.Tensor, torch.Tensor]:
        x = self.x[i]
        if self.train:                           # never for the data you measure with
            top, left = torch.randint(3, (2,)).tolist()
            x = F.pad(x, (1, 1, 1, 1))[top:top + 8, left:left + 8]      # an empty edge all round, then cut out 8 by 8
        return x, self.y[i]


if __name__ == "__main__":
    torch.manual_seed(1)
    data = ShiftedDigits(train=True)
    first, second = data[0][0], data[0][0]
    for left, right in zip(first, second):
        print("  ".join("".join(" .:oO@"[int(v * 5)] for v in row) for row in (left, right)))
    print("the same digit, asked for twice. Label:", data[0][1].item())
```

```text
 .O:
 OOoO.     .O:
 O  o:     OOoO.
.o  ::     O  o:
.:  ::    .o  ::
.o  o:    .:  ::
 O.oo     .o  o:
 .Oo       O.oo
the same digit, asked for twice. Label: 0
```

What leaves the picture on one side is gone. `x.roll(...)` would be shorter, but it brings those points back on the other side, and a 7 would carry a piece of its bar under its foot.

This is **augmentation**. Two rules: change only what doesn't change the answer (a 6 turned upside down is a 9), and switch it off for the data you measure with. For photos, `torchvision.transforms.v2` has the usual changes ready: `v2.RandomResizedCrop`, `v2.RandomHorizontalFlip`, `v2.ColorJitter`.

## When there is no number i

A log file of 500 GB has no length you know and no line 17 that you can jump to. For that there is `IterableDataset`: it only knows how to give you the next one. It comes with a trap. Every worker gets a copy of the dataset, and each of them reads all of it:

```python
"""A stream read by two workers arrives twice, unless they share the work."""
import torch
from torch.utils.data import DataLoader, IterableDataset, get_worker_info


class Lines(IterableDataset):
    """Reads one item after the other. There is no length and no number i."""
    def __init__(self, share: bool) -> None:
        self.share = share

    def __iter__(self):
        me = get_worker_info()                   # None in the main process
        for n in range(8):                       # stands in for the lines of a huge file
            if self.share and me and n % me.num_workers != me.id:
                continue
            yield n


if __name__ == "__main__":
    for share in (False, True):
        loader = DataLoader(Lines(share), batch_size=4, num_workers=2)
        print("shared:" if share else "naive: ", sorted(torch.cat(list(loader)).tolist()))
```

```text
naive:  [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7]
shared: [0, 1, 2, 3, 4, 5, 6, 7]
```

With two workers, every example is seen twice. With eight, eight times. Nothing complains. `get_worker_info()` tells each worker who it is, so that they can share the work.

## Making it fast

| Setting | What it does | When |
| --- | --- | --- |
| `num_workers=4` | four processes prepare batches in advance | reading or decoding takes time. For numbers that are in memory already, `0` is faster |
| `persistent_workers=True` | keeps them alive between epochs | starting them takes longer than an epoch |
| `pin_memory=True` | speeds up the copy to an NVIDIA GPU | only there |
| `drop_last=True` | leaves out the last, smaller batch | the model has batch normalisation, or you use `torch.compile` |

To find out whether data is your problem, run through the loader once **without a model** and take the time. If that takes nearly as long as training, no GPU will help you.

If the whole dataset fits into memory as tensors, you may not need a loader at all. `for rows in torch.randperm(len(x)).split(64)` gives you shuffled batches, and it is the fastest way there is. The small programs in this section do just that.

## Mistakes that bite

- **No main guard.** On a Mac and on Windows, and on Linux from Python 3.14 on, each worker starts by importing your script again. Without `if __name__ == "__main__":` around the training code, every worker would begin the whole training once more. Python stops it with "An attempt has been made to start a new process before ...". With an older Python on Linux the same script works, which is why it tends to break on somebody else's computer.
- **Preparing with the test rows.** See Step 3. The usual form is `x = (x - x.mean()) / x.std()` in the line **before** the split.
- **The same thing on both sides of the split.** Ten photos of one patient, eight in training and two in the test: the network recognises the patient. Split by patient, by customer or by day, not by row.
- **A forgotten `shuffle=True`.** If the file is sorted by class, each batch holds a single class, and the network forgets the others in turn.
- **Heavy work in `__getitem__`.** It runs again in every epoch. Decode and resize once, save the result, and read that.
- **Augmentation left on when measuring.** The score changes from one run to the next.

## Your turn

Make a dataset of the numbers 0 to 99 and a `collate_fn` that returns two tensors: the numbers, and their squares. Then ask the loader for batches of 30 and print the length of each. How many batches come out, and how long is the last?

<details class="check" markdown="1">
<summary>The program</summary>

```python
import torch
from torch.utils.data import DataLoader


def with_squares(numbers: list[int]) -> tuple[torch.Tensor, torch.Tensor]:
    n = torch.tensor(numbers)
    return n, n ** 2


if __name__ == "__main__":
    loader = DataLoader(range(100), batch_size=30, collate_fn=with_squares)
    print([len(n) for n, _ in loader])
    print(next(iter(loader))[1][:5])
```

```text
[30, 30, 30, 10]
tensor([ 0,  1,  4,  9, 16])
```

`range(100)` has a length and an index, so it is a dataset already.

</details>

## Check yourself

<details class="check">
<summary>Your loader works with num_workers=0, but with 4 workers and an IterableDataset one epoch suddenly has four times as many batches. Why?</summary>
<p>Each worker reads the whole stream. Split it with <code>get_worker_info()</code>: worker k takes the items whose number leaves the remainder k.</p>
</details>

<details class="check">
<summary>You scale all the data to mean 0, then split it. The test score is excellent. What is wrong?</summary>
<p>The mean and the spread contain information about the test rows. Split first, and use the training rows only for both numbers. Often the difference is small. With few rows, or with steps such as choosing columns, it is large.</p>
</details>

<details class="check">
<summary>Where would you put the code that turns a file name into a tensor: in __init__, in __getitem__ or in collate_fn?</summary>
<p>In <code>__getitem__</code>. In <code>__init__</code> it would load everything before the first batch. In <code>collate_fn</code> it could be done, but then each example can no longer be looked at on its own.</p>
</details>

<details class="check">
<summary>A model for reviews gives a different answer for the same review, depending on which other reviews are in the batch. What is the likely reason?</summary>
<p>Padding. The length of the longest neighbour decides how many zeros are added, and the model counts them. The mask is missing or used the wrong way round.</p>
</details>
