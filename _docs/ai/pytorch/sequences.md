---
title: "Networks for Sequences"
description: "Text, sound and measurements over time: a GRU, attention in one call, a small transformer that invents city names, and the padding and mask mistakes that nobody warns you about."
level: Intermediate
time: 35 min
kind: guide
requires:
  python: [torch]
prereqs:
  - /ai/pytorch/tables-and-images/
next:
  - /ai/pytorch/saving/
---

## Why it matters

"Dog bites man" and "man bites dog" have the same words. A sentence, a song or a heartbeat is not a bag of values. The order carries the meaning, and the piece that matters may be far away: the name at the start of a letter decides who "she" is on page three.

PyTorch has three kinds of layers for this, and one task on this page shows how much the choice matters. The rest is about using them without falling into the two classic traps: padding, and masks that mean the opposite of what you think.

## The mental model

### Step 1: The shape has a new direction

A batch of sequences has the shape `(batch, time, features)`: 32 sentences, 20 words each, 64 numbers for each word. Text starts as `(32, 20)` whole numbers, and `nn.Embedding` turns each of them into a vector.

Beware: PyTorch's older layers expect the time **first** unless you write `batch_first=True`. If you forget it, there's no error. The network then reads across your 32 sentences as if they were one.

### Step 2: Three ways to pass something on

| Layer | How word 20 hears about word 1 | Strong at |
| --- | --- | --- |
| `nn.Conv1d` | it doesn't, unless the windows of several layers reach that far | short local patterns, sound |
| `nn.GRU`, `nn.LSTM` | through a memory that is updated 19 times on the way | streams, small devices |
| attention | it looks there directly | nearly everything else |

### Step 3: Attention needs to be told two things

It sees all words at once. So it doesn't know their **order**, and you have to add it. And it can look at things that it **shouldn't** see: padding, or, if it is supposed to predict the next word, that very word. Masks close those doors.

The way attention works inside is explained in [Attention](/ai/transformers/attention/). Here we use it.

## One task, three networks

Twelve pairs of a name and a number, then one of the names again. Which number stood next to it? You do this whenever you look up a phone number.

```python
"""One task, three kinds of network: find a name in a list, and say the number next to it."""
import torch
import torch.nn.functional as F
from torch import nn

NAMES, ENTRIES, UNKNOWN = 20, 12, 10


def make(n: int) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
    """Twelve entries such as (Ana, 7), then one name with no number: what is it?"""
    name = torch.rand(n, NAMES).argsort(dim=1)[:, :ENTRIES]
    number = torch.randint(10, (n, ENTRIES))
    asked = torch.randint(ENTRIES, (n, 1))
    answer = number.gather(1, asked)
    return (torch.cat([name, name.gather(1, asked)], dim=1),
            torch.cat([number, torch.full((n, 1), UNKNOWN)], dim=1), answer.squeeze(1))


class Net(nn.Module):
    def __init__(self, kind: str, width: int = 64) -> None:
        super().__init__()
        self.kind = kind
        self.name, self.number = nn.Embedding(NAMES, width), nn.Embedding(11, width)
        if kind == "convolution":
            self.body = nn.Sequential(nn.Conv1d(width, width, 5, padding=2), nn.ReLU(),
                                      nn.Conv1d(width, width, 5, padding=2), nn.ReLU())
        elif kind == "GRU":
            self.body = nn.GRU(width, 128, batch_first=True)
        else:
            layer = nn.TransformerEncoderLayer(width, nhead=4, dim_feedforward=128, dropout=0.0,
                                               batch_first=True, norm_first=True)
            self.body = nn.TransformerEncoder(layer, num_layers=2, enable_nested_tensor=False)
        self.out = nn.Linear(128 if kind == "GRU" else width, 10)

    def forward(self, name: torch.Tensor, number: torch.Tensor) -> torch.Tensor:
        x = self.name(name) + self.number(number)                   # (batch, 13, 64)
        if self.kind == "convolution":
            x = self.body(x.transpose(1, 2)).transpose(1, 2)        # Conv1d wants (batch, 64, 13)
        elif self.kind == "GRU":
            x, _ = self.body(x)
        else:
            x = self.body(x)
        return self.out(x[:, -1])                                   # what is known at the question


if __name__ == "__main__":
    for kind in ["convolution", "GRU", "attention"]:
        torch.manual_seed(0)
        net = Net(kind)
        optimiser = torch.optim.AdamW(net.parameters(), lr=2e-3)
        for _ in range(700):
            name, number, answer = make(128)
            loss = F.cross_entropy(net(name, number), answer)
            optimiser.zero_grad()
            loss.backward()
            nn.utils.clip_grad_norm_(net.parameters(), 1.0)
            optimiser.step()
        with torch.inference_mode():
            name, number, answer = make(2000)
            right = (net(name, number).argmax(dim=1) == answer).float().mean()
        print(f"{kind:12} {sum(p.numel() for p in net.parameters()):7,} weights   right {right:4.0%}")
```

```text
convolution   43,722 weights   right  18%
GRU           77,770 weights   right  26%
attention     69,578 weights   right 100%
```

A blind guess would be right 10% of the time. The convolution only sees the last few entries. The GRU has to carry twelve pairs in its memory, because it doesn't know which one will be asked for. With more training it gets better. Attention waits for the question, and then looks for the name. That is why it took over.

It isn't always the best choice. Its cost grows with the **square** of the length, and with little data it has more to learn from scratch.

## The last column is not the last word

A GRU returns its memory after each step. For one answer per row, people take the last step: `states[:, -1]`. With rows of different length, that is the state after many steps of padding.

The task: money goes in and out. Is there anything left at the end?

```python
"""A GRU reads rows of different lengths. The last column is not the last word."""
import torch
import torch.nn.functional as F
from torch import nn


def make(n: int, longest: int = 40, columns: int = 200) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
    """Money in and out. Question: is the balance above zero at the end?"""
    length = torch.randint(2, longest + 1, (n,))
    real = torch.arange(columns)[None, :] < length[:, None]
    moves = torch.randn(n, columns) * real                  # zeros after the end
    return moves[:, :, None], length, (moves.sum(dim=1) > 0).long()


class Reader(nn.Module):
    def __init__(self, use_length: bool) -> None:
        super().__init__()
        self.gru = nn.GRU(input_size=1, hidden_size=32, batch_first=True)
        self.out = nn.Linear(32, 2)
        self.use_length = use_length

    def forward(self, x: torch.Tensor, length: torch.Tensor) -> torch.Tensor:
        states, _ = self.gru(x)                             # (batch, time, 32): what it knows after each step
        last = length - 1 if self.use_length else torch.full_like(length, x.shape[1] - 1)
        return self.out(states[torch.arange(len(x)), last])


if __name__ == "__main__":
    for use_length in (False, True):
        torch.manual_seed(0)
        x, length, y = make(2000)
        model = Reader(use_length)
        optimiser = torch.optim.AdamW(model.parameters(), lr=5e-3)
        for _ in range(5):
            for rows in torch.randperm(len(x)).split(64):
                loss = F.cross_entropy(model(x[rows], length[rows]), y[rows])
                optimiser.zero_grad()
                loss.backward()
                optimiser.step()
        with torch.inference_mode():
            x, length, y = make(2000)
            right = model(x, length).argmax(dim=1) == y
        print("state at the real end: " if use_length else "state at the last column:",
              f"short rows {right[length <= 20].float().mean():.0%}, all rows {right.float().mean():.0%}")
```

```text
state at the last column: short rows 48%, all rows 47%
state at the real end:  short rows 99%, all rows 98%
```

Each row has at most 40 moves, and the table has 200 columns. With the last column, the network has learnt nothing at all, and there was no message. With less padding it is a matter of luck: in a table with 80 columns and up to 80 moves, the same network ended anywhere between 51% and 93%, depending on the seed and the computer. So the fault can also hide behind a result that looks fair. The line to remember is `states[torch.arange(len(x)), length - 1]`: for each row its own last step.

## Attention in one call

`F.scaled_dot_product_attention` is the fast version that all modern models use. `is_causal=True` lets each word look only at itself and at those before it. For padding you hand over a mask. And there it gets confusing:

```python
"""Attention in one call, and two masks that mean the opposite of each other."""
import torch
import torch.nn.functional as F
from torch import nn

if __name__ == "__main__":
    torch.manual_seed(0)
    words = torch.randn(1, 4, 8)                            # one sentence, 4 words, 8 numbers each

    out = F.scaled_dot_product_attention(words, words, words, is_causal=True)
    changed = words.clone()
    changed[0, 3] = 100.0                                   # a different last word
    again = F.scaled_dot_product_attention(changed, changed, changed, is_causal=True)
    print("words whose result changed:", (out != again).any(dim=2).nonzero()[:, 1].tolist())

    real = torch.tensor([[True, True, True, False]])        # the 4th word is padding
    ours = F.scaled_dot_product_attention(words, words, words, attn_mask=real[:, None, :])
    layer = nn.MultiheadAttention(8, 1, batch_first=True)
    for name, mask in [("~real", ~real), ("real ", real)]:
        _, looked_at = layer(words, words, words, key_padding_mask=mask)
        print(f"MultiheadAttention with {name}: weight on each word", [round(w, 2) for w in looked_at[0, 0].tolist()])
    looked_at = (words @ words.transpose(1, 2) / 8 ** 0.5).masked_fill(~real[:, None, :], float("-inf")).softmax(dim=2)
    print("scaled_dot_product_attention took real:", torch.allclose(ours, looked_at @ words))
```

```text
words whose result changed: [3]
MultiheadAttention with ~real: weight on each word [0.38, 0.28, 0.34, 0.0]
MultiheadAttention with real : weight on each word [0.0, 0.0, 0.0, 1.0]
scaled_dot_product_attention took real: True
```

The first line shows that the causal mask works: we changed the last word, and only the result of the last word changed. The rest is the trap:

| Where | `True` means |
| --- | --- |
| `scaled_dot_product_attention(attn_mask=...)` | **look** at it |
| `nn.MultiheadAttention`, `nn.TransformerEncoder(key_padding_mask / src_key_padding_mask=...)` | **ignore** it |
| Hugging Face `attention_mask` | 1 = look at it |

With the wrong one, the network looks **only** at the padding. It still trains, and still gives answers. Test it as this program does: change something that the network must not see, and check that the output stays the same.

## Order has to be added

```python
"""Attention alone does not know the order of the words."""
import torch
from torch import nn

if __name__ == "__main__":
    torch.manual_seed(0)
    word = nn.Embedding(5, 16)
    place = nn.Embedding(3, 16)
    layer = nn.TransformerEncoderLayer(16, nhead=2, dim_feedforward=32, dropout=0.0, batch_first=True)
    dog, bites, man = 0, 1, 2
    a, b = torch.tensor([[dog, bites, man]]), torch.tensor([[man, bites, dog]])

    def summary(ids: torch.Tensor, with_place: bool) -> torch.Tensor:
        x = word(ids) + (place(torch.arange(3)) if with_place else 0)
        return layer(x).mean(dim=1)

    for with_place in (False, True):
        gap = (summary(a, with_place) - summary(b, with_place)).abs().max().item()
        print("with places:   " if with_place else "without places:", "same" if gap < 1e-5 else "different")
```

```text
without places: same
with places:    different
```

Without places, "dog bites man" and "man bites dog" are the same to attention. A second embedding, one vector for each place, fixes that. Larger models turn the vectors instead of adding something ([rotary positions](/ai/transformers/transformer-architecture/)), for the same reason.

## A small transformer that writes

This one puts everything together. It reads about 400 names of cities, letter by letter, and learns to guess the next letter. (They come from Python's list of time zones. Windows doesn't have that list, so run `pip install tzdata` there first. If your list differs a little from ours, so will the invented names.) Then you let it guess, add its guess to the text, and ask again. A large language model does the same thing with more of everything.

```python
"""A small transformer that writes: it reads city names and invents new ones."""
from zoneinfo import available_timezones

import torch
import torch.nn.functional as F
from torch import nn

CITIES = sorted({zone.split("/")[-1].replace("_", " ").lower() for zone in available_timezones()
                 if zone.startswith(("Europe/", "Asia/", "Africa/", "America/", "Australia/"))})
LETTERS = ["."] + sorted(set("".join(CITIES)))              # the dot starts and ends every name
LENGTH = 16


class Block(nn.Module):
    def __init__(self, width: int, heads: int) -> None:
        super().__init__()
        self.heads = heads
        self.norm1, self.norm2 = nn.LayerNorm(width), nn.LayerNorm(width)
        self.query_key_value = nn.Linear(width, 3 * width)
        self.mix = nn.Linear(width, width)
        self.think = nn.Sequential(nn.Linear(width, 4 * width), nn.GELU(), nn.Linear(4 * width, width))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        batch, time, width = x.shape
        parts = self.query_key_value(self.norm1(x)).view(batch, time, 3, self.heads, width // self.heads)
        q, k, v = parts.permute(2, 0, 3, 1, 4)              # each (batch, heads, time, width of a head)
        looked = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        x = x + self.mix(looked.transpose(1, 2).reshape(batch, time, width))
        return x + self.think(self.norm2(x))


class Writer(nn.Module):
    def __init__(self, width: int = 64) -> None:
        super().__init__()
        self.letter, self.place = nn.Embedding(len(LETTERS), width), nn.Embedding(LENGTH, width)
        self.blocks = nn.Sequential(Block(width, 4), Block(width, 4))
        self.out = nn.Linear(width, len(LETTERS))

    def forward(self, ids: torch.Tensor) -> torch.Tensor:
        return self.out(self.blocks(self.letter(ids) + self.place(torch.arange(ids.shape[1]))))


@torch.inference_mode()
def invent(model: Writer) -> str:
    ids = [0]
    while len(ids) < LENGTH and (len(ids) == 1 or ids[-1] != 0):
        chances = (model(torch.tensor([ids]))[0, -1] / 0.8).softmax(dim=0)
        ids.append(torch.multinomial(chances, 1).item())
    return "".join(LETTERS[i] for i in ids).strip(".")


if __name__ == "__main__":
    torch.manual_seed(0)
    rows = torch.zeros(len(CITIES), LENGTH + 1, dtype=torch.long)
    for row, city in zip(rows, CITIES):
        ids = [LETTERS.index(c) for c in city[:LENGTH - 1]]
        row[1:len(ids) + 1] = torch.tensor(ids)
        row[len(ids) + 2:] = -100                           # after the closing dot, nothing counts
    model = Writer()
    optimiser = torch.optim.AdamW(model.parameters(), lr=2e-3)
    for step in range(241):
        batch = rows[torch.randint(len(rows), (64,))]
        loss = F.cross_entropy(model(batch[:, :-1].clamp(min=0)).flatten(0, 1), batch[:, 1:].flatten())
        optimiser.zero_grad()
        loss.backward()
        optimiser.step()
        if step % 80 == 0:
            print(f"step {step}: loss {loss.item():.2f}")
    invented = {invent(model) for _ in range(30)} - set(CITIES)
    print(len(CITIES), "cities read. Invented:", ", ".join(sorted(invented)[:10]))
```

```text
step 0: loss 3.77
step 80: loss 2.21
step 160: loss 1.43
step 240: loss 1.00
400 cities read. Invented: comosiclopa, gabosata, hevlka, ilabiv, lusano, macago, malago, monrova, nicoskin, nicua
```

Things to look for in the code:

- **The target is the input, moved by one**: `batch[:, :-1]` goes in, and `batch[:, 1:]` should come out. So one row trains up to 16 guesses at once.
- **`is_causal=True`** is what keeps it honest. Without it, each letter could see the next one, the loss would drop to almost nothing, and the model would write rubbish.
- **-100** marks the places after the end. `cross_entropy` skips them.
- **`/ 0.8`** makes likely letters a little likelier. [Sampling](/ai/transformers/sampling/) is about that number.

[Build a GPT](/ai/transformers/build-a-gpt/) goes through such a network piece by piece, and the [capstone](/ai/capstone/) trains one that you can chat with.

## Mistakes that bite

- **`batch_first` forgotten.** The output has the same shape either way, so it doesn't help to look at that. Change one row of the batch: only the output of this row may change. With a GRU, you can also look at the final state. For a batch of 2 and a length of 5, `(1, 2, ...)` is right and `(1, 5, ...)` is wrong.
- **Masks the wrong way round.** See above.
- **The future leaks in.** If the loss of a model that writes falls below what seems possible within minutes, look at the mask first, and at the shift by one second.
- **`dropout` in a GRU with one layer.** It works only between layers. With `num_layers=1` nothing happens, apart from a warning.
- **The memory of a GRU across batches.** If you hand the final state on to the next batch, `detach()` it. Otherwise the way back leads into the batch before, and the second `backward()` stops with `Trying to backward through the graph a second time`.
- **A sequence that is longer than the table of places.** `Embedding(16, ...)` knows 16 places. The 17th stops with `index out of range in self`.

## Your turn

In `invent`, change the 0.8 to 0.1, and then to 2.0. What do you expect to see? Try it, and compare.

<details class="check" markdown="1">
<summary>What happened here</summary>

```text
0.1   macaio
0.8   comosiclopa, gabosata, hevlka, ilabiv, lusano, macago, malago ...
2.0   asmesmelst, curno xene, gbiblur, gratelyatod, helnif crtynq, illbui ...
```

At 0.1 it nearly always takes the most likely letter, so you get the same few names again and again. The 30 tries gave only five different ones. Four of them exist, such as Thimphu and Tehran, and the program leaves those out. At 2.0 the unlikely letters get a real chance, and the names fall apart. The network is the same all three times. Only the dice are different.

</details>

## Check yourself

<details class="check">
<summary>You change the last word of a sentence, and the output for the first word changes. Is that a mistake?</summary>
<p>It depends on the job. A model that classifies whole sentences may look in both directions. A model that predicts the next word must not. For that one, it means that the causal mask is missing.</p>
</details>

<details class="check">
<summary>Why does the GRU have to remember all twelve pairs, and attention doesn't?</summary>
<p>The question comes last. The GRU reads from left to right and can't go back, so it has to store everything that could be asked. Attention keeps all the entries and picks the right one once it knows the question.</p>
</details>

<details class="check">
<summary>What does flatten(0, 1) do in the loss of the city model, and why is it there?</summary>
<p>The scores have the shape (64, 16, letters). <code>cross_entropy</code> wants one row for each guess, so the first two directions become one: 1,024 guesses. The target is flattened in the same way, and the pairs stay together.</p>
</details>

<details class="check">
<summary>Your sentences have between 5 and 500 words. What do you do so that most of the work isn't padding?</summary>
<p>Put sentences of similar length into the same batch, and pad only up to the longest of that batch, inside <code>collate_fn</code>. The few very long ones are cut off, or get a smaller batch.</p>
</details>
