"""Figures of Stage 14, Probability and statistics."""

from __future__ import annotations

import math
import random

from . import Axes, Fig, figure, show
from .stage_12 import _Open
from .stage_13 import _bell_at, _curve, _plate, _under


# -- 14.1 outcomes, events and the rules of probability ----------------------------


def _grid(f, x, y, size, colour_of):
    """The 36 throws of two dice as squares, blue die to the right, red die upwards."""
    for i in range(6):
        for j in range(6):
            c = colour_of(i + 1, j + 1)
            f.rect(x + i * size + 2, y + (5 - j) * size + 2, size - 4, size - 4, c or "muted", c, 1.8 if c else 0.9)
            f.text(x + (i + 0.5) * size, y + (5.5 - j) * size, str(i + j + 2), c or "muted", 13.5, bold=bool(c))
    for k in range(6):
        f.text(x + (k + 0.5) * size, y + 6 * size + 14, str(k + 1), "ink", 13)
        f.text(x - 12, y + (5.5 - k) * size, str(k + 1), "ink", 13)


@figure("pb-grid")
def _():
    f = Fig(600, 300, "A square of six by six small squares, one for each throw of two dice, with the sum written in it. The six squares with the sum 7 lie on a line that falls from the upper left to the lower right. The last column and the top row, together eleven squares, hold the throws with at least one six.")
    _grid(f, 66, 16, 40, lambda i, j: "active" if i + j == 7 else ("path" if 6 in (i, j) else None))
    f.text(186, 286, "blue die", "ink", 13.5)
    f.text(24, 136, "red", "ink", 13.5)
    f.text(24, 153, "die", "ink", 13.5)
    f.rect(342, 64, 18, 18, "active", "active", 1.8)
    f.text(370, 73, "the sum is 7: 6 of 36", "active", 14, "start", bold=True)
    f.rect(342, 104, 18, 18, "path", "path", 1.8)
    f.text(370, 113, "at least one six:", "path", 14, "start", bold=True)
    f.text(370, 134, "these 9, and (1, 6), (6, 1)", "path", 14, "start")
    f.text(342, 184, "Number in a square:", "ink", 13.5, "start")
    f.text(342, 204, "the sum of the two dice", "ink", 13.5, "start")
    return f


@figure("pb-overlap")
def _():
    f = Fig(520, 210, "A frame with two overlapping areas, A on the left and B on the right. The part that both share is marked as A and B.")
    f.rect(12, 12, 496, 186, "ink", None, 1.4)
    f.rect(70, 48, 230, 112, "path", "path", 2.4)
    f.rect(220, 68, 210, 112, "active", "active", 2.4)
    f.rect(220, 68, 80, 92, "done", "done", 2.4)
    f.text(140, 104, "A", "path", 18, bold=True)
    f.text(372, 126, "B", "active", 18, bold=True)
    f.text(260, 105, "A and", "done", 13.5, bold=True)
    f.text(260, 123, "B", "done", 13.5, bold=True)
    f.text(470, 34, "neither", "muted", 13.5)
    return f


@figure("pb-tree")
def _():
    f = Fig(620, 268, "A tree with two steps. First bulb: dead with 3 tenths, good with 7 tenths. After a dead one: dead with 2 ninths, good with 7 ninths. After a good one: dead with 3 ninths, good with 6 ninths. At the ends stand 6, 21, 21 and 42 ninetieths.")
    y1 = {"dead": 74, "good": 194}
    ends = [("dead", "dead", 40, "2/9", "3/10 · 2/9 = 6/90"), ("dead", "good", 104, "7/9", "3/10 · 7/9 = 21/90"), ("good", "dead", 164, "3/9", "7/10 · 3/9 = 21/90"), ("good", "good", 228, "6/9", "7/10 · 6/9 = 42/90")]
    f.text(152, 14, "first bulb", "muted", 13)
    f.text(338, 14, "second bulb", "muted", 13)
    for name, share in (("dead", "3/10"), ("good", "7/10")):
        c = "warn" if name == "dead" else "done"
        f.line(24, 134, 122, y1[name], c, 2.6)
        f.text(60, (134 + y1[name]) / 2 + (-14 if name == "dead" else 16), share, c, 14, bold=True)
        f.text(152, y1[name], name, c, 15, bold=True)
    for a, b, y, share, end in ends:
        c = "warn" if b == "dead" else "done"
        f.line(182, y1[a], 306, y, c, 2.6)
        f.text(238, (y1[a] + y) / 2 + (-12 if y < y1[a] else 14), share, c, 14, bold=True)
        f.text(338, y, b, c, 15, bold=True)
        f.text(388, y, end, "active" if a == b == "dead" else "ink", 14, "start", bold=a == b == "dead")
    f.dot(24, 134, "ink", 5)
    return f


@figure("pb-alarm")
def _():
    f = Fig(620, 290, "The chance of an alarm against the number of nights, from 0 to 60. A straight line rises through 1 at 25 nights. The exact curve starts along it, bends and reaches 0.70 at 30 nights and 0.91 at 60. A third line stays close to 0.")
    ax = _Open(f, (52, 16, 430, 218), (0, 60), (0, 1.18))
    for v in (0, 0.5, 1):
        ax.seg(0, v, 60, v, "ink" if v in (0, 1) else "muted", 1.4 if v == 0 else 1, dash=v > 0)
        f.text(42, ax.Y(v), show(v), "muted", 13, "end")
    for k in range(0, 61, 10):
        f.text(ax.X(k), 251, str(k), "muted", 13)
    f.text(ax.X(30), 274, "nights", "ink", 13.5)
    ax.seg(0, 0, 29.5, 1.18, "warn", 2.4, dash=True)
    _curve(ax, lambda n: 1 - 0.999 ** (40 * n), 0, 60, "path", 3)
    _curve(ax, lambda n: 1 - 0.999**n, 0, 60, "done", 2.4)
    f.dot(ax.X(30), ax.Y(1 - 0.999**1200), "path", 5)
    f.text(ax.X(31), ax.Y(0.6), "0.70 after a month", "path", 14, "start", bold=True)
    f.text(ax.X(31), ax.Y(1.11), "the sum: 40 · n/1000", "warn", 14, "start", bold=True)
    f.text(ax.X(26), ax.Y(0.13), "all go off together", "done", 14, "start", bold=True)
    f.text(ax.X(60) + 8, ax.Y(0.91), "exact", "path", 14, "start", bold=True)
    return f


@figure("pb-pump")
def _():
    f = Fig(560, 180, "A chain from left to right: the box electricity with 0.98, then two boxes one above the other, pump 1 and pump 2 with 0.90 each, then the village.")
    f.line(20, 90, 60, 90, "ink", 2.4)
    f.rect(60, 62, 130, 56, "warn", "warn", 2.4)
    f.text(125, 81, "electricity", "warn", 14, bold=True)
    f.text(125, 101, "0.98", "warn", 14)
    f.line(190, 90, 230, 90, "ink", 2.4)
    f.poly([(230, 90), (230, 42), (270, 42)], "ink", None, 2.4)
    f.poly([(230, 90), (230, 138), (270, 138)], "ink", None, 2.4)
    for y, name in ((42, "pump 1"), (138, "pump 2")):
        f.rect(270, y - 28, 110, 56, "path", "path", 2.4)
        f.text(325, y - 9, name, "path", 14, bold=True)
        f.text(325, y + 11, "0.90", "path", 14)
        f.poly([(380, y), (420, y), (420, 90)], "ink", None, 2.4)
    f.line(420, 90, 466, 90, "ink", 2.4, arrow=True)
    f.text(472, 90, "the village", "done", 14.5, "start", bold=True)
    return f


@figure("pb-galileo")
def _():
    f = Fig(600, 250, "Sixteen columns for the sums 3 to 18 of three dice. Their heights are 1, 3, 6, 10, 15, 21, 25, 27, 27, 25, 21, 15, 10, 6, 3, 1. The columns for 9 and 10 are marked.")
    ways = [1, 3, 6, 10, 15, 21, 25, 27, 27, 25, 21, 15, 10, 6, 3, 1]
    for k, n in enumerate(ways):
        s, x, h = k + 3, 18 + 35.5 * k, 6.6 * n
        c = "active" if s == 10 else ("warn" if s == 9 else "path")
        f.rect(x, 206 - h, 28, h, c, c, 1.8)
        f.text(x + 14, 206 - h - 12, str(n), c, 13.5, bold=s in (9, 10))
        f.text(x + 14, 221, str(s), "ink", 13)
    f.line(12, 206, 588, 206, "ink", 1.4)
    f.text(300, 241, "sum of three dice", "ink", 13.5)
    return f


@figure("pb-round")
def _():
    f = Fig(280, 236, "Four dice at the corners of a square, A, B, C and D. Arrows run from A to B, from B to C, from C to D and from D back to A, each with the number two thirds.")
    at = {"A": (52, 46), "B": (228, 46), "C": (228, 190), "D": (52, 190)}
    sides = {"A": ("4 4 4", "4 0 0"), "B": ("3 3 3", "3 3 3"), "C": ("6 6 2", "2 2 2"), "D": ("5 5 5", "1 1 1")}
    for n, (x, y) in at.items():
        f.rect(x - 36, y - 32, 72, 64, "path", "path", 2.2)
        f.text(x, y - 18, n, "path", 15, bold=True)
        f.text(x, y + 3, sides[n][0], "ink", 13)
        f.text(x, y + 19, sides[n][1], "ink", 13)
    for a, b, (dx, dy) in (("A", "B", (0, -13)), ("B", "C", (-15, 0)), ("C", "D", (0, -13)), ("D", "A", (15, 0))):
        (x1, y1), (x2, y2) = at[a], at[b]
        w, h = (40 if x2 != x1 else 0) * (1 if x2 > x1 else -1), (36 if y2 != y1 else 0) * (1 if y2 > y1 else -1)
        f.line(x1 + w, y1 + h, x2 - w, y2 - h, "active", 3, arrow=True)
        f.text((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, "⅔", "active", 15, bold=True)
    return f


@figure("pb-hash")
def _():
    f = Fig(284, 238, "Seven shingles in a random order, one below the other. Three of them belong to both texts and four only to B. In this order the first one belongs to both texts.")
    rows = [("rose is a", 1), ("flower which is", 0), ("a rose is", 1), ("is a flower", 0), ("which is a", 0), ("is a rose", 1), ("a flower which", 0)]
    for k, (name, both) in enumerate(rows):
        y = 34 + 28 * k
        c = "active" if both else "path"
        f.rect(34, y - 11, 140, 23, c, c if k == 0 else None, 2.4 if k == 0 else 1.3)
        f.text(104, y + 1, name, c, 13.5, bold=k == 0)
        f.text(22, y + 1, str(k + 1), "muted", 13)
        f.text(186, y + 1, "in A and B" if both else "only in B", c, 13.5, "start")
    f.text(104, 12, "a random order", "ink", 13.5)
    return f


# -- 14.2 conditional probability and Bayes' rule ----------------------------------


@figure("by-crowd")
def _():
    f = Fig(610, 296, "One thousand dots. On the left a small block of 10 runners who take the substance, 9 of them marked as positive. On the right a large block of 990 clean runners, 10 of them scattered and marked as positive.")
    f.text(44, 14, "take it", "ink", 14, bold=True)
    for k in range(10):
        x, y = 34 + 20 * (k % 2), 40 + 20 * (k // 2)
        if k < 9:
            f.dot(x, y, "warn", 6.5)
        else:
            f.circle(x, y, 5.5, "path", "path", 1.6)
    f.text(44, 152, "9 of 10", "warn", 14, bold=True)
    f.text(44, 170, "positive", "warn", 14)
    f.text(352, 14, "clean", "ink", 14, bold=True)
    rnd = random.Random(1402)
    spots = [(int(45 * (k + 0.5) / 10 + rnd.uniform(-1.6, 1.6)), rnd.randrange(1, 21)) for k in range(10)]
    for i in range(45):
        for j in range(22):
            if (i, j) not in spots:
                f.dot(110 + 11 * i, 34 + 11 * j, "path", 2)
    for i, j in spots:
        f.circle(110 + 11 * i, 34 + 11 * j, 8, "warn", "warn", 1)
        f.dot(110 + 11 * i, 34 + 11 * j, "warn", 6.5)
    f.text(352, 286, "about 10 of 990 positive", "warn", 14, bold=True)
    return f


@figure("by-tree")
def _():
    f = Fig(610, 250, "A tree. The upper branch, takes it, has 0.01, and of these 0.90 are positive, which gives 0.0090. The lower branch, clean, has 0.99, and of these 0.01 are positive, which gives 0.0099. Both paths end at positive. The two other paths end at negative.")
    mid = {"takes it": (72, "0.01", "warn"), "clean": (184, "0.99", "done")}
    for name, (y, share, c) in mid.items():
        f.line(20, 128, 122, y, c, 2.6)
        f.text(58, (128 + y) / 2 + (-14 if y < 128 else 16), share, c, 14, bold=True)
        f.text(158, y, name, c, 14.5, bold=True)
    f.line(196, 72, 330, 104, "warn", 3)
    f.text(262, 74, "0.90", "warn", 14, bold=True)
    f.line(196, 184, 330, 142, "done", 3)
    f.text(262, 148, "0.01", "done", 14, bold=True)
    f.line(196, 72, 330, 26, "muted", 1.6)
    f.text(338, 26, "negative: 0.0010", "muted", 13.5, "start")
    f.line(196, 184, 330, 226, "muted", 1.6)
    f.text(338, 226, "negative: 0.9801", "muted", 13.5, "start")
    f.rect(336, 84, 262, 78, "active", "active", 2.2)
    f.text(350, 123, "positive", "active", 15, "start", bold=True)
    f.text(430, 104, "0.01 · 0.90 = 0.0090", "warn", 14, "start", bold=True)
    f.text(430, 142, "0.99 · 0.01 = 0.0099", "done", 14, "start", bold=True)
    f.dot(20, 128, "ink", 5)
    return f


@figure("by-quiz")
def _():
    f = Fig(600, 256, "Three rows, one for each place of the prize. Your box is always box 1. Prize in box 1: the quiz master opens box 2 or box 3, so box 3 with one half. Prize in box 2: box 3 must be opened, 1. Prize in box 3: it is never opened, 0.")
    for k, name in enumerate(("your box 1", "box 2", "box 3")):
        f.text(190 + 90 * k, 14, name, "ink", 13.5)
    f.text(512, 14, "opens box 3 with", "ink", 13.5)
    for row, (prize, chance) in enumerate(((0, "½"), (1, "1"), (2, "0"))):
        y = 72 + 76 * row
        f.text(12, y, f"prize in {prize + 1}", "path", 14.5, "start", bold=True)
        for k in range(3):
            x = 190 + 90 * k
            colour = "active" if k == 0 else "ink"
            f.rect(x - 30, y - 22, 60, 44, colour, "active" if k == 0 else None, 2)
            if k == prize:
                f.dot(x, y, "path", 9)
            elif k > 0:
                sure = prize == 3 - k
                f.line(x - 30, y - 22, x + 16, y - 40, "warn", 3.2 if sure else 2.2, dash=not sure)
                f.text(x, y, "opened" if prize and k != prize else "or this", "warn", 13)
        f.text(512, y, chance, "warn" if chance != "0" else "muted", 20, bold=True)
    return f


@figure("by-stones")
def _():
    f = Fig(288, 262, "Share of patients free of stones. For small stones 93 per cent with A and 87 with B, for large stones 73 and 69. The dot for large stones is big at A and small at B. So the total is 78 for A and 83 for B.")
    y = lambda v: 226 - (v - 62) * 5.6
    for v in (70, 80, 90):
        f.line(36, y(v), 282, y(v), "muted", 0.9)
        f.text(28, y(v), str(v), "muted", 12.5, "end")
    a, b = 98, 206
    for name, va, vb, na, nb, c in (("small", 81 / 87, 234 / 270, 87, 270, "path"), ("large", 192 / 263, 55 / 80, 263, 80, "compare")):
        f.line(a, y(100 * va), b, y(100 * vb), c, 2)
        f.dot(a, y(100 * va), c, 0.85 * math.sqrt(na))
        f.dot(b, y(100 * vb), c, 0.85 * math.sqrt(nb))
        f.text(258, y(100 * vb) + (-2 if name == "small" else 0), name, c, 13.5, bold=True)
    f.line(a, y(78), b, y(289 / 3.5), "active", 3, dash=True)
    for x, v, anchor in ((a - 22, 78, "end"), (b + 22, 289 / 3.5, "start")):
        f.rect(x + (16 if anchor == "end" else -28), y(v) - 5, 12, 10, "active", "solid-active", 1)
    f.text(76, y(78), "78", "active", 14, bold=True)
    f.text(230, y(289 / 3.5), "83", "active", 14, bold=True)
    f.text(a, 246, "A, open", "ink", 13.5)
    f.text(b, 246, "B, small hole", "ink", 13.5)
    f.text(152, 9, "free of stones, per cent", "ink", 13)
    return f


@figure("by-view")
def _():
    f = Fig(288, 206, "A square of four equal fields with 25 restaurants each. Good food and good view: 25. Good food only: 25. Good view only: 25. The fourth field, neither, is crossed out because you never visit it.")
    for i, j, name, more in ((0, 0, "food", "and view"), (1, 0, "food", "only"), (0, 1, "view", "only"), (1, 1, "neither:", "forgotten")):
        x, y = 74 + 106 * i, 28 + 86 * j
        c = "muted" if i and j else ("done" if not (i or j) else "path")
        f.rect(x, y, 100, 80, c, None if i and j else c, 2, dash=bool(i and j))
        f.text(x + 50, y + 22, "25", c, 16, bold=True)
        f.text(x + 50, y + 44, name, c, 13.5)
        f.text(x + 50, y + 61, more, c, 13.5)
    f.text(124, 13, "view", "ink", 13.5)
    f.text(230, 13, "no view", "ink", 13.5)
    f.text(66, 60, "good", "ink", 13.5, "end")
    f.text(66, 77, "food", "ink", 13.5, "end")
    f.text(66, 146, "bad", "ink", 13.5, "end")
    f.text(66, 163, "food", "ink", 13.5, "end")
    return f


# -- 14.3 random variables and their distributions ---------------------------------


def _choose(n, p):
    """The weights of the binomial distribution, from 0 to n."""
    return [math.comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(n + 1)]


def _rare(mean, top):
    """The weights of the Poisson distribution, from 0 to top."""
    return [mean**k / math.factorial(k) * math.exp(-mean) for k in range(top + 1)]


def _bars(f, x, y, step, high, weights, colour_of, first=0, wide=0.76):
    """Bars that stand on the line y; `high` pixels are the weight 1. Returns the middle of bar k."""
    mid = lambda k: x + (k - first + 0.5) * step
    f.line(x - 4, y, x + step * len(weights) + 4, y, "ink", 1.4)
    for i, w in enumerate(weights):
        c = colour_of(i + first)
        if w * high > 0.5:
            f.rect(mid(i + first) - wide * step / 2, y - w * high, wide * step, w * high, c, c, 1.6)
    return mid


@figure("rv-bus")
def _():
    f = Fig(622, 250, "Eleven columns for 0 to 10 guests. The columns for 0 to 4 are almost nothing, then 0.03, 0.09, 0.20, 0.30 at 8, 0.27 at 9 and 0.11 at 10. The columns for 9 and 10 stand to the right of a line and are marked.")
    w = _choose(10, 0.8)
    mid = _bars(f, 20, 204, 51, 500, w, lambda k: "warn" if k > 8 else "path")
    for k in range(11):
        f.text(mid(k), 220, str(k), "ink", 13.5)
        if w[k] > 0.004:
            f.text(mid(k), 204 - 500 * w[k] - 11, f"{w[k]:.2f}", "warn" if k > 8 else "path", 13.5, bold=k in (8, 9, 10))
    f.line(mid(8) + 25.5, 14, mid(8) + 25.5, 204, "ink", 1.6, dash=True)
    f.text(mid(8) + 16, 14, "8 seats", "ink", 13.5, "end")
    f.text(mid(8) + 36, 14, "somebody stands", "warn", 13.5, "start", bold=True)
    f.text(300, 241, "guests who come", "ink", 13.5)
    return f


@figure("rv-wait")
def _():
    f = Fig(610, 226, "Two rows of falling columns. On the left the weights 0.2, 0.16, 0.128 and so on for the tries 1 to 12. On the right the weights for the tries 6 to 17, given that five have failed. Both pictures have the same shape.")
    w = [0.2 * 0.8**k for k in range(12)]
    for x, first, colour, title in ((14, 1, "path", "at the start"), (324, 6, "active", "after five failures")):
        mid = _bars(f, x, 178, 22.5, 700, w, lambda k, c=colour: c, first)
        for k in range(first, first + 12):
            f.text(mid(k), 193, str(k), "ink", 12.5)
        f.text(mid(first) - 8, 26, "0.20", colour, 13.5, "start", bold=True)
        f.text(x + 134, 54, title, colour, 14.5, "start", bold=True)
        f.text(x + 134, 214, "number of the first yes", "ink", 13)
    return f


@figure("rv-strip")
def _():
    f = Fig(610, 208, "Five strips, one under the other, each cut into 96 small cells. In each strip a few cells are marked, in random places. The numbers of marks are written at the right end. Some marks stand close together, and there are long gaps.")
    rnd = random.Random(33)
    for d in range(5):
        y = 14 + 36 * d
        hits = [k for k in range(96) if rnd.random() < 3 / 96]
        f.text(12, y + 11, f"day {d + 1}", "ink", 13.5, "start")
        for k in range(1, 96):
            f.line(64 + 5 * k, y, 64 + 5 * k, y + 22, "muted", 0.6)
        for k in hits:
            f.rect(64 + 5 * k, y, 5, 22, "warn", "solid-warn", 0.6)
        f.rect(64, y, 480, 22, "ink", None, 1.3)
        f.text(566, y + 11, str(len(hits)), "warn", 15, bold=True)
    f.text(64, 196, "0 h", "muted", 13)
    f.text(304, 196, "12 h", "muted", 13)
    f.text(544, 196, "24 h", "muted", 13)
    return f


@figure("rv-storm")
def _():
    f = Fig(610, 240, "Two rows of columns for 0 to 20 calls. Left: a single hill around 3 that has died out at 9. Right: a higher hill around 2, and a second, low and broad hill around 12, whose columns from 9 on are marked.")
    calm, wild = _rare(2, 20), _rare(12, 20)
    for x, w, title, tail in ((12, _rare(3, 20), "planned: always 3", "0.4 per cent"), (322, [0.9 * a + 0.1 * b for a, b in zip(calm, wild)], "in fact: mostly 2, sometimes 12", "8.5 per cent")):
        mid = _bars(f, x, 192, 13.2, 640, w, lambda k: "warn" if k > 8 else "path")
        for k in range(0, 21, 5):
            f.text(mid(k), 207, str(k), "ink", 13)
        f.line(mid(8) + 6.6, 60, mid(8) + 6.6, 192, "ink", 1.3, dash=True)
        f.text(x + 138, 14, title, "ink", 14, bold=True)
        f.text(mid(9), 82, "9 or more:", "warn", 13.5, "start")
        f.text(mid(9), 101, tail, "warn", 14, "start", bold=True)
        f.text(x + 138, 230, "calls in an hour", "ink", 13)
    return f


@figure("rv-kicks")
def _():
    f = Fig(286, 210, "Columns for 109, 65, 22, 3 and 1 corps years with 0 to 4 deaths. Dots at 108.7, 66.3, 20.2, 4.1 and 0.6 lie almost exactly on their tops.")
    seen = [109, 65, 22, 3, 1]
    mid = _bars(f, 14, 168, 51, 1.25, seen, lambda k: "path")
    for k, w in enumerate(_rare(0.61, 4)):
        f.text(mid(k), 183, str(k), "ink", 13)
        f.text(mid(k), 168 - 1.25 * seen[k] - 15, str(seen[k]), "path", 13.5, bold=True)
        f.circle(mid(k), 168 - 250 * w, 5, "active", "solid-active", 1.5)
    f.text(142, 202, "deaths in a corps year", "ink", 13)
    return f


# -- 14.4 expectation --------------------------------------------------------------


@figure("ev-beam")
def _():
    f = Fig(600, 220, "A beam with the values 0 to 20. At 0 stands a block of ten small squares, at 2 five, at 5 four and at 20 a single one. The beam rests on a triangle at 2.5.")
    x = lambda v: 40 + 25.5 * v
    f.line(x(-0.8), 150, x(20.8), 150, "ink", 3)
    for v, count in ((0, 10), (2, 5), (5, 4), (20, 1)):
        for k in range(count):
            f.rect(x(v) - 9, 148 - 12.4 * (k + 1), 18, 11, "path", "path", 1.4)
        f.text(x(v), 148 - 12.4 * count - 13, f"{count} of 20", "path", 13.5, bold=True)
    for v in (0, 2, 5, 10, 15, 20):
        f.line(x(v), 150, x(v), 156, "ink", 1.4)
        f.text(x(v) - (7 if v == 2 else 0), 168, str(v), "ink", 13)
    f.poly([(x(2.5), 152), (x(2.5) - 12, 180), (x(2.5) + 12, 180)], "active", "solid-active", 1.5, closed=True)
    f.text(x(2.5), 194, "2.5", "active", 15, bold=True)
    f.text(x(12), 206, "what the wheel pays", "ink", 13.5)
    return f


@figure("ev-tail")
def _():
    f = Fig(600, 256, "The same area twice. On the left horizontal bars: the bar for the value 1 has length 1, for 2 length 2, up to 5, and their thickness is the weight. On the right the area is cut into columns of width 1, whose heights are the tails.")
    w = [0.36, 0.26, 0.18, 0.12, 0.08]
    for x0, title in ((40, "by rows: value times weight"), (340, "by columns: the tails")):
        X = lambda v, x0=x0: x0 + 42 * v
        y = 208
        left = 1.0
        if x0 < 100:
            for k, p in enumerate(w, 1):
                f.rect(X(0), y - 176 * p, X(k) - X(0), 176 * p, "path", "path", 1.6)
                f.text(X(k) + 18, y - 88 * p, f"T = {k}", "path", 12.5, "start" if k == 5 else "start")
                y -= 176 * p
        else:
            for k in range(5):
                f.rect(X(k), 208 - 176 * left, 42, 176 * left, "active", "active", 1.6)
                f.text(X(k) + 21, 208 - 176 * left - 11, f"> {k}", "active", 12.5)
                left -= w[k]
        f.line(X(0) - 6, 208, X(5) + 12, 208, "ink", 1.4)
        for k in range(6):
            f.text(X(k), 222, str(k), "ink", 12.5)
        f.text(X(2.6), 242, title, "ink", 13.5)
    return f


@figure("ev-double")
def _():
    f = Fig(600, 150, "A long beam. On the right end at plus 1 a large block of weight 0.9987. At the far left at minus 1,023 a tiny weight 0.0013. The beam rests at minus 0.31, slightly left of the large block, and the drawing notes that the distances are not to scale.")
    f.line(30, 96, 570, 96, "ink", 3)
    f.rect(470, 30, 76, 64, "path", "path", 2)
    f.text(508, 62, "0.9987", "path", 14, bold=True)
    f.text(508, 114, "+1", "ink", 14)
    f.rect(50, 86, 8, 8, "warn", "solid-warn", 1.5)
    f.text(64, 74, "0.0013", "warn", 14, "start", bold=True)
    f.text(54, 114, "−1023", "ink", 14)
    f.poly([(446, 98), (434, 124), (458, 124)], "active", "solid-active", 1.5, closed=True)
    f.text(446, 138, "−0.31", "active", 14, bold=True)
    f.line(70, 104, 432, 104, "muted", 1.2, dash=True)
    f.text(250, 119, "very long arm (not to scale)", "muted", 13)
    return f


@figure("ev-skip")
def _():
    heights = [1, 2, 1, 3, 1, 1, 2, 1, 1, 2, 1, 1]
    f = Fig(620, 190, "Twelve entries in a row with heights from 1 to 3, and a start post of height 3. A marked path goes along the top level from the start to entry 4, down one level, along to 7 and 10, and ends in front of 11 on the lowest level.")
    x = lambda k: 42 + 44 * k
    y = lambda level: 150 - 34 * (level - 1)
    tall = [3] + heights
    for level in (1, 2, 3):
        last = 0
        for k in range(1, 13):
            if tall[k] >= level:
                f.line(x(last), y(level), x(k), y(level), "muted", 1.4)
                last = k
    for k, h in enumerate(tall):
        for level in range(1, h + 1):
            f.rect(x(k) - 9, y(level) - 11, 18, 22, "path" if k else "ink", "path" if k else None, 1.6)
        f.text(x(k), 176, str(k) if k else "start", "ink", 13)
    steps = [(0, 3), (4, 3), (4, 2), (7, 2), (10, 2), (10, 1), (11, 1)]
    for (a, la), (b, lb) in zip(steps, steps[1:]):
        f.line(x(a), y(la), x(b), y(lb), "warn", 3)
    for a, la in steps:
        f.dot(x(a), y(la), "warn", 4.6)
    f.text(x(1), 30, "", "ink", 13)
    f.text(x(7), y(3), "express", "muted", 13)
    f.text(x(12) + 40, y(2), "", "muted", 13)
    return f


# -- 14.5 variance and covariance ---------------------------------------------------


@figure("vc-spread")
def _():
    f = Fig(600, 230, "Two bar charts with the values 0 to 10. On the left the weights sit at 3 to 7, mostly at 5. On the right they are spread from 0 to 10. A double arrow around 5 reaches one standard deviation to each side, short on the left and long on the right.")
    lists = (("small scatter", [0, 0, 0, 0.05, 0.2, 0.5, 0.2, 0.05, 0, 0, 0]), ("large scatter", [0.05, 0.07, 0.09, 0.12, 0.11, 0.12, 0.11, 0.12, 0.09, 0.07, 0.05]))
    for i, (title, w) in enumerate(lists):
        x0 = 26 + 296 * i
        mid = _bars(f, x0, 156, 23, 250, w, lambda k: "path")
        sigma = math.sqrt(sum(v * (k - 5) ** 2 for k, v in enumerate(w)))
        for k in range(0, 11, 5):
            f.text(mid(k), 172, str(k), "ink", 12.5)
        per = mid(1) - mid(0)
        f.line(mid(5) - per * sigma, 192, mid(5) + per * sigma, 192, "active", 2.6, arrow=True)
        f.line(mid(5) + per * sigma, 192, mid(5) - per * sigma, 192, "active", 2.6, arrow=True)
        f.line(mid(5), 184, mid(5), 200, "active", 2)
        f.text(mid(5), 214, f"σ = {sigma:.2f}", "active", 14, bold=True)
        f.text(mid(5), 20, title, "ink", 14)
    return f


@figure("vc-quad")
def _():
    f = Fig(520, 330, "A cross of two lines at the averages. In the upper right a point with a rectangle marked plus, in the lower left another one marked plus, in the upper left and lower right smaller rectangles marked minus.")
    cx, cy = 260, 160
    for dx, dy, sign in ((130, 92, "+"), (-150, -70, "+"), (-64, 60, "−"), (96, -40, "−")):
        colour = "path" if sign == "+" else "warn"
        f.rect(min(cx, cx + dx), min(cy, cy - dy), abs(dx), abs(dy), colour, colour, 1.6)
        f.text(cx + dx / 2, cy - dy / 2 + 1, sign, colour, 26, bold=True)
        f.dot(cx + dx, cy - dy, colour, 5.5)
    f.line(40, cy, 480, cy, "ink", 1.8)
    f.line(cx, 24, cx, 300, "ink", 1.8)
    f.text(cx + 10, 292, "average of X", "ink", 13.5, "start")
    f.text(44, cy - 12, "average of Y", "ink", 13.5, "start")
    f.text(cx + 65, cy - 104, "X'", "path", 14)
    f.text(cx + 143, cy - 46, "Y'", "path", 14, "start")
    f.text(424, 56, "both above", "muted", 13)
    f.text(76, 262, "both below", "muted", 13)
    return f


@figure("vc-clouds")
def _():
    f = Fig(640, 176, "Five small clouds of points side by side: falling, round, slightly rising, close to a rising line, and a curve like a valley. Below them stand the correlations.")
    rng = random.Random(1405)
    for i, rho in enumerate((-0.8, 0, 0.5, 0.95, None)):
        x0 = 8 + 126 * i
        f.rect(x0, 10, 118, 118, "muted", None, 1.2)
        for _k in range(70):
            for _try in range(50):
                a, b = rng.gauss(0, 1), rng.gauss(0, 1)
                if rho is None:
                    a = 1.9 * (2 * rng.random() - 1)
                    b = 1.15 * a * a - 1.7 + 0.25 * b
                else:
                    b = rho * a + math.sqrt(1 - rho * rho) * b
                if abs(a) < 2.6 and abs(b) < 2.6:
                    break
            f.dot(x0 + 59 + 21 * a, 69 - 21 * b, "path" if rho is not None else "compare", 2.3)
        f.text(x0 + 59, 146, "ρ = 0" if not rho else f"ρ = {rho}".replace("-", "−"), "ink", 14, bold=True)
    f.text(8 + 126 * 4 + 59, 164, "and yet not free", "muted", 12.5)
    return f


@figure("vc-sides")
def _():
    f = Fig(620, 190, "Three times the sides 3 and 4. On the left they lie in one line and reach 7. In the middle they stand at a right angle and the third side is 5. On the right the second runs back over the first and 1 is left.")
    s = 25
    f.line(16, 110, 16 + 4 * s, 110, "path", 3.2, arrow=True)
    f.line(16 + 4 * s, 110, 16 + 7 * s, 110, "compare", 3.2, arrow=True)
    f.text(16 + 2 * s, 94, "4", "path", 15, bold=True)
    f.text(16 + 5.5 * s, 94, "3", "compare", 15, bold=True)
    f.brace(16, 16 + 7 * s, 124, "7", "active", below=True)
    f.text(16 + 3.5 * s, 178, "ρ = 1", "ink", 14)
    x = 262
    f.line(x, 130, x + 4 * s, 130, "path", 3.2, arrow=True)
    f.line(x + 4 * s, 130, x + 4 * s, 130 - 3 * s, "compare", 3.2, arrow=True)
    f.line(x, 130, x + 4 * s, 130 - 3 * s, "active", 3.2, arrow=True)
    f.rect(x + 4 * s - 11, 119, 11, 11, "muted", None, 1.2)
    f.text(x + 2 * s, 146, "4", "path", 15, bold=True)
    f.text(x + 4 * s + 13, 130 - 1.5 * s, "3", "compare", 15, bold=True)
    f.text(x + 1.5 * s, 80, "5", "active", 15, bold=True)
    f.text(x + 2 * s, 178, "ρ = 0", "ink", 14)
    x = 460
    f.line(x, 110, x + 4 * s, 110, "path", 3.2, arrow=True)
    f.line(x + 4 * s, 98, x + s, 98, "compare", 3.2, arrow=True)
    f.line(x, 98, x + s, 98, "active", 3.2, arrow=True)
    f.text(x + 2 * s, 128, "4", "path", 15, bold=True)
    f.text(x + 2.7 * s, 82, "3", "compare", 15, bold=True)
    f.text(x + 0.45 * s, 82, "1", "active", 15, bold=True)
    f.text(x + 2 * s, 178, "ρ = −1", "ink", 14)
    return f


@figure("vc-mix")
def _():
    f = Fig(290, 230, "Three curves over the share of the kayaks from 0 to 1. All begin at 3 and end at 6. The lowest one dips to 1.96 at 0.29, the middle one to 2.68 at 0.2, and the upper one rises from the start.")
    ax = _Open(f, (34, 14, 246, 176), (0, 1), (0, 6.6))
    for rho, colour in ((0.5, "warn"), (0, "path"), (-0.5, "active")):
        go = lambda w, r=rho: math.sqrt(36 * w * w + 9 * (1 - w) ** 2 + 36 * r * w * (1 - w))
        _curve(ax, go, 0, 1, colour, 2.6, 60)
    f.dot(ax.X(2 / 7), ax.Y(1.964), "active", 5)
    f.dot(ax.X(0.2), ax.Y(2.683), "path", 4.5)
    f.dot(ax.X(0), ax.Y(3), "ink", 4.5)
    f.dot(ax.X(1), ax.Y(6), "ink", 4.5)
    f.text(ax.X(0.34), ax.Y(1.45), "−0.5", "active", 13.5, "start", bold=True)
    f.text(ax.X(0.43), ax.Y(2.62), "0", "path", 13.5, bold=True)
    f.text(ax.X(0.36), ax.Y(4.1), "0.5", "warn", 13.5, "end", bold=True)
    f.line(ax.X(0), ax.Y(0), ax.X(1), ax.Y(0), "ink", 1.6)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(6.4), "ink", 1.6)
    for v in (2, 4, 6):
        f.text(ax.X(0) - 8, ax.Y(v), str(v), "ink", 12.5, "end")
    for w in (0, 0.5, 1):
        f.text(ax.X(w), ax.Y(0) + 15, str(w), "ink", 12.5)
    f.text(ax.X(0.5), 222, "share w of the kayaks", "ink", 13)
    return f


# -- 14.6 continuous distributions ----------------------------------------------------


def _axis(f, x, y, w, marks, scale, label=None):
    """A line with labels under it; scale turns a value into pixels from x."""
    f.line(x - 4, y, x + w + 6, y, "ink", 1.5)
    for v in marks:
        f.line(x + scale * v, y, x + scale * v, y + 5, "ink", 1.2)
        f.text(x + scale * v, y + 17, str(v), "ink", 12.5)
    if label:
        f.text(x + w / 2, y + 34, label, "ink", 13)


@figure("cd-finer")
def _():
    f = Fig(640, 214, "The same waiting times in three pictures. With columns of 20 minutes there are six wide steps, with 10 minutes twelve narrower ones, with 4 minutes thirty very narrow ones whose tops follow a falling curve.")
    for i, wide in enumerate((20, 10, 4)):
        x0 = 14 + 212 * i
        scale = 190 / 120
        for k in range(int(120 / wide)):
            share = math.exp(-k * wide / 30) - math.exp(-(k + 1) * wide / 30)
            h = share / wide * 4600
            f.rect(x0 + scale * k * wide, 160 - h, scale * wide, h, "path", "path", 1.2)
        points = [(x0 + scale * t, 160 - math.exp(-t / 30) / 30 * 4600) for t in range(0, 121, 2)]
        f.poly(points, "active", None, 2.4)
        _axis(f, x0, 160, 190, (0, 40, 80, 120), scale, f"columns of {wide} minutes")
    return f


@figure("cd-pair")
def _():
    f = Fig(560, 372, "Above a hill-shaped density with a shaded stretch from a to b. Below the cumulative curve that rises from 0 to 1, with two dashed lines that lead from a and b up to the curve and across to the axis.")
    dens = lambda x: x * x * math.exp(-x) / 2  # noqa: E731
    cum = lambda x: 1 - math.exp(-x) * (1 + x + x * x / 2)  # noqa: E731
    top = _Open(f, (70, 16, 440, 130), (0, 9), (0, 0.3))
    low = _Open(f, (70, 196, 440, 140), (0, 9), (0, 1.05))
    a, b = 2, 4
    f.poly([(top.X(a), top.Y(0))] + [(top.X(a + (b - a) * i / 40), top.Y(dens(a + (b - a) * i / 40))) for i in range(41)] + [(top.X(b), top.Y(0))], "active", "active", 1.4, closed=True)
    for ax, fn in ((top, dens), (low, cum)):
        f.line(ax.X(0), ax.Y(0), ax.X(9) + 8, ax.Y(0), "ink", 1.5)
        f.line(ax.X(0), ax.Y(0), ax.X(0), ax.y - 4, "ink", 1.5)
        _curve(ax, fn, 0, 9, "path", 2.8, 120)
    for v, name in ((a, "a"), (b, "b")):
        f.line(low.X(v), low.Y(0), low.X(v), low.Y(cum(v)), "muted", 1.4, dash=True)
        f.line(low.X(0), low.Y(cum(v)), low.X(v), low.Y(cum(v)), "muted", 1.4, dash=True)
        f.dot(low.X(v), low.Y(cum(v)), "path", 4.5)
        f.text(top.X(v), top.Y(0) + 16, name, "ink", 14)
        f.text(low.X(v), low.Y(0) + 16, name, "ink", 14)
        f.text(low.X(0) - 10, low.Y(cum(v)), f"F({name})", "ink", 13, "end")
    f.line(low.X(0) + 5, low.Y(cum(a)), low.X(0) + 5, low.Y(cum(b)), "active", 5)
    f.text(low.X(0) - 10, low.Y(1), "1", "ink", 13, "end")
    f.text(top.X(5.6), top.Y(0.2), "density f", "path", 14, "start", bold=True)
    f.text(low.X(5.6), low.Y(0.72), "F, the share up to here", "path", 14, "start", bold=True)
    return f


@figure("cd-memory")
def _():
    f = Fig(620, 210, "On the left a falling exponential curve, whose part to the right of 40 minutes is shaded. An arrow leads to the right picture, in which this shaded part is stretched upwards until it starts at the same height as the original.")
    scale = 250 / 140
    dens = lambda t: math.exp(-t / 30)  # noqa: E731
    for x0, shift in ((20, 0), (350, 40)):
        X = lambda t, x0=x0: x0 + scale * t
        Y = lambda v: 160 - 130 * v
        if shift == 0:
            f.poly([(X(40), Y(0))] + [(X(t), Y(dens(t))) for t in range(40, 141, 4)] + [(X(140), Y(0))], "active", "active", 1.6, closed=True)
            f.poly([(X(t), Y(dens(t))) for t in range(0, 141, 2)], "path", None, 2.8)
            f.line(X(40), Y(0), X(40), Y(0.6), "warn", 2, dash=True)
            f.text(X(44), Y(0.66), "nobody until here", "warn", 13, "start")
            _axis(f, x0, 160, 250, (0, 40, 80, 120), scale, "minutes")
        else:
            f.poly([(X(0), Y(0))] + [(X(t), Y(dens(t))) for t in range(0, 141, 4)] + [(X(140), Y(0))], "active", "active", 2.4, closed=True)
            f.line(x0 - 4, 160, x0 + 256, 160, "ink", 1.5)
            for t in (0, 40, 80, 120):
                f.line(X(t), 160, X(t), 165, "ink", 1.2)
                f.text(X(t), 177, str(t + 40), "ink", 12.5)
            f.text(x0 + 125, 194, "minutes", "ink", 13)
    f.line(286, 96, 334, 96, "muted", 2.6, arrow=True)
    return f


@figure("cd-rest")
def _():
    f = Fig(520, 260, "A curve that begins at 1.2 hours, rises steeply between one and three hours, passes 3.6 at two hours and approaches a dashed line at 4.")
    ax = _Open(f, (62, 20, 420, 180), (0, 6), (0, 4.6))
    f.line(ax.X(0), ax.Y(0), ax.X(6) + 8, ax.Y(0), "ink", 1.5)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(4.6), "ink", 1.5)

    def rest(t):
        small, large = 0.8 * math.exp(-t / 0.5), 0.2 * math.exp(-t / 4)
        return (0.5 * small + 4 * large) / (small + large)

    f.line(ax.X(0), ax.Y(4), ax.X(6), ax.Y(4), "muted", 1.6, dash=True)
    f.text(ax.X(5.9), ax.Y(4) - 12, "a large job", "muted", 13, "end")
    _curve(ax, rest, 0, 6, "path", 3, 120)
    f.line(ax.X(2), ax.Y(0), ax.X(2), ax.Y(rest(2)), "active", 1.8, dash=True)
    f.dot(ax.X(2), ax.Y(rest(2)), "active", 6)
    f.text(ax.X(2.15), ax.Y(3.2), "after 2 hours: 3.6 more", "active", 14, "start", bold=True)
    f.dot(ax.X(0), ax.Y(1.2), "path", 5)
    f.text(ax.X(0.18), ax.Y(0.95), "1.2 at the start", "path", 13.5, "start")
    for v in range(0, 5):
        f.text(ax.X(0) - 9, ax.Y(v), str(v), "ink", 12.5, "end")
    for t in range(0, 7):
        f.text(ax.X(t), ax.Y(0) + 16, str(t), "ink", 12.5)
    f.text(ax.X(3), 238, "hours that the repair has already taken", "ink", 13)
    return f


@figure("cd-coast")
def _():
    f = Fig(290, 230, "A lighthouse above a straight coast. Eleven beams at equal angles go down to the coast. Near the middle their points lie close together, further out they lie far apart, and the outermost beams leave the picture.")
    x0, y0, y1 = 145, 34, 150
    f.line(6, y1, 284, y1, "ink", 2)
    for k in range(-5, 6):
        angle = k * math.pi / 13
        x = x0 + (y1 - y0) * math.tan(angle)
        if 8 < x < 282:
            f.line(x0, y0, x, y1, "active", 1.4)
            f.dot(x, y1, "warn", 4)
        else:
            edge = 8 if x < 8 else 282
            f.line(x0, y0, edge, y0 + (edge - x0) / math.tan(angle), "active", 1.4)
    f.dot(x0, y0, "path", 7)
    f.text(x0, 14, "lamp", "path", 13.5, bold=True)
    f.text(x0, y1 + 20, "0", "ink", 13)
    f.text(x0 + (y1 - y0), y1 + 20, "1 km", "ink", 13)
    f.text(x0 - (y1 - y0), y1 + 20, "−1 km", "ink", 13)
    f.text(x0, 214, "equal angles, unequal distances", "muted", 13)
    return f


# -- 14.7 several random variables ----------------------------------------------------


def _spots(n, seed):
    """The same cloud of points in the unit square every time, without clumps."""
    rng = random.Random(seed)
    return [((i + rng.random()) / n, (i * 0.6180339887 + 0.13 * rng.random()) % 1) for i in range(n)]


@figure("sv-fence")
def _():
    f = Fig(600, 320, "Two copies of the same cloud of points, dense near the lower left corner. On the left the square up to 15 days on both axes is shaded, on the right the triangle below the slanting line from 15 to 15.")
    cloud = [(-10 * math.log(1 - 0.999 * u), -10 * math.log(1 - 0.999 * v)) for u, v in _spots(170, 7)]
    for x0, kind in ((46, "square"), (344, "triangle")):
        ax = _Open(f, (x0, 30, 236, 236), (0, 32), (0, 32))
        corner = [(0, 0), (15, 0), (15, 15), (0, 15)] if kind == "square" else [(0, 0), (15, 0), (0, 15)]
        f.poly([(ax.X(a), ax.Y(b)) for a, b in corner], "warn", "warn", 2, closed=True)
        for a, b in cloud:
            if a < 32 and b < 32:
                lost = max(a, b) < 15 if kind == "square" else a + b < 15
                f.dot(ax.X(a), ax.Y(b), "warn" if lost else "path", 2.6)
        f.line(ax.X(0), ax.Y(0), ax.X(32) + 6, ax.Y(0), "ink", 1.5)
        f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(32) - 6, "ink", 1.5)
        for v in (0, 15, 30):
            f.text(ax.X(v), ax.Y(0) + 17, str(v), "ink", 12.5)
            if v:
                f.text(ax.X(0) - 8, ax.Y(v), str(v), "ink", 12.5, "end")
        f.text(ax.X(16), 14, "both on" if kind == "square" else "one in the bag", "ink", 14, bold=True)
        f.text(ax.X(16), ax.Y(0) + 37, "days of the first radio", "ink", 13)
    return f


@figure("sv-map")
def _():
    f = Fig(480, 400, "A tilted oval cloud of points. Above it a bell curve, the shadow on the x axis, on the right another one, the shadow on the y axis. A thin vertical strip through the cloud carries a narrower bell that lies higher than the middle.")
    ax = _Open(f, (40, 110, 260, 260), (-3, 3), (-3, 3))
    rho = 0.75
    for u, v in _spots(240, 3):
        r, t = math.sqrt(-2 * math.log(1 - 0.995 * u)), 2 * math.pi * v
        a, b = r * math.cos(t), r * math.sin(t)
        b = rho * a + math.sqrt(1 - rho * rho) * b
        if abs(a) < 3 and abs(b) < 3:
            f.dot(ax.X(a), ax.Y(b), "muted", 2.3)
    bell = lambda x, m, s: math.exp(-((x - m) ** 2) / (2 * s * s)) / s  # noqa: E731
    f.rect(ax.X(1.2) - 4, ax.Y(3), 8, 260, "active", "active", 1.2)
    grid = [-3 + 6 * i / 80 for i in range(81)]
    f.poly([(ax.X(1.2) + 5 + 40 * bell(y, 1.2 * rho, math.sqrt(1 - rho * rho)), ax.Y(y)) for y in grid if -1.3 < y < 3], "active", None, 2.8)
    f.poly([(ax.X(x), 100 - 66 * bell(x, 0, 1)) for x in grid], "path", None, 2.8)
    f.poly([(312 + 66 * bell(y, 0, 1), ax.Y(y)) for y in grid], "path", None, 2.8)
    f.line(ax.X(-3), 100, ax.X(3), 100, "ink", 1.3)
    f.line(312, ax.Y(-3), 312, ax.Y(3), "ink", 1.3)
    f.line(ax.X(-3), ax.Y(-3), ax.X(3), ax.Y(-3), "ink", 1.5)
    f.line(ax.X(-3), ax.Y(-3), ax.X(-3), ax.Y(3), "ink", 1.5)
    f.text(ax.X(1.2), ax.Y(-3) + 16, "x", "active", 14, bold=True)
    f.text(ax.X(-2.0), 40, "shadow on X", "path", 13.5, bold=True)
    f.text(386, ax.Y(-1.0), "shadow on Y", "path", 13.5, "start", bold=True)
    f.text(386, ax.Y(1.4), "slice at x", "active", 13.5, "start", bold=True)
    return f


@figure("sv-dice")
def _():
    f = Fig(560, 270, "On the left a square of 36 cells with the sums from 2 to 12, in which the five cells with the sum 6 lie on a diagonal. On the right the columns 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1, with the column for 6 marked.")
    size = 34
    for a in range(1, 7):
        for b in range(1, 7):
            x, y = 34 + size * (a - 1), 16 + size * (6 - b)
            hit = a + b == 6
            f.rect(x, y, size, size, "active" if hit else "muted", "active" if hit else None, 1.2)
            f.text(x + size / 2, y + size / 2, str(a + b), "active" if hit else "ink", 13.5, bold=hit)
    for k in range(1, 7):
        f.text(34 + size * (k - 0.5), 16 + 6 * size + 15, str(k), "muted", 12.5)
        f.text(24, 16 + size * (6.5 - k), str(k), "muted", 12.5, "end")
    for s in range(2, 13):
        n = 6 - abs(7 - s)
        x = 284 + 23 * (s - 2)
        for i in range(n):
            f.rect(x, 220 - 23 * (i + 1), 23, 23, "active" if s == 6 else "path", "active" if s == 6 else "path", 1.2)
        f.text(x + 11.5, 235, str(s), "active" if s == 6 else "ink", 12.5, bold=s == 6)
    f.text(410, 256, "sum of the two dice", "ink", 13)
    return f


@figure("sv-tent")
def _():
    f = Fig(600, 190, "Three densities: a rectangle from 0 to 1, a tent from 0 to 2 with its top at 1, and a rounded hill from 0 to 3 with its top at one and a half.")

    def three(x):
        if x < 1:
            return x * x / 2
        return (-2 * x * x + 6 * x - 3) / 2 if x < 2 else (3 - x) ** 2 / 2

    shapes = [(1, [(0, 0), (0, 1), (1, 1), (1, 0)]), (2, [(0, 0), (1, 1), (2, 0)]), (3, [(3 * i / 60, three(3 * i / 60)) for i in range(61)])]
    x0 = 30
    for n, points in shapes:
        scale = 56
        f.poly([(x0 + scale * a, 130 - 100 * b) for a, b in points], "path", "path", 2.8, closed=True)
        f.line(x0 - 10, 130, x0 + scale * n + 10, 130, "ink", 1.5)
        for v in range(n + 1):
            f.text(x0 + scale * v, 147, str(v), "ink", 12.5)
        f.text(x0 + scale * n / 2, 172, ["one", "two", "three"][n - 1], "ink", 14, bold=True)
        x0 += scale * n + 80
    return f


@figure("sv-rolls")
def _():
    f = Fig(540, 304, "A rectangle, 20 minutes wide and 10 high. The region left of a slanting line that runs from 8 at the bottom to 18 at the top is shaded. Three lines across it, near the bottom, in the middle and near the top, get longer from below upwards.")
    ax = _Open(f, (76, 36, 430, 200), (0, 20), (0, 10))
    f.poly([(ax.X(a), ax.Y(b)) for a, b in ((0, 0), (8, 0), (18, 10), (0, 10))], "done", "done", 1.4, closed=True)
    f.rect(ax.X(0), ax.Y(10), 430, 200, "ink", None, 1.6)
    f.line(ax.X(8), ax.Y(0), ax.X(18), ax.Y(10), "done", 3)
    for y, n in ((1.2, 9.2), (5, 13), (8.8, 16.8)):
        f.line(ax.X(0), ax.Y(y), ax.X(n), ax.Y(y), "active", 3.4)
        f.dot(ax.X(n), ax.Y(y), "active", 4.5)
    f.text(ax.X(5), ax.Y(6.9), "you get rolls", "done", 15, bold=True)
    f.text(ax.X(15.6), ax.Y(2.4), "you are too early", "muted", 15, bold=True)
    for v in (0, 8, 18, 20):
        f.text(ax.X(v), ax.Y(0) + 17, str(v), "ink", 12.5)
    for v in (0, 5, 10):
        f.text(ax.X(0) - 9, ax.Y(v), str(v), "ink", 12.5, "end")
    f.text(ax.X(10), 276, "x: the rolls come so many minutes after 7:00", "ink", 13)
    f.text(24, 14, "y: you come so many minutes after 7:08", "ink", 13, "start")
    return f


@figure("sv-ten")
def _():
    f = Fig(560, 230, "A narrow bell around 50 days. A dashed line at 54 days cuts off a small tail on the right. Far to the right, where the curve has long reached the axis, another dashed line stands at 63 days.")
    ax = _Open(f, (24, 20, 512, 156), (38, 66), (0, 1.08))
    s = math.sqrt(10)
    bell = lambda x: math.exp(-((x - 50) ** 2) / (2 * s * s))  # noqa: E731
    f.poly([(ax.X(54.05), ax.Y(0))] + [(ax.X(54.05 + i * 0.2), ax.Y(bell(54.05 + i * 0.2))) for i in range(51)] + [(ax.X(64.05), ax.Y(0))], "warn", "warn", 1.2, closed=True)
    _curve(ax, bell, 38, 66, "path", 3, 160)
    f.line(ax.X(38), ax.Y(0), ax.X(66), ax.Y(0), "ink", 1.5)
    f.line(ax.X(54.05), ax.Y(0), ax.X(54.05), ax.Y(0.86), "done", 2.4, dash=True)
    f.text(ax.X(54.5), ax.Y(0.82), "54: kept nine times in ten", "done", 13.5, "start", bold=True)
    f.line(ax.X(62.8), ax.Y(0), ax.X(62.8), ax.Y(0.5), "warn", 2.4, dash=True)
    f.text(ax.X(62.4), ax.Y(0.46), "63: ten limits added", "warn", 13.5, "end", bold=True)
    for v in range(40, 66, 5):
        f.text(ax.X(v), ax.Y(0) + 17, str(v), "ink", 12.5)
    f.text(280, 214, "days for all ten steps", "ink", 13)
    return f


@figure("sv-flats")
def _():
    f = Fig(280, 250, "A square full of points. Those above the falling diagonal are pale, those below are strong. A vertical slice near the left is long, one near the right is short.")
    ax = _Open(f, (46, 14, 196, 196), (0, 1), (0, 1))
    f.poly([(ax.X(0), ax.Y(0)), (ax.X(1), ax.Y(0)), (ax.X(0), ax.Y(1))], "path", "path", 1.4, closed=True)
    for a, b in _spots(120, 11):
        f.dot(ax.X(a), ax.Y(b), "path" if a + b < 1 else "muted", 2.7)
    for x in (0.2, 0.7):
        f.line(ax.X(x), ax.Y(0), ax.X(x), ax.Y(1 - x), "active", 3.2)
        f.dot(ax.X(x), ax.Y((1 - x) / 2), "active", 5)
    f.rect(ax.X(0), ax.Y(1), 196, 196, "ink", None, 1.4)
    f.text(144, 228, "size", "ink", 13)
    f.text(24, 112, "quiet", "ink", 13)
    return f


@figure("sv-ramp")
def _():
    f = Fig(280, 260, "A square with the side 24 hours. Along the diagonal runs a narrow shaded band. The two triangles beside it have legs of 22.5 hours.")
    ax = _Open(f, (46, 14, 196, 196), (0, 24), (0, 24))
    f.poly([(ax.X(a), ax.Y(b)) for a, b in ((0, 0), (1.5, 0), (24, 22.5), (24, 24), (22.5, 24), (0, 1.5))], "warn", "warn", 1.6, closed=True)
    f.rect(ax.X(0), ax.Y(24), 196, 196, "ink", None, 1.4)
    f.text(ax.X(7), ax.Y(17), "free", "done", 14, bold=True)
    f.text(ax.X(17), ax.Y(7), "free", "done", 14, bold=True)
    for v in (0, 12, 24):
        f.text(ax.X(v), 226, str(v), "ink", 12.5)
        if v:
            f.text(38, ax.Y(v), str(v), "ink", 12.5, "end")
    f.text(144, 248, "first lorry comes at", "ink", 13)
    return f


# -- 14.8 the normal distribution in one and many dimensions ---------------------------


@figure("nd-rulers")
def _():
    f = Fig(560, 260, "A bell curve over the heights from 157 to 194 centimetres. A second ruler below counts from minus three to three. The strip from 173.95 to 177.95 centimetres near the middle is shaded.")
    ax = _Open(f, (26, 14, 508, 150), (-3.1, 3.1), (0, 1.06))
    bell = lambda z: math.exp(-z * z / 2)  # noqa: E731
    a, b = -0.25, 0.395
    f.poly([(ax.X(a), ax.Y(0))] + [(ax.X(a + (b - a) * i / 20), ax.Y(bell(a + (b - a) * i / 20))) for i in range(21)] + [(ax.X(b), ax.Y(0))], "active", "active", 1.2, closed=True)
    _curve(ax, bell, -3.1, 3.1, "path", 3, 140)
    f.line(ax.X(-3.1), ax.Y(0), ax.X(3.1), ax.Y(0), "ink", 1.5)
    for cm in (160, 165, 170, 175, 180, 185, 190):
        z = (cm - 175.5) / 6.2
        f.line(ax.X(z), ax.Y(0), ax.X(z), ax.Y(0) + 6, "ink", 1.3)
        f.text(ax.X(z), ax.Y(0) + 19, str(cm), "ink", 12.5)
    f.text(ax.X(2.98), ax.Y(0) + 19, "cm", "ink", 12.5)
    low = 212
    f.line(ax.X(-3.1), low, ax.X(3.1), low, "done", 1.8)
    for z in range(-3, 4):
        f.line(ax.X(z), low, ax.X(z), low + 6, "done", 1.5)
        f.text(ax.X(z), low + 19, f"{z}".replace("-", "−"), "done", 13, bold=True)
    f.text(280, 249, "standard deviations from the average", "done", 13)
    f.text(ax.X(0.62), ax.Y(0.97), "about average: 25 per cent", "active", 13.5, "start", bold=True)
    return f


@figure("nd-hills")
def _():
    f = Fig(620, 226, "Three clouds of points with two ellipses each. In the first the lines are circles, in the second they are wider than high, in the third they are tilted from the lower left to the upper right.")
    base = []
    for u, v in _spots(110, 5):
        r, t = math.sqrt(-2 * math.log(1 - 0.99 * u)), 2 * math.pi * v
        base.append((r * math.cos(t), r * math.sin(t)))
    root = math.sqrt(1 - 0.64)
    kinds = (("round", lambda a, b: (a, b)), ("stretched", lambda a, b: (1.35 * a, 0.7 * b)), ("tilted", lambda a, b: (1.1 * a, 1.1 * (0.8 * a + root * b))))
    for i, (name, go) in enumerate(kinds):
        ax = _Open(f, (10 + 206 * i, 8, 188, 188), (-3.6, 3.6), (-3.6, 3.6))
        for r in (2, 1):
            f.poly([(ax.X(x), ax.Y(y)) for x, y in (go(r * math.cos(k * math.pi / 36), r * math.sin(k * math.pi / 36)) for k in range(72))], "path", "path" if r == 1 else None, 2, closed=True)
        for a, b in base:
            x, y = go(a, b)
            if abs(x) < 3.6 and abs(y) < 3.6:
                f.dot(ax.X(x), ax.Y(y), "muted", 2.1)
        f.line(ax.X(-3.6), ax.Y(0), ax.X(3.6), ax.Y(0), "ink", 1.1)
        f.line(ax.X(0), ax.Y(-3.6), ax.X(0), ax.Y(3.6), "ink", 1.1)
        f.text(ax.X(0), 215, name, "ink", 14, bold=True)
    return f


@figure("nd-far")
def _():
    f = Fig(560, 236, "Three curves over the distance from the middle. For one number it is highest at 0 and falls, for two it has its top at 1, for ten it is a narrow hill around 3 and practically zero below 1.")
    ax = _Open(f, (26, 16, 508, 160), (0, 5.4), (0, 0.84))
    shapes = (
        (1, "muted", lambda r: math.sqrt(2 / math.pi) * math.exp(-r * r / 2)),
        (2, "active", lambda r: r * math.exp(-r * r / 2)),
        (10, "path", lambda r: r**9 * math.exp(-r * r / 2) / 384),
    )
    for _n, colour, fn in shapes:
        _curve(ax, fn, 0, 5.4, colour, 3, 140)
    f.line(ax.X(0), ax.Y(0), ax.X(5.4), ax.Y(0), "ink", 1.5)
    for r in range(6):
        f.text(ax.X(r), ax.Y(0) + 17, str(r), "ink", 12.5)
    f.text(ax.X(0.3), ax.Y(0.81), "one number", "muted", 13.5, "start", bold=True)
    f.text(ax.X(1.3), ax.Y(0.64), "two", "active", 13.5, "start", bold=True)
    f.text(ax.X(3.5), ax.Y(0.55), "ten", "path", 13.5, "start", bold=True)
    f.text(280, 222, "distance from the middle", "ink", 13)
    return f


@figure("nd-street")
def _():
    f = Fig(420, 370, "Three ellipses around the origin that are long towards the upper right. The bus stop at five to the right and five up lies inside the second one. The café at five to the right and five down lies outside the third one.")
    ax = _Open(f, (34, 14, 340, 320), (-10.625, 10.625), (-10, 10))
    for d in (3, 2, 1):
        points = []
        for k in range(72):
            u, v = 4 * d * math.cos(k * math.pi / 36), 2 * d * math.sin(k * math.pi / 36)
            points.append((ax.X((u + v) / math.sqrt(2)), ax.Y((u - v) / math.sqrt(2))))
        f.poly(points, "path", "path" if d == 1 else None, 1.8, closed=True)
    f.line(ax.X(-10.6), ax.Y(0), ax.X(10.6), ax.Y(0), "ink", 1.2)
    f.line(ax.X(0), ax.Y(-10), ax.X(0), ax.Y(10), "ink", 1.2)
    f.circle(ax.X(0), ax.Y(0), 7.07 * 16, "muted", None, 1.6)
    f.dot(ax.X(0), ax.Y(0), "ink", 5)
    f.dot(ax.X(5), ax.Y(5), "done", 7)
    f.dot(ax.X(5), ax.Y(-5), "warn", 7)
    f.text(ax.X(5.7), ax.Y(6.3), "bus stop", "done", 14, "start", bold=True)
    f.text(ax.X(5.7), ax.Y(-5.6), "café", "warn", 14, "start", bold=True)
    f.text(ax.X(10.2), ax.Y(0) - 11, "east", "ink", 13, "end")
    f.text(ax.X(0) + 8, ax.Y(9.7), "north", "ink", 13, "start")
    f.text(204, 356, "metres from the point on the display: 7 on the circle", "muted", 12.5)
    return f


@figure("nd-lamps")
def _():
    f = Fig(420, 360, "A square from minus two to two on both axes. A narrow tilted ellipse runs from its lower left to its upper right corner. The point at minus 1.8 and 1.2 lies in the upper left part of the square, far from the ellipse.")
    ax = _Open(f, (40, 12, 320, 320), (-3, 3), (-3, 3))
    f.rect(ax.X(-2), ax.Y(2), ax.X(2) - ax.X(-2), ax.Y(-2) - ax.Y(2), "done", "done", 2)
    for u, v in _spots(150, 9):
        r, t = math.sqrt(-2 * math.log(1 - 0.99 * u)), 2 * math.pi * v
        a, b = r * math.cos(t), 0.8 * r * math.cos(t) + 0.6 * r * math.sin(t)
        if abs(a) < 3 and abs(b) < 3:
            f.dot(ax.X(a), ax.Y(b), "muted", 2.2)
    f.poly([(ax.X(2 * math.cos(k * math.pi / 36)), ax.Y(1.6 * math.cos(k * math.pi / 36) + 1.2 * math.sin(k * math.pi / 36))) for k in range(72)], "path", None, 2.4, closed=True)
    f.line(ax.X(-3), ax.Y(0), ax.X(3), ax.Y(0), "ink", 1.2)
    f.line(ax.X(0), ax.Y(-3), ax.X(0), ax.Y(3), "ink", 1.2)
    f.dot(ax.X(-1.8), ax.Y(1.2), "warn", 7)
    f.text(ax.X(-1.62), ax.Y(1.42), "today", "warn", 14, "start", bold=True)
    f.text(ax.X(3), ax.Y(0) + 16, "speed", "ink", 13, "end")
    f.text(ax.X(0) + 8, ax.Y(2.9), "fuel", "ink", 13, "start")
    f.text(ax.X(0.12), ax.Y(-2.28), "both lamps green", "done", 13.5, "start", bold=True)
    return f


@figure("nd-back")
def _():
    f = Fig(600, 220, "Two pictures of possible origins. On the left two spikes at minus one and plus one, the right one higher. On the right one narrow bell close to 0.3.")
    for x0, giant in ((20, True), (320, False)):
        ax = _Open(f, (x0, 34, 260, 130), (-1.6, 1.6), (0, 1.06))
        f.line(ax.X(-1.6), ax.Y(0), ax.X(1.6), ax.Y(0), "ink", 1.5)
        if giant:
            left = 0.05
            odds = math.exp(2 * math.sqrt(left) * 0.3 / (1 - left))
            up = odds / (1 + odds)
            for v, h in ((-1, 1 - up), (1, up)):
                f.line(ax.X(v), ax.Y(0), ax.X(v), ax.Y(1.5 * h), "active", 9)
        else:
            left, beta = 0.5, 0.0053
            before = lambda x: math.exp(-((x - math.sqrt(left)) ** 2) / (2 * (1 - left))) + math.exp(-((x + math.sqrt(left)) ** 2) / (2 * (1 - left)))  # noqa: E731
            post = lambda x: before(x) * math.exp(-((0.3 - math.sqrt(1 - beta) * x) ** 2) / (2 * beta))  # noqa: E731
            top = max(post(0.2 + i / 500) for i in range(100))
            _curve(ax, lambda x: post(x) / top, -1.6, 1.6, "active", 3, 200)
        f.line(ax.X(0.3), ax.Y(0) + 3, ax.X(0.3), ax.Y(0) + 12, "path", 3)
        for v in (-1, 0, 1):
            f.text(ax.X(v), ax.Y(0) + 24, f"{v}".replace("-", "−"), "ink", 12.5)
        f.text(ax.X(0.42), ax.Y(0) + 24, "seen", "path", 12.5, "start", bold=True)
        f.text(ax.X(0), 16, "one giant step" if giant else "one small step", "ink", 14, bold=True)
    f.text(300, 210, "value before the step", "ink", 13)
    return f


# -- 14.9 tail bounds ---------------------------


@figure("tb-lids")
def _():
    f = Fig(620, 226, "Three panels with the same stair, which is 0 up to a and then 1, and the same small hill of values to the left of it. In the first a straight line from the origin passes the corner of the stair, in the second a parabola with its lowest point at the average, in the third a curve that rises faster and faster.")
    lids = (("Markov", "path", lambda x: x / 2.5), ("Chebyshev", "done", lambda x: ((x - 1) / 1.5) ** 2), ("Chernoff", "active", lambda x: math.exp(1.7 * (x - 2.5))))
    for i, (name, colour, lid) in enumerate(lids):
        ax = _Open(f, (12 + 206 * i, 12, 184, 164), (0, 3.4), (0, 1.75))
        hill = [(ax.X(x / 20), ax.Y(0.42 * math.exp(-(((x / 20) - 1) ** 2) / 0.32))) for x in range(0, 61)]
        f.poly([(ax.X(0), ax.Y(0))] + hill + [(ax.X(3), ax.Y(0))], "muted", "muted", 1, closed=True)
        f.line(ax.X(0), ax.Y(0), ax.X(3.4), ax.Y(0), "ink", 1.4)
        f.poly([(ax.X(0), ax.Y(0)), (ax.X(2.5), ax.Y(0)), (ax.X(2.5), ax.Y(1)), (ax.X(3.4), ax.Y(1))], "ink", None, 3.2)
        top = 3.4
        while lid(top) > 1.72:
            top -= 0.01
        _curve(ax, lid, 0, top, colour, 3, 100)
        f.text(ax.X(1), ax.Y(0) + 18, "average", "ink", 12.5)
        f.text(ax.X(2.5), ax.Y(0) + 18, "a", "ink", 14, bold=True)
        f.text(ax.X(3.36), ax.Y(1) + 18, "stair", "ink", 12.5, "end")
        f.text(ax.X(1.7), 218, name, colour, 14.5, bold=True)
    return f


@figure("tb-tanks")
def _():
    f = Fig(560, 262, "Four horizontal bars. With the average alone 800,000 litres, a bar that runs out of the picture. With the scatter 11,536 litres, with limit and independence 10,575 litres. The last one, 8,824 litres, is dashed. A vertical line marks the average of 8,000 litres.")
    x0, scale = 16, 500 / 12600
    rows = (("average alone: 800,000 litres", None, "warn"), ("and the scatter: 11,536", 11536, "path"), ("limit and independence: 10,575", 10575, "active"), ("estimate with a bell: 8,824", 8824, "done"))
    for i, (label, size, colour) in enumerate(rows):
        y = 28 + 58 * i
        f.text(x0, y - 7, label, colour, 13.5, "start", bold=True)
        if size is None:
            f.rect(x0, y, 488, 22, colour, colour, 1.6)
            f.line(x0 + 490, y + 11, x0 + 530, y + 11, colour, 3.2, arrow=True)
        else:
            f.rect(x0, y, size * scale, 22, colour, None if colour == "done" else colour, 1.8, dash=colour == "done")
    line = x0 + 8000 * scale
    f.line(line, 80, line, 230, "ink", 1.8, dash=True)
    f.text(line, 250, "average: 8,000 litres", "ink", 13)
    return f


@figure("tb-year")
def _():
    f = Fig(560, 270, "Two curves over the number of mornings from 1 to 10,000. The one of Chebyshev climbs from 11,500 litres to over 45,000 at about 100 mornings and leaves the picture. The one of Hoeffding climbs from 10,600 to 12,700.")
    ax = _Open(f, (62, 16, 474, 196), (0, 4), (0, 46000))
    for litres in (0, 10000, 20000, 30000, 40000):
        f.line(ax.X(0), ax.Y(litres), ax.X(4), ax.Y(litres), "muted" if litres else "ink", 1 if litres else 1.5)
        f.text(ax.X(0) - 8, ax.Y(litres) + 4, f"{litres:,}", "ink", 12, "end")
    for k in range(5):
        f.line(ax.X(k), ax.Y(0), ax.X(k), ax.Y(0) + 6, "ink", 1.3)
        f.text(ax.X(k), ax.Y(0) + 20, f"{10**k:,}", "ink", 12.5)
    f.text(ax.X(2), 258, "mornings that must all go well", "ink", 13)
    _curve(ax, lambda k: 8000 + 353.55 * math.sqrt(100 * 10**k), 0, 2.06, "path", 3, 90)
    _curve(ax, lambda k: 8000 + 120 * math.sqrt(100 * math.log(100 * 10**k)), 0, 4, "active", 3, 60)
    day = math.log10(365)
    f.dot(ax.X(day), ax.Y(11889), "active", 5)
    f.text(ax.X(day), ax.Y(11889) - 12, "a year: 11,889", "active", 13, bold=True)
    f.text(ax.X(1.5), ax.Y(33500), "Chebyshev", "path", 13.5, "end", bold=True)
    f.text(ax.X(3.98), ax.Y(5200), "Hoeffding", "active", 13.5, "end", bold=True)
    return f


@figure("tb-cable")
def _():
    f = Fig(560, 236, "Two hills over the load of the cable, both around 600 kilowatts. The first is high and narrow and ends far before the limit of 1,000. The second is flat and wide, and a part of it lies beyond the limit.")
    ax = _Open(f, (22, 14, 516, 168), (0, 1800), (0, 1.02))
    narrow = lambda x: math.exp(-(((x - 600) / 33.5) ** 2) / 2)  # noqa: E731
    wide = lambda x: 0.16 * math.exp(-(((x - 600) / 337) ** 2) / 2)  # noqa: E731
    f.poly([(ax.X(1000), ax.Y(0))] + [(ax.X(1000 + 8 * i), ax.Y(wide(1000 + 8 * i))) for i in range(101)] + [(ax.X(1800), ax.Y(0))], "warn", "warn", 1, closed=True)
    _curve(ax, wide, 0, 1800, "warn", 3, 120)
    _curve(ax, narrow, 460, 740, "path", 3, 120)
    f.line(ax.X(0), ax.Y(0), ax.X(1800), ax.Y(0), "ink", 1.5)
    f.line(ax.X(1000), ax.Y(0), ax.X(1000), ax.Y(0.86), "ink", 2.2, dash=True)
    f.text(ax.X(1000), ax.Y(0.9), "limit of the cable", "ink", 13)
    for kw in (0, 600, 1000, 1500):
        f.text(ax.X(kw) + (6 if kw == 0 else 0), ax.Y(0) + 18, f"{kw:,}", "ink", 12.5)
    f.text(ax.X(545), ax.Y(0.66), "independent", "path", 13.5, "end", bold=True)
    f.text(ax.X(1120), ax.Y(0.2), "hanging together", "warn", 13.5, "start", bold=True)
    f.text(280, 226, "load of 500 houses in kilowatts", "ink", 13)
    return f


@figure("tb-table")
def _():
    f = Fig(560, 236, "A table with two rows and three cells. The first row holds tea 9 and rice 2, jam 4, and salt 1. The second row holds salt 1, tea 9, and jam 4 and rice 2. The two cells of the rice, 11 and 6, are marked.")
    cells = ((("tea 9 + rice 2", 11, True), ("jam 4", 4, False), ("salt 1", 1, False)), (("salt 1", 1, False), ("tea 9", 9, False), ("jam 4 + rice 2", 6, True)))
    for c in range(3):
        f.text(150 + 155 * c, 20, f"cell {c + 1}", "ink", 13)
    for r, row in enumerate(cells):
        y = 30 + 84 * r
        f.text(62, y + 42, f"row {r + 1}", "ink", 13, "end")
        for c, (inside, number, mine) in enumerate(row):
            x = 74 + 155 * c
            f.rect(x, y, 152, 72, "active" if mine else "path", "active" if mine else None, 3 if mine else 1.6)
            f.text(x + 76, y + 33, str(number), "ink", 21, bold=True)
            f.text(x + 76, y + 57, inside, "ink", 13)
    f.text(304, 222, "answer for rice: the smaller of 11 and 6", "active", 14, bold=True)
    return f


# -- 14.10 the law of large numbers and the central limit theorem ---------------------------


@figure("cl-settle")
def _():
    f = Fig(620, 250, "Two panels with the same twelve wandering lines over 1,000 flips. On the left, the share of heads, they are pressed together towards one half. On the right, the surplus of heads, they fan out.")
    rng = random.Random(21)
    runs = [[rng.random() < 0.5 for _ in range(1000)] for _ in range(12)]
    left = _Open(f, (44, 14, 252, 184), (0, 1000), (0.3, 0.7))
    right = _Open(f, (356, 14, 238, 184), (0, 1000), (-48, 48))
    for share in (0.3, 0.4, 0.5, 0.6, 0.7):
        f.text(38, left.Y(share) + 4, f"{share}", "ink", 12, "end")
    for more in (-40, -20, 0, 20, 40):
        f.text(350, right.Y(more) + 4, f"{more}".replace("-", "−"), "ink", 12, "end")
    for i, run in enumerate(runs):
        heads, a, b = 0, [], []
        for n, hit in enumerate(run, 1):
            heads += hit
            if n % 10 == 0 or n < 40 and n % 4 == 0:
                share = heads / n
                if n >= 12 and 0.3 <= share <= 0.7:
                    a.append((left.X(n), left.Y(share)))
                b.append((right.X(n), right.Y(max(-47, min(47, heads - n / 2)))))
        colour = "active" if i == 0 else "path"
        width = 2.6 if i == 0 else 1.1
        f.poly(a, colour, None, width)
        f.poly(b, colour, None, width)
    for ax, fn, start in ((left, lambda n, s: 0.5 + s / math.sqrt(n), 26), (right, lambda n, s: s * math.sqrt(n), 0.1)):
        for s in (1, -1):
            _curve(ax, lambda n, s=s, fn=fn: fn(n, s), start, 1000, "warn", 2.4, 80)
        f.line(ax.X(0), ax.Y(0.5 if ax is left else 0), ax.X(1000), ax.Y(0.5 if ax is left else 0), "ink", 1.4)
        for n in (0, 500, 1000):
            f.text(ax.X(n), 214, f"{n:,}", "ink", 12)
    f.text(170, 240, "share of heads", "ink", 13.5, bold=True)
    f.text(475, 240, "heads minus half", "ink", 13.5, bold=True)
    return f


@figure("cl-schools")
def _():
    f = Fig(560, 300, "600 points over the number of pupils on a scale from 10 to 500. On the left the points lie between 420 and 580, on the right very near 500. Two curves form a funnel. The ten highest and the ten lowest points are marked, and all are on the left.")
    ax = _Open(f, (46, 14, 498, 222), (0, math.log(50)), (410, 590))
    rng = random.Random(8)
    schools = []
    for _ in range(600):
        size = 10 * 50 ** rng.random()
        schools.append((rng.gauss(500, 100 / math.sqrt(size)), size))
    schools.sort()
    for i, (score, size) in enumerate(schools):
        marked = i < 10 or i >= 590
        if 410 < score < 590:
            f.dot(ax.X(math.log(size / 10)), ax.Y(score), "warn" if marked else "muted", 4.4 if marked else 2.4)
    for s in (2, -2):
        _curve(ax, lambda t, s=s: max(411, min(589, 500 + s * 100 / math.sqrt(10 * math.exp(t)))), 0, math.log(50), "path", 2.6, 80)
    f.line(ax.X(0), ax.Y(500), ax.X(math.log(50)), ax.Y(500), "ink", 1.4)
    for score in (420, 460, 500, 540, 580):
        f.text(40, ax.Y(score) + 4, str(score), "ink", 12, "end")
    for size in (10, 20, 50, 100, 200, 500):
        f.text(ax.X(math.log(size / 10)), 254, str(size), "ink", 12.5)
    f.text(295, 284, "pupils who took the test", "ink", 13)
    return f


@figure("cl-grow")
def _():
    f = Fig(620, 210, "Four panels. With one copy three separate bars of different height, with three copies a jagged row of bars, with ten a lopsided hill, with forty a hill that follows the bell curve.")
    source = {0: 0.5, 1: 0.4, 6: 0.1}
    for i, n in enumerate((1, 3, 10, 40)):
        total = {0: 1.0}
        for _ in range(n):
            new = {}
            for a, p in total.items():
                for b, q in source.items():
                    new[a + b] = new.get(a + b, 0) + p * q
            total = new
        mean, sigma = float(n), math.sqrt(3 * n)
        ax = _Open(f, (8 + 153 * i, 12, 145, 154), (-2.9, 3.6), (0, 0.92))
        half = 0.42 / sigma
        for k, p in total.items():
            z = (k - mean) / sigma
            if -2.8 < z < 3.5 and p * sigma > 0.002:
                f.rect(ax.X(z - half), ax.Y(p * sigma), ax.X(z + half) - ax.X(z - half), ax.Y(0) - ax.Y(p * sigma), "active", "active", 1)
        _curve(ax, lambda z: math.exp(-z * z / 2) / math.sqrt(2 * math.pi), -2.9, 3.6, "path", 2.4, 80)
        f.line(ax.X(-2.9), ax.Y(0), ax.X(3.6), ax.Y(0), "ink", 1.4)
        f.text(ax.X(0.35), 190, f"{n} cop{'y' if n == 1 else 'ies'}", "ink", 13.5, bold=True)
    return f


@figure("cl-stone")
def _():
    f = Fig(560, 250, "A curve over the size from 0 to 12 per cent. It rises steeply to a top near 1 per cent and falls with a long tail to the right. The median at 2.0 and the average at 2.8 per cent are marked. A dashed bell reaches below 0.")
    ax = _Open(f, (20, 14, 520, 178), (-2.6, 12.4), (0, 0.38))
    m, s = -3.891 + math.log(100), 0.819
    curve = lambda x: math.exp(-(((math.log(x) - m) / s) ** 2) / 2) / (x * s * math.sqrt(2 * math.pi)) if x > 0.02 else 0  # noqa: E731
    _curve(ax, lambda x: math.exp(-(((x - 2.8) / 2.5) ** 2) / 2) / (2.5 * math.sqrt(2 * math.pi)), -2.6, 11, "muted", 2.6, 100)
    f.poly([(ax.X(0), ax.Y(0))] + [(ax.X(k / 10), ax.Y(curve(k / 10))) for k in range(1, 125)] + [(ax.X(12.4), ax.Y(0))], "active", "active", 3, closed=True)
    f.line(ax.X(-2.6), ax.Y(0), ax.X(12.4), ax.Y(0), "ink", 1.5)
    for value, colour, label, top in ((2.04, "done", "typical: 2.0", 0.335), (2.82, "path", "average: 2.8", 0.265)):
        f.line(ax.X(value), ax.Y(0), ax.X(value), ax.Y(top), colour, 2.2)
        f.text(ax.X(value) + 7, ax.Y(top) + 10, label, colour, 13.5, "start", bold=True)
    for k in (0, 2, 4, 6, 8, 10, 12):
        f.text(ax.X(k), 210, str(k), "ink", 12.5)
    f.text(ax.X(-2.5), ax.Y(0.075), "bell?", "muted", 13, "start", bold=True)
    f.text(280, 238, "size after ten blows, in per cent of the first size", "ink", 13)
    return f


@figure("cl-wide")
def _():
    f = Fig(620, 226, "Three panels with a bell curve in each. With one unit there is a thick bar at zero and a sharp peak around it, with three units a small bar and a narrower peak, with thirty units the curve lies almost on the bell.")
    rng = random.Random(3)
    for i, units in enumerate((1, 3, 30)):
        loud = []
        for _ in range(900):
            q = 2 / units * sum(max(rng.gauss(0, 1), 0) ** 2 for _ in range(units))
            loud.append(q)
        off = 0.5**units
        inside = [q for q in loud if q > 0]
        dens = lambda z, inside=inside, off=off: (1 - off) * sum(math.exp(-z * z / (2 * max(q, 0.003))) / math.sqrt(max(q, 0.003)) for q in inside) / (len(inside) * math.sqrt(2 * math.pi))  # noqa: E731
        ax = _Open(f, (10 + 206 * i, 12, 190, 164), (-3.3, 3.3), (0, 0.72))
        points = []
        for k in range(-66, 67):
            z = k / 20
            points.append((ax.X(z), ax.Y(min(0.72, dens(z)))))
        f.poly(points, "active", None, 3)
        _curve(ax, lambda z: math.exp(-z * z / 2) / math.sqrt(2 * math.pi), -3.3, 3.3, "path", 2, 80)
        if off > 0.01:
            f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(off), "warn", 6)
        f.line(ax.X(-3.3), ax.Y(0), ax.X(3.3), ax.Y(0), "ink", 1.4)
        for z in (-2, 0, 2):
            f.text(ax.X(z), 192, str(z).replace("-", "−"), "ink", 12)
        f.text(ax.X(0), 216, f"{units} unit{'s' if units > 1 else ''}", "ink", 14, bold=True)
    return f


# -- 14.11 estimating parameters ------------------------------------------------------------


@figure("es-recipes")
def _():
    f = Fig(560, 338, "Three hills over the answers from 200 to 700, one under the other, with a vertical line at 431. The hill of the largest number leans against the line from the left. The hill of twice the mean is wide and centred on the line. The hill of one more gap is steeper, falls slowly to the left and ends at 484.")
    n, taxis = 8, 431
    left, right = 200, 700
    X = lambda v: 24 + 512 * (v - left) / (right - left)  # noqa: E731
    top = lambda m: n / m * math.prod((m - i) / (taxis - i) for i in range(n)) if n <= m <= taxis else 0  # noqa: E731
    twice = lambda v: math.exp(-(((v - 431) / 87.3) ** 2) / 2) / (87.3 * math.sqrt(2 * math.pi))  # noqa: E731
    gap = lambda v: top((v + 1) / 1.125) / 1.125  # noqa: E731
    rows = (("the largest number", top, "active", 384), ("twice the mean", twice, "done", 431), ("one more gap", gap, "path", 431))
    for i, (name, fn, colour, mean) in enumerate(rows):
        base = 92 + 98 * i
        points = [(X(left), base)]
        for k in range(251):
            v = left + 2 * k
            points.append((X(v), base - 3900 * fn(v)))
        points.append((X(right), base))
        f.poly(points, colour, colour, 2.6, closed=True)
        f.line(X(left), base, X(right), base, "ink", 1.3)
        f.dot(X(mean), base, colour, 5)
        f.text(X(505), base - 46, name, colour, 14, "start", bold=True)
    f.line(X(431), 8, X(431), 292, "warn", 2, dash="5 4")
    for v in (200, 300, 400, 500, 600, 700):
        f.text(X(v), 308, str(v), "ink", 12.5)
    f.text(X(450), 330, "answer of the recipe", "ink", 13)
    return f


@figure("es-hill")
def _():
    f = Fig(560, 236, "Two hills over the worlds p from 0 to 0.8 with their top at 0.35. The hill for 20 seeds reaches from about 0.1 to 0.65, the hill for 200 seeds from about 0.25 to 0.45.")
    ax = _Open(f, (24, 14, 512, 170), (0, 0.8), (0, 1.06))
    for n, colour, width in ((20, "active", 3), (200, "path", 3)):
        k = 0.35 * n
        fn = lambda p, n=n, k=k: math.exp(k * math.log(p / 0.35) + (n - k) * math.log((1 - p) / 0.65)) if 0.001 < p < 0.999 else 0  # noqa: E731
        _curve(ax, fn, 0.002, 0.8, colour, width, 200)
    f.line(ax.X(0), ax.Y(0), ax.X(0.8), ax.Y(0), "ink", 1.5)
    f.line(ax.X(0.35), ax.Y(0), ax.X(0.35), ax.Y(1), "muted", 1.8, dash="4 4")
    f.text(ax.X(0.52), ax.Y(0.5), "7 of 20", "active", 14.5, "start", bold=True)
    f.text(ax.X(0.425), ax.Y(0.93), "70 of 200", "path", 14.5, "start", bold=True)
    for k in range(9):
        f.text(ax.X(k / 10), 203, f"{k / 10:.1f}" if k else "0", "ink", 12.5)
    f.text(280, 229, "world p", "ink", 13)
    return f


@figure("es-germs")
def _():
    f = Fig(560, 240, "A curve over the water in each tube from 1 to 50 ml. It falls steeply from 10 at 1 ml, is lowest with 3.6 near 17 ml and rises again to 6.2 at 50 ml. The point at 10 ml has the error 3.9.")
    ax = _Open(f, (40, 14, 500, 172), (0, 50), (0, 10.4))
    lam = 0.0916
    error = lambda v: 100 * math.sqrt((math.exp(lam * v) - 1) / 10) / v  # noqa: E731
    for y in (2, 4, 6, 8, 10):
        f.line(ax.X(0), ax.Y(y), ax.X(50), ax.Y(y), "muted", 0.8)
        f.text(34, ax.Y(y) + 4, str(y), "ink", 12.5, "end")
    _curve(ax, error, 0.95, 50, "path", 3, 160)
    f.line(ax.X(0), ax.Y(0), ax.X(50), ax.Y(0), "ink", 1.5)
    f.dot(ax.X(10), ax.Y(error(10)), "active", 6)
    f.text(ax.X(10), ax.Y(error(10)) + 24, "our test", "active", 13.5, bold=True)
    f.dot(ax.X(17.4), ax.Y(error(17.4)), "done", 6)
    f.text(ax.X(18.6), ax.Y(error(17.4)) + 24, "best", "done", 13.5, bold=True)
    for v in (0, 10, 20, 30, 40, 50):
        f.text(ax.X(v), 205, str(v), "ink", 12.5)
    f.text(290, 231, "ml of water in each tube", "ink", 13)
    return f


@figure("es-lynx")
def _():
    f = Fig(560, 260, "Bars of the height 26, 9, 4 and 1 over one, two, three and four pictures. Filled points at 25, 11, 3 and 1 lie near the tops of the bars. Open points at 17, 13, 6 and 2 do not. Over zero pictures there is no bar, only a filled point at 29 and an open one at 11.")
    ax = _Open(f, (40, 14, 500, 190), (-0.6, 4.6), (0, 31))
    for y in (0, 10, 20, 30):
        f.line(ax.X(-0.6), ax.Y(y), ax.X(4.6), ax.Y(y), "ink" if y == 0 else "muted", 1.5 if y == 0 else 0.8)
        f.text(34, ax.Y(y) + 4, str(y), "ink", 12.5, "end")
    for k, seen in ((1, 26), (2, 9), (3, 4), (4, 1)):
        f.rect(ax.X(k - 0.32), ax.Y(seen), ax.X(k + 0.32) - ax.X(k - 0.32), ax.Y(0) - ax.Y(seen), "active", "active", 1.6)
    f.text(ax.X(0), ax.Y(2), "not seen", "muted", 13, bold=True)
    for k in range(5):
        right = 68.64 * math.exp(-0.874) * 0.874**k / math.factorial(k)
        wrong = 51.5 * math.exp(-1.5) * 1.5**k / math.factorial(k)
        f.dot(ax.X(k), ax.Y(right), "done", 6)
        f.hollow(ax.X(k), ax.Y(wrong), "warn", 6)
        f.text(ax.X(k), 224, str(k), "ink", 13)
    f.text(290, 250, "pictures of one lynx in the winter", "ink", 13)
    return f


@figure("es-em")
def _():
    f = Fig(560, 190, "A long bar for 197 animals, divided into 125, 18, 20 and 34. Below it the same bar with the first part divided again into 95.2 and 29.8. The parts 29.8 and 34 have the same colour, and so have the parts 18 and 20.")
    scale = 520 / 197
    x = 20
    for size, colour, label in ((125, "compare", "125"), (18, "active", "18"), (20, "active", "20"), (34, "done", "34")):
        f.rect(x, 34, size * scale, 40, colour, colour, 1.6)
        f.text(x + size * scale / 2, 59, label, "ink", 14.5, bold=True)
        x += size * scale
    f.text(20, 24, "seen", "ink", 13.5, "start", bold=True)
    x = 20
    for size, colour, label in ((95.17, "muted", "95.2"), (29.83, "done", "29.8"), (18, "active", "18"), (20, "active", "20"), (34, "done", "34")):
        f.rect(x, 114, size * scale, 40, colour, colour, 1.6)
        f.text(x + size * scale / 2, 139, label, "ink", 14.5, bold=True)
        x += size * scale
    f.text(20, 104, "filled in", "ink", 13.5, "start", bold=True)
    for a, word, colour in ((47.6, "tells nothing", "muted"), (110.1, "hits", "done"), (144, "misses", "active"), (180, "hits", "done")):
        f.text(20 + a * scale, 175, word, "ink", 13)
    return f


# -- 14.12 confidence intervals and error bars ----------------------------------------------


def _student(t, k):
    """Density of the t distribution with k degrees of freedom."""
    return math.gamma((k + 1) / 2) / (math.gamma(k / 2) * math.sqrt(k * math.pi)) * (1 + t * t / k) ** (-(k + 1) / 2)


@figure("ci-nets")
def _():
    f = Fig(560, 330, "Thirty horizontal intervals, one under the other, around a dashed vertical line. Twenty-eight of them cross the line. Two do not and are marked. The intervals have different positions and different lengths.")
    ax = _Open(f, (20, 12, 520, 282), (5.7, 11.3), (0, 30))
    rng = random.Random(246)
    truth = 8.5
    for i in range(30):
        values = [rng.gauss(truth, 1.7) for _ in range(12)]
        mean = sum(values) / 12
        half = 2.201 * math.sqrt(sum((v - mean) ** 2 for v in values) / 11 / 12)
        miss = abs(mean - truth) > half
        y = ax.Y(29.5 - i)
        colour = "warn" if miss else "path"
        f.line(ax.X(mean - half), y, ax.X(mean + half), y, colour, 3.4 if miss else 2.2)
        f.dot(ax.X(mean), y, colour, 4 if miss else 3)
    f.line(ax.X(truth), 6, ax.X(truth), 300, "ink", 1.8, dash="5 4")
    f.text(ax.X(truth), 320, "the truth", "ink", 13.5, bold=True)
    return f


@figure("ci-t")
def _():
    f = Fig(560, 250, "Three hills around 0. The bell is highest in the middle and lowest beyond 3. The curve for two values is lowest in the middle and still visible at 6. The curve for five values lies between them.")
    ax = _Open(f, (20, 14, 520, 186), (-6.4, 6.4), (0, 0.42))
    _curve(ax, lambda t: _student(t, 1), -6.4, 6.4, "warn", 3, 160)
    _curve(ax, lambda t: _student(t, 4), -6.4, 6.4, "active", 3, 160)
    _curve(ax, lambda t: math.exp(-t * t / 2) / math.sqrt(2 * math.pi), -6.4, 6.4, "path", 3, 160)
    f.line(ax.X(-6.4), ax.Y(0), ax.X(6.4), ax.Y(0), "ink", 1.5)
    for t in range(-6, 7, 2):
        f.text(ax.X(t), 219, str(t).replace("-", "−"), "ink", 12.5)
    f.text(ax.X(1.05), ax.Y(0.34), "bell", "path", 14, "start", bold=True)
    f.text(ax.X(1.75), ax.Y(0.17), "five values", "active", 14, "start", bold=True)
    f.text(ax.X(3.1), ax.Y(0.055), "two values", "warn", 14, "start", bold=True)
    f.text(280, 243, "distance from the truth, in estimated standard errors", "ink", 13)
    return f


@figure("ci-three")
def _():
    f = Fig(560, 214, "The five samples 6.2, 7.4, 8.9, 9.8 and 10.2 as points on a scale from 5 to 12. Below them three bars around 8.5: one from 6.8 to 10.2, one from 7.75 to 9.25 and one from 6.4 to 10.6. The limit 10 is a dashed line.")
    ax = _Open(f, (120, 10, 420, 164), (5, 12), (0, 4))
    f.line(ax.X(10), 8, ax.X(10), 180, "warn", 2, dash="5 4")
    f.text(ax.X(10) + 7, 20, "limit", "warn", 13, "start", bold=True)
    for v in (6.2, 9.8, 7.4, 8.9, 10.2):
        f.dot(ax.X(v), ax.Y(3.5), "active", 5.5)
    f.text(112, ax.Y(3.5) + 5, "samples", "ink", 13.5, "end")
    for row, half, name, colour in ((2.5, 1.68, "± s", "muted"), (1.5, 0.75, "± SE", "done"), (0.5, 2.08, "95 per cent", "path")):
        y = ax.Y(row)
        f.line(ax.X(8.5 - half), y, ax.X(8.5 + half), y, colour, 3.4)
        for side in (-1, 1):
            f.line(ax.X(8.5 + side * half), y - 8, ax.X(8.5 + side * half), y + 8, colour, 3)
        f.dot(ax.X(8.5), y, colour, 5.5)
        f.text(112, y + 5, name, "ink", 13.5, "end")
    f.line(ax.X(5), 182, ax.X(12), 182, "ink", 1.4)
    for v in range(5, 13):
        f.line(ax.X(v), 182, ax.X(v), 187, "ink", 1.2)
        f.text(ax.X(v), 203, str(v), "ink", 12.5)
    return f


@figure("ci-angle")
def _():
    f = Fig(420, 330, "A circle around the origin of a plane with the first value to the right and the second value upwards. A line at 45 degrees is the line of equal values. Two narrow double sectors around it are marked. An arrow points into another direction, with its angle to the line.")
    cx, cy, r = 210, 160, 132
    at = lambda deg, k=1.0: (cx + r * k * math.cos(math.radians(deg)), cy - r * k * math.sin(math.radians(deg)))  # noqa: E731
    for middle in (45, 225):
        wedge = [(cx, cy)] + [at(middle - 4.5 + 9 * i / 12) for i in range(13)]
        f.poly(wedge, "warn", "solid-warn", 1.2, closed=True)
    f.circle(cx, cy, r, "ink", None, 1.6)
    f.line(cx - 160, cy, cx + 160, cy, "muted", 1.3)
    f.line(cx, cy + 152, cx, cy - 152, "muted", 1.3)
    f.line(*at(225, 1.16), *at(45, 1.16), "path", 1.8, dash="5 4")
    f.line(cx, cy, *at(112), "active", 3.4, arrow=True)
    arc = [at(45 + 67 * i / 20, 0.34) for i in range(21)]
    f.poly(arc, "active", None, 2)
    f.text(*at(78, 0.46), "φ", "active", 17, bold=True)
    f.text(at(45, 1.16)[0] + 4, at(45, 1.16)[1] + 2, "equal values", "path", 13.5, "start", bold=True)
    f.text(at(37, 1.06)[0] + 6, at(37, 1.06)[1] + 12, "9°", "warn", 14, "start", bold=True)
    f.text(cx + 160, cy + 20, "first", "ink", 13, "end")
    f.text(cx + 8, cy - 143, "second", "ink", 13, "start")
    return f


@figure("ci-beds")
def _():
    f = Fig(560, 262, "Six columns of small points, one for each bed, on a scale from 25 to 80 cm. The long marks of the three beds with fertiliser are at 52, 47 and 57, those of the three beds without it at 48, 43 and 50.")
    ax = _Open(f, (40, 12, 508, 190), (0, 6), (25, 80))
    rng = random.Random(4)
    for y in (30, 40, 50, 60, 70, 80):
        f.line(ax.X(0), ax.Y(y), ax.X(6), ax.Y(y), "muted", 0.8)
        f.text(34, ax.Y(y) + 4, str(y), "ink", 12.5, "end")
    for i, mean in enumerate((52, 47, 57, 48, 43, 50)):
        plants = [rng.gauss(0, 8) for _ in range(40)]
        shift = mean - sum(plants) / 40
        colour = "active" if i < 3 else "compare"
        for p in plants:
            f.dot(ax.X(i + 0.5 + rng.uniform(-0.26, 0.26)), ax.Y(p + shift), colour, 2.3)
        f.line(ax.X(i + 0.14), ax.Y(mean), ax.X(i + 0.86), ax.Y(mean), "ink", 3.4)
        f.text(ax.X(i + 0.5), 222, f"bed {i + 1}", "ink", 12.5)
    f.line(ax.X(3), 10, ax.X(3), 228, "ink", 1.4)
    f.text(ax.X(1.5), 250, "with fertiliser", "active", 14, bold=True)
    f.text(ax.X(4.5), 250, "without", "compare", 14, bold=True)
    return f


# -- 14.13 hypothesis tests and p-values -----------------------------------------------------


@figure("ht-glasses")
def _():
    f = Fig(560, 268, "Eleven bars for 0 to 10 right answers. They are highest at 5 with 252 of 1,024 and symmetric. The three bars for 8, 9 and 10 are marked and small: 45, 10 and 1 of 1,024.")
    ways = _choose(10, 0.5)
    base, step = 214, 46
    for k, p in enumerate(ways):
        x, h = 50 + k * step, p * 740
        colour = "warn" if k >= 8 else "path"
        f.rect(x - 17, base - h, 34, h, colour, "solid-" + colour if k >= 8 else colour, 1.4)
        f.text(x, base - h - 7, str(round(p * 1024)), colour if k >= 8 else "ink", 12.5, bold=k >= 8)
        f.text(x, base + 19, str(k), "ink", 13)
    f.line(24, base, 536, base, "ink", 1.5)
    f.brace(50 + 8 * step - 19, 50 + 10 * step + 19, base - 60, "p = 56/1,024", "warn", below=False)
    f.text(280, 256, "right answers of ten (numbers above: rows of 1,024)", "ink", 13)
    return f


@figure("ht-ideas")
def _():
    f = Fig(560, 318, "A field of 1,000 small squares, 40 wide and 25 high. The four columns on the left are the 100 good ideas: 80 of them are filled. The other 900 are not good: 45 of them, scattered over the field, are filled too.")
    size, left, top = 11.4, 52, 34
    rng = random.Random(12)
    false = set(rng.sample([(c, r) for c in range(4, 40) for r in range(25)], 45))
    for c in range(40):
        for r in range(25):
            x, y = left + c * size, top + r * size
            if c < 4:
                found = r * 4 + c < 80
                f.rect(x, y, size - 1.6, size - 1.6, "done", "solid-done" if found else None, 1)
            else:
                f.rect(x, y, size - 1.6, size - 1.6, "warn" if (c, r) in false else "muted", "solid-warn" if (c, r) in false else None, 1 if (c, r) in false else 0.6)
    f.text(left, 22, "100 good", "done", 13.5, "start", bold=True)
    f.text(left + 40 * size, 22, "900 others", "ink", 13.5, "end", bold=True)
    f.line(left + 4 * size - 0.8, 28, left + 4 * size - 0.8, top + 25 * size + 2, "ink", 1.6)
    return f


@figure("ht-hills")
def _():
    f = Fig(560, 258, "Two hills of the same width. The left one stands at 0, the right one at 2.8 standard errors. A fence stands at 1.96. The small tail of the left hill beyond the fence is marked as false alarms. The part of the right hill in front of the fence is marked as overlooked.")
    ax = _Open(f, (20, 30, 520, 180), (-3.4, 6.2), (0, 1.08))
    low = lambda x: math.exp(-x * x / 2)  # noqa: E731
    high = lambda x: math.exp(-((x - 2.8) ** 2) / 2)  # noqa: E731
    f.poly([(ax.X(x), ax.Y(y)) for x, y in _under(ax, high, -0.6, 1.96, 60)], "compare", "compare", 1, closed=True)
    f.poly([(ax.X(x), ax.Y(y)) for x, y in _under(ax, low, 1.96, 3.4, 40)], "warn", "solid-warn", 1, closed=True)
    _curve(ax, low, -3.4, 4, "path", 3, 120)
    _curve(ax, high, -1, 6.2, "done", 3, 120)
    f.line(ax.X(-3.4), ax.Y(0), ax.X(6.2), ax.Y(0), "ink", 1.5)
    f.line(ax.X(1.96), 26, ax.X(1.96), ax.Y(0) + 6, "ink", 2.4)
    f.text(ax.X(1.96), 20, "fence", "ink", 13.5, bold=True)
    f.text(ax.X(-1.05), 52, "boring world", "path", 13.5, "end", bold=True)
    f.text(ax.X(4.0), 52, "real effect", "done", 13.5, "start", bold=True)
    f.text(ax.X(0.9), 238, "overlooked", "compare", 13.5, bold=True)
    f.text(ax.X(2.35), 238, "false alarm", "warn", 13.5, "start", bold=True)
    f.line(ax.X(1.1), 224, ax.X(1.35), ax.Y(0.12), "compare", 1.4)
    f.line(ax.X(2.9), 224, ax.X(2.35), ax.Y(0.025), "warn", 1.4)
    return f


@figure("ht-swap")
def _():
    f = Fig(560, 236, "Two overlapping bands, list A above and list B below. The part that both have is taken away. The rest of A is marked: use at least c times price. The rest of B is marked: use below c times price.")
    for y in (24, 126):
        f.rect(200, y, 150, 64, "muted", None, 1.4, dash="5 4")
        f.text(275, y + 37, "in both", "ink", 13.5)
    f.rect(350, 24, 150, 64, "done", "done", 2)
    f.rect(50, 126, 150, 64, "warn", "warn", 2)
    f.text(425, 52, "only in A", "done", 14, bold=True)
    f.text(425, 73, "use ≥ c · price", "ink", 13.5)
    f.text(125, 154, "only in B", "warn", 14, bold=True)
    f.text(125, 175, "use < c · price", "ink", 13.5)
    f.text(188, 61, "list A", "ink", 14, "end", bold=True)
    f.text(362, 163, "list B", "ink", 14, "start", bold=True)
    f.text(275, 222, "width = price in the boring world", "ink", 13)
    return f


@figure("ht-groups")
def _():
    f = Fig(560, 236, "Four intervals on a scale from minus 3 to 5 points. Under 50: 0.2 to 4.2. Over 50: minus 0.6 to 3.4. Their difference: minus 2.0 to 3.6. Both together: 0.4 to 3.2. A dashed line marks zero.")
    ax = _Open(f, (150, 10, 390, 176), (-3, 5), (0, 4))
    f.line(ax.X(0), 8, ax.X(0), 192, "ink", 1.8, dash="5 4")
    for row, middle, half, name, colour in ((3.5, 2.2, 1.96, "under 50", "path"), (2.5, 1.4, 1.96, "over 50", "path"), (1.5, 0.8, 2.77, "difference", "compare"), (0.5, 1.8, 1.39, "together", "done")):
        y = ax.Y(row)
        f.line(ax.X(middle - half), y, ax.X(middle + half), y, colour, 3.4)
        for side in (-1, 1):
            f.line(ax.X(middle + side * half), y - 8, ax.X(middle + side * half), y + 8, colour, 3)
        f.dot(ax.X(middle), y, colour, 5.5)
        f.text(140, y + 5, name, "ink", 13.5, "end")
    f.line(ax.X(-3), 194, ax.X(5), 194, "ink", 1.4)
    for v in range(-3, 6):
        f.line(ax.X(v), 194, ax.X(v), 199, "ink", 1.2)
        f.text(ax.X(v), 215, str(v).replace("-", "−"), "ink", 12.5)
    f.text(140, 215, "points", "ink", 13, "end")
    return f


# -- 14.14 regression ----------------------------------------------


def _fitted(points):
    """Intercept and slope of the least-squares line."""
    n = len(points)
    mx, my = sum(x for x, _ in points) / n, sum(y for _, y in points) / n
    b = sum((x - mx) * (y - my) for x, y in points) / sum((x - mx) ** 2 for x, _ in points)
    return my - b * mx, b


_GAS_BEFORE = [(0, 12.0), (2, 10.5), (4, 8.2), (6, 6.1), (8, 5.2)]
_GAS_AFTER = [(-4, 10.7), (-2, 8.9), (0, 7.8), (2, 6.9), (4, 5.7)]


def _cross(f, x, y, colour):
    f.line(x - 7, y, x + 7, y, colour, 3)
    f.line(x, y - 7, x, y + 7, colour, 3)


@figure("rg-gas")
def _():
    f = Fig(560, 330, "Gas in cubic metres a day against the temperature outside. Five points before the insulation lie on a line from 12 at 0 degrees to 4.8 at 8 degrees. Five points after it lie on a lower and flatter line from 10.4 at minus 4 to 5.6 at 4 degrees. Two crosses mark the means 8.4 and 8.0.")
    ax = _Open(f, (56, 14, 484, 262), (-5, 9), (0, 14))
    for y in range(0, 15, 2):
        f.line(ax.X(-5), ax.Y(y), ax.X(9), ax.Y(y), "muted", 0.6)
        f.text(46, ax.Y(y) + 4.5, str(y), "ink", 12.5, "end")
    for x in range(-4, 9, 2):
        f.text(ax.X(x), 295, str(x).replace("-", "−"), "ink", 12.5)
    for points, colour, lo, hi in ((_GAS_BEFORE, "active", -0.8, 8.8), (_GAS_AFTER, "path", -4.8, 4.8)):
        a, b = _fitted(points)
        ax.seg(lo, a + b * lo, hi, a + b * hi, colour, 3)
        for x, y in points:
            f.dot(ax.X(x), ax.Y(y), colour, 5)
        _cross(f, ax.X(sum(x for x, _ in points) / 5), ax.Y(sum(y for _, y in points) / 5), "ink")
    f.text(ax.X(1.2), ax.Y(12.3), "before", "active", 14.5, "start", bold=True)
    f.text(ax.X(-3.6), ax.Y(11.5), "after", "path", 14.5, "start", bold=True)
    f.text(ax.X(4), ax.Y(9.5), "mean 8.4", "ink", 13, "start")
    f.text(ax.X(-0.35), ax.Y(6.5), "mean 8.0", "ink", 13, "end")
    f.text(298, 322, "temperature outside, °C", "ink", 13.5)
    return f


@figure("rg-bands")
def _():
    f = Fig(560, 330, "The five points before the insulation with their line. A narrow band around the line is thinnest at 4 degrees and widens to both sides. A wider band around it, about one and a half cubic metres on each side, contains all points.")
    ax = _Open(f, (56, 14, 484, 262), (-5, 13), (-2, 20))
    s = math.sqrt(0.54 / 3)
    xs = [-5 + 18 * i / 60 for i in range(61)]
    for extra, colour in ((1, "active"), (0, "path")):
        half = lambda x: 3.18 * s * math.sqrt(extra + 0.2 + (x - 4) ** 2 / 40)  # noqa: B023, E731
        up = [(ax.X(x), ax.Y(12 - 0.9 * x + half(x))) for x in xs]
        down = [(ax.X(x), ax.Y(12 - 0.9 * x - half(x))) for x in reversed(xs)]
        f.poly(up + down, colour, colour, 1.4, closed=True)
    for y in range(0, 21, 5):
        f.text(46, ax.Y(y) + 4.5, str(y), "ink", 12.5, "end")
    for x in range(-4, 13, 4):
        f.text(ax.X(x), 295, str(x).replace("-", "−"), "ink", 12.5)
    ax.seg(-5, 16.5, 13, 0.3, "ink", 2.4)
    for x, y in _GAS_BEFORE:
        f.dot(ax.X(x), ax.Y(y), "ink", 4.5)
    f.line(ax.X(-5), ax.Y(0), ax.X(13), ax.Y(0), "muted", 1)
    f.text(ax.X(5.6), ax.Y(15.4), "a new week", "active", 14.5, "start", bold=True)
    f.line(ax.X(5.5), ax.Y(15), ax.X(3.6), ax.Y(9.9), "active", 1.4)
    f.text(ax.X(-1.2), ax.Y(3.6), "the line itself", "path", 14.5, "middle", bold=True)
    f.line(ax.X(-1.2), ax.Y(5), ax.X(0.2), ax.Y(11.2), "path", 1.4)
    f.text(298, 322, "temperature outside, °C", "ink", 13.5)
    return f


@figure("rg-triangle")
def _():
    f = Fig(560, 300, "A right-angled triangle. The long side goes from the origin up to the right and is called total. The side along the direction of x is the explained part. The third side stands at a right angle on it and is the rest. The angle at the origin has the cosine r.")
    o, p, q = (60, 250), (430, 250), (430, 70)
    f.poly([o, p, q], "muted", None, 1, closed=True)
    f.line(*o, 524, 250, "muted", 1.6, arrow=True)
    f.line(*o, *p, "done", 4)
    f.line(*p, *q, "warn", 3.4)
    f.line(*o, *q, "path", 3.4)
    f.line(414, 250, 414, 234, "ink", 1.6)
    f.line(414, 234, 430, 234, "ink", 1.6)
    n = 16
    top = math.atan2(180, 370)
    f.poly([(60 + 78 * math.cos(top * i / n), 250 - 78 * math.sin(top * i / n)) for i in range(n + 1)], "active", None, 2.6)
    f.text(150, 236, "cos = r", "active", 14.5, "start", bold=True)
    f.text(225, 140, "total", "path", 15.5, "end", bold=True)
    f.text(245, 277, "explained by the line", "done", 15, bold=True)
    f.text(442, 165, "rest", "warn", 15.5, "start", bold=True)
    f.text(522, 236, "x − x̄", "ink", 14, "end")
    f.text(438, 60, "y − ȳ", "ink", 14, "middle")
    return f


def _two_years(seed):
    """Two hundred crossings with their own danger: accidents in two years."""
    rng = random.Random(seed)

    def count(mean):
        k, q = 0, rng.random()
        limit = math.exp(-mean)
        while q > limit:
            k, q = k + 1, q * rng.random()
        return k

    pairs = []
    for _ in range(200):
        danger = rng.gammavariate(4, 1)
        pairs.append((count(danger), count(danger)))
    return sorted(pairs, key=lambda p: -p[0]), rng


@figure("rg-cross")
def _():
    f = Fig(560, 390, "Two hundred points: accidents in the first year to the right, accidents in the second year upwards. Most lie between 0 and 8. The ten points furthest to the right are marked. Most of them lie below the diagonal. A flat line starts at 2 and rises by one half for each accident.")
    ax = _Open(f, (50, 14, 490, 322), (-0.6, 15.6), (-0.6, 13))
    pairs, rng = _two_years(3780)
    for v in range(0, 16, 5):
        f.text(ax.X(v), 354, str(v), "ink", 12.5)
        if v < 13:
            f.text(40, ax.Y(v) + 4.5, str(v), "ink", 12.5, "end")
    ax.seg(-0.3, -0.3, 13, 13, "muted", 2)
    ax.seg(-0.3, 1.85, 15.3, 9.65, "path", 3.2)
    for i, (x, y) in enumerate(pairs):
        dx, dy = rng.uniform(-0.27, 0.27), rng.uniform(-0.27, 0.27)
        f.dot(ax.X(x + dx), ax.Y(y + dy), "warn" if i < 10 else "muted", 5.2 if i < 10 else 2.6)
    f.text(ax.X(12.75), ax.Y(12.2), "no change", "ink", 13.5, "start")
    f.text(ax.X(15.3), ax.Y(10.4), "regression line", "path", 14, "end", bold=True)
    f.text(295, 380, "accidents in the first year", "ink", 13.5)
    f.text(58, 28, "second year", "ink", 13.5, "start")
    return f


@figure("rg-four")
def _():
    f = Fig(560, 420, "Four small pictures, each with eleven points and the same rising line. First: points scattered around the line. Second: points on a smooth arch. Third: ten points exactly on a flatter line and one far above. Fourth: ten points above each other at the same x and one far to the right.")
    x1 = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
    sets = [
        (x1, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
        (x1, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
        (x1, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
        ([8] * 7 + [19] + [8] * 3, [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89]),
    ]
    for i, (xs, ys) in enumerate(sets):
        left, top = 20 + 275 * (i % 2), 28 + 200 * (i // 2)
        f.rect(left, top, 245, 160, "muted", None, 1.2)
        ax = _Open(f, (left, top, 245, 160), (2, 21), (2, 14))
        ax.seg(2, 4, 21, 13.5, "path", 2.4)
        for x, y in zip(xs, ys):
            f.dot(ax.X(x), ax.Y(y), "active", 4.6)
        f.text(left + 6, top - 8, ("first", "second", "third", "fourth")[i], "ink", 14, "start", bold=True)
    return f


_GALTON = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0], [0, 0, 0, 0, 0, 0, 0, 1, 2, 1, 2, 7, 2, 4],
    [0, 0, 0, 0, 1, 3, 4, 3, 5, 10, 4, 9, 2, 2], [1, 0, 1, 0, 1, 1, 3, 12, 18, 14, 7, 4, 3, 3],
    [0, 0, 1, 16, 4, 17, 27, 20, 33, 25, 20, 11, 4, 5], [1, 0, 7, 11, 16, 25, 31, 34, 48, 21, 18, 4, 3, 0],
    [0, 3, 5, 14, 15, 36, 38, 28, 38, 19, 11, 4, 0, 0], [0, 3, 3, 5, 2, 17, 17, 14, 13, 4, 0, 0, 0, 0],
    [1, 0, 9, 5, 7, 11, 11, 7, 7, 5, 2, 1, 0, 0], [1, 1, 4, 4, 1, 5, 5, 0, 2, 0, 0, 0, 0, 0],
    [1, 0, 2, 4, 1, 2, 2, 1, 1, 0, 0, 0, 0, 0],
]


@figure("rg-galton")
def _():
    f = Fig(560, 440, "A field of circles: mid-parents from 63.5 to 73.5 inches to the right, children from 61.2 to 74.2 inches upwards. The largest circles lie near 68 for both. A flat full line rises by two thirds of an inch for each inch. A steep dashed line rises by three inches for each inch. Both cross in the middle.")
    ax = _Open(f, (110, 12, 360, 384), (62.5, 74.5), (60.4, 76.4))
    for i, row in enumerate(_GALTON):
        for j, k in enumerate(row):
            if k:
                f.dot(ax.X(73.5 - i), ax.Y(61.2 + j), "active", 1.75 * math.sqrt(k))
    for x in range(64, 75, 2):
        f.text(ax.X(x), 412, str(x), "ink", 12.5)
    for y in range(62, 75, 4):
        f.text(100, ax.Y(y) + 4.5, str(y), "ink", 12.5, "end")
    ax.seg(62.7, 68.09 + 0.646 * (62.7 - 68.3), 74.3, 68.09 + 0.646 * (74.3 - 68.3), "path", 3.4)
    y0, y1 = 60.6, 76.2
    f.line(ax.X(68.3 + 0.328 * (y0 - 68.09)), ax.Y(y0), ax.X(68.3 + 0.328 * (y1 - 68.09)), ax.Y(y1), "done", 3.2, dash="8 5")
    f.text(290, 434, "mid-parents, inches", "ink", 13.5)
    f.text(118, 24, "children", "ink", 13.5, "start")
    f.text(476, ax.Y(71.8), "from", "path", 13.5, "start", bold=True)
    f.text(476, ax.Y(71.8) + 17, "parents", "path", 13.5, "start", bold=True)
    f.text(ax.X(71.2), 24, "from children", "done", 13.5, "start", bold=True)
    return f


# -- 14.15 Bayesian inference ----------------------------------------------


def _beta(x, a, b):
    """Density of the beta distribution."""
    if x <= 0 or x >= 1:
        edge = (x <= 0 and a == 1) or (x >= 1 and b == 1)
        return (b if x <= 0 else a) if edge else 0.0
    return math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + (a - 1) * math.log(x) + (b - 1) * math.log(1 - x))


@figure("bi-worlds")
def _():
    f = Fig(560, 270, "Six pairs of bars for the worlds 0.5 to 1.0. The left bar of each pair is always 0.167. The right bars are 0.014, 0.035, 0.077, 0.149, 0.269 and 0.456.")
    ax = _Open(f, (30, 16, 510, 200), (0, 6), (0, 0.5))
    after = [p**5 for p in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0)]
    total = sum(after)
    for i, w in enumerate(after):
        for x, h, colour in ((i + 0.16, 1 / 6, "muted"), (i + 0.5, w / total, "path")):
            f.rect(ax.X(x), ax.Y(h), ax.X(x + 0.32) - ax.X(x), ax.Y(0) - ax.Y(h), colour, colour, 1.4)
        f.text(ax.X(i + 0.66), ax.Y(w / total) - 7, f"{w / total:.2f}", "path", 13, bold=True)
        f.text(ax.X(i + 0.5), 234, f"{0.5 + 0.1 * i:.1f}", "ink", 13)
    f.line(ax.X(0), ax.Y(0), ax.X(6), ax.Y(0), "ink", 1.5)
    f.text(285, 260, "share p of happy guests", "ink", 13.5)
    f.text(ax.X(0.1), ax.Y(0.19), "before", "muted", 14, "start", bold=True)
    f.text(ax.X(4.0), ax.Y(0.4), "after five happy guests", "path", 14, "middle", bold=True)
    return f


@figure("bi-houses")
def _():
    f = Fig(560, 300, "Two curves over the shares from 0.3 to 1. The curve for the Lantern rises slowly and is highest at 1. The curve for the Harbour is a narrow hill around 0.9.")
    ax = _Open(f, (30, 14, 500, 232), (0.3, 1.0), (0, 20))
    for a, b, colour in ((181, 21, "active"), (6, 1, "path")):
        f.poly([(ax.X(x), ax.Y(y)) for x, y in _under(ax, lambda x, a=a, b=b: _beta(x, a, b), 0.3, 1.0, 200)], colour, colour, 1, closed=True)
    _curve(ax, lambda x: _beta(x, 181, 21), 0.3, 1.0, "active", 3, 240)
    _curve(ax, lambda x: _beta(x, 6, 1), 0.3, 1.0, "path", 3, 120)
    f.line(ax.X(0.3), ax.Y(0), ax.X(1.0), ax.Y(0), "ink", 1.5)
    for t in range(3, 11):
        f.text(ax.X(t / 10), 265, f"{t / 10:.1f}", "ink", 12.5)
    f.text(ax.X(0.825), ax.Y(15), "Harbour, 180 of 200", "active", 14.5, "end", bold=True)
    f.text(ax.X(0.7), ax.Y(3.2), "Lantern, 5 of 5", "path", 14.5, "end", bold=True)
    f.text(280, 292, "share p of happy guests", "ink", 13.5)
    return f


@figure("bi-bells")
def _():
    f = Fig(560, 270, "Three bells over temperatures from 10 to 33 degrees. The prior is wide and stands at 20. The measurement stands at 26. The posterior is the narrowest and highest and stands at 24.2.")
    ax = _Open(f, (20, 14, 520, 200), (10, 33), (0, 0.255))
    post = math.sqrt(36 / 13)
    f.poly([(ax.X(x), ax.Y(y)) for x, y in _under(ax, lambda x: _bell_at(x, 314 / 13, post), 17, 31, 120)], "path", "path", 1, closed=True)
    _curve(ax, lambda x: _bell_at(x, 20, 3), 10, 33, "active", 2.8, 140)
    _curve(ax, lambda x: _bell_at(x, 26, 2), 10, 33, "done", 2.8, 140)
    _curve(ax, lambda x: _bell_at(x, 314 / 13, post), 10, 33, "path", 3.2, 140)
    f.line(ax.X(10), ax.Y(0), ax.X(33), ax.Y(0), "ink", 1.5)
    for t in (10, 15, 20, 25, 30):
        f.text(ax.X(t), 233, str(t), "ink", 12.5)
    f.text(ax.X(17.2), ax.Y(0.12), "prior", "active", 14.5, "end", bold=True)
    f.text(ax.X(27.9), ax.Y(0.15), "measurement", "done", 14.5, "start", bold=True)
    f.text(ax.X(22.2), ax.Y(0.215), "posterior", "path", 14.5, "end", bold=True)
    f.text(280, 261, "temperature of the lake, °C", "ink", 13.5)
    return f


@figure("bi-balls")
def _():
    f = Fig(560, 150, "A line from 0 to 1 with eight balls. The sixth from the left is marked as p. Five balls lie to its left and are hits, two lie to its right and are misses. Below the line the nine gaps are numbered from 1 to 9.")
    places = [0.07, 0.19, 0.27, 0.42, 0.53, 0.66, 0.79, 0.91]
    X = lambda t: 24 + 512 * t  # noqa: E731
    f.line(X(0), 70, X(1), 70, "ink", 2)
    for t, name in ((0, "0"), (1, "1")):
        f.line(X(t), 62, X(t), 78, "ink", 2)
        f.text(X(t), 52, name, "ink", 13)
    edges = [0, *places, 1]
    for i, (a, b) in enumerate(zip(edges, edges[1:])):
        f.text(X((a + b) / 2), 101, str(i + 1), "path" if i < 6 else "muted", 13.5, bold=i < 6)
    for i, t in enumerate(places):
        f.dot(X(t), 70, "warn" if i == 5 else "done" if i < 5 else "muted", 9 if i == 5 else 7.5)
    f.text(X(0.66), 46, "p", "warn", 16, bold=True)
    f.text(X(0.3), 30, "five hits", "done", 14.5, bold=True)
    f.text(X(0.85), 30, "two misses", "muted", 14.5, bold=True)
    f.text(X(0.33), 132, "six gaps on the left of p", "path", 14)
    f.text(X(0.83), 132, "three on the right", "muted", 14)
    return f


@figure("bi-arms")
def _():
    f = Fig(560, 280, "Three densities over the shares from 0 to 1. The first arm is a line rising from 0 to 2. The second is flat at 1. The third falls from 3 to 0.")
    ax = _Open(f, (30, 14, 500, 210), (0, 1), (0, 3.1))
    _curve(ax, lambda x: 2 * x, 0, 1, "path", 3.2, 2)
    _curve(ax, lambda x: 1.0, 0, 1, "active", 3.2, 2)
    _curve(ax, lambda x: 3 * (1 - x) ** 2, 0, 1, "warn", 3.2, 80)
    f.line(ax.X(0), ax.Y(0), ax.X(1), ax.Y(0), "ink", 1.5)
    for t in range(0, 11, 2):
        f.text(ax.X(t / 10), 243, f"{t / 10:.1f}", "ink", 12.5)
    f.text(ax.X(0.86), ax.Y(2.0), "one hit", "path", 14.5, "end", bold=True)
    f.text(ax.X(0.98), ax.Y(0.72), "not tried", "active", 14.5, "end", bold=True)
    f.text(ax.X(0.2), ax.Y(2.4), "two misses", "warn", 14.5, "start", bold=True)
    f.text(280, 271, "share p of the arm", "ink", 13.5)
    return f


# -- 14.16 information ------------------------------------------------------


@figure("in-tree")
def _():
    f = Fig(560, 330, "A tree that grows downwards. From the top a branch 0 ends at sun. A branch 1 forks into 0, which ends at cloud, and 1, which forks into rain and snow. Below it a bar of the same width is divided into one half, one quarter and two eighths.")
    X = lambda t: 30 + 500 * t  # noqa: E731
    level = [34, 96, 158, 220]
    for x0, y0, x1, y1, sign in ((0.5, 0, 0.25, 1, "0"), (0.5, 0, 0.75, 1, "1"), (0.75, 1, 0.625, 2, "0"), (0.75, 1, 0.875, 2, "1"), (0.875, 2, 0.8125, 3, "0"), (0.875, 2, 0.9375, 3, "1")):
        f.line(X(x0), level[y0], X(x1), level[y1], "ink", 2)
        side = -1 if x1 < x0 else 1
        f.text((X(x0) + X(x1)) / 2 + 12 * side, (level[y0] + level[y1]) / 2 - 3, sign, "ink", 14.5, bold=True)
    for x, y in ((0.5, 0), (0.75, 1), (0.875, 2)):
        f.dot(X(x), level[y], "ink", 4)
    for x, y, name, colour, a, b, size in ((0.25, 1, "sun", "path", 0, 0.5, "1/2"), (0.625, 2, "cloud", "active", 0.5, 0.75, "1/4"), (0.8125, 3, "rain", "done", 0.75, 0.875, "1/8"), (0.9375, 3, "snow", "compare", 0.875, 1, "1/8")):
        f.line(X(x), level[y] + 30, X(x), 264, colour, 1.4, dash=True)
        f.dot(X(x), level[y], colour, 7)
        f.text(X(x), level[y] + 21, name, colour, 14.5, bold=True)
        f.rect(X(a), 268, X(b) - X(a), 34, colour, colour, 1.6)
        f.text((X(a) + X(b)) / 2, 290, size, colour, 14, bold=True)
    f.text(280, 322, "the budget, all together 1", "ink", 13.5)
    return f


@figure("in-coin")
def _():
    f = Fig(560, 300, "A curve over the chances from 0 to 1. It starts at 0, climbs steeply, reaches 1 bit at 0.5 and falls back to 0 in the same way. Marked points: 0.1 with 0.469 and 0.5 with 1.")
    ax = _Open(f, (52, 18, 480, 224), (0, 1), (0, 1.08))
    h = lambda p: 0.0 if p <= 0 or p >= 1 else -p * math.log2(p) - (1 - p) * math.log2(1 - p)  # noqa: E731
    f.poly([(ax.X(x), ax.Y(y)) for x, y in _under(ax, h, 0, 1, 200)], "path", "path", 1, closed=True)
    _curve(ax, h, 0, 1, "path", 3.2, 240)
    f.line(ax.X(0), ax.Y(0), ax.X(1), ax.Y(0), "ink", 1.5)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(1.06), "ink", 1.5)
    for t in range(0, 11, 2):
        f.text(ax.X(t / 10), 262, f"{t / 10:.1f}", "ink", 12.5)
    for v, name in ((0.5, "0.5"), (1, "1")):
        f.line(ax.X(0) - 5, ax.Y(v), ax.X(0), ax.Y(v), "ink", 1.5)
        f.text(ax.X(0) - 10, ax.Y(v) + 4, name, "ink", 12.5, "end")
    for p, dx, dy, anchor in ((0.1, 16, 12, "start"), (0.5, 0, 26, "middle")):
        f.dot(ax.X(p), ax.Y(h(p)), "warn", 6)
        f.text(ax.X(p) + dx, ax.Y(h(p)) + dy, f"{h(p):.3f}" if p < 0.5 else "1 bit", "warn", 14.5, anchor, bold=True)
    f.text(292, 290, "chance p of one of the two results", "ink", 13.5)
    return f


@figure("in-wrong")
def _():
    f = Fig(560, 338, "Four columns, side by side. Sun is an eighth wide, the thick line is at 1 and the dashed line at 3. Cloud is a half wide, thick 2, dashed 1. Rain is a quarter wide, thick 3, dashed 2. Snow is an eighth wide, both at 3.")
    ax = _Open(f, (46, 24, 494, 240), (0, 1), (0, 3.2))
    left = 0.0
    rows = (("sun", 1 / 8, 1, 3), ("cloud", 1 / 2, 2, 1), ("rain", 1 / 4, 3, 2), ("snow", 1 / 8, 3, 3))
    for name, p, book, own in rows:
        f.rect(ax.X(left), ax.Y(book), ax.X(left + p) - ax.X(left), ax.Y(0) - ax.Y(book), "path", "path", 0.8)
        f.text(ax.X(left + p / 2), ax.Y(0) + 19, name, "ink", 14, bold=True)
        f.text(ax.X(left + p / 2), ax.Y(0) + 38, {1 / 8: "1/8", 1 / 4: "1/4", 1 / 2: "1/2"}[p], "ink", 13)
        left += p
    left = 0.0
    for name, p, book, own in rows:
        f.line(ax.X(left), ax.Y(book), ax.X(left + p), ax.Y(book), "path", 4)
        lift = 7 if own == book else 0
        f.line(ax.X(left) + 2, ax.Y(own) - lift, ax.X(left + p) - 2, ax.Y(own) - lift, "warn", 2.8, dash=True)
        left += p
    f.line(ax.X(0), ax.Y(0), ax.X(1), ax.Y(0), "ink", 1.5)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(3.2), "ink", 1.5)
    for v in (1, 2, 3):
        f.text(ax.X(0) - 9, ax.Y(v) + 4, str(v), "ink", 12.5, "end")
    f.text(ax.X(0.375), ax.Y(2) - 11, "with the old book", "path", 14, bold=True)
    f.text(ax.X(0.375), ax.Y(1) - 10, "with the right one", "warn", 14, bold=True)
    f.text(ax.X(0) + 6, 16, "signs", "ink", 12.5, "start")
    f.text(293, 325, "width = how often it really happens", "ink", 13.5)
    return f


@figure("in-two")
def _():
    f = Fig(560, 230, "Three bars of bits. The upper one is 1.811 long. Below it the barometer has 1 bit from the left end and the weather 1 bit up to the right end. The two overlap in a strip of 0.189.")
    X = lambda t: 40 + 265 * t  # noqa: E731
    f.rect(X(0.811), 86, X(1) - X(0.811), 122, "warn", "warn", 0)
    for a, b, y, name, colour in ((0, 1.811, 34, "both together, 1.811 bits", "ink"), (0, 1, 92, "barometer, 1 bit", "path"), (0.811, 1.811, 150, "weather, 1 bit", "active")):
        f.rect(X(a), y, X(b) - X(a), 36, colour, colour if colour != "ink" else None, 2)
        f.text((X(a) + X(b)) / 2 + (22 if colour == "active" else -22 if colour == "path" else 0), y + 23, name, colour, 14.5, bold=True)
    for t in (0.811, 1):
        f.line(X(t), 78, X(t), 208, "warn", 1.8, dash=True)
    f.text(X(0.9055), 224, "0.189 in both", "warn", 14, bold=True)
    return f


@figure("in-buoy")
def _():
    f = Fig(560, 350, "A tree with knots 1.00, 0.55, 0.30 and 0.15 from top to bottom. On the left hangs calm 0.45, then light 0.25, moderate 0.15, and at the bottom rough 0.10 and very rough 0.05.")
    xs = [58, 166, 274, 382, 490]
    knots = [((58 + 273) / 2, 28, "1.00"), ((166 + 355) / 2, 92, "0.55"), ((274 + 436) / 2, 156, "0.30"), (436, 220, "0.15")]
    leaves = [("calm", "0.45", "0", 92), ("light", "0.25", "10", 156), ("moderate", "0.15", "110", 220), ("rough", "0.10", "1110", 284), ("very rough", "0.05", "1111", 284)]
    for i, (x, y, _) in enumerate(knots):
        a = (xs[i], leaves[i][3])
        b = (knots[i + 1][0], knots[i + 1][1]) if i < 3 else (xs[4], leaves[4][3])
        for (u, v), sign, side in ((a, "0", -1), (b, "1", 1)):
            f.line(x, y, u, v, "ink", 2)
            f.text((x + u) / 2 + 11 * side, (y + v) / 2 - 5, sign, "ink", 14, bold=True)
    for x, y, name in knots:
        f.rect(x - 25, y - 14, 50, 28, "active", "active", 1.6)
        f.text(x, y + 5, name, "active", 14, bold=True)
    for x, (name, chance, word, y) in zip(xs, leaves):
        f.rect(x - 25, y - 14, 50, 28, "path", "path", 1.6)
        f.text(x, y + 5, chance, "path", 14, bold=True)
        f.text(x, y + 33, name, "ink", 13.5)
        f.text(x, y + 53, word, "path", 14.5, bold=True)
    return f


@figure("in-thirteen")
def _():
    f = Fig(700, 200, "Two bars of the same length. The upper one is divided into the thirteen chances 0.20, 0.18, three times 0.10, two times 0.06, four times 0.04, 0.03 and 0.01. The lower one is divided into 1/4, four times 1/8, 1/16, five times 1/32 and two times 1/64. Thin lines join the borders.")
    chances = [0.20, 0.18, 0.10, 0.10, 0.10, 0.06, 0.06, 0.04, 0.04, 0.04, 0.04, 0.03, 0.01]
    believed = [2.0**-n for n in (2, 3, 3, 3, 3, 4, 5, 5, 5, 5, 5, 6, 6)]
    X = lambda t: 20 + 660 * t  # noqa: E731
    a = b = 0.0
    for i, (p, q) in enumerate(zip(chances, believed)):
        for start, w, y, colour in ((a, p, 34, "path"), (b, q, 126, "active")):
            f.rect(X(start), y, X(start + w) - X(start), 38, colour, colour if i % 2 == 0 else None, 1.5)
        if i < 6:
            f.text(X(a + p / 2), 58, f"{p:.2f}", "path", 13.5, bold=True)
            f.text(X(b + q / 2), 150, {2: "1/4", 3: "1/8", 4: "1/16"}[(2, 3, 3, 3, 3, 4)[i]], "active", 13.5, bold=True)
        a, b = a + p, b + q
        if i < 12:
            f.line(X(a), 74, X(b), 124, "muted", 1.1)
    f.text(20, 24, "how often the messages come", "path", 14, "start", bold=True)
    f.text(20, 186, "what the words believe", "active", 14, "start", bold=True)
    return f


# -- 14.17 mixed practice ---------------------------------------------------


def _small(f, xr, yr, box=(38, 12, 240, 170)):
    """Axes for a picture that stands inside a solution."""
    ax = _Open(f, box, xr, yr)
    f.line(ax.X(xr[0]), ax.Y(yr[0]), ax.X(xr[1]), ax.Y(yr[0]), "ink", 1.5)
    f.line(ax.X(xr[0]), ax.Y(yr[0]), ax.X(xr[0]), ax.Y(yr[1]), "ink", 1.5)
    return ax


@figure("mq-suitcase")
def _():
    f = Fig(290, 236, "Three bands over the waiting time from 0 to 19 minutes, together always 1. The band for later is large at the beginning and vanishes at the end. The bands for lost and for the next minute are thin for ten minutes and share everything at 19 minutes.")
    ax = _small(f, (0, 19), (0, 1))
    left = lambda t: 0.05 + 0.95 * (1 - t / 20)  # noqa: E731
    ts = [19 * i / 80 for i in range(81)]
    low = [(ax.X(t), ax.Y(0.05 / left(t))) for t in ts]
    mid = [(ax.X(t), ax.Y(0.0975 / left(t))) for t in ts]
    f.poly([(ax.X(0), ax.Y(1)), (ax.X(19), ax.Y(1))] + mid[::-1], "muted", "muted", 0, closed=True)
    f.poly(mid + low[::-1], "path", "path", 0, closed=True)
    f.poly([(ax.X(0), ax.Y(0)), *low, (ax.X(19), ax.Y(0))], "warn", "warn", 0, closed=True)
    f.poly(mid, "path", None, 2.6)
    f.poly(low, "warn", None, 2.6)
    for t in (0, 5, 10, 15, 19):
        f.text(ax.X(t), 200, str(t), "ink", 12)
    for v in (0.5, 1):
        f.text(ax.X(0) - 7, ax.Y(v) + 4, f"{v:g}", "ink", 12, "end")
    f.text(ax.X(7), ax.Y(0.62), "comes later", "ink", 13.5, bold=True)
    f.text(ax.X(13.4), ax.Y(0.38), "next minute", "path", 13, "end", bold=True)
    f.line(ax.X(13.6), ax.Y(0.37), ax.X(16.6), ax.Y(0.33), "path", 1.3)
    f.text(ax.X(18.6), ax.Y(0.12), "lost", "warn", 13.5, "end", bold=True)
    f.text(158, 226, "minutes waited", "ink", 13)
    return f


@figure("mq-auction")
def _():
    f = Fig(290, 226, "Two hills over the estimates from 400 to 1,700 euros. The wide one has its middle at the true value 1,000. The narrower and higher one is shifted to the right, with its mean at 1,284.")
    ax = _Open(f, (10, 12, 270, 160), (400, 1700), (0, 0.0036))
    one = lambda x: _bell_at(x, 1000, 200)  # noqa: E731
    below = lambda x: 0.5 * (1 + math.erf((x - 1000) / (200 * math.sqrt(2))))  # noqa: E731
    most = lambda x: 8 * below(x) ** 7 * one(x)  # noqa: E731
    f.poly([(ax.X(x), ax.Y(y)) for x, y in _under(ax, most, 700, 1700, 120)], "warn", "warn", 1, closed=True)
    _curve(ax, one, 400, 1700, "path", 2.8, 120)
    _curve(ax, most, 700, 1700, "warn", 3, 120)
    f.line(10, ax.Y(0), 280, ax.Y(0), "ink", 1.5)
    f.line(ax.X(1000), ax.Y(0), ax.X(1000), ax.Y(0.0021), "path", 1.6, dash=True)
    f.line(ax.X(1284), ax.Y(0), ax.X(1284), ax.Y(0.0031), "warn", 1.6, dash=True)
    f.text(ax.X(1000), 190, "1,000", "path", 13, bold=True)
    f.text(ax.X(1284), 190, "1,284", "warn", 13, bold=True)
    f.text(ax.X(770), ax.Y(0.00155), "one", "path", 13.5, "end", bold=True)
    f.text(ax.X(1395), ax.Y(0.0029), "the highest", "warn", 13.5, "start", bold=True)
    f.text(ax.X(1395), ax.Y(0.0029) + 17, "of eight", "warn", 13.5, "start", bold=True)
    f.text(145, 216, "estimate in euros", "ink", 13)
    return f


@figure("mq-glacier")
def _():
    f = Fig(290, 246, "Six points from year 0 to year 5 close to a line that climbs by 10.8 metres a year. Around the line a band that becomes wider towards year 13. A dashed level at 120 metres meets the line in year 10.8.")
    ax = _small(f, (0, 13), (0, 160), (42, 12, 238, 180))
    wide = lambda t: 2.776 * 2.387 * math.sqrt(1 + 1 / 6 + (t - 2.5) ** 2 / 17.5)  # noqa: E731
    ts = [13 * i / 60 for i in range(61)]
    up = [(ax.X(t), ax.Y(3 + 10.8 * t + wide(t))) for t in ts]
    down = [(ax.X(t), ax.Y(max(0, 3 + 10.8 * t - wide(t)))) for t in ts]
    f.poly(up + down[::-1], "path", "path", 0, closed=True)
    ax.seg(0, 3, 13, 143.4, "path", 2.8)
    f.line(ax.X(0), ax.Y(120), ax.X(13), ax.Y(120), "warn", 1.8, dash=True)
    for t, y in enumerate((3, 12, 27, 34, 49, 55)):
        f.dot(ax.X(t), ax.Y(y), "ink", 4.2)
    f.dot(ax.X(10.83), ax.Y(120), "warn", 5.5)
    for t in (0, 5, 10):
        f.text(ax.X(t), 210, str(t), "ink", 12)
    for v in (50, 100, 150):
        f.text(ax.X(0) - 6, ax.Y(v) + 4, str(v), "ink", 12, "end")
    f.text(ax.X(0.4), ax.Y(120) - 7, "end of the view", "warn", 13, "start", bold=True)
    f.text(161, 236, "year", "ink", 13)
    f.text(ax.X(0) + 6, 22, "metres", "ink", 12, "start")
    return f


@figure("mq-chain")
def _():
    f = Fig(290, 226, "Two hills over the strength from 8.5 to 14.5 kilonewtons. The wide one of a single link has its middle at 12. The one of the weakest of 150 links is narrow and high and has its top near 10. A dashed line at 9.5 cuts off the left end of the narrow hill.")
    ax = _Open(f, (10, 12, 270, 160), (8.5, 14.5), (0, 1.35))
    link = lambda x: _bell_at(x, 12, 0.8)  # noqa: E731
    above = lambda x: 0.5 * (1 - math.erf((x - 12) / (0.8 * math.sqrt(2))))  # noqa: E731
    weakest = lambda x: 150 * above(x) ** 149 * link(x)  # noqa: E731
    f.poly([(ax.X(x), ax.Y(y)) for x, y in _under(ax, weakest, 8.5, 9.5, 60)], "warn", "warn", 1, closed=True)
    _curve(ax, link, 8.5, 14.5, "path", 2.8, 140)
    _curve(ax, weakest, 8.5, 11.6, "active", 3, 160)
    f.line(10, ax.Y(0), 280, ax.Y(0), "ink", 1.5)
    f.line(ax.X(9.5), ax.Y(0), ax.X(9.5), ax.Y(1.1), "warn", 1.8, dash=True)
    for t in (12, 14):
        f.text(ax.X(t), 190, str(t), "ink", 12)
    f.text(ax.X(9.5), 190, "9.5", "warn", 12.5, bold=True)
    f.text(ax.X(10.35), ax.Y(1.12), "weakest of 150", "active", 13.5, "start", bold=True)
    f.text(ax.X(12.9), ax.Y(0.4), "one link", "path", 13.5, "start", bold=True)
    f.text(145, 216, "strength in kilonewtons", "ink", 13)
    return f


@figure("mq-chord")
def _():
    f = Fig(290, 150, "Three round tables with the triangle of equal sides. In the first the ends are points on the edge, and one of three arcs is marked. In the second the distance from the centre is marked from 0 to a half. In the third the inner circle with half the radius is filled.")
    r = 42
    for k, (cx, name, value) in enumerate(((49, "ends", "1/3"), (145, "distance", "1/2"), (241, "middle", "1/4"))):
        cy = 52
        P = lambda deg, q=1.0, cx=cx, cy=cy: (cx + q * r * math.cos(math.radians(deg)), cy - q * r * math.sin(math.radians(deg)))  # noqa: E731
        if k == 2:
            f.circle(cx, cy, r / 2, "path", "path", 1.5)
        f.circle(cx, cy, r, "ink", None, 1.6)
        f.poly([P(90), P(210), P(330)], "muted", None, 1.6, closed=True)
        if k == 0:
            f.poly([P(a) for a in range(210, 331, 6)], "path", None, 5)
            f.line(*P(90), *P(262), "warn", 2.4)
            f.dot(*P(90), "ink", 4)
        if k == 1:
            f.line(cx, cy, *P(270), "ink", 1.4)
            f.line(cx, cy, *P(270, 0.5), "path", 5)
            y = cy + 0.28 * r
            half = r * math.sqrt(1 - 0.28**2)
            f.line(cx - half, y, cx + half, y, "warn", 2.4)
        if k == 2:
            a, b = P(65), P(188)
            f.line(*a, *b, "warn", 2.4)
            f.dot((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, "ink", 4)
        f.text(cx, 118, name, "ink", 13)
        f.text(cx, 139, value, "path", 15, bold=True)
    return f


@figure("mq-rumour")
def _():
    f = Fig(290, 250, "A curve from 0.2 at the left to 1 at the right, and the diagonal. They meet at two thirds and at 1. A staircase starts at 0, climbs to 0.2, 0.312, 0.385 and on, and comes close to the first meeting point.")
    ax = _small(f, (0, 1), (0, 1), (38, 12, 200, 200))
    g = lambda q: 0.2 + 0.5 * q + 0.3 * q * q  # noqa: E731
    ax.seg(0, 0, 1, 1, "muted", 1.8)
    _curve(ax, g, 0, 1, "path", 3, 80)
    q = 0.0
    for _ in range(9):
        ax.seg(q, q, q, g(q), "warn", 1.9)
        ax.seg(q, g(q), g(q), g(q), "warn", 1.9)
        q = g(q)
    f.dot(ax.X(2 / 3), ax.Y(2 / 3), "warn", 5)
    f.dot(ax.X(1), ax.Y(1), "ink", 4.5)
    for v, name in ((0.2, "0.2"), (1, "1")):
        f.text(ax.X(0) - 6, ax.Y(v) + 4, name, "ink", 12, "end")
    f.text(ax.X(2 / 3), 231, "2/3", "warn", 13, bold=True)
    f.line(ax.X(2 / 3), ax.Y(2 / 3), ax.X(2 / 3), ax.Y(0), "warn", 1.3, dash=True)
    f.text(ax.X(0), 231, "0", "ink", 12)
    f.text(ax.X(1), 231, "1", "ink", 12)
    f.text(ax.X(0.36), ax.Y(0.62), "right side", "path", 13.5, "end", bold=True)
    return f


@figure("mq-road")
def _():
    f = Fig(290, 236, "Costs of one day in thousands of euros over the chance of an avalanche from 0 to 0.03. A level line at 30 for the closed road, a line from 0 to 60 for the open road. They cross at 0.015.")
    ax = _small(f, (0, 0.03), (0, 62), (42, 12, 236, 170))
    ax.seg(0, 30, 0.03, 30, "active", 3)
    ax.seg(0, 0, 0.03, 60, "path", 3)
    f.line(ax.X(0.015), ax.Y(0), ax.X(0.015), ax.Y(30), "warn", 1.8, dash=True)
    f.dot(ax.X(0.015), ax.Y(30), "warn", 5.5)
    f.text(ax.X(0), 200, "0", "ink", 12)
    f.text(ax.X(0.015), 200, "0.015", "warn", 13, bold=True)
    f.text(ax.X(0.0288), 200, "0.03", "ink", 12)
    for v in (30, 60):
        f.text(ax.X(0) - 6, ax.Y(v) + 4, str(v), "ink", 12, "end")
    f.text(ax.X(0.001), ax.Y(30) - 9, "closed", "active", 13.5, "start", bold=True)
    f.text(ax.X(0.0215), ax.Y(47), "open", "path", 13.5, "end", bold=True)
    f.text(160, 226, "chance of an avalanche", "ink", 13)
    f.text(ax.X(0) + 6, 22, "thousand euros a day", "ink", 12, "start")
    return f


# -- 14.18 paper lab --------------------------------------------------------


def _two(p):
    """Entropy of two chances p and 1 - p in bits."""
    return 0.0 if p <= 0 or p >= 1 else -p * math.log2(p) - (1 - p) * math.log2(1 - p)


@figure("lab14-letters")
def _():
    f = Fig(560, 300, "Three circles A, B and C with arrows between them. From A to B 4/5 and to C 1/5. From B to A 1/2 and to itself 1/2. From C to A 1/2, to B 2/5 and to itself 1/10. The circles have areas like 9, 16 and 2.")
    A, B, C = (150, 96), (420, 96), (285, 236)
    r = {"A": 33, "B": 44, "C": 20}

    def go(p, q, rp, rq, shift, name, dx, dy, colour):
        ux, uy = q[0] - p[0], q[1] - p[1]
        size = math.hypot(ux, uy)
        ux, uy = ux / size, uy / size
        ox, oy = -uy * shift, ux * shift
        f.line(p[0] + ux * (rp + 3) + ox, p[1] + uy * (rp + 3) + oy, q[0] - ux * (rq + 5) + ox, q[1] - uy * (rq + 5) + oy, colour, 2.6, arrow=True)
        f.text((p[0] + q[0]) / 2 + ox + dx, (p[1] + q[1]) / 2 + oy + dy, name, colour, 15, bold=True)

    go(A, B, r["A"], r["B"], -11, "4/5", 0, -9, "path")
    go(B, A, r["B"], r["A"], -11, "1/2", 0, 20, "active")
    go(A, C, r["A"], r["C"], 9, "1/5", -20, 14, "path")
    go(C, A, r["C"], r["A"], 9, "1/2", 20, -2, "compare")
    go(C, B, r["C"], r["B"], 0, "2/5", 22, 12, "compare")
    for (x, y), name, colour in ((A, "A", "path"), (B, "B", "active"), (C, "C", "compare")):
        f.circle(x, y, r[name], colour, colour, 2.4)
        f.text(x, y + 7, name, colour, 20, bold=True)
    f.arc(B[0] + 58, B[1] - 34, 27, 215, 455, "active", 2.6)
    f.text(B[0] + 101, B[1] - 36, "1/2", "active", 15, bold=True)
    f.arc(C[0] - 4, C[1] + 31, 17, 160, 380, "compare", 2.6)
    f.text(C[0] - 48, C[1] + 48, "1/10", "compare", 15, bold=True)
    return f


@figure("lab14-typical")
def _():
    f = Fig(560, 300, "Three distributions of the surprise per letter around 1.75. For 8 letters broad bars from 1 to 3, for 80 letters a narrow hill, for 800 letters a needle.")
    ax = _Open(f, (24, 20, 512, 212), (1, 2.75), (0, 14.5))
    base = {0: 1.0}
    f.line(ax.X(1), ax.Y(0), ax.X(2.75), ax.Y(0), "ink", 1.5)

    def spread(n):
        out = [1.0]
        for _ in range(n):
            new = [0.0] * (len(out) + 3)
            for k, w in enumerate(out):
                new[k + 1] += w / 2
                new[k + 2] += w / 4
                new[k + 3] += w / 4
            out = new
        return out

    for n, colour, width in ((8, "compare", 2.4), (80, "path", 2.6), (800, "warn", 2.6)):
        w = spread(n)
        points = [(k / n, p * n) for k, p in enumerate(w) if 1 <= k / n <= 2.75]
        f.poly([(ax.X(1), ax.Y(0))] + [(ax.X(x), ax.Y(y)) for x, y in points] + [(ax.X(2.75), ax.Y(0))], colour, colour, 0, closed=True)
        f.poly([(ax.X(x), ax.Y(y)) for x, y in points], colour, None, width)
    for t in (1, 1.25, 1.5, 1.75, 2, 2.25, 2.5):
        f.line(ax.X(t), ax.Y(0), ax.X(t), ax.Y(0) + 5, "ink", 1.5)
        f.text(ax.X(t), 254, f"{t:g}", "ink", 12.5)
    f.text(ax.X(1.82), ax.Y(12.2), "800 letters", "warn", 14.5, "start", bold=True)
    f.text(ax.X(1.94), ax.Y(3.3), "80 letters", "path", 14.5, "start", bold=True)
    f.text(ax.X(2.2), ax.Y(1.15), "8 letters", "compare", 14.5, "start", bold=True)
    f.text(280, 286, "surprise of the whole message, per letter, in bits", "ink", 13.5)
    return f


@figure("lab14-capacity")
def _():
    f = Fig(560, 320, "Over the chance of an error from 0 to 1 a curve that starts at 1, falls steeply to 0 at one half and climbs back to 1. A dashed straight line from 1 down to 0 at chance 1 lies above it on the left. Marked: 0.01 with 0.919, 0.11 with one half, 0.9 with 0.531.")
    ax = _Open(f, (52, 18, 480, 240), (0, 1), (0, 1.06))
    f.line(ax.X(0), ax.Y(0), ax.X(1), ax.Y(0), "ink", 1.5)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(1.05), "ink", 1.5)
    good = lambda p: 1 - _two(p)  # noqa: E731
    f.line(ax.X(0), ax.Y(1), ax.X(1), ax.Y(0), "muted", 2, dash=True)
    _curve(ax, good, 0, 1, "path", 3.2, 400)
    for p, name, dx, dy, anchor in ((0.01, "0.919", 16, 3, "start"), (0.11, "0.500", 14, -4, "start"), (0.5, "0", 0, -14, "middle"), (0.9, "0.531", -14, 0, "end")):
        f.dot(ax.X(p), ax.Y(good(p)), "warn", 6)
        f.text(ax.X(p) + dx, ax.Y(good(p)) + dy, name, "warn", 14.5, anchor, bold=True)
    f.text(ax.X(0.42), ax.Y(0.66), "share of right digits", "muted", 13.5, "start", bold=True)
    for t in range(0, 11, 2):
        f.text(ax.X(t / 10), 278, f"{t / 10:.1f}", "ink", 12.5)
    for v in (0.5, 1):
        f.text(ax.X(0) - 9, ax.Y(v) + 4, f"{v:g}", "ink", 12.5, "end")
    f.text(292, 308, "chance that a digit is turned round", "ink", 13.5)
    return f


@figure("lab14-seven")
def _():
    f = Fig(560, 330, "Three circles that overlap. In the middle X7. In the overlaps of two circles X6, X5 and X3. In the parts that belong to one circle only X4, X2 and X1. The first circle has 4, 5, 6, 7, the second 2, 3, 6, 7, the third 1, 3, 5, 7.")
    R, d = 96, 58
    centres = [(280 + d * math.cos(math.radians(a)), 168 - d * math.sin(math.radians(a))) for a in (90, 210, 330)]
    for (x, y), colour in zip(centres, ("path", "active", "compare")):
        f.circle(x, y, R, colour, None, 3)
    put = lambda a, far: (280 + far * math.cos(math.radians(a)), 168 - far * math.sin(math.radians(a)) + 7)  # noqa: E731
    for name, spot, colour in (("4", put(90, 108), "path"), ("2", put(210, 108), "active"), ("1", put(330, 108), "compare"), ("6", put(150, 66), "ink"), ("5", put(30, 66), "ink"), ("3", put(270, 66), "ink"), ("7", put(0, 0), "ink")):
        f.text(*spot, name, colour, 22, bold=True)
    f.text(168, 52, "α even", "path", 15.5, "end", bold=True)
    f.text(116, 226, "β even", "active", 15.5, "end", bold=True)
    f.text(444, 226, "γ even", "compare", 15.5, "start", bold=True)
    return f


@figure("lab14-trade")
def _():
    f = Fig(290, 300, "Rates from 0 to 1 against the chance of a damaged message, from 1 down to 0.0001. Repeated three, five and seven times: rates one third, one fifth and one seventh, chances 0.26, 0.01 and 0.0003. Hamming's codes with 7, 15 and 31 positions lie at the top right. The drawn code lies far below, at rate 0.85. A dashed line at 0.919.")
    ax = _small(f, (0, 1), (-4, 0), (50, 12, 230, 214))
    for k in range(-3, 1):
        f.line(ax.X(0), ax.Y(k), ax.X(1), ax.Y(k), "muted", 0.7)
    for k, name in ((0, "1"), (-1, "0.1"), (-2, "0.01"), (-3, "0.001")):
        f.text(ax.X(0) - 6, ax.Y(k) + 4, name, "ink", 12, "end")
    f.line(ax.X(0.919), ax.Y(-4), ax.X(0.919), ax.Y(0), "warn", 2, dash=True)
    f.text(ax.X(0.9), ax.Y(-3.72), "C", "warn", 14.5, "end", bold=True)
    one = lambda k: sum(math.comb(k, j) * 0.01**j * 0.99 ** (k - j) for j in range((k + 1) // 2, k + 1))  # noqa: E731
    block = lambda n: 1 - 0.99**n - n * 0.01 * 0.99 ** (n - 1)  # noqa: E731
    for k in (3, 5, 7):
        y = math.log10(1 - (1 - one(k)) ** 1000)
        f.dot(ax.X(1 / k), ax.Y(y), "active", 5.5)
        side = -1 if k == 3 else 1
        f.text(ax.X(1 / k) + 10 * side, ax.Y(y) + 5, f"{k} times", "active", 13, "end" if k == 3 else "start", bold=True)
    for n, m in ((7, 4), (15, 11), (31, 26)):
        f.dot(ax.X(m / n), ax.Y(math.log10(1 - (1 - block(n)) ** (1000 / m))), "path", 5.5)
    f.text(ax.X(0.73), ax.Y(-0.62), "Hamming", "path", 13, bold=True)
    f.dot(ax.X(0.85), ax.Y(math.log10(0.0020)), "warn", 5.5)
    f.text(ax.X(0.81), ax.Y(math.log10(0.0020)) + 5, "drawn", "warn", 13, "end", bold=True)
    for v in (0, 0.5, 1):
        f.text(ax.X(v), 246, f"{v:g}", "ink", 12)
    f.text(165, 268, "rate", "ink", 13)
    f.text(165, 290, "height: message damaged", "ink", 13)
    return f


def _lab14_run(seed, n=3, size=60):
    rng, t, out = random.Random(seed), n, []
    while t < size:
        if rng.random() < n / (t + 1):
            out.append((t, rng.randrange(n)))
        t += 1
    return out


@figure("lab14-reservoir")
def _():
    f = Fig(560, 268, "A strip of 60 records. The first three are taken. After that arcs jump over the records that are not even looked at, to the records 4, 9, 18, 19, 31, 34, 39 and 52. The arcs become longer. Below three rows show who sits in the three places at which time.")
    X = lambda k: 22 + 8.7 * k  # noqa: E731
    taken = _lab14_run(37)
    for k in range(60):
        colour = "active" if k < 3 else ("path" if any(k == t for t, _ in taken) else "muted")
        f.rect(X(k), 92, 7.2, 24, colour, colour, 1)
    last = 2
    for t, _ in taken:
        a, b = X(last) + 3.6, X(t) + 3.6
        if t - last > 1:
            high = min(62, 12 + 2.4 * (t - last))
            pts = [(a + (b - a) * i / 24, 88 - high * math.sin(math.pi * i / 24)) for i in range(25)]
            f.poly(pts, "path", None, 2)
        last = t
    rows = [[(0, k)] for k in range(3)]
    for t, place in taken:
        rows[place].append((t, t))
    for place, row in enumerate(rows):
        y = 150 + 32 * place
        for i, (start, who) in enumerate(row):
            end = row[i + 1][0] if i + 1 < len(row) else 60
            colour = "active" if who < 3 else "path"
            f.rect(X(start) if start else X(0), y, X(end) - (X(start) if start else X(0)) - 2, 22, colour, colour, 1.2)
            if end - start > 2:
                f.text((X(start) + X(end)) / 2 - 1, y + 16, str(who + 1), colour, 13, bold=True)
    f.text(280, 260, "records 1 to 60, and who sits in the three places meanwhile", "ink", 13.5)
    return f


@figure("lab14-angle")
def _():
    f = Fig(560, 300, "Left a circle around the true value with a diagonal. The diagonal belongs to the error of the mean, the line at right angles to it belongs to s. The angle theta goes from that line to the ray through the point. Right three curves over z: for two measurements low with long tails, for four higher, for ten a narrow hill.")
    cx, cy, r = 140, 146, 104
    f.circle(cx, cy, r, "muted", None, 1.6)
    f.line(cx - r - 12, cy, cx + r + 12, cy, "ink", 1.4)
    f.line(cx, cy + r + 12, cx, cy - r - 12, "ink", 1.4)
    c = math.cos(math.pi / 4)
    f.line(cx - 112 * c, cy + 112 * c, cx + 112 * c, cy - 112 * c, "path", 2, dash=True)
    a = math.radians(45 + 28)
    px, py = cx + r * math.cos(a), cy - r * math.sin(a)
    f.line(cx, cy, px, py, "warn", 3)
    f.dot(px, py, "warn", 6)
    f.line(cx, cy, cx - 112 * c, cy - 112 * c, "active", 2, dash=True)
    f.arc(cx, cy, 46, 73, 135, "warn", 2.4)
    f.text(cx - 14, cy - 54, "θ", "warn", 16, bold=True)
    f.text(cx - r * c - 14, cy - r * c - 8, "s", "active", 14.5, "end", bold=True)
    f.text(cx + r * c + 14, cy - r * c - 8, "mean", "path", 13.5, "start", bold=True)
    f.text(cx + r + 14, cy + 17, "x₁", "ink", 14, bold=True)
    f.text(cx - 15, cy - r - 4, "x₂", "ink", 14, bold=True)
    ax = _Open(f, (300, 24, 246, 224), (-3, 3), (0, 1.25))
    f.line(ax.X(-3), ax.Y(0), ax.X(3), ax.Y(0), "ink", 1.5)

    def curve(n):
        size = math.gamma(n / 2) / math.gamma((n - 1) / 2) / math.sqrt(math.pi)
        return lambda z: size * (1 + z * z) ** (-n / 2)

    for n, colour in ((10, "path"), (4, "active"), (2, "warn")):
        _curve(ax, curve(n), -3, 3, colour, 2.8, 160)
    f.text(ax.X(0.42), ax.Y(1.05), "n = 10", "path", 14, "start", bold=True)
    f.text(ax.X(0.85), ax.Y(0.42), "n = 4", "active", 14, "start", bold=True)
    f.text(ax.X(1.75), ax.Y(0.15), "n = 2", "warn", 14, "start", bold=True)
    for t in (-2, -1, 0, 1, 2):
        f.text(ax.X(t), 268, f"{t}".replace("-", "−"), "ink", 12.5)
    f.text(ax.X(0), 291, "z", "ink", 14)
    return f


@figure("lab14-sleep")
def _():
    f = Fig(290, 300, "Ten patients, one row each. A mark for the first drug and one for the second, joined by a line. In nine rows the second mark lies further to the right, in one row both are at the same place.")
    ax = _Open(f, (34, 10, 246, 236), (-2, 6), (0, 10))
    one = (0.7, -1.6, -0.2, -1.2, -0.1, 3.4, 3.7, 0.8, 0, 2.0)
    two = (1.9, 0.8, 1.1, 0.1, -0.1, 4.4, 5.5, 1.6, 4.6, 3.4)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(10), "muted", 1.4, dash=True)
    for k, (a, b) in enumerate(zip(one, two)):
        y = ax.Y(9.5 - k)
        f.line(ax.X(a), y, ax.X(b), y, "muted", 2.4)
        f.dot(ax.X(a), y, "path", 5)
        f.hollow(ax.X(b), y, "warn", 5) if a == b else f.dot(ax.X(b), y, "warn", 5)
        f.text(22, y + 4, str(k + 1), "ink", 12)
    f.line(ax.X(-2), ax.Y(0), ax.X(6), ax.Y(0), "ink", 1.5)
    for t in (-2, 0, 2, 4, 6):
        f.text(ax.X(t), 264, f"{t}".replace("-", "−"), "ink", 12)
    f.text(158, 290, "hours of sleep gained", "ink", 13)
    return f


@figure("lab14-security")
def _():
    f = Fig(560, 340, "The chance to be mistaken, on a scale of powers of ten, over z from 0 to 1.5. The curve for ten measurements falls slowly to about one in 1,350. The bell with the root of 7 falls faster, the bell with the root of 10 fastest. The points that Student printed for the bell with the root of 7 lie on its curve up to 0.9, lie below it from 1.0 to 1.3, and are back on it at 1.4.")
    ax = _Open(f, (62, 16, 476, 254), (0, 1.5), (-6, 0))
    f.line(ax.X(0), ax.Y(-6), ax.X(1.5), ax.Y(-6), "ink", 1.5)
    f.line(ax.X(0), ax.Y(-6), ax.X(0), ax.Y(0), "ink", 1.5)
    for k in range(-6, 1):
        f.line(ax.X(0), ax.Y(k), ax.X(1.5), ax.Y(k), "muted", 0.7)
        f.text(ax.X(0) - 8, ax.Y(k) + 4, {0: "1", -1: "0.1", -2: "0.01", -3: "0.001"}.get(k, f"10{str(-k).translate(str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹'))}".replace("10", "10⁻")), "ink", 12.5, "end")
    over = lambda x: math.log10(0.5 * math.erfc(x / math.sqrt(2)))  # noqa: E731
    size = math.gamma(5) / math.gamma(4.5) / math.sqrt(math.pi)

    def own(z):
        steps = 400
        h = math.atan(z) / steps
        return math.log10(0.5 - h * sum(size * math.cos((i + 0.5) * h) ** 8 for i in range(steps)))

    _curve(ax, own, 0, 1.5, "path", 3.2, 60)
    _curve(ax, lambda z: over(z * math.sqrt(7)), 0, 1.5, "active", 2.8, 90)
    _curve(ax, lambda z: over(z * math.sqrt(10)), 0, 1.5, "warn", 2.8, 90)
    printed = (0.60411, 0.70159, 0.78641, 0.85520, 0.90691, 0.94375, 0.96799, 0.98253, 0.99137, 0.99820, 0.99926, 0.99971, 0.99986, 0.99989, 0.99999)
    for k, p in enumerate(printed, 1):
        f.dot(ax.X(k / 10), ax.Y(math.log10(1 - p)), "active", 4.6)
    for t in (0, 0.3, 0.6, 0.9, 1.2, 1.5):
        f.text(ax.X(t), 290, f"{t:g}", "ink", 12.5)
    for k, (name, colour) in enumerate((("ten measurements", "path"), ("bell with √7", "active"), ("bell with √10", "warn"))):
        y = ax.Y(-0.42 - 0.5 * k)
        f.line(ax.X(0.97), y - 5, ax.X(1.05), y - 5, colour, 3)
        f.text(ax.X(1.07), y, name, colour, 14.5, "start", bold=True)
    f.text(300, 322, "z, the distance of the mean in units of s", "ink", 13.5)
    return f
